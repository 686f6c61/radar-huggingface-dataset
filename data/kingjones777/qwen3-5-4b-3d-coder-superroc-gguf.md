# kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-3D-Coder-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo ccore/Qwen3.5-4B-3D-Coder (una variante de 4.205.751.296 parámetros, según los metadatos del Hub), publicada por el usuario kingjones777. El paquete está construido específicamente para Super Roc, un motor de inferencia local para Strix Halo (Ryzen AI Max+ 395, gfx1151), y emplea un formato de 4 bits diseñado para GPU AMD que almacena 4,25 bits por peso con una escala por cada 32 pesos.

El objetivo del modelo es ofrecer una cuantización mixta de pesos en un único archivo de 2,43 GB que se pueda cargar en GPUs AMD con memoria limitada, con una pérdida mínima de calidad: la perplejidad sobre un documento técnico en inglés de 11.000 tokens (contexto 4096) es de 10,80 frente a 10,78 del Q4_K_M estándar del mismo modelo. Según la model card, el modelo admite hasta 131.072 tokens de contexto y un modo de razonamiento opcional activable por petición.

Es relevante ahora porque atiende el cuello de botella de software en Strix Halo: la cuantización ROCm-FP4 aprovecha los núcleos de AMD, y el autor publica medidas de rendimiento concretas (3311,6 tok/s en procesamiento de prompt y 67,22 tok/s en generación) sobre una sola petición, además de un paquete de compatibilidad preliminar para RDNA 3, RDNA 3.5 y RDNA 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según el modelo base); no se detallan capas recurrentes/híbridas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración de ejemplo en la model card; no es un dato verificable de especificación base) |
| Tipos de cuantizacion | GGUF con cuantización mixta: ROCmFP4 (4,25 bits/peso) para capas feed-forward, atención y recurrentes; Q6_K (6,56 bits/peso) para embedding de entrada; Q8_0 (8,5 bits/peso) para capas recurrentes; FP32 para capas recurrentes, normas y escalas. Media: 4,61 bits por peso |
| Idiomas soportados | no disponibles (la model card no indica idiomas; el benchmark de perplejidad usa un documento en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único Qwen3.5-4B-3D-Coder-Q4_0-ROCmFP4-FAST-imatrix.gguf, 2,43 GB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5, con 4.205.751.296 parámetros. La model card no describe la arquitectura del modelo base ni los detalles de entrenamiento (número de tokens, composición del dataset, RLHF, DPO u otras técnicas). El único dato estructural relevante es que la cuantización se aplicó de forma diferenciada por tipo de capa: los tensores de atención, feed-forward y capas recurrentes usan ROCmFP4 (4,25 bits/peso, una escala por cada 32 pesos), el embedding de entrada usa Q6_K (6,56 bits/peso), y las capas recurrentes se mantienen en Q8_0 (8,5 bits/peso) o FP32 para normas y escalas.

La cuantización se realizó con imatrix y está etiquetada como "FAST". Se incluye un modo de razonamiento opcional que en la configuración de Super Roc se desactiva con `--think off` y se activa por petición mediante `chat_template_kwargs.enable_thinking`. El paquete también anota que el archivo está pensado para Super Roc 0.20.0 y que existe una compilación preliminar para otras arquitecturas AMD (RDNA 3, RDNA 3.5 y RDNA 4).

## Capacidades

- Generación de texto y código (la model card reporta 68,2 tok/s en generación de código, media de dos prompts).
- Modo de razonamiento opcional ("thinking") activable por petición a través de `enable_thinking`.
- Soporte de tool calling / function calling: la model card reporta 7/8 en las pruebas de llamadas a herramientas obligatorias y 7/8 en automáticas.
- Conversación mult-turno: la model card mide caché de prompt en el turno 2 (6962/6986 tokens en caché), lo que facilita mantener estado entre turnos.
- Contexto largo configurable: el ejemplo de arranque carga 131.072 tokens de contexto.
- Cuantización de bajo bit para GPU AMD con uso de memoria reducido (ROCm-FP4).
- Idiomas: no disponibles. No hay evidencia en la información proporcionada de capacidades multilingües, visión, audio ni otras modalidades.

## Casos de uso

- Asistente de código local en Strix Halo: con la cuantización ROCm-FP4 y Super Roc, el modelo puede atender generación y autocompletado de código en una GPU integrada, con 68,2 tok/s en generación de código y 3311,6 tok/s en procesamiento de prompt, lo que reduce latencia al reenviar ficheros grandes.
- Desarrollo con ventana de contexto amplia: el ejemplo de arranque carga 131.072 tokens; un desarrollador puede pasar el árbol completo de un proyecto o documentación extensa sin fragmentar el contexto.
- Tool calling en agentes locales: la model card reporta 7/8 en pruebas de tool calling obligatorio y 7/8 en automático, lo que permite construir agentes de un solo paso con llamadas a funciones sobre datos locales.
- Conversación multi-turno con caché de prompt: la caché del turno 2 (6962/6986 tokens) sugiere que, en conversaciones encadenadas, el modelo reutiliza casi todo el prompt, útil en asistentes de soporte locales con contexto largo.
- Evaluación de cuantizaciones de bajo bit: el propio autor la compara con Q4_K_M (perplejidad 10,80 frente a 10,78), por lo que es adecuada como banco de referencia para estudiar la pérdida de calidad de formatos de 4 bits en AMD.
- Sustitución de inferencia en CPU por GPU integrada: en equipos Strix Halo con 128 GB de memoria unificada, el modelo cabe en la parte de GPU sin depender de llama.cpp genérico, según las medidas del autor.
- Explotación mediante Lemonade: el repositorio documenta `lemonade pull`/`lemonade chat` con el binario ROCm de Super Roc, adecuado para integrar el modelo en una herramienta de chat local de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conocimiento o generación de código (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de perplejidad y de rendimiento del motor, publicados por el autor:

| Metrica | Valor |
|---|---|
| Perplejidad (documento técnico inglés de 11K tokens, contexto 4096) | 10,80 |
| Perplejidad de Q4_K_M del mismo modelo (referencia) | 10,78 |
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 3311,6 |
| Prompt tok/s (p8k) | 3387,5 |
| Generación tok/s (p1k) | 67,22 |
| Generación tok/s (p8k) | 59,35 |
| Generación de código tok/s | 68,2 (media de 2 prompts) |
| Tool calls requeridos / automáticos | 7/8 / 7/8 |
| Caché de prompt turno 2 (en caché / prompt) | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter (decodificación especulativa) | off |

Mediciones realizadas sobre Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 (release candidate), una petición cada vez, el 2026-11-23.

## Requisitos de hardware

- Inferencia en GPU: el archivo de pesos ocupa 2,43 GB; el uso total de VRAM no está indicado, pero debe ser superior a ese tamaño por el contexto y buffers. No disponible como cifra exacta.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), la única con velocidades medidas. El autor publica una compilación de previsualización para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin cifras de velocidad.
- Cabe en GPU de consumo: sí, por tamaño de peso (2,43 GB), aunque el formato ROCm-FP4 requiere actualmente soporte de AMD ROCm; no se indica compatibilidad con NVIDIA ni con Apple Silicon.
- Opciones de despliegue: Super Roc (motor de referencia, servidor en 127.0.0.1:8080 con `superroc serve ...`), Lemonade (con el binario ROCm de Super Roc configurado con `lemonade config set llamacpp.rocm_bin`). No se menciona compatibilidad con vLLM, TGI, Ollama ni llama.cpp estándar.
- Latencia y throughput: 3311,6/3387,5 tok/s de prompt y 67,22/59,35 tok/s de generación en p1k/p8k; 68,2 tok/s en código; carga en 4 s. Son medidas en una sola petición; no se publican datos de concurrencia.
- Si la GPU tiene menos memoria que el modelo, la model card indica que algunas capas pueden permanecer en memoria del sistema a menor velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder-SuperRoc-GGUF | 4,21 B | 131.072 (configuración del motor) | GGUF ROCm-FP4 (4,61 bits/peso medio) | Apache-2.0 | Optimizado para Strix Halo; perplejidad 10,80 |
| Qwen3.5-4B-3D-Coder (modelo base) | 4,21 B | no disponible | no disponible | Apache-2.0 (según este derivado) | Modelo de partida sin cuantizar; no se mencionan cifras |
| Q4_K_M "stock" de Qwen3.5-4B-3D-Coder | 4,21 B | no disponible | GGUF Q4_K_M | Apache-2.0 | Referencia de perplejidad: 10,78 |

No hay datos sobre capacidades comparadas, benchmarks de conocimiento ni otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni riesgos de alucinación del modelo base.
- El formato ROCm-FP4 no es reconocido por Hugging Face: la etiqueta de cuantización del repositorio puede mostrar un valor distinto del real (4,61 bits por peso medio según la tabla del autor).
- El soporte para GPUs AMD distintas de Strix Halo es de previsualización y no tiene cifras de rendimiento publicadas; puede haber fallos.
- Requiere Super Roc (o Lemonade configurado con su binario ROCm) para aprovechar el formato; no se indica funcionamiento en vLLM, TGI, Ollama o llama.cpp estándar.
- Las mediciones son de una sola petición concurrente; no hay datos de latencia en carga concurrente ni de estabilidad bajo batching.
- Los idiomas soportados no están documentados; la perplejidad se midió en inglés, por lo que el comportamiento en castellano u otros idiomas no es verificable con la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero procede del derivado; no se aporta documentación adicional del modelo base en esta página.
- El modo de razonamiento está desactivado en el comando de ejemplo y se activa por petición; el comportamiento con la etiqueta think no está documentado más allá de `enable_thinking`.
- El repositorio tiene 354 descargas y 0 likes; no hay validaciones independientes publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de notificación de resultados en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
