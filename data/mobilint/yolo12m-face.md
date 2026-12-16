# mobilint/YOLO12m-face

## Resumen
YOLO12m-face es un modelo de deteccion de rostros derivado de YOLO12 (variante "m", medium) y adaptado por el proyecto yolo-face de akanametov, empaquetado y publicado por Mobilint como artefacto cuantizado en formato MXQv7 para su plataforma de aceleracion NPU Aries-RB. El modelo resuelve la tarea de deteccion de caras en imagenes, con enfasis en escenarios dificiles (caras pequenas, ocluidas o con poca luz) evaluados sobre el conjunto WIDER FACE.

La publicacion no es un modelo de lenguaje ni un modelo multimodal generativo: es un detector de objetos especializado en rostros, con un unico artefacto compilado de 28.336.200 bytes (aproximadamente 27 MiB) y SHA-256 `4ce9427bf173b821b473e292f2a79a7bd65a9c9037ae5c9cdb43dfbc99963af5`. Su relevancia actual radica en que demuestra el flujo de despliegue de un detector YOLO de ultima generacion sobre hardware NPU propio, con metricas de retencion tras cuantizacion (99,25 % de hard_ap respecto al modelo original) y soporte de varios modos de ejecucion (`single`, `multi`, `global4`, `global8`).

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; no se dispone de informacion sobre el entrenamiento, la composicion del dataset ni el rendimiento en otros conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO12 variante medium (YOLO12m) adaptada a deteccion de rostros; artefacto compilado para NPU Aries-RB |
| Parametros totales | no disponible (el artefacto MXQv7 ocupa 28.336.200 bytes; el numero de parametros del modelo base no se indica) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | cuantizacion propia de Mobilint en formato MXQv7, variante `bias-corr-taylor2-postact` |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para NPU); el repositorio tambien se etiqueta como `onnx` |

## Arquitectura y entrenamiento
El modelo es una adaptacion de YOLO12m a la deteccion de rostros, tomada del repositorio `akanametov/yolo-face`. YOLO12 es la familia de detectores de objetos de la linea YOLO que introduce mecanismos de atencion en el backbone y en el cuello de la red, manteniendo el paradigma de deteccion en una sola pasada (single-stage) con asignacion de etiquetas y funcion de perdida propias de la familia YOLO. La variante "m" (medium) se situa en el rango medio de la familia en cuanto a capacidad y coste computacional.

El artefacto publicado no contiene los pesos originales en formato de entrenamiento, sino una version cuantizada y compilada para la NPU Aries-RB de Mobilint. La variante de cuantizacion se denomina `bias-corr-taylor2-postact`, lo que sugiere correccion de sesgo y una aproximacion de Taylor de segundo orden aplicada tras las activaciones, tecnicas habituales para reducir el error de cuantizacion en redes convolucionales y de atencion. El modelo soporta cuatro modos de ejecucion en el core: `single`, `multi`, `global4` y `global8`, que corresponden a distintas estrategias de reparto de la carga entre nucleos o de procesamiento por lotes.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos ni de ajuste fino adicional (RLHF, DPO u otros), ya que la model card solo documenta el proceso de release check y la evaluacion.

