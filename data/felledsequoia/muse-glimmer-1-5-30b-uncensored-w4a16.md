# felledsequoia/Muse-Glimmer-1.5-30B-Uncensored-W4A16

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-W4A16 es una cuantización de 4 bits del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez deriva de Meta's Muse Glimmer 1.5 30B con la dirección de rechazo eliminada (abliterated). El modelo original es un transformer multimodal de 30.000 millones de parámetros con capacidad de entrada imagen-texto y una ventana de contexto de hasta 256.000 tokens. La cuantización la firma el usuario felledsequoia y emplea GPTQ con formato `compressed-tensors` para que vLLM lo sirva con kernels Marlin en GPU Ampere o superiores.

La relevancia de esta versión radica en que reduce el peso de los pesos de 59,6 GB en BF16 a 21 GB en int4, manteniendo en BF16 el vision tower, los embeddings, el `lm_head` y las capas de normalización. El ajuste de "uncensoring" se aplica sobre los pesos BF16 originales, por lo que se conserva tras la cuantización sin necesidad de parches en tiempo de ejecución. El modelo está pensado para despliegue en vLLM con decodificación especulativa mediante un modelo borrador DFlash-2 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos de capas no disponibles |
| Parametros totales | 30B (según nombre del modelo; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256k), según configuración de vLLM y notas del autor |
| Tipos de cuantizacion | GPTQ W4A16 (int4 simétrico, group size 128) en capas lineales del modelo de texto; vision tower, embeddings, `lm_head` y norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | muse-glimmer-license (license: other), con USAGE_POLICY.md de Meta |
| Formato de pesos | safetensors en formato `compressed-tensors` (compatible con vLLM/Marlin) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un modelo multimodal de tipo image-text-to-text. La información disponible no detalla el número de capas, la composición del dataset de entrenamiento ni si se empleó RLHF o DPO. La model card sí indica que la versión cuantizada conserva 52 capas, de las cuales solo 13 mantienen KV cache de longitud completa, lo que permite sostener contextos de hasta ~550k tokens con 4,5 GiB de KV por tarjeta.

