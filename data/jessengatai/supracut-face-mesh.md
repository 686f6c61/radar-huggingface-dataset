# jessengatai/supracut-face-mesh

## Resumen

SupraCut Face Mesh es un modelo Core ML compilado para la deteccion de puntos faciales (face landmarks) a partir de recortes RGB de 192x192 pixeles. No es un modelo de lenguaje: es un modelo de vision por computador especializado que devuelve 478 puntos faciales (468 puntos de malla con profundidad, mas 5 puntos de iris por ojo) junto con una puntuacion de cara. Lo desarrolla el usuario jessengatai como parte del proyecto SupraCut, y el modelo se distribuye como un archivo `.mlmodelc` comprimido en ZIP que la aplicacion descarga en tiempo de ejecucion.

El modelo deriva del MediaPipe Face Mesh con atencion de Google, convertido desde una version ONNX mediante el script `facemesh/install.sh` de la factoria de modelos de SupraCut. La conversion fue validada contra el modelo ONNX original, con una desviacion maxima de 0,27 pixeles sobre el recorte de 192 px. Los operadores personalizados del modelo original fueron reescritos con operadores estandar por el zoo de modelos de PINTO0309 (entrada #282).

Es relevante para desarrolladores que necesiten seguimiento facial en tiempo real dentro del ecosistema Apple (iOS, macOS, visionOS), ya que el formato Core ML permite ejecucion acelerada en el Neural Engine y la GPU de los dispositivos. El repositorio tiene un tamano de 0,0 GB (practicamente vacio o con pesos de muy pocos MB) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para deteccion de landmarks faciales (MediaPipe Face Mesh con atencion), compilada a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 192x192 RGB) |
| Tipos de cuantizacion | no disponible (formato Core ML compilado) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 (la reescritura de operadores personalizados es MIT, Akiya Research Institute) |
| Formato de pesos | `.mlmodelc` compilado, distribuido en ZIP (`FaceMesh-Attention-192.mlmodelc.zip`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a MediaPipe Face Mesh con mecanismo de atencion, un modelo de vision disenado para localizar 468 puntos de malla facial con informacion de profundidad y 5 puntos de iris por ojo, todo ello a partir de un recorte RGB de 192x192 pixeles. El modelo original es de Google; la version aqui publicada es una conversion a Core ML realizada por la factoria de modelos de SupraCut, que partio de una implementacion ONNX. Los operadores personalizados del modelo original fueron reconstruidos con operadores estandar por PINTO0309 (entrada #282 de su zoo de modelos), lo que facilita la conversion a Core ML.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens (no aplica), ni sobre procesos de RLHF o DPO (no aplica a un modelo de vision). La innovacion tecnica destacable es la validacion de la conversion: la desviacion respecto al ONNX original es de como maximo 0,27 pixeles sobre el recorte de 192 px, lo que indica una fidelidad numerica alta. El modelo incluye una salida adicional de puntuacion de cara (face score) que permite filtrar detecciones de baja confianza.

## Capacidades

- Deteccion de 478 puntos faciales: 468 puntos de malla con profundidad mas 5 puntos de iris por ojo.
- Salida de puntuacion de cara (face score) para validacion de deteccion.
- Procesamiento de recortes RGB de 192x192 pixeles.
- Ejecucion nativa en el ecosistema Apple mediante Core ML (Neural Engine, GPU y CPU).
- Inferencia en tiempo real apta para seguimiento facial en video.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades generativas.

## Casos de uso

- Seguimiento facial en tiempo real en aplicaciones iOS y macOS: el modelo procesa recortes de 192x192 y devuelve la malla facial completa, adecuado para animar avatares o filtros con latencia baja en el Neural Engine.
- Animacion de avatares y personajes virtuales: los 468 puntos con profundidad y los puntos de iris permiten mapear expresiones faciales (parpadeo, mirada, apertura de boca) sobre un rig de un avatar.
- Filtros y efectos de realidad aumentada: la puntuacion de cara permite descartar detecciones erroneas antes de aplicar maquillaje virtual, gafas o mascaras.
- Analisis de atencion y mirada: los 5 puntos de iris por ojo habilitan estimacion de direccion de mirada para estudios de usabilidad o interfaces controladas por ojos.
- Captura de movimiento facial para produccion audiovisual: el modelo puede integrarse en un pipeline que registre expresiones de un actor y las transfiera a un personaje digital.
- Verificacion de presencia y encuadre en videollamadas o apps de telemedicina: la puntuacion de cara y la malla permiten comprobar que el rostro esta centrado, visible y bien iluminado antes de iniciar una sesion.
- Preprocesamiento para modelos mayores: los landmarks pueden alimentar etapas posteriores de reconocimiento de emociones, deteccion de somnolencia o analisis de fatiga en entornos de conduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento objetivo es la desviacion maxima de 0,27 pixeles respecto al modelo ONNX original sobre el recorte de 192 px.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de vision de muy pocos parametros y ejecutarse via Core ML, el consumo de memoria es reducido (el repositorio ocupa 0,0 GB).
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta pensado para el Neural Engine y la GPU integrada de dispositivos Apple (iPhone, iPad, Mac con chip M-series).
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; en hardware NVIDIA o AMD requeriria conversion a otro runtime, no soportada de forma nativa por el formato `.mlmodelc`.
- Opciones de despliegue: Core ML (framework nativo de Apple), con integracion en apps iOS/macOS/visionOS. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SupraCut Face Mesh (este modelo) | no disponible | 192x192 RGB | 478 puntos + face score | Apache 2.0 | Core ML compilado (ZIP) |
| MediaPipe Face Mesh (Google, original) | no disponible | 192x192 RGB | 468 puntos + iris | Apache 2.0 | MediaPipe / TFLite / ONNX |
| PINTO0309 model zoo #282 (ONNX) | no disponible | 192x192 RGB | 468 puntos + iris | MIT (reescritura) | ONNX |
| MediaPipe Face Landmarker (Google) | no disponible | variable | 478 puntos + blendshapes | Apache 2.0 | MediaPipe Tasks |

La diferencia principal frente a las alternativas es el formato: este modelo se distribuye ya compilado para Core ML, lo que simplifica su uso en apps Apple, mientras que las versiones de Google y PINTO0309 requieren conversion o el runtime de MediaPipe. No se dispone de datos de precision comparativos mas alla de la validacion de 0,27 px frente al ONNX.

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Dependencia del ecosistema Apple: el formato `.mlmodelc` solo se ejecuta con Core ML; fuera de Apple requiere conversion.
- Entrada fija de 192x192: rostros muy pequenos, lejanos o parcialmente ocluidos pueden degradar la deteccion.
- Sesgos conocidos: no se documentan sesgos demograficos en la informacion disponible; como todo modelo de landmarks entrenado con datos de Google, puede tener sesgos no reportados.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir landmarks erroneos en caras ocluidas o con iluminacion extrema; la face score ayuda a filtrarlos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la reescritura de operadores por Akiya Research Institute es MIT; conviene conservar los avisos de atribucion de ambas licencias.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuo; el autor es un particular (jessengatai) y la fecha de actualizacion es reciente pero sin historial.
- Sin documentacion sobre cuantizacion ni sobre el rendimiento en dispositivos concretos, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jessengatai/supracut-face-mesh
- PINTO0309 model zoo, entrada #282 (face landmark with attention): https://github.com/PINTO0309/PINTO_model_zoo/tree/main/282_face_landmark_with_attention
- MediaPipe Face Mesh (Google): https://github.com/google-ai-edge/mediapipe
- Documentacion de Core ML: https://developer.apple.com/documentation/coreml
