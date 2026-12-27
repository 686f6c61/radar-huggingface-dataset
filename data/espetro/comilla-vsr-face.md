# espetro/comilla-vsr-face

## Resumen

`espetro/comilla-vsr-face` es un repositorio que agrupa dos modelos ONNX auxiliares para la lectura de labios (visual speech recognition, VSR): un detector de rostros (`face_detector.onnx`, basado en BlazeFace short range) y un detector de puntos faciales (`face_landmarks_detector.onnx`, basado en Face Mesh V2). Ambos se emplean para recortar la region de la boca antes de alimentar un modelo de lip reading en el proyecto [ComillaVSR](https://github.com/espetro/comilla-vsr).

No se trata de un modelo generativo ni de un modelo de lenguaje: son componentes de vision por computador orientados a inferencia local. El autor (espetro) no ha entrenado los pesos, sino que ha convertido a formato ONNX dos ficheros TFLite incluidos en el paquete `face_landmarker.task` de Google MediaPipe. La conversion se realiza con el script `crates/capture/scripts/convert_models.sh` del propio proyecto.

Su relevancia es practica: permite desplegar pipelines de lip reading en entornos donde se prefiere el runtime ONNX (por ejemplo, ONNX Runtime en Rust, C++ o Python) en lugar de TFLite, sin depender del ecosistema MediaPipe. El repo es muy reciente (creado el 27 de diciembre de 2026), con 0 descargas y 0 likes en el momento de redactar esta ficha, y ocupa 0.0 GB segun los metadatos del hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos CNN ligeros: BlazeFace short range (deteccion de rostros) y Face Mesh V2 (landmarks faciales), convertidos de TFLite a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los ficheros originales provienen de `face_landmarker.task` en float16, pero la cuantizacion del ONNX resultante no se detalla) |
| Idiomas soportados | no disponibles (procesamiento de imagen, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`face_detector.onnx`, `face_landmarks_detector.onnx`) |

## Arquitectura y entrenamiento

Los dos modelos son redes convolucionales ligeras disenadas por Google para MediaPipe. BlazeFace short range es un detector de rostros de una sola etapa, optimizado para imagenes de camara con rostros cercanos; Face Mesh V2 es una red que predice una malla de puntos clave sobre el rostro a partir del recorte detectado. El autor no entrena ninguno de los dos: su aportacion es exclusivamente la conversion de los ficheros TFLite originales a ONNX mediante `crates/capture/scripts/convert_models.sh`.

La model card no proporciona informacion sobre datos de entrenamiento, numero de tokens (no aplica), composicion del dataset ni procesos de RLHF/DPO (no aplica). Tampoco se documentan innovaciones tecnicas propias; se trata de una conversion de formato sin modificaciones funcionales. El codigo y los pesos originales son propiedad de Google LLC y se distribuyen bajo Apache License 2.0.

## Capacidades

- Deteccion de rostros en imagen (BlazeFace short range): localiza una o varias caras y devuelve sus cuadros delimitadores.
- Deteccion de landmarks faciales (Face Mesh V2): predice puntos clave sobre el rostro detectado, lo que permite localizar la boca y recortarla con precision.
- Recorte automatico de la region bucal: combinando ambos modelos se obtiene el crop que alimenta el modelo de lip reading de ComillaVSR.
- Inferencia con ONNX Runtime: compatible con el runtime ONNX estandar, lo que facilita integrarlo en pipelines en Rust, C++ o Python.
- Ejecucion local y ligera: al derivar de modelos MediaPipe, estan pensados para funcionar en CPU o en GPU de gama baja.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, multilingue, audio ni thinking mode.

## Casos de uso

- Pipeline de lip reading en produccion: como preprocesado de ComillaVSR, detectar el rostro con `face_detector.onnx`, extraer la malla con `face_landmarks_detector.onnx` y recortar la boca antes de pasar el recorte a un modelo de VSR.
- Reconocimiento de voz visual en aplicaciones de accesibilidad: en herramientas que ayudan a personas con discapacidad auditiva transcribiendo lo que se ve decir a un interlocutor en video.
- Transcripcion silenciosa en entornos ruidosos: integrar el recorte facial en un sistema que combina audio y video para mejorar la transcripcion cuando el audio es deficiente.
- Control por gestos o comunicacion asistida: usar los landmarks faciales para interpretar movimientos bucales como comandos en interfaces sin teclado.
- Analisis de video offline: procesar grabaciones para localizar y seguir la boca de un hablante a lo largo de una secuencia antes de pasarla al modelo de VSR.
- Portabilidad de pipelines MediaPipe a ONNX: sustituir la dependencia de TFLite en entornos donde ONNX Runtime es el runtime estandar, sin reescribir el pipeline de vision.
- Investigacion academica en VSR: reproducir o extender el proyecto ComillaVSR con pesos abiertos y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por la naturaleza de BlazeFace y Face Mesh V2, son modelos ligeros pensados para ejecutarse en CPU y en GPU de gama baja, aunque no se documenta la huella exacta de memoria.
- GPU recomendadas: no disponible; se espera que funcionen en cualquier GPU con soporte de ONNX Runtime (incluidas RTX 3060/4090, A100, H100), pero no hay datos publicados.
- Caben en consumer GPU: si, por el tipo de arquitectura ligera; no se detalla en que modelos concretos.
- Opciones de despliegue: ONNX Runtime (principal), con posible integracion en Rust mediante `ort` u otras bindings; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| espetro/comilla-vsr-face | BlazeFace + Face Mesh V2 en ONNX | no disponible | no aplica | Apache-2.0 | Hub de Hugging Face | Conversion de los TFLite de MediaPipe; 0 descargas, 0 likes |
| Google MediaPipe `face_landmarker.task` | BlazeFace + Face Mesh V2 en TFLite | no disponible | no aplica | Apache-2.0 | storage.googleapis.com | Distribucion original de Google de la que se derivan los pesos |
| OpenCV YuNet | Detector de rostros CNN | no disponible | no aplica | Apache-2.0 (OpenCV) | GitHub de OpenCV | Alternativa solo para deteccion, sin landmarks faciales |
| dlib face landmarks | Detector + predictor de 68 landmarks | no disponible | no aplica | Boost Software License | GitHub de dlib | Alternativa clasica; mas lenta y menos precisa en imagenes modernas |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser modelos de Google sin informacion de entrenamiento, no se puede evaluar su comportamiento en distintos tonos de piel, edades o condiciones de iluminacion.
- Riesgo de alucinacion: no aplica directamente (no es un modelo generativo), pero un fallo de deteccion o de landmarks puede producir recortes erroneos que degraden el lip reading aguas abajo.
- Limitaciones de contexto o idioma: no aplica por ser modelos de vision; el rendimiento puede caer con rostros muy lejanos, oclusiones parciales o angulos laterales.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; al derivar de codigo y pesos de Google LLC, se debe conservar el aviso de copyright y la licencia Apache 2.0.
- Caveat para produccion: la model card no documenta resolucion de entrada, umbrales de deteccion, precision ni latencia; aunque los pesos son los de MediaPipe, el autor no ha publicado validaciones propias de la conversion a ONNX. Conviene verificar la equivalencia numerica entre el TFLite original y el ONNX resultante antes de desplegar.
- Proyecto incipiente: 0 descargas y 0 likes en el hub; el proyecto ComillaVSR puede estar en desarrollo, por lo que la API y los ficheros podrian cambiar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/espetro/comilla-vsr-face
- Proyecto ComillaVSR: https://github.com/espetro/comilla-vsr
- Paquete original de Google MediaPipe: https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
