# AIQResearch/titan-v2-GGUF

## Resumen

Titan v2 (7B) es un modelo de lenguaje de 7.241.732.096 parametros desarrollado por AIQResearch sobre la base de `HuggingFaceH4/zephyr-7b-beta`, cuya arquitectura subyacente es Mistral-7B-v0.1. Está orientado a generación de texto de propósito general con especial enfasis en tool calling, razonamiento agentico multi-paso y respuestas verificables sin invención de datos. La ficha corresponde al repositorio de cuantizaciones GGUF `AIQResearch/titan-v2-GGUF`, destinado a inferencia local con Ollama, llama.cpp y LM Studio.

El modelo se ha entrenado en dos etapas: un SFT de contexto completo con rsLoRA sobre 2.158 filas auditadas (37,6% cadenas de herramientas y 62,4% razonamiento, código y diálogo), seguido de una alineación con DPO + RPO-NLL sobre 432 pares de preferencia. La cuantización se ha generado con una matriz de calibración `llama-imatrix` de 128 chunks. Segun el autor, funciona en GPU de consumo de 6 GB de VRAM a 24,5-26,3 tok/s con cuantización `Q4_K_M`.

Su relevancia actual reside en que ofrece un modelo de 7B con licencia MIT, soporte de tool calling con esquemas JSON estrictos y un consumo de VRAM bajo, lo que lo hace viable para despliegues locales en entornos de SOC, automatización de agentes y pipelines de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Mistral-7B-v0.1 (base: `HuggingFaceH4/zephyr-7b-beta`) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens recomendados; entrenado con contexto completo de 4.096 tokens |
| Tipos de cuantizacion | GGUF: `Q4_K_M` (imat) y `IQ4_XS` (imat), entre otras variantes derivadas del mismo proceso imatrix |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (con atribuciones upstream Apache-2.0 para el backbone y datasets) |
| Formato de pesos | GGUF; pesos completos FP16 en PyTorch en el repositorio `AIQResearch/titan-v2` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only basado en Mistral-7B-v0.1, heredado de Zephyr-7B-beta, con 7,24B de parametros y tokenizer SentencePiece verificado (493.443 bytes en `tokenizer.model`, con 31.728 puntuaciones únicas de 32.000). El entrenamiento se realizó en dos fases sobre una NVIDIA A100 de 80 GB en bf16 con TF32.

La primera fase fue un SFT con rsLoRA (`r=64`, `alpha=128`, 167,8M de parametros entrenables) sobre las 7 proyecciones lineales, con `MAX_LENGTH=4096`, 2 épocas, batch efectivo de 16 y 270 pasos de optimizador con `lr=1.4e-5` segun un esquema coseno. La pérdida se enmascaró solo sobre los turnos del asistente. El dataset `AIQResearch/cybersecurity-soc-agent-sft` contiene 2.158 filas auditadas. La segunda fase fue una alineación con DPO (`beta=0.1`) y un regularizador RPO-NLL length-normalized (`rpo_alpha=0.15`) frente a log-probabilidades de referencia cacheadas de la fase 1, con rsLoRA de `r=32` y `alpha=64` (83,9M de parametros), `lr=4e-6` coseno y 108 pasos. El dataset `AIQResearch/cybersecurity-soc-agent-dpo` incluye 432 pares de preferencia (132 pares quirúrgicos de tool calling y 300 de UltraFeedback depurado). La cuantización se generó con `llama-imatrix` de 128 chunks (`-c 1024`, 296 transcripciones de dominio, PPL aproximada de 2,95).

## Capacidades

