# DeliVali/cogito-estella

## Resumen

Cogito Estella (v0.20.1) es un conjunto de cabezas decodificadoras no autorregresivas que convierten embeddings de frases en tripletas de grafo de conocimiento (sujeto, relación, objeto) en un único paso forward. Lo desarrolla DeliVali y forma parte del paquete `cogito-mcp`, una memoria de documentos y código para agentes que responde preguntas en unos pocos cientos de tokens. El modelo no es un generador de texto: es un extractor estructurado de conocimiento pensado para alimentar pipelines de GraphRAG y memoria de agentes.

La pieza central es un ensemble de cabezas sobre el encoder `facebook/m2m100_418M` (revisión `55c2e61b`), con pooling propio entrenado sobre frases en inglés de hasta 128 tokens. El ensemble decodifica 76 relaciones sobre un vocabulario de 20 000 entidades y reporta un Triple F1 de 0,852 en un conjunto de validación con combinaciones entidad-relación nunca vistas en entrenamiento. El repositorio incluye además cabezas de investigación independientes para extracción de llamadas a herramientas (F1 1,000) y para líneas de código Python con adaptación LoRA (F1 0,979).

Es relevante ahora porque propone una alternativa determinista y barata en cómputo a la extracción de grafos mediante LLM generativo: una sola pasada del encoder produce tanto el grafo como el vector de recuperación, con una mejora reportada de 1,7× en velocidad sobre CPU respecto al modo lite. La licencia es Apache-2.0 para cabezas y pooling, con el encoder M2M-100 bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder M2M-100 (transformer) con cabezas decodificadoras no autorregresivas y pooling entrenado; ensemble de 3 modelos para prosa/ontología |
| Parametros totales | No disponible (el encoder base `facebook/m2m100_418M` tiene 418M; el tamaño agregado de las cabezas no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (frases de entrenamiento del pooling); longitud máxima del encoder no especificada |
| Tipos de cuantizacion | No disponible para las cabezas; el índice lite usa int8 para `multilingual-e5-small` |
| Idiomas soportados | Inglés (entrenamiento del pooling); encoder multilingüe M2M-100 como base |
| Licencia | Apache-2.0 (cabezas y pooling); encoder M2M-100 bajo MIT |
| Formato de pesos | safetensors con sidecars JSON; scripts de carga en Python (`load_code_lora.py`) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder transformer preentrenado (`facebook/m2m100_418M`) con un pooling entrenado y varias cabezas decodificadoras que predicen, en un solo paso forward, nodos y relaciones de un grafo. El ensemble principal de prosa/ontología agrega tres checkpoints (`cogito-prose-ontology-m2mpool`, `-s2`, `-s3`) y decodifica 76 relaciones sobre un vocabulario de 20 000 lemas. Cada fichero safetensors lleva en su cabecera y sidecar el contrato completo: encoder, revisión, anchura, normalización, hashes sha256 de vocabulario y pooling, F1 y step.

El oráculo de entrenamiento es el SVO (sujeto-verbo-objeto) de un análisis de dependencias, de modo que los grafos sobre prosa libre heredan el ruido de ese parser. La cabeza de código no usa el mismo esquema: adapta el propio encoder con LoRA (r=32, α=64, dropout 0,1) en todas las proyecciones de atención y feed-forward de las 12 capas, porque un encoder congelado se estancaba en F1 0,38. La cabeza de llamadas a herramientas usa un `GraphDecoder` plano con K=24, node_dim=448, V=8192 y R=48. No se documenta el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Extracción de tripletas (sujeto, relación, objeto) a partir de embeddings de frases en una sola pasada, sin decodificación autorregresiva.
- Decodificación de 76 clases de relación sobre un vocabulario cerrado de 20 000 entidades (lemas).
- Extracción de entidades condicionada por candidatos aportados por el llamador, además de la selección automática entre los sustantivos de la frase.
- Extracción de llamadas a herramientas (tool calls) con F1 reportado de 1,000 en el conjunto de evaluación del autor.
- Extracción de relaciones en código Python (`defines`, `contains`, `calls`, `imports`, `inherits`) mediante parser tree-sitter en el paquete, y una cabeza LoRA específica para líneas de código, llamadas e imports con vocabulario de 501 nombres.
- Generación de vectores de recuperación en la misma pasada del encoder que alimenta las cabezas de grafo (modo full).
- Integración con LlamaIndex mediante `CogitoGraphExtractor`.
- Soporte multilingüe heredado del encoder M2M-100; el pooling está entrenado en inglés.
- No genera texto libre, no razona de forma multi-step y no procesa visión ni audio.

## Casos de uso

- Ingesta de GraphRAG sobre documentación técnica: el extractor convierte cada frase en tripletas que se cargan en un grafo de conocimiento, y el pipeline de recuperación puede navegar por relaciones en lugar de solo por similitud vectorial.
- Memoria persistente de agentes: `cogito-mcp --full` indexa documentos y código y responde preguntas en unos pocos cientos de tokens, adecuado para agentes con presupuesto de contexto ajustado.
- Indexación de bases de código: en modo full, un fichero de código obtiene su grafo (`defines`, `contains`, `calls`, `imports`, `inherits`) a partir de tree-sitter, lo que permite responder preguntas sobre dependencias y estructura sin ejecutar el código.
- Extracción de llamadas a herramientas en trazas de agentes: la cabeza `cogito-toolcalls` identifica invocaciones de funciones en texto, útil para auditar o reconstruir el comportamiento de un agente a partir de logs.
- Normalización de ontologías: al restringir entidades a un vocabulario de 20 000 lemas y relaciones a 76 clases, encaja en tareas de mapeo de entidades a una ontología controlada en pipelines de datos empresariales.
- Enriquecimiento de corpus para búsqueda híbrida: los vectores de recuperación y las tripletas se generan en la misma pasada del encoder, lo que reduce el coste de preprocesar grandes colecciones en CPU (1,7× más rápido que el modo lite según el autor).
- Análisis estático asistido de Python: la cabeza LoRA con vocabulario de 501 nombres extrae llamadas e imports por línea, aprovechable en herramientas de revisión de código o generación de documentación de dependencias.

## Benchmarks y rendimiento

| Activo | Tarea | Triple F1 |
|---|---|---|
| `cogito-prose-ontology-m2mpool` (+ s2, s3) | Prosa/ontología, 76 relaciones, 20k entidades | 0,852 |
| `cogito-prose-candidates-m2mpool` (+ s2 a s5) | Prosa condicionada por entidad, 60 relaciones de verbo crudo | 0,878 |
| `cogito-toolcalls-m2mpool` | Extracción de llamadas a herramientas | 1,000 |
| `cogito-code-lora-m2mpool` | Líneas de código Python, llamadas e imports, 501 nombres | 0,979 |

El F1 del ensemble principal se mide sobre frases reservadas cuyas combinaciones entidad-relación nunca aparecieron en entrenamiento, en una partición no usada para seleccionar umbrales. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de generación, porque el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El encoder base de 418M ocupa aproximadamente 1,7 GB en fp32 y unos 0,9 GB en fp16, a lo que se suman las cabezas y el pooling; el repositorio completo pesa 3,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el encoder en fp16; A100 o H100 no son necesarias para inferencia, solo para entrenamiento o lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y superiores, dado el tamaño del encoder.
- Opciones de despliegue: paquete Python `cogito-estella` (modo lite sin torch y modo full con los pesos), `cogito-mcp` como servidor MCP, `CogitoGraphExtractor` para LlamaIndex, y carga directa con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 1,7× más velocidad en CPU en modo full frente al modo lite al compartir una sola pasada del encoder; no se publican cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Cogito Estella | Cabezas de extracción de grafo sobre M2M-100 | 418M (encoder) + cabezas | 128 tokens (pooling) | No autorregresivo, vocabulario cerrado | Apache-2.0 / MIT |
| REBEL (`Babelscape/rebel-large`) | Extracción de relaciones seq2seq | ~400M | 512 tokens | Generativo, relaciones abiertas | CC BY-NC-SA 4.0 |
| GLiNER | Extracción de entidades zero-shot | ~200M-500M | 384 tokens | Span-based, tipos arbitrarios | Apache-2.0 |
| Extracción con LLM generativo (p. ej. Llama 3.1 8B) | Tripletas vía prompting | 8B | 128k tokens | Autorregresivo, esquema libre | Llama 3.1 Community |

Frente a REBEL, Cogito Estella no genera texto y restringe las relaciones a 76 clases, pero evita la decodificación autorregresiva y permite integrar recuperación y grafo en una sola pasada. Frente a GLiNER, cubre relaciones además de entidades, aunque con un vocabulario cerrado de 20 000 lemas. Frente a un LLM generativo, es mucho más barato en cómputo y determinista, pero no cubre contenido fuera de su espacio de entidades y relaciones. No se dispone de comparaciones directas publicadas por el autor con estos modelos.

## Limitaciones y advertencias

- Las entidades se restringen a sustantivos de la frase o candidatos del llamador dentro de un vocabulario de 20 000 lemas; el contenido fuera de ese espacio no se captura.
- Las relaciones están limitadas a 76 clases; relaciones no contempladas se pierden o se mapean incorrectamente.
- El oráculo de entrenamiento es el SVO de un análisis de dependencias, por lo que los grafos sobre prosa libre heredan el ruido de ese parser.
- El pooling se entrenó con frases en inglés de hasta 128 tokens; el rendimiento en otros idiomas, pese al encoder multilingüe, no está validado.
- Riesgo de alucinación estructural: el modelo puede producir tripletas plausibles pero incorrectas cuando la sintaxis es ambigua o el texto es muy largo.
- Los ficheros en la raíz del repositorio provienen de versiones anteriores y no los usa el paquete; usarlos puede dar resultados distintos a los documentados.
- Las cabezas de candidatos, tool calls y código son activos de investigación independientes y no forman parte de la ruta `ask`/`ingest` del paquete.
- El repositorio tiene 0 descargas y 5 likes, por lo que la validación externa es prácticamente inexistente; conviene verificar los F1 reportados en datos propios antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial de cabezas y pooling, pero debe conservarse la atribución del encoder M2M-100 bajo MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeliVali/cogito-estella
- Repositorio de código, tests y benchmarks: https://github.com/DeliVali/cogito-estella
- Loader de la cabeza de código: https://huggingface.co/DeliVali/cogito-estella/blob/main/m2m100-pool/load_code_lora.py
- Encoder base: https://huggingface.co/facebook/m2m100_418M
- Modelo del índice lite: https://huggingface.co/intfloat/multilingual-e5-small
