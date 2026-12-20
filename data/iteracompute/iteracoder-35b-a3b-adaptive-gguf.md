# IteraCompute/IteraCoder-35B-A3B-Adaptive-GGUF

## Resumen

IteraCoder-35B-A3B-Adaptive-GGUF es la distribucion en formato GGUF del modelo IteraCoder-35B-A3B-Adaptive, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por IteraCompute sobre la base de Qwen/Qwen3.6-35B-A3B. El modelo cuenta con 35.505.251.456 parametros totales y activa aproximadamente 3.000 millones por token, lo que permite obtener la calidad de un modelo de 35B con la velocidad de inferencia de uno de 3B. Esta orientado a generacion de codigo, uso de herramientas (tool calling) y flujos de agentes.

La relevancia de esta release radica en su enfoque para ejecucion local en hardware de consumo: se distribuye en dos cuantizaciones GGUF, Q4_K_M (20,25 GiB) y Q6_K (27,20 GiB), pensadas para GPUs de 24 GB (RTX 3090, RTX 4090) y de 32 GB (RTX 5090) o Apple Silicon de 32-64 GB. El ajuste se realizo mediante un pipeline de tres etapas (rsLoRA+, ORPO y RLVR) que, segun el autor, mejora el rendimiento en tareas deterministas de codigo y tool-use frente al modelo base Qwen3.6-35B-A3B.

La licencia es Apache 2.0 y los idiomas declarados son ingles y chino, lo que condiciona su uso en entornos en castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3.000 millones por token (denominacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 32768) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K (el modelo base dispone tambien de BF16 y FP8) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde el checkpoint BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts derivada de Qwen3.6-35B-A3B, con 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta configuracion permite que, en inferencia, solo se compute una fraccion de la red, reduciendo el coste computacional por token frente a un modelo denso de tamano equivalente. Los pesos GGUF se convirtieron directamente desde el checkpoint BF16 fusionado de IteraCompute/IteraCoder-35B-A3B-Adaptive mediante las herramientas upstream de llama.cpp (convert_hf_to_gguf.py y llama-quantize), con verificacion de integridad en SHA256SUMS.

El ajuste se realizo en tres etapas: rsLoRA+ (adaptacion de bajo rango con escalado de rango), ORPO (Optimized Relative Preference Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards). El autor declara mejoras en tareas deterministas de codigo y tool-use frente al modelo base, asi como una reduccion del 30,8% en la sobrecarga de las etiquetas think en el nivel rapido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles adicionales del pipeline.

## Capacidades

- Generacion de codigo y depuracion multi-archivo, orientada a tareas de ingenieria de software.
- Uso de herramientas y function calling, con una tasa declarada del 100% en la tarea estructurada de tool-use del benchmark del autor.
- Flujos de agentes y razonamiento multi-paso, integrable en harnesses compatibles con la API de OpenAI (Cursor, Cline, Roo Code, OpenCode, IteraBot).
- Modo de razonamiento con etiquetas think, con optimizacion declarada para reducir su sobrecarga en el nivel rapido.
- Capacidades multilingues limitadas a ingles y chino.
- Generacion de texto conversacional (pipeline text-generation, conversational).

## Casos de uso

- Asistente de codigo local en IDE: el modelo puede ejecutarse en una RTX 4090 con la cuantizacion Q4_K_M (20,25 GiB) y conectarse a harnesses como Cursor, Cline o Roo Code mediante llama-server con API compatible con OpenAI, ofreciendo tool calling fiable en un entorno sin dependencia de la nube.
- Agentes de ingenieria de software multi-paso: la combinacion de tool-use verificado y razonamiento multi-paso permite automatizar tareas como localizar un bug, editar varios ficheros y ejecutar pruebas dentro de un bucle de agente.
- Atencion al cliente automatizada en ingles o chino: el modelo gestiona conversaciones multi-turno con contexto de hasta 32.768 tokens segun el ejemplo de despliegue, aunque no se declara soporte para castellano.
- Generacion y revision de codigo en pipelines de CI/CD: puede integrarse como servicio local via llama-server para revisar diffs, generar tests o sugerir correcciones antes de fusionar cambios.
- Despliegue en estaciones de trabajo con Apple Silicon: la version Q6_K (27,20 GiB) cabe en Macs de 48-64 GB de memoria unificada, permitiendo depuracion de codigo con contexto largo sin GPU dedicada.
- Prototipado de agentes de investigacion: la licencia Apache 2.0 y la disponibilidad de pesos GGUF facilitan experimentar con ajustes, evaluaciones y harnesses propios sin restricciones comerciales.