## Capacidades
- Deteccion de rostros en imagenes, con pipeline `object-detection` y etiqueta especifica `face-detection`.
- Optimizado para escenarios dificiles de WIDER FACE (caras pequenas, ocluidas, con expresiones extremas o poca iluminacion), segun el protocolo de evaluacion `widerface/widerface-hard-ap@1`.
- Ejecucion sobre NPU Aries-RB de Mobilint en cuatro modos de core: `single`, `multi`, `global4` y `global8`.
- Artefacto compilado y verificado con hash SHA-256 y metadatos de release check (release 1.5.1, run `20261205T091500Z-cc14f2a3`, toolchain `2ce0bc8a4676`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos.
- No se documentan capacidades de seguimiento de rostros entre fotogramas, estimacion de puntos clave faciales ni reconocimiento de identidad.

## Casos de uso
- Control de acceso y presencia en edificios: el detector se integra en un pipeline de camara IP que ejecuta inferencia sobre la NPU Aries-RB y activa el desbloqueo o el registro de entrada cuando se detecta un rostro; su tamano reducido (27 MiB) permite empotrarlo en dispositivos de borde.
- Moderacion y anonimizacion de imagenes: en un servicio de subida de contenido, el modelo localiza caras para aplicar desenfoque o pixelado antes de almacenar la imagen, cumpliendo requisitos de privacidad sin enviar el contenido a un tercero.
- Analitica de aforo y experiencia en retail: conteo de personas a partir de detecciones de rostro en fotogramas muestreados, con los modos `global4` o `global8` para procesar varios fotogramas en paralelo sobre la NPU.
- Verificacion de calidad en pipelines de fotografia: deteccion automatica de caras en fotos de producto o de identidad para comprobar que el rostro esta presente, centrado y con tamano suficiente antes de pasar a etapas posteriores.
- Sistemas de videovigilancia en el borde: al estar cuantizado y compilado para NPU, el modelo puede ejecutarse en dispositivos con restricciones termicas y de consumo, detectando rostros en escenas dificiles (angulos amplios, poca luz) gracias al entrenamiento orientado a WIDER FACE hard.
- Prototipado de aplicaciones de realidad aumentada: localizacion de rostros como paso previo a la superposicion de filtros o efectos, usando la salida de cajas del detector como region de interes para etapas posteriores de landmark detection.
- Evaluacion comparativa de cuantizacion: el propio artefacto sirve como referencia reproducible (hash, run_id, toolchain) para medir la perdida de precision introducida por la cuantizacion MXQv7 frente al modelo YOLO12m-face original.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / protocolo |
|---|---|---|
| hard_ap | 0,84973 | WIDER FACE, 3226 muestras, protocolo `widerface/widerface-hard-ap@1` |
| Retencion de hard_ap tras cuantizacion | 99,2548 % | Respecto al modelo de referencia |
| Tamano del artefacto | 28.336.200 bytes | Formato MXQv7 |
| Release check | 1.5.1, run `20261205T091500Z-cc14f2a3`, toolchain `2ce0bc8a4676` | — |

No se han publicado resultados de easy_ap ni medium_ap, ni comparativas con otros detectores de rostros en la informacion disponible.

## Requisitos de hardware
- Inferencia pensada para la NPU Aries-RB de Mobilint; no se documenta ejecucion en GPU generica ni en CPU.
- VRAM estimada: no disponible. El artefacto MXQv7 ocupa aproximadamente 27 MiB, por lo que la huella de memoria es muy reducida, pero no se especifica el consumo exacto en la NPU.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Aries-RB. No se indica compatibilidad con A100, H100, RTX 4090 ni otras GPU.
- Cabe en hardware de borde: si, dado el tamano del artefacto y el soporte de modos `single`, `multi`, `global4` y `global8` para adaptarse a la capacidad de computo disponible.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (libreria `mobilint`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/YOLO12m-face | Detector de rostros (YOLO12m cuantizado) | no disponible | no aplica | hard_ap 0,84973 en WIDER FACE (3226 muestras) | GPL-3.0 | Hugging Face, artefacto MXQv7 para NPU Aries-RB |
| akanametov/yolo-face (modelo base) | Detector de rostros YOLO | no disponible en la informacion proporcionada | no aplica | no disponible | no disponible | GitHub |
| Alternativas de deteccion de rostros (RetinaFace, SCRFD, etc.) | Detectores de rostros | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la unica referencia directa es el repositorio origen `akanametov/yolo-face`, del que este artefacto es una version cuantizada.

## Limitaciones y advertencias
- La licencia GPL-3.0 es copyleft: cualquier distribucion de un producto que incorpore el modelo puede verse obligada a liberar el codigo fuente bajo la misma licencia. Es un punto critico para uso comercial propietario.
- El modelo esta compilado para la NPU Aries-RB de Mobilint; no es portable a GPU o CPU sin volver a compilar o convertir desde el modelo original.
- Solo se ha publicado la metrica hard_ap de WIDER FACE; no hay datos de easy_ap, medium_ap ni de otros conjuntos, por lo que el rendimiento en escenas faciles o en dominios distintos (caras sinteticas, mascaras, perfiles extremos) no esta caracterizado.
- Riesgo de falsos positivos y negativos en escenas con rostros muy pequenos u ocluidos, propio de los detectores de una sola pasada; no se documenta calibracion de umbrales de confianza.
- No se documentan sesgos demograficos (genero, edad, tono de piel) ni el equilibrio del dataset de entrenamiento, lo que impide evaluar su comportamiento diferencial entre grupos.
- No se especifican los terminos de uso aceptable ni restricciones adicionales mas alla de la licencia GPL-3.0.
- El modelo no realiza reconocimiento de identidad ni analisis de emociones; usarlo para esas tareas requeriria etapas adicionales no incluidas.
- La fecha de creacion del repositorio (2026-06-25) y los identificadores de release check son los unicos datos de versionado disponibles; no hay historial de cambios documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLO12m-face
- Repositorio origen yolo-face: https://github.com/akanametov/yolo-face
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLO12m_face
- Conjunto de evaluacion WIDER FACE: no disponible como enlace en la informacion proporcionada
- Paper de YOLO12: no disponible como enlace en la informacion proporcionada