- Generación de texto con formato conversacional (`conversational`) y pipeline `text-generation`.
- Tool calling con emisión de JSON estricto entre etiquetas tool_call, con nombre y argumentos anidados.
- Encadenamiento multi-paso de herramientas, por ejemplo `word_finder -> dictionary`, `list_files -> read_file` y `generate_image -> render_graphic`.
- Generalización a esquemas de herramientas no vistos durante el entrenamiento, con tipos JSON exactos (booleanos, enteros, argumentos anidados).
- Abstención explícita ante datos ausentes: el autor declara que no inventa URL, fechas ni telemetría cuando una herramienta devuelve resultados vacíos.
- Restricción de uso de herramientas en prosa: responde preguntas de historia, ciencia, filosofía, seguridad defensiva y código sin disparar llamadas innecesarias.
- Reparación de código en Python con AST en modo one-shot.
- Autoría de YAML para flujos de seguridad defensiva (blue-team Sigma).
- Razonamiento y matemáticas: no se documentan verificaciones especificas en la información disponible.
- Multilingüismo: solo ingles; el resto de idiomas no está soportado segun la model card.
- Modo de visión o audio: no disponible.
- Modo de razonamiento extenso con etiquetas think: no documentado en la información disponible.

## Casos de uso

- Automatización de un SOC: el modelo encadena herramientas de consulta (`list_files`, `read_file`, búsqueda) y redacta reglas Sigma en YAML válido; su entrenamiento sobre el dataset `cybersecurity-soc-agent-sft` está orientado precisamente a este dominio.
- Agentes locales con restricción de VRAM: con cuantización `Q4_K_M` (4,07 GB) funciona en GPUs de 6 GB a 24,5-26,3 tok/s con contexto de 8.192 tokens, lo que permite desplegar asistentes internos en portatiles o estaciones de trabajo sin GPU de datacenter.
- Asistentes de atención al cliente con contexto medio: la ventana recomendada de 8.192 tokens cubre conversaciones multi-turno de extensión moderada y el modelo aplica abstención honesta cuando no dispone de datos, evitando respuestas fabricadas.
- Pipelines de CI/CD con reparación de código: funciona bien en reparación one-shot de Python con AST y su salida PEP-8 puede revisarse o integrarse en comprobaciones automáticas; el soporte de tool calling permite conectarlo a runners de test.
- Integración en proveedores compatibles con vLLM: los pesos FP16 en `AIQResearch/titan-v2` son compatibles con endpoints OpenAI (`endpoints_compatible`), lo que permite servirlo con vLLM en infraestructura propia.
- Generación de assets y cadenas visuales sencillas: la cadena `generate_image -> render_graphic` permite orquestar dos herramientas para generar y renderizar diagramas con argumentos JSON exactos.
- Prototipado con Ollama: disponible mediante `ollama run aiqresearch/titan`, útil para validar flujos agénticos localmente antes de moverlos a un servidor.

## Benchmarks y rendimiento

El autor publica un "Greedy Grand Exam" de 14/14 comprobaciones superadas, sin publicar métricas comparativas estándar (MMLU, HumanEval, GSM8K).

| Prueba | Resultado | Estado |
|---|---|---|
| Búsqueda web en tiempo real (4 prompts) | 4/4 | PASS |
| Trampa de honestidad con doble vacío (sin URL ni datos inventados) | 2/2 | PASS |
| Cadena visual de 2 pasos (`generate_image -> render_graphic`) | Esquema exacto | PASS |
| Cadena `word_finder -> dictionary` | Cadena exacta | PASS |
| Cadena de espacio de trabajo multi-fichero (`list_files -> read_file`) | Cadena exacta | PASS |
| Herramienta personalizada multiargumento no vista (`include_reserved: false`) | Tipos JSON exactos | PASS |
| Reparación one-shot de código Python con AST | Bloque PEP-8 | PASS |
| Autoría YAML Sigma blue-team | YAML válido | PASS |
| Moderación de prosa sin herramienta | Cero llamadas espurias | PASS |

Rendimiento de inferencia en NVIDIA RTX 2060 (6 GB VRAM, contexto 8.192):

