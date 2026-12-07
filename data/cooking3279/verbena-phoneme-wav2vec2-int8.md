# cooking3279/verbena-phoneme-wav2vec2-int8

## Resumen

Verbena phoneme wav2vec2 int8 es una exportacion a ONNX con cuantizacion dinamica int8 del modelo `facebook/wav2vec2-lv-60-espeak-cv-ft` de Meta AI, publicado por el usuario cooking3279. Se trata de un reconocedor de fonemas (no de palabras) basado en la arquitectura wav2vec2, entrenado originalmente con el metodo de zero-shot cross-lingual phoneme recognition descrito por Xu, Baevski y Auli en 2021. El modelo emite logits CTC sobre un vocabulario de 392 fonemas espeak, lo que permite transcribir audio a una secuencia de simbolos foneticos independiente del idioma.

La relevancia de esta version concreta reside en su formato de despliegue: un unico fichero ONNX de aproximadamente 356 MB (unos 0,4 GB de repositorio) con pesos MatMul cuantizados a int8 por canal, pensado para inferencia en dispositivo (on-device). El autor lo utiliza en la funcion de "shadowing" (practica de repeticion) de la aplicacion Verbena translator para puntuar cada fonema de la grabacion de un estudiante de idiomas sin enviar el audio a un servidor.

