# gilje/Saetbyeol-30B-FP8

## Resumen

Saetbyeol-30B-FP8 (샛별-30B-FP8) es un modelo de lenguaje de 29.950 millones de parámetros, especializado en comprensión, razonamiento y seguimiento de instrucciones en coreano, publicado por el desarrollador gilje. Se trata de la versión cuantizada en FP8 del modelo Saetbyeol-30B en BF16, construida sobre la arquitectura Gemma 4 de Google (concretamente sobre `google/gemma-4-31B-it`).

El modelo parte de una cadena de ajuste fino sobre la base Gemma 4: primero `JGOS-Model/JGOS-31B-Citizen` y después `FINAL-Bench/JGOS-31B-Citizen-R`, sobre los que se aplica el ajuste orientado a coreano que da lugar a Saetbyeol. El resultado es un modelo de texto puro con una ventana de contexto de 256K tokens, pensado para tareas de generación de texto y razonamiento en coreano e inglés.

La relevancia de esta versión FP8 radica en el formato de cuantización `compressed-tensors` (pesos por canal, activaciones dinámicas por token), que reduce el peso en memoria frente al BF16 y facilita el despliegue en vLLM con un único comando. La licencia Apache-2.0 permite uso comercial, aunque hereda las condiciones de la arquitectura Gemma 4 subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (transformer decoder-only, texto puro, 60 capas, `intermediate_size=20736`) |
| Parámetros totales | 29.954.167.040 (29,95B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | FP8 (`compressed-tensors`: pesos por canal, activaciones dinámicas por token); existe versión BF16 completa |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con cuantización `compressed-tensors` (FP8) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Gemma4ForCausalLM`, un transformer decoder-only de 60 capas con `intermediate_size=20736` y 29,95B de parámetros, especializado en texto (sin visión ni audio). La versión FP8 aplica cuantización `compressed-tensors` con pesos por canal y activaciones dinámicas por token, lo que permite reducir el peso en memoria manteniendo la compatibilidad con vLLM y Transformers.

El proceso de entrenamiento parte de `google/gemma-4-31B-it` y pasa por dos ajustes finos sucesivos: `JGOS-Model/JGOS-31B-Citizen` y `FINAL-Bench/JGOS-31B-Citizen-R`, sobre los que se construye el ajuste final orientado a coreano. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo incorpora plantilla de chat con `enable_thinking=false` por defecto, lo que indica la existencia de un modo de razonamiento desactivable mediante etiquetas think.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Seguimiento de instrucciones multirritmo (comprensión de instrucciones complejas y ejecución de tareas).
- Modo de razonamiento activable o desactivable mediante etiquetas think (desactivado por defecto con `enable_thinking=false`).
- Conversación multi-turno mediante plantilla de chat compatible con Transformers y vLLM.
- Contexto largo de hasta 256K tokens para documentos extensos.
- Texto puro: no se declaran capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con contexto largo (256K tokens) para mantener el historial completo de un cliente sin truncar, lo que resulta adecuado para soporte con múltiples interacciones previas.
- Procesamiento de documentos legales o administrativos coreanos: con 256K tokens de contexto puede ingerir contratos o expedientes completos y responder preguntas sobre ellos en una sola pasada.
- Resumen y análisis de informes extensos: la ventana de contexto permite resumir documentos de decenas de miles de tokens sin fragmentación manual.
- Asistencia a la redacción en coreano: generación y revisión de textos con seguimiento de instrucciones estilísticas, aprovechando el ajuste específico en coreano.
- Razonamiento paso a paso con modo think: para tareas analíticas donde conviene activar el razonamiento explícito, el modelo permite alternar entre respuestas directas y razonamiento extendido.
- Despliegue en producción con vLLM: el formato FP8 `compressed-tensors` permite servir el modelo con `vllm serve gilje/Saetbyeol-30B-FP8`, reduciendo el coste de memoria frente a la versión BF16.
- Investigación comparativa de ajustes finos sobre Gemma 4: sirve como referencia para estudiar el efecto de ajustes sucesivos (JGOS, FINAL-Bench) sobre la base Gemma 4 en tareas coreanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 30 GB solo para pesos, más overhead de KV cache y activaciones; con contexto largo el consumo crece de forma significativa.
- GPU recomendadas: A100 80GB, H100 80GB o L40S 48GB para contexto moderado; para contexto cercano a 256K se requiere memoria adicional considerable.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090) en FP8 sin técnicas adicionales; podría requerir offloading o cuantización más agresiva no publicada.
- Opciones de despliegue: vLLM (`vllm serve gilje/Saetbyeol-30B-FP8 --max-model-len 8192`) y Transformers con `device_map="auto"`. No se documenta soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Saetbyeol-30B-FP8 | 29,95B | 256K | Apache-2.0 | Hugging Face (gilje) |
| Saetbyeol-30B (BF16) | 29,95B | 256K | Apache-2.0 | Hugging Face (gilje) |
| Gemma 4 31B IT (base) | ~31B | no disponible | licencia Gemma | Hugging Face (google) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de texto puro: no soporta visión, audio ni otras modalidades.
- Idiomas limitados a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Sesgos no documentados en la model card; al derivar de Gemma 4 y de ajustes finos sucesivos puede heredar sesgos de las etapas previas.
- La cuantización FP8 puede introducir degradación de calidad frente a la versión BF16; no se publican comparativas de rendimiento entre ambas.
- Aunque la licencia declarada es Apache-2.0, el modelo deriva de `google/gemma-4-31B-it`, por lo que conviene verificar las condiciones de la licencia Gemma subyacente para uso comercial.
- El contexto de 256K no implica que el modelo mantenga calidad uniforme en toda la ventana; no se documentan pruebas de aguja en pajar.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gilje/Saetbyeol-30B-FP8
- Versión BF16: https://huggingface.co/gilje/Saetbyeol-30B
- Modelo base Gemma 4: https://huggingface.co/google/gemma-4-31B-it
- Ajuste intermedio: https://huggingface.co/JGOS-Model/JGOS-31B-Citizen
- Ajuste intermedio: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