## Benchmarks y rendimiento

El autor publica resultados de un benchmark determinista propio (IteraCoder-36-Deterministic-Eval-v1, 36 tareas, BF16 nativo, do_sample=False, max_new_tokens=768):

| Metrica | Base Qwen3.6-35B-A3B | IteraCoder-35B-A3B-Adaptive | Delta verificado |
|---|---|---|---|
| Overall Pass@1 (36 tareas) | 36,11% | 52,78% | +16,67 pp |
| Structured Tool-Use (12 tareas) | 91,67% | 100,00% | +8,33 pp |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 20,25 GiB para Q4_K_M (recomendado por defecto, con espacio para KV cache en 24 GB) y 27,20 GiB para Q6_K (requiere 32 GB o mas).
- GPUs recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M; RTX 5090 (32 GB) para Q6_K; el modelo base BF16 requiere 1x 80-96 GB (H100, A100, RTX PRO 6000) y la version FP8 1x 48-80 GB (L40S, RTX 6000 Ada, H100).
- Apple Silicon: 32 GB de memoria unificada para Q4_K_M; 48-64 GB para Q6_K.
- Opciones de despliegue: Ollama (ollama run hf.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-GGUF:Q4_K_M), llama.cpp (llama-server con -ngl 99 --jinja), LM Studio e IteraBot; para BF16/FP8, vLLM, SGLang y Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor destaca velocidad de inferencia de 3B activos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| IteraCoder-35B-A3B-Adaptive-GGUF | 35,5B totales / ~3B activos | No disponible (ejemplo con 32.768) | 52,78% Pass@1 en eval propio de 36 tareas | Apache 2.0 | GGUF Q4_K_M, Q6_K |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5B totales / ~3B activos | No disponible | 36,11% Pass@1 en el mismo eval | No disponible en la informacion | BF16 |
| IteraCoder-35B-A3B-Adaptive (BF16) | 35,5B totales / ~3B activos | No disponible | 52,78% Pass@1 en el mismo eval | Apache 2.0 | BF16 (66,97 GiB) |
| IteraCoder-35B-A3B-Adaptive-FP8 | 35,5B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | FP8 (35,67 GiB) |

No se dispone de datos de benchmarks estandar para comparar con alternativas de otros autores (por ejemplo, otros MoE de ~35B); la comparativa se limita a las variantes de la propia familia IteraCoder y al modelo base Qwen.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; no hay soporte declarado para castellano, lo que limita su uso en productos dirigidos a usuarios hispanohablantes.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo o afirmaciones incorrectas; los benchmarks publicados son propios del autor y de alcance limitado (36 tareas deterministas).
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B, cuya licencia no se detalla en la informacion proporcionada.
- Contexto: la longitud de contexto no se declara en la model card; el ejemplo de despliegue usa 32.768 tokens, por lo que conviene verificar el limite real antes de usarlo en produccion.
- Cuantizacion: Q4_K_M introduce perdida de precision respecto a BF16; para tareas sensibles se recomienda Q6_K o la version FP8/BF16.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- Rendimiento en produccion: no hay datos publicados de latencia ni throughput; las cifras de velocidad ("3B active speed") son afirmaciones del autor sin medicion detallada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-GGUF
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive
- Version FP8: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-FP8
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Coleccion IteraCoder Adaptive Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Web de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Fichero Q4_K_M: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-GGUF/blob/main/IteraCoder-35B-A3B-Adaptive-Q4_K_M.gguf
- Fichero Q6_K: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-GGUF/blob/main/IteraCoder-35B-A3B-Adaptive-Q6_K.gguf
- Checksums SHA256: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-GGUF/blob/main/SHA256SUMS