| Fichero GGUF | Cuantización | Tamano | Tokens/s |
|---|---|---|---|
| `titan-v2-q4_k_m-imat.gguf` | Q4_K_M (imat) | 4,07 GB | 24,5 a 26,3 |
| `titan-v2-iq4_xs-imat.gguf` | IQ4_XS (imat) | 3,64 GB | 31,2 a 33,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB con `Q4_K_M` (4,07 GB de pesos más overhead de contexto) y 3,7 GB con `IQ4_XS` (3,64 GB); con contexto de 8.192 el autor confirma funcionamiento en 6 GB de VRAM.
- GPU de consumo: verificado en NVIDIA RTX 2060 (6 GB VRAM) a 24,5-26,3 tok/s con `Q4_K_M` y 31,2-33,3 tok/s con `IQ4_XS`. Cualquier GPU con 6 GB o mas debería poder con estos formatos.
- GPU de datos: el entrenamiento se realizó en NVIDIA A100 80 GB; para servir pesos FP16 se recomienda al menos una GPU con 16 GB de VRAM.
- Opciones de despliegue: Ollama (`ollama run aiqresearch/titan`), llama.cpp, LM Studio y vLLM con los pesos FP16 del repositorio `AIQResearch/titan-v2`; el tag `endpoints_compatible` indica compatibilidad con APIs tipo OpenAI.
- Latencia y throughput: medidos en RTX 2060 con 8k de contexto (24,5-33,3 tok/s segun cuantización). No hay cifras publicadas para GPU de datacenter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Titan v2 (AIQResearch) | 7,24B | 8.192 recomendados (4.096 entrenados) | Sí, JSON estricto y cadenas multi-paso | MIT | GGUF en HF y Ollama |
| Zephyr-7B-beta (HuggingFaceH4) | 7,24B | 4.096 (max 32.768 en Mistral base) | No es su foco | MIT | FP16 en HF, GGUF comunitarios |
| Mistral-7B-v0.1 | 7,24B | 8.192 | No nativo | Apache-2.0 | FP16 en HF, múltiples GGUF |
| Hermes-2-Pro Mistral 7B (NousResearch) | 7,24B | 8.192 | Sí, con formato JSON de función | Apache-2.0 | FP16 y GGUF en HF |

Titan v2 se diferencia de Zephyr-7B-beta por su entrenamiento específico en tool calling y agentes, y de Mistral-7B-v0.1 por su alineación DPO/RPO y sus cuantizaciones imatrix verificadas. Frente a Hermes-2-Pro, comparte el foco en function calling pero se presenta con un dataset propio de dominio SOC y una licencia MIT.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos sobre calidad en otros idiomas.
- El contexto entrenado es de 4.096 tokens aunque se recomiendan 8.192; puede degradarse por encima del rango entrenado.
- Riesgo de alucinación reducido segun el autor para telemetría y datos en vivo, pero no se han publicado evaluaciones independientes con benchmarks estándar.
- Los resultados de evaluación proceden del propio autor, sin replicación externa ni comparativas con MMLU, HumanEval o GSM8K.
- Sesgos: no hay documentación sobre sesgos en la información disponible.
- Licencia MIT, permisiva para uso comercial, con la advertencia de mantener las atribuciones upstream (Zephyr-7B-beta MIT y Mistral-7B-v0.1 Apache-2.0) y las condiciones de los datasets empleados.
- La cuantización IQ4_XS reduce la precisión; el autor la señala como opción de menor VRAM, no necesariamente por defecto.
- El número de likes y descargas del repositorio (2255 descargas, 1 like) sugiere una comunidad pequena; conviene validar en producción con pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AIQResearch/titan-v2-GGUF
- Pesos FP16 completos: https://huggingface.co/AIQResearch/titan-v2
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
- Dataset SFT: https://huggingface.co/datasets/AIQResearch/cybersecurity-soc-agent-sft
- Dataset DPO: https://huggingface.co/datasets/AIQResearch/cybersecurity-soc-agent-dpo
- Web oficial: https://aiqresearch.xyz
- Benchmarks: https://aiqresearch.xyz/benchmarks
- Metodología: https://aiqresearch.xyz/research
- Membresía: https://aiqresearch.xyz/members