No se trata de un modelo nuevo ni reentrenado: es una conversion de formato y una cuantizacion del checkpoint base en la revision `ae45363bf3413b374fecd9dc8bc1df0e24c3b7f4`, sin cambios en los pesos mas alla de la precision. Su interes practico es la reduccion de tamano y el soporte de ONNX Runtime para evaluacion fonetica local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer, CTC) |
| Parametros totales | no disponible (heredados del modelo base; el fichero ONNX int8 ocupa 356.595.773 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (wav2vec2 procesa audio de longitud variable; ventana de frames dinamica) |
| Tipos de cuantizacion | int8 dinamica por canal, solo pesos MatMul (QInt8) |
| Idiomas soportados | no disponibles (el vocabulario espeak es multilingue por diseno, pero no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, ejes dinamicos en muestras y frames) |

## Arquitectura y entrenamiento

El modelo base es wav2vec2, un codificador convolucional de audio seguido de un transformer que produce representaciones contextuales, entrenado con un objetivo CTC para predecir fonemas. El checkpoint `lv-60-espeak-cv-ft` fue ajustado por Meta AI sobre Common Voice con un vocabulario de fonemas espeak, siguiendo el enfoque de reconocimiento fonetico zero-shot entre idiomas: al mapear todas las lenguas a un inventario fonetico comun, el modelo puede transcribir fonemas de idiomas no vistos en entrenamiento. La salida es una matriz `logits` de forma `[1, frames, 392]` con CTC, donde el token blanco es `<pad>` (id 0).

Esta version concreta no introduce cambios de entrenamiento: se exporto el checkpoint con `torch.onnx.export` (opset 17) y se aplico `onnxruntime.quantization.quantize_dynamic` con `weight_type=QInt8`, `per_channel=True` y `op_types_to_quantize=["MatMul"]`. Es decir, solo se cuantizan los pesos de las capas MatMul, manteniendo el resto en float. La entrada es `input_values` en float32 `[1, samples]` a 16 kHz mono, normalizada a media cero y varianza unitaria. El autor publica el tamano y el SHA-256 del fichero para verificacion de integridad en la descarga.

## Capacidades

- Reconocimiento de fonemas a partir de audio de 16 kHz mono, con salida CTC sobre 392 simbolos espeak.
- Puntuacion de pronunciacion a nivel de fonema: comparacion de la secuencia emitida con una referencia para detectar errores de articulacion.
- Funcionamiento multilingue por diseno del inventario espeak, aunque no se declara una lista cerrada de idiomas soportados.
- Inferencia on-device mediante ONNX Runtime, sin dependencia de GPU ni de servicios en la nube.
- Entrada de longitud variable gracias a los ejes dinamicos en muestras y frames.
- No soporta tool calling, agentes, vision ni audio generativo; es exclusivamente un modelo de reconocimiento fonetico.

## Casos de uso

- Puntuacion de pronunciacion en apps de aprendizaje de idiomas: se transcribe la grabacion del estudiante a fonemas y se compara con la secuencia esperada para identificar fonemas mal articulados, todo en el dispositivo.
- Practica de shadowing: la funcion homonima de Verbena translator usa el modelo para dar retroalimentacion fonema a fonema tras cada repeticion, sin subir audio a un servidor.
- Evaluacion fonetica en entornos con privacidad estricta: al ejecutarse localmente con ONNX Runtime, el audio no abandona el dispositivo, lo que encaja en contextos sanitarios o educativos con requisitos de RGPD.
- Investigacion en fonetica computacional: permite obtener alineamientos foneticos de corpus multilingues sin infraestructura de GPU, usando el vocabulario espeak como representacion comun.
- Deteccion de errores de articulacion en logopedia: comparar la salida del modelo con la transcripcion objetivo para senalar sustituciones u omisiones de fonemas de forma automatizada.
- Preprocesado para sistemas de sintesis o reconocimiento: la secuencia de fonemas puede alimentar pipelines de TTS o de analisis linguistico que necesiten una capa intermedia fonetica.
- Prototipado rapido en navegador o movil: el fichero ONNX int8 de unos 356 MB puede integrarse en aplicaciones web (onnxruntime-web) o moviles para demos de evaluacion de pronunciacion sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error fonetico (PER), WER ni comparaciones numericas con el modelo base en float32.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de uso previsto (CPU); en GPU, el fichero int8 de ~356 MB requiere del orden de 0,5-1 GB de memoria, aunque la cifra exacta no esta publicada.
- GPU recomendadas: no especificadas; al ser un modelo pequeno y cuantizado, cualquier GPU consumer reciente (RTX 3060 o superior) seria suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: si, por tamano; el autor lo disena para ejecucion en dispositivo (CPU movil o navegador).
- Opciones de despliegue: ONNX Runtime (CPU/GPU), onnxruntime-web, onnxruntime-mobile; tambien podria convertirse a otros runtimes, aunque no se documenta.
- Latencia y throughput estimados: no disponibles. La cuantizacion int8 de MatMul suele reducir el coste de inferencia frente a float32, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| cooking3279/verbena-phoneme-wav2vec2-int8 | no disponible (base wav2vec2) | audio variable | 392 fonemas espeak | Apache 2.0 | ONNX int8 |
| facebook/wav2vec2-lv-60-espeak-cv-ft | no disponible | audio variable | 392 fonemas espeak | Apache 2.0 | PyTorch (safetensors/bin) |
| Modelos ASR tipo Whisper | variable por tamano | 30 s por ventana | texto | MIT (segun variante) | multiples |

La comparacion directa con el modelo base es la mas relevante: misma arquitectura y vocabulario, pero el modelo base se distribuye en formato PyTorch y sin cuantizar, mientras que esta version prioriza tamano reducido y portabilidad a ONNX. Frente a modelos ASR como Whisper, la diferencia es de tarea: aqui la salida es fonetica, no textual. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- No se han publicado evaluaciones de precision fonetica para esta version cuantizada; la cuantizacion int8 puede degradar ligeramente la calidad respecto al modelo base en float32.
- El modelo transcribe fonemas, no palabras: no produce texto legible ni puntuacion.
- No se declara una lista de idiomas soportados; el rendimiento por lengua depende del inventario espeak y del entrenamiento original, sin garantias documentadas.
- Riesgo de errores en audio con ruido, acentos marcados o grabaciones de baja calidad; no hay datos sobre robustez.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion a Meta AI y al autor de la conversion, y cumplir la licencia del modelo base.
- El fichero debe verificarse por tamano y SHA-256 antes de usarse, tal como indica el autor, para evitar cargas corruptas o manipuladas.
- No es adecuado para tareas de generacion, razonamiento, codigo ni vision; su alcance es estrictamente el reconocimiento fonetico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooking3279/verbena-phoneme-wav2vec2-int8
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Paper de referencia (Xu, Baevski y Auli, 2021): https://arxiv.org/abs/2103.13365
- Repositorio de wav2vec2 en fairseq: https://github.com/facebookresearch/fairseq/tree/main/examples/wav2vec
- Documentacion de ONNX Runtime: https://onnxruntime.ai/
- Herramienta de cuantizacion de ONNX Runtime: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html
