# hf-index-slots/few-shot-speaker-id-rf0bf693e

## Resumen
`few-shot-speaker-id-rf0bf693e` es un modelo de reconocimiento de locutor (speaker ID) en few-shot desarrollado por la cuenta `hf-index-slots`. Resuelve la identificacion de clientes en un servicio de atencion telefonica ("callback desk") a partir de unas pocas grabaciones de enrolamiento por cliente, sin depender de una lista preentrenada de clientes ni de acceso a red, claves API o GPU. El repositorio incluye un `model.onnx` (ECAPA-TDNN cuantizado a int8 de forma dinamica) y el codigo de inferencia necesario para ejecutarlo en CPU con ONNX Runtime.

La propuesta es relevante por su enfoque operativo y restringido: inferencia offline, solo CPU, ~21 MB de repositorio con un `.onnx` generado a partir de `speechbrain/spkrec-ecapa-voxceleb` (Apache-2.0, preentrenado en VoxCeleb). No se han publicado datos de arquitectura detallados, parametros totales, licencia propia del repo ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red de embeddings de locutor), exportada a ONNX y cuantizada dinamicamente a int8 |
| Parametros totales | no disponible (el repo pesa ~21 MB, incluye pesos int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa grabaciones de audio individuales, ventanas de 25 ms con hop de 10 ms) |
| Tipos de cuantizacion | int8 dinamica (ONNX) |
| Idiomas soportados | no disponible (independiente del idioma a nivel de locutor) |
| Licencia | no disponible en la ficha; los pesos derivan de `speechbrain/spkrec-ecapa-voxceleb` (Apache-2.0), con `LICENSE-APACHE-2.0` en el repo |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento
El modelo es una red ECAPA-TDNN de embeddings de locutor. El flujo de preprocesado convierte audio a 16 kHz en log filterbanks de 80 dimensiones (ventanas de 25 ms, hop de 10 ms) con normalizacion por media de frase. Despues, `model.onnx` genera un embedding por grabacion en modo CPU y para un solo audio a la vez mediante ONNX Runtime. La cuantizacion int8 se aplica dinamicamente en local.

El reconocimiento se hace por comparacion coseno: cada cliente tiene una plantilla calculada como la media de los embeddings L2-normalizados de sus grabaciones de enrolamiento, y cada llamada se ordena frente a esas plantillas. Para rechazo open-set, el embedding de la llamada se suaviza con sus dos llamadas mas cercanas dentro de la misma rama y se compara el margen de la mejor plantilla frente a la media de la rama con un umbral fijo calibrado en ramas simuladas held-out. La identidad final siempre sale del embedding de la propia llamada. No se usaron locutores del dataset de la tarea ni llamadas de test para entrenar el modelo; los pesos derivan de SpeechBrain (`speechbrain/spkrec-ecapa-voxceleb`), preentrenado en VoxCeleb. No hay informacion sobre RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades
- Reconocimiento de locutor few-shot a partir de grabaciones de enrolamiento por cliente.
- Rechazo open-set: devuelve `unknown` cuando la similitud no supera un umbral calibrado.
- Inferencia offline y solo CPU mediante ONNX Runtime, sin red, sin claves API y sin GPU.
- Procesamiento de audio a 16 kHz en log filterbanks de 80 dimensiones.
- Entrada y salida por ficheros: estructura `episodes/<branch>/enrol/<customer>/*.wav` y `episodes/<branch>/query/*.wav`, con salida en JSON Lines (`{"id": ..., "speaker": ...}`).
- Dependencias minimas: NumPy, SciPy y ONNX Runtime.
- No se mencionan capacidades de generacion de texto, vision, tool calling, agentes ni otros modos.

## Casos de uso
- Identificacion de clientes en un call center de devolucion de llamadas: el modelo construye una plantilla por cliente con las grabaciones de enrolamiento de cada episodio y clasifica las llamadas de consulta por similitud coseno, sin mantener una lista global de clientes.
- Deteccion de llamadas de terceros no enrolados: el mecanismo de rechazo open-set devuelve `unknown` cuando el margen frente al umbral no es suficiente, lo que permite auditar accesos no autorizados.
- Despliegue en entornos sin GPU ni conectividad: el `.onnx` int8 y las dependencias NumPy/SciPy/ONNX Runtime permiten ejecutar la clasificacion en CPU en puestos de atencion o entornos aislados.
- Pipelines de evaluacion o grading offline: el script `predict.py --input <dir> --output <file>` produce JSON Lines directamente, encajando en procesos por lotes sin servidores de inferencia.
- Prototipado de sistemas de verificacion de voz con datos minimos: con una plantilla media por cliente y un umbral calibrado se puede levantar un baseline de identificacion sin entrenamiento adicional.
- Analisis forense o de calidad sobre un conjunto de grabaciones por ramas: el suavizado con las dos llamadas mas cercanas de la misma rama reduce decisiones aisladas en el rechazo open-set.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se indica metrica de EER, accuracy ni latencia medida.

## Requisitos de hardware
- Inferencia solo CPU por diseno (ONNX Runtime); no requiere GPU.
- VRAM estimada: no aplica.
- GPU recomendadas: ninguna; el autor indica explicitamente que no se usa GPU.
- Consumo de disco: repositorio de aproximadamente 21 MB.
- Opciones de despliegue: ONNX Runtime (unico runtime indicado); el script `predict.py` se ejecuta en linea de comandos sobre un directorio de entrada y un fichero de salida JSON Lines.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han publicado comparativas en la informacion disponible. Como referencia de procedencia, los pesos derivan de `speechbrain/spkrec-ecapa-voxceleb` (Apache-2.0, preentrenado en VoxCeleb), pero no se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada.

| Modelo | Arquitectura | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| few-shot-speaker-id-rf0bf693e | ECAPA-TDNN int8 (ONNX) | no disponible | no disponible en ficha; pesos derivados bajo Apache-2.0 | ONNX | Repo ~21 MB, 0 descargas |
| speechbrain/spkrec-ecapa-voxceleb | ECAPA-TDNN | no disponible | Apache-2.0 | PyTorch / SpeechBrain | Referencia de origen |
| Otros modelos de speaker ID | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio tiene 0 descargas y 0 likes, creado el 2026-12-24; no hay evidencia de uso real ni validacion externa.
- La licencia del repositorio no esta declarada en la ficha; los pesos derivan de un modelo Apache-2.0 y el repo incluye `LICENSE-APACHE-2.0`, pero conviene verificar las condiciones antes de uso comercial.
- El umbral de rechazo open-set esta calibrado sobre ramas simuladas held-out; su traslado a datos reales puede requerir recalibracion.
- No hay informacion sobre sesgos por genero, edad, acento, canal telefonico ni ruido; el rendimiento en produccion no esta documentado.
- Todo el procesado es offline y en CPU; no se reportan metricas de latencia ni throughput para dimensionar un servicio.
- La API es por ficheros y ramas con una estructura de directorios estricta (`episodes/<branch>/enrol/<customer>/*.wav` y `episodes/<branch>/query/*.wav`); no hay servidor HTTP ni API de streaming.
- El suavizado con las dos llamadas mas cercanas de la misma rama solo afecta a la decision de rechazo; la identidad se asigna con el embedding individual, por lo que errores de agrupacion entre llamadas no se corrigen.
- No se dispone de informacion sobre idiomas, duracion minima de audio ni calidad/bitrate exigidos mas alla del formato 16 kHz .
- Los outputs son `speaker` o `unknown`; no se exponen puntuaciones de confianza, lo que limita la trazabilidad en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/few-shot-speaker-id-rf0bf693e
- Modelo base de SpeechBrain: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
