# mobilint/YOLOv8n_face

## Resumen

YOLOv8n_face es un modelo de deteccion de rostros derivado de la arquitectura YOLOv8 en su variante nano, adaptado especificamente para la tarea de face detection por el proyecto yolo-face y empaquetado para el ecosistema de aceleradores de Mobilint (familia Aries-RB). El modelo se distribuye en formato MXQ, un formato propietario compilado para el runtime de Mobilint, no como pesos estandar de PyTorch o safetensors.

El paquete ocupa 4.533.384 bytes (aproximadamente 4,3 MB) e incluye un artefacto compilado verificado mediante release check 1.5.1 del toolchain de Mobilint. Soporta cuatro modos de ejecucion en el acelerador: single, multi, global4 y global8. En la evaluacion oficial sobre WIDER FACE (conjunto de validacion de 3226 muestras) alcanza un hard AP de 0,76947 con una retencion del 98,47 % respecto al modelo de referencia.

Su relevancia es acotada: no es un modelo de proposito general sino un artefacto de despliegue para hardware especifico de Mobilint. Resulta util para desarrolladores que integren deteccion facial en dispositivos con aceleradores Aries-RB y necesiten un modelo precompilado y verificado, pero no es directamente portable a GPU convencionales sin conversiones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (variante yolo-face) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (compilado a MXQv7) |
| Idiomas soportados | no aplica |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (compilado); fuente original en ONNX segun tags |

## Arquitectura y entrenamiento

El modelo parte de YOLOv8n, el backbone detector de una sola etapa de la familia YOLO, adaptado para deteccion de caras mediante el repositorio akanametov/yolo-face. La variante "nano" de YOLOv8 esta disenada para minimizar coste computacional, con un backbone CSP y cabezas de deteccion ancladas que devuelven cajas delimitadoras con puntuacion de confianza. La variante mostrada en el paquete es "bias-corr-ls" y ha sido compilada con el toolchain de Mobilint (hash 2ce0bc8a4676) para el acelerador Aries-RB.

No se detallan en la model card el numero de tokens ni el dataset de entrenamiento original, aunque la evaluacion se realiza sobre WIDER FACE, el estandar de facto para deteccion de rostros en condiciones de dificultad creciente. El protocolo de evaluacion reportado es widerface/widerface-hard-ap@1 sobre el conjunto de validacion completo (3226 muestras), con hard AP de 0,76947 y una retencion del 98,47 % frente al modelo precompilado de referencia.

## Capacidades

- Deteccion de rostros en imagenes con cajas delimitadoras y puntuacion de confianza.
- Inferencia optimizada para los aceleradores Aries-RB de Mobilint, con modos single, multi, global4 y global8.
- Ejecucion sobre WIDER FACE con hard AP documentado.
- No soporta generacion de texto, tool calling, razonamiento ni capacidades multilingues.
- No incorpora vision-language, audio ni agentes.

## Casos de uso

- Control de acceso en dispositivos embebidos: el modelo se ejecuta sobre aceleradores Aries-RB en kioscos o lectores de entrada, detectando rostros antes de un pipeline posterior de reconocimiento facial.
- Analisis de aforo en camaras locales: con los modos multi o globalN se pueden procesar varios fotogramas simultaneamente para contar personas en entornos controlados (tiendas, oficinas) sin necesidad de servidores externos.
- Moderacion de contenido en el borde: deteccion rapida de rostros en flujos de subida de imagenes para decidir si se requiere un paso de revision adicional.
- Automatizacion de galerias fotograficas: etiquetado previo de imagenes que contienen caras antes de aplicar un detector mas costoso o un modelo de reconocimiento.
- Sistemas de videovigilancia con privacidad: el modelo puede ofuscar regiones faciales en el dispositivo antes de emitir el video a un servicio remoto.
- Preprocesado en pipelines de biometria: localizar y recortar la region facial para alimentar un modelo de verificacion o identificacion posterior.
- Investigacion en deteccion de caras en hardware de borde: reproducir la evaluacion sobre WIDER FACE en el acelerador para comparar con variantes ONNX.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| hard_ap | 0,76947 | WIDER FACE val (3226 muestras) |
| retention_percent (hard_ap) | 98,47 % | respecto al modelo de referencia |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, easy/medium AP de WIDER FACE, ni comparativas con otros detectores).

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo esta compilado para MXQ y se ejecuta sobre aceleradores Aries-RB; no se publican requisitos de memoria en la model card).
- GPU recomendadas: no aplica para ejecucion nativa; el modelo se ejecuta sobre aceleradores Mobilint Aries-RB.
- Cabe en consumer GPU: no directamente; los pesos estan en formato MXQv7 y no se distribuyen pesos GGUF ni safetensors en este repositorio.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos single, multi, global4 y global8. Para despliegue en GPU convencional seria necesario recuperar el modelo ONNX original del repositorio yolo-face (o el modelo preentrenado de akanametov/yolo-face) y reconvertirlo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Metrica WIDER FACE hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n_face (Mobilint) | YOLOv8 nano | MXQv7 | hard AP 0,76947 (release check 1.5.1) | GPL-3.0 | Hugging Face (este repo) |
| yolo-face (akanametov) | YOLOv8 (n/s/m/l) | PyTorch / ONNX | no disponible | no disponible | GitHub |
| RetinaFace / SCRFD | Detector facial especializado | PyTorch / ONNX | no disponible | variable | repositorios publicos |

No se dispone en la informacion proporcionada de resultados comparativos directos con otros detectores bajo el mismo protocolo; la tabla solo refleja los datos disponibles.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial en productos distribuidos obliga a liberar codigo derivado bajo la misma licencia; revisar antes de integrar en productos propietarios.
- El modelo esta compilado en MXQv7 para aceleradores Aries-RB; no es portable a GPU convencionales sin reconversion.
- La evaluacion solo reporta hard AP sobre WIDER FACE; no hay datos sobre easy/medium AP, false positives ni comportamiento con rostros pequenos, ocluidos o en condiciones de baja iluminacion.
- No hay informacion sobre sesgos de genero, edad o etnia en la deteccion; en entornos de produccion con decision biometrica debe acompanarse de evaluacion propia por subgrupo.
- No es un modelo de reconocimiento facial: solo localiza caras, no las identifica.
- El autor no documenta el dataset de entrenamiento ni el proceso de ajuste fino, lo que limita la auditoria.
- Repositorio con pocas descargas y actualizacion reciente; el soporte y la mantenibilidad a largo plazo son inciertos.
- El release check es de una version concreta (1.5.1); versiones posteriores del runtime pueden cambiar el rendimiento o la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLOv8n_face
- Repositorio fuente de yolo-face: https://github.com/akanametov/yolo-face
- Modelo de referencia y evaluacion de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv8n_face
- Conjunto de evaluacion WIDER FACE: no disponible en la informacion proporcionada (se cita por nombre en la model card).
