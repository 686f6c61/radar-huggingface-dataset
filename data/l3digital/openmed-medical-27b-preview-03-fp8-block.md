# L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block

## Resumen

OpenMed-Medical-27B-Preview-03-FP8-Block es una cuantización en FP8 de bloques de 128x128 del checkpoint Preview 03 de OpenMed, un ajuste fino orientado a dominio médico sobre Qwen3.8-27B. La conversión la ha realizado L3Digital de forma independiente, sin calibrar con datos y sin respaldo de OpenMed ni del equipo de Qwen, y está construida y probada específicamente para SGLang. El modelo conserva la arquitectura híbrida del base (capas de atención y capas gated DeltaNet) y una ventana de contexto nativa de 262.144 tokens.

La relevancia práctica de esta build es doble: reduce el peso en disco de 55,6 GB (FP16) a 30,9 GB en 18 shards safetensors, y permite servir un modelo de 27B con contexto de 256K en una única GPU profesional. El autor solo ha validado la carga y unas pocas comprobaciones de configuración sobre una RTX PRO 6000 Blackwell (96 GB), sin ejecutar benchmarks. Se trata de un preview de investigación experimental, no de una herramienta clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y capas gated DeltaNet (familia Qwen3.8), más capa de multi-token prediction y torre de visión |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (longitud nativa; entrada más larga probada: 257.898 tokens) |
| Tipos de cuantizacion | FP8 e4m3 en bloques 128x128 con una escala por bloque; activaciones cuantizadas dinámicamente en grupos de 128 valores por token; 407 tensores en FP8 y 792 en 16 bits sin cambios |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (18 shards, 30,9 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer híbrido que combina capas de atención convencional con capas gated DeltaNet, e incluye una torre de visión y una capa de multi-token prediction. OpenMed aplicó un ajuste fino de dominio médico sobre ese base; no se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión a FP8 se realizó con `llm-compressor` 0.15.0 (método `model_free_ptq`, esquema `FP8_BLOCK`) y se guardó en compressed-tensors 0.20.1, en CPU y sin datos de calibración. Se cuantizaron las proyecciones de atención del modelo de texto, las proyecciones de gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), las proyecciones del MLP y las proyecciones de atención y MLP de la capa de multi-token prediction. Se mantuvieron en 16 bits, byte a byte, la torre de visión y los mergers, los embeddings de tokens y `lm_head`. El tokenizer, la plantilla de chat y los ficheros de configuración son los originales de OpenMed. El repositorio incluye un `SHA256SUMS` con el hash de cada fichero.

## Capacidades

- Generación de texto y conversación en inglés, con especialización declarada en dominio médico (ajuste fino de OpenMed).
- Razonamiento opcional: la model card indica que, con el modo think activado, el modelo suele omitir razonamiento, por lo que el autor lo desactivó en sus pruebas.
- Tool calling / function calling: se validó el parseo de una llamada a función.
- Capacidades de visión presentes en la arquitectura (torre de visión incluida en los pesos), pero desactivadas y sin probar por el autor de la conversión.
- Decodificación especulativa opcional mediante un drafter DFlash 2, que no se incluye en el repositorio.
- Contexto muy largo: 262.144 tokens nativos, con una entrada de 257.898 tokens probada.
- Multilingüe: no disponible; la model card solo declara inglés.

## Casos de uso

- Resumen de historiales clínicos largos: con 262.144 tokens de contexto, el modelo puede ingerir notas clínicas, informes y evolución de un paciente en una sola pasada y generar un resumen estructurado, algo inviable en modelos de 8K-32K.
- Asistente de documentación médica en inglés: generación y reescritura de informes, resúmenes de alta o notas de evolución con terminología especializada, aprovechando el ajuste fino de dominio de OpenMed.
- Extracción estructurada con tool calling: el soporte de function calling permite convertir texto clínico libre en campos JSON (diagnósticos, códigos, dosis) dentro de un pipeline de ingesta.
- Búsqueda y respuesta sobre corpus médicos extensos: RAG con decenas de guías o artículos concatenados en el prompt, usando el contexto de 256K para reducir la pérdida de información por troceado.
- Investigación en NLP clínico: evaluación de un fine-tune médico de 27B en tareas de comprensión y generación, como punto de partida para comparativas con modelos generalistas.
- Servicio de inferencia en una sola GPU profesional: despliegue con SGLang en una RTX PRO 6000 Blackwell (96 GB) para prototipos internos, con 28,5 GB de pesos en GPU tras la carga.
- Clasificación y triaje de consultas médicas en inglés: etiquetado de urgencia o especialidad mediante prompts con ejemplos, integrable en un sistema de enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Setup checks only (no benchmarks run)".

## Requisitos de hardware

- VRAM estimada para inferencia: 28,5 GB de pesos en GPU tras la carga, medido en una RTX PRO 6000 Blackwell (96 GB) con contexto configurado a 262.144 tokens. La RAM de host no se midió.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), única configuración probada. No hay datos de otras GPU.
- Cabe en GPU de consumo: no disponible; el autor no ha probado GPU de consumo y el formato compressed-tensors FP8 está orientado a aceleradores con soporte FP8 nativo.
- Opciones de despliegue: SGLang 0.5.24.dev1 es el único motor probado. Otros motores (vLLM, TGI, llama.cpp, Ollama) no están probados; llama.cpp y Ollama no soportan de forma estándar el formato compressed-tensors FP8 de este repositorio.
- Latencia y throughput: no disponible.
- Almacenamiento: 30,9 GB en 18 shards safetensors (28,7 GiB), frente a los 55,6 GB de los ficheros FP16 originales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block | ~27,8B | 262.144 | safetensors FP8 block (compressed-tensors) | apache-2.0 | Hugging Face, 88 descargas |
| OpenMed/OpenMed-Medical-27B-Preview-03 (original) | ~27,8B | 262.144 | safetensors FP16 (55,6 GB) | apache-2.0 | Hugging Face |
| L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block | ~27,8B | no disponible | safetensors FP8 block | apache-2.0 | Hugging Face (preview que OpenMed sugiere como punto de partida) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un preview de investigación experimental: la model card lo declara explícitamente no apto como herramienta clínica.
- Conversión independiente de L3Digital, no revisada ni respaldada por OpenMed ni por el equipo de Qwen; no hubo calibración con datos, por lo que la calidad numérica de la cuantización FP8 no está evaluada con benchmarks.
- Validación mínima: solo comprobaciones de carga y unas pocas prompts de texto; visión desactivada y sin probar; tool calling validado con una única llamada a función.
- Con el modo think activado, el modelo suele omitir razonamiento; el autor recomienda desactivarlo.
- Idioma: solo inglés declarado; el rendimiento en castellano no está verificado.
- Motor: solo probado con SGLang 0.5.24.dev1; el comportamiento en vLLM u otros motores es desconocido.
- Riesgo de alucinación en contenido médico: no hay evaluación de seguridad clínica ni de sesgos publicada en la información disponible.
- Licencia apache-2.0: permite uso comercial, pero al ser un fine-tune médico experimental sin validación clínica, cualquier uso en producción sanitaria requeriría evaluación propia y supervisión profesional.
- El drafter DFlash 2 para decodificación especulativa no está incluido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
- Modelo base: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03
- Perfil del conversor: https://huggingface.co/L3Digital
- Colección de releases FP8 de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-fp8-model-releases-6b26c4194f572e3dc373bdb8
- Conversión equivalente de Preview 02: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
