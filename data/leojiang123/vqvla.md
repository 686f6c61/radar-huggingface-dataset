# LeoJiang123/VQVLA

## Resumen

VQVLA es un repositorio de pesos cuantizados para modelos de vision-language-action (VLA) orientados a robótica, publicado por el usuario LeoJiang123 bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un conjunto de archivos de cuantización GPTVQ (archivos `.pt`) que se aplican sobre checkpoints originales de dos familias de modelos VLA: Isaac-GR00T (NVIDIA) y OpenVLA-OFT. El repositorio actúa como artefacto de inferencia complementario al proyecto de código ACA-Lab/VQVLA, que implementa una ruta de ejecución mixta con estados de ejecución en 4 bits y estados de transición en 3 bits.

La propuesta técnica consiste en un enrutador que decide, consulta a consulta, si una capa se ejecuta con los pesos de 4 bits (mayor fidelidad) o con los de 3 bits (menor huella de memoria), mediante un umbral de routing configurable. Los archivos cubren las cuatro suites de LIBERO (Spatial, Object, Goal y 10) y permiten reproducir los resultados de éxito reportados por el autor en cada una de ellas, con tasas que van del 92% al 98% en 100 episodios por suite.

El repositorio ocupa 185,9 GB y no incluye los checkpoints base: el usuario debe obtenerlos por separado. Es relevante para quienes despliegan políticas VLA en hardware con memoria limitada y quieren reducir el coste de inferencia sin reentrenar, manteniendo el rendimiento de la política original dentro de unos márgenes medidos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en VLM con cabeza de acción y proyector propioceptivo; cuantización GPTVQ sobre los componentes del modelo |
| Parametros totales | no disponible (el repositorio contiene archivos de cuantización, no un modelo único) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTVQ: 4 bits (execution-state) y 3 bits (transition-state); variantes con bloques b256/k256 y b128x128/cb64; OpenVLA-OFT con b256x256/k256 y b128x128/k64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | archivos `.pt` (PyTorch) de cuantización GPTVQ; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo. Los archivos GPTVQ cuantizan los parámetros en coma flotante de los componentes de dos familias VLA: Isaac-GR00T y OpenVLA-OFT. En el caso de OpenVLA-OFT, la model card indica que se cuantizan los 1.002 parámetros en coma flotante de los componentes del modelo afinado (VLM, cabeza de acción y proyector propioceptivo). La innovación es la doble ruta de inferencia: un archivo de 4 bits para el estado de ejecución y otro de 3 bits para el estado de transición, con un enrutador que asigna cada consulta a una de las dos rutas según un umbral.

El mecanismo de cuantización GPTVQ emplea bloques de distinto tamaño y codebooks (b256/k256, b128x128/cb64, b256x256/k256, b128x128/k64) según la variante. El umbral de routing se pasa al servidor con `--routing-threshold` y su valor óptimo depende del checkpoint y de la suite. La model card no detalla la composición del dataset de entrenamiento original ni el número de tokens, ya que esos datos pertenecen a los modelos base (Isaac-GR00T y OpenVLA-OFT), no a este repositorio.

## Capacidades

- Ejecución de políticas de manipulación robótica en entornos LIBERO: las suites Spatial, Object, Goal y 10.
- Inferencia con cuantización mixta: ruta de 4 bits para estados de ejecución y de 3 bits para estados de transición.
- Enrutamiento por consulta mediante umbral configurable, que permite ajustar el equilibrio entre fidelidad y ahorro de memoria.
- Integración con Isaac-GR00T (subdirectorio `Isaac-GR00T/`) y con OpenVLA-OFT (subdirectorio `OpenVLA-OFT/<suite>/`).
- Cuantización de los componentes completos del modelo OpenVLA-OFT: VLM, cabeza de acción y proyector propioceptivo.
- Descarga selectiva por suite y por variante mediante `hf download` o clonado disperso con Git LFS.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento; el alcance es la política VLA para robótica.

## Casos de uso