La cuantización se realizó con llm-compressor 0.16.0 usando GPTQ simétrico de 4 bits con group size 128 (W4A16) sobre todas las capas lineales del modelo de texto. La calibración empleó 128 muestras de 2.048 tokens de `HuggingFaceH4/ultrachat_200k`. El vision tower, los embeddings, el `lm_head` y las capas de normalización se mantuvieron en BF16. El ajuste de abliteration (eliminación de la dirección de rechazo) se aplicó en los pesos BF16 de origen, por lo que persiste tras la cuantización. El autor recomienda usar un modelo borrador DFlash-2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`) con 8 tokens especulativos para acelerar la decodificación.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 256k tokens.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con vision tower en BF16.
- Razonamiento matemático y generación de código, con velocidades de decodificación medidas superiores en código y matemáticas que en prosa.
- Soporte de tool calling y function calling mediante los parsers `muse_glimmer` de vLLM (`--tool-call-parser`, `--enable-auto-tool-choice`).
- Modo de razonamiento configurable (`--reasoning-parser muse_glimmer`, "reasoning effort low" en las mediciones).
- Soporte de agentes multi-paso y cargas de trabajo con prefix caching (repetición de turnos en conversaciones largas).
- Comportamiento "uncensored": se ha eliminado la dirección de rechazo del modelo base, por lo que no aplica filtrado de contenido por defecto.
- Decodificación especulativa compatible con DFlash-2 (8 tokens recomendados).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 256k tokens y prefix caching, lo que reduce a 0,6 s la repetición de un turno sobre una conversación de 54k tokens (frente a 54 s sin caché).
- Generación de código en producción: con tool calling nativo y velocidades medidas de 109-187 tok/s en tareas de código y reescritura de ficheros, es adecuado para pipelines de CI/CD que requieran edición de código asistida.
- Análisis de documentos extensos con imágenes: la ventana de 256k tokens y la entrada multimodal permiten procesar informes, capturas o diagramas junto con texto largo en una sola pasada.
- Agentes autónomos multi-paso: el soporte de tool calling, reasoning parser y decodificación especulativa con DFlash-2 (hasta 173 tok/s en tareas de agente con profundidad 12) lo hace viable para bucles de agente con muchas llamadas.
- Asistente de matemáticas y análisis técnico: las mediciones del autor muestran 152-184 tok/s en tareas matemáticas, útil para resolución de problemas y verificación de cálculos.
- Despliegue en hardware de gama alta con dos GPU: con 21 GB de pesos y 4,5 GiB de KV por tarjeta, cabe en 2× RTX 3090 con tensor parallel 2, lo que permite servir el modelo en estaciones de trabajo con GPUs consumer de gama alta.
- Procesamiento de conversaciones largas con memoria: el modelo puede mantener contexto de hasta ~550k tokens de KV por tarjeta gracias a que solo 13 de las 52 capas conservan KV de longitud completa.

## Benchmarks y rendimiento

Mediciones del autor en 2× RTX 3090, tensor parallel 2, 250 W por tarjeta, reloj limitado a 1400 MHz, un stream, temperatura 0, 600 tokens, reasoning effort low, con DFlash-2 (8 tokens) como borrador:

| Build | Prose tok/s | Code tok/s | Maths tok/s | Perplejidad, texto nuevo | Perplejidad, texto memorizado |
|---|---|---|---|---|---|
| BF16 source, FP8 at load, sin drafter | 38,7 | 37,5 | 29,1 | 7,196 | 1,347 |
| Esta versión (GPTQ W4A16) + DFlash-2 | 84,7 | 151,5 | 184,5 | 7,453 | 1,676 |

Carga de agente con contexto de 256k y prefix caching (mismo hardware, 400-800 tokens de salida, temperatura 0, media de dos ejecuciones):

| Tarea | tok/s |
|---|---|
| Prosa | 87 |
| Código (nuevo) | 109 |
| Matemáticas | 152 |
| Chat | 86 |
| Reescritura de fichero fuente con un cambio | 187 |
| Llamada a herramienta JSON citando rutas del contexto | 141 |
| Prefill (~30k tokens de prompt) | 1.025 |

Notas del autor: la cuantización int4 supone un coste de perplejidad del 3,6% en texto nuevo; en texto memorizado el impacto es mayor (1,347 → 1,676). Con prefix caching, un turno repetido sobre 54k tokens pasa de 54 s a 0,6 s. Un prompt de 161k tokens se completó en 190 s. Profundidad de borrador óptima: 8 tokens (12 es más rápido en agentes, 173 tok/s, pero más lento en texto nuevo, 99 tok/s).

## Requisitos de hardware

- VRAM estimada para inferencia: ~21 GB de pesos más KV cache. El autor reporta 4,5 GiB de KV por tarjeta para ~550k tokens con 13 capas de KV completo; para 256k de contexto se reservan 4.831.838.208 bytes (~4,5 GiB) por tarjeta en la configuración de ejemplo.
- GPU recomendadas: el autor valida en 2× RTX 3090 (Ampere) con tensor parallel 2. Los kernels Marlin de vLLM requieren Ampere o superior; en Ampere el KV cache debe permanecer en BF16 porque el kernel de contexto DFlash usa fp8 e4m3, no soportado en Ampere.
- Cabe en consumer GPU de gama alta: sí, en 2× RTX 3090; no se indica si cabe en una sola GPU de 24 GB (los 21 GB de pesos más KV lo harían muy justo).
- Opciones de despliegue: vLLM con soporte de Muse Glimmer (build específico), `--tensor-parallel-size 2`, `--max-model-len 262144`, `--enable-prefix-caching`, `--language-model-only`, parsers `muse_glimmer` de razonamiento y tool calling, y decodificación especulativa DFlash-2. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (84,7-184,5 tok/s según tarea en 2× RTX 3090; prefill de ~30k tokens a 1.025 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| felledsequoia/Muse-Glimmer-1.5-30B-Uncensored-W4A16 | 30B (no verificado) | 256k | GPTQ W4A16, compressed-tensors | muse-glimmer-license | Cuantizado, uncensored, multimodal |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (no verificado) | no disponible | BF16 | muse-glimmer-license | Modelo base sin cuantizar (59,6 GB) |
| Meta Muse Glimmer 1.5 30B (original) | 30B (no verificado) | no disponible | BF16 | muse-glimmer-license | Modelo original con filtrado de rechazo |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se incluyen cifras de rendimiento comparativas.

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo eliminado (abliterated): no aplica filtrado de contenido por defecto y el usuario es responsable del uso, según indica el autor.
- La licencia es `muse-glimmer-license` (license: other) con `USAGE_POLICY.md` de Meta; es necesario revisar las restricciones de uso comercial antes de desplegarlo en producción.
- La cuantización int4 degrada la perplejidad un 3,6% en texto nuevo y de forma más acusada en texto memorizado (1,347 → 1,676), lo que puede afectar a tareas de recuperación exacta de información.
- Los idiomas soportados no están disponibles en la información; no se puede confirmar cobertura multilingüe.
- El tamaño de 30B no está verificado por el recuento de parámetros del repo; el autor advierte que no se infiera tamaño de pesos ni VRAM a partir de él.
- El despliegue requiere un build de vLLM con soporte específico de Muse Glimmer; en Ampere el KV cache debe mantenerse en BF16 (el kernel DFlash usa fp8 e4m3 no soportado en esas GPU).
- Riesgo de alucinación no cuantificado en la información disponible; el autor no reporta evaluaciones de factualidad.
- El modelo está orientado a `image-text-to-text`; el despliegue con `--language-model-only` desactiva la parte de visión.

## Enlaces

- Hugging Face: https://huggingface.co/felledsequoia/Muse-Glimmer-1.5-30B-Uncensored-W4A16
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