- Despliegue de políticas LIBERO en GPUs con memoria ajustada: usar los archivos de 3 bits para los estados de transición reduce la huella de memoria frente a la ejecución en coma flotante, manteniendo tasas de éxito del 92% al 98% según suite.
- Reproducción de experimentos de cuantización: los pares de archivos 4 bits/3 bits y los umbrales documentados (0,55 y 0,00 y 0,79) permiten replicar los resultados reportados por el autor en cada suite.
- Evaluación comparativa de cuantización en robótica: sirve para medir la degradación de éxito al pasar de la línea base sin cuantizar (91/100 en LIBERO-10) a la configuración mixta (92/100 en LIBERO-10).
- Integración en pipelines de Isaac-GR00T: el subdirectorio `Isaac-GR00T/` se expone como `quant_weight/` y se enlaza simbólicamente desde la raíz del proyecto para que el servidor lo consuma.
- Ajuste del enrutador por tarea: en LIBERO-Object, con umbral 0,00, el 94,52% de las consultas se enrutan a 3 bits con 98/100 de éxito; en LIBERO-Goal, con umbral 0,55, el 60,47% se enrutan a 3 bits con 96/100.
- Investigación en compresión de modelos VLA: los archivos permiten estudiar el efecto de distintas configuraciones de bloques y codebooks (b256/k256 frente a b128x128/cb64) sobre el comportamiento de la política.
- Distribución de artefactos de inferencia: el repositorio aloja pesos de varias familias VLA bajo una misma ruta, lo que simplifica la gestión de dependencias en entornos de evaluación.

## Benchmarks y rendimiento

Los datos disponibles son tasas de éxito en LIBERO sobre 100 episodios por suite, con la configuración mixta probada por el autor. No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

| Suite | Umbral de routing | Episodios exitosos | Consultas enrutadas a 3 bits |
|---|---|---|---|
| LIBERO-Spatial (OpenVLA-OFT) | 0,79 | 98/100 | 741/1.369 (54,13%) |
| LIBERO-Object (OpenVLA-OFT) | 0,00 | 98/100 | 1.726/1.826 (94,52%) |
| LIBERO-Goal (OpenVLA-OFT) | 0,55 | 96/100 (96,0%) | 956/1.581 (60,47%) |
| LIBERO-10 (OpenVLA-OFT) | 0,00 | 92/100 (92,0%) frente a 91/100 sin cuantizar | 3.617/3.717 (97,31%) |

Para Isaac-GR00T, la model card indica la configuración recomendada (model1 con 4 bits de ejecución, model2 con 3 bits de transición, umbral 0,55) y la tabla de archivos por checkpoint, pero no publica tasas de éxito numéricas para esas suites.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del checkpoint base (Isaac-GR00T u OpenVLA-OFT) y de la configuración mixta. La cuantización a 4 y 3 bits reduce la huella frente a los pesos en coma flotante, pero el repositorio no publica cifras de VRAM.
- GPU recomendadas: no disponibles. El tamaño del repositorio (185,9 GB) incluye todos los archivos de todas las suites y familias, no la memoria necesaria en ejecución.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: servidor del proyecto ACA-Lab/VQVLA con el argumento `--routing-threshold`; integración con el proyecto Isaac-GR00T (directorio `quant_weight/`) y con OpenVLA-OFT (argumentos de modelo de ejecución y de transición). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta el porcentaje de consultas enrutadas a la ruta de 3 bits, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VQVLA (este repositorio) | Pesos GPTVQ para VLA | 4 bits y 3 bits mixtos | no disponible | Apache 2.0 | Hugging Face, 185,9 GB |
| Isaac-GR00T (checkpoint base) | VLA para robótica | Coma flotante original | no disponible | no disponible en la información | Requiere descarga separada |
| OpenVLA-OFT (checkpoint base) | VLA para robótica | Coma flotante original | no disponible | no disponible en la información | Requiere descarga separada |

La comparación directa con otros métodos de cuantización para VLA no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene modelos completos: son archivos de cuantización de solo inferencia. Es imprescindible obtener el checkpoint LIBERO correspondiente por separado, y sin él los archivos no son utilizables.
- Los archivos no son los checkpoints originales de NVIDIA ni de OpenVLA-OFT; son artefactos derivados y su validez depende de la correspondencia exacta con el checkpoint base.
- El umbral de routing óptimo varía por suite (0,79; 0,00; 0,55) y debe ajustarse; un valor incorrecto degrada el equilibrio entre fidelidad y ahorro de memoria.
- La model card advierte que el umbral 0,00 maximiza el enrutamiento a 3 bits para la métrica del enrutador no negativa, lo que puede no ser deseable en todos los escenarios.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma; el alcance es la ejecución de políticas robóticas, no la generación de lenguaje abierta.
- No hay datos publicados de latencia, throughput ni VRAM, lo que dificulta planificar el despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- La licencia Apache 2.0 se aplica a los archivos del repositorio, pero el uso comercial de los checkpoints base depende de las licencias de Isaac-GR00T y OpenVLA-OFT, que no se detallan aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LeoJiang123/VQVLA
- Proyecto de código ACA-Lab/VQVLA: https://github.com/ACA-Lab/VQVLA/tree/main/Isaac-GR00T
