# mobilint/YOLOv5s-face

## Resumen

YOLOv5s-face es un modelo de deteccion de rostros basado en la arquitectura YOLOv5s, adaptado por el proyecto deepcam-cn/yolov5-face y empaquetado por Mobilint para su ecosistema de aceleracion hardware (Aries-RB). El repositorio distribuye el modelo en formato MXQv7, un formato propietario de Mobilint derivado de una cuantizacion asimetrica GPTQ, junto con metadatos de evaluacion sobre el conjunto WiderFace.

El modelo resuelve la tarea de deteccion de caras en imagenes, incluyendo escenarios dificiles (poca luz, oclusion, rostros pequenos), y esta optimizado para ejecutarse en los aceleradores de Mobilint en cuatro modos de nucleo: `single`, `multi`, `global4` y `global8`. Su relevancia actual radica en que ofrece un pipeline de deteccion facial cuantizado y verificado (release check 1.5.1) con metricas reproducibles y hashes de integridad, lo que facilita su integracion en produccion sobre hardware dedicado.

El tamano del repositorio es de aproximadamente 0,1 GB y el artefacto MXQ pesa 8.323.226 bytes. No se dispone de informacion sobre el numero de parametros del modelo original ni sobre la longitud de contexto, al tratarse de un modelo de vision por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5s (detector de objetos de una etapa, backbone CSPDarknet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | Cuantizacion asimetrica GPTQ (variante `c0923-asym-gptq`), formato MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el modelo base se distribuye como ONNX segun los tags |
| Tamano del artefacto | 8.323.226 bytes (SHA-256: `a89b49236219126a12d9f118104d5e58cf3f3ee06df269483e7c80a2ba7ba946`) |
| Modos de nucleo soportados | `single`, `multi`, `global4`, `global8` |
| Pipeline | object-detection |
| Libreria | mobilint |

## Arquitectura y entrenamiento

YOLOv5s-face es una variante de YOLOv5s, un detector de objetos de una etapa con backbone CSPDarknet y cabezas de prediccion multi-escala. La adaptacion de deepcam-cn/yolov5-face introduce puntos clave faciales (landmarks) y ajustes especificos para deteccion de rostros. Mobilint toma el modelo base y lo cuantiza mediante GPTQ asimetrico para generar el artefacto MXQv7 que se ejecuta en sus aceleradores Aries-RB.

No se dispone de informacion sobre el numero de tokens de entrenamiento (no aplica, es vision), la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de ajuste fino adicionales. La evaluacion publicada se realizo sobre WiderFace (conjunto de validacion `all-3226`, 3226 muestras) con el protocolo `widerface/widerface-hard-ap@1`, obteniendo un `hard_ap` de 0,82656. La retencion respecto al modelo de referencia es del 99,19 % en `hard_ap`, lo que indica una perdida minima por cuantizacion. El release check 1.5.1 se ejecuto con el toolchain `2ce0bc8a4676` y el run `20261205T101922Z-6da745f2`.

## Capacidades

- Deteccion de rostros en imagenes, incluyendo escenarios dificiles (baja iluminacion, oclusion, rostros pequenos) segun el protocolo WiderFace hard.
- Deteccion de puntos clave faciales (landmarks) heredada de yolov5-face (no confirmado en la informacion proporcionada; se infiere del proyecto base).
- Ejecucion en cuatro modos de nucleo (`single`, `multi`, `global4`, `global8`) para adaptarse a distintas configuraciones de hardware Aries-RB.
- Inferencia cuantizada en formato MXQv7 optimizada para aceleradores Mobilint.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo de vision por computador.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Control de acceso biometrico en edificios: el modelo detecta rostros en tiempo real sobre imagenes de camara y permite alimentar un pipeline posterior de reconocimiento facial; su `hard_ap` de 0,82656 en WiderFace hard lo hace adecuado para condiciones de iluminacion adversas.
- Analisis de aforo y conteo de personas en espacios publicos: al ser un detector de una etapa con inferencia cuantizada, puede procesar fotogramas de video a alta velocidad en hardware Aries-RB para contar rostros por fotograma.
- Moderacion de contenido en plataformas sociales: deteccion automatica de rostros para aplicar politicas de privacidad (desenfoque o eliminacion) antes de publicar imagenes.
- Sistemas de videovigilancia inteligente: integracion en camaras IP o NVR con aceleracion hardware para detectar presencia de personas en zonas restringidas y disparar alertas.
- Preprocesado para pipelines de reconocimiento facial: el detector localiza y recorta rostros que despues se envian a un modelo de embedding facial, reduciendo el coste computacional del pipeline completo.
- Aplicaciones de fotografia y edicion: deteccion automatica de caras para aplicar enfoque, retoque o etiquetado en herramientas de edicion de imagen.
- Analisis de audiencia en retail: conteo de visitantes y deteccion de rostros en camaras de tienda para metricas de trafico, ejecutandose en dispositivos edge con acelerador Mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|---|
| WiderFace | hard_ap | 0,82656 | widerface/val/all-3226 (3226 muestras) | widerface/widerface-hard-ap@1 |
| WiderFace | Retencion hard_ap | 99,19 % | widerface/val/all-3226 | respecto al modelo de referencia |

No se han publicado resultados adicionales de benchmarks (easy, medium, mAP@0.5, latencia o throughput) en la informacion disponible. No se dispone de comparativas numericas con otros detectores faciales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 pesa 8,3 MB, lo que sugiere un consumo de memoria muy bajo, pero no se especifica la VRAM necesaria.
- GPU recomendadas: el modelo esta disenado para aceleradores Mobilint Aries-RB (modos `single`, `multi`, `global4`, `global8`). No se indica compatibilidad con GPUs convencionales (NVIDIA, AMD) en la informacion disponible.
- Cabe en GPU consumer: no disponible; el modelo se distribuye en formato propietario MXQv7, no en GGUF ni safetensors, por lo que no se puede ejecutar directamente en GPUs consumer sin el toolchain de Mobilint.
- Opciones de despliegue: runtime de Mobilint para Aries-RB. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no aplicables a este detector).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia cualitativa, el modelo base YOLOv5s-face de deepcam-cn/yolov5-face es el origen del artefacto cuantizado; no se han publicado metricas de otros detectores faciales (como RetinaFace, SCRFD o MTCNN) en la informacion disponible para establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5s-face (Mobilint, MXQv7) | no disponible | no aplica | hard_ap 0,82656 (WiderFace) | GPL-3.0 | Hugging Face (mobilint/YOLOv5s-face) |
| YOLOv5s-face (deepcam-cn, base) | no disponible | no aplica | no disponible en la informacion | no disponible en la informacion | GitHub deepcam-cn/yolov5-face |
| Otros detectores faciales | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft: cualquier uso comercial o distribucion de software derivado obliga a liberar el codigo fuente bajo la misma licencia. Esto puede ser restrictivo para productos propietarios.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain y hardware Aries-RB; no es portable a otros runtimes sin conversion.
- No se dispone de informacion sobre sesgos del modelo (por ejemplo, rendimiento diferencial por tono de piel, genero o edad), lo que es un riesgo relevante en aplicaciones de vigilancia o biometria.
- Riesgo de falsos positivos y negativos en condiciones extremas; el `hard_ap` de 0,82656 implica que aproximadamente un 17 % de los rostros dificiles no se detectan correctamente.
- No se especifica el dataset de entrenamiento ni su composicion, por lo que no se puede evaluar la cobertura demografica.
- El modelo no procesa lenguaje ni contexto textual; cualquier aplicacion que requiera comprension semantica debe combinarse con otro modelo.
- La cuantizacion GPTQ asimetrica introduce una perdida de aproximadamente el 0,81 % en `hard_ap` respecto al modelo de referencia, segun el dato de retencion del 99,19 %.
- No se han publicado datos de latencia ni throughput, lo que dificulta dimensionar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5s-face
- Repositorio del modelo base: https://github.com/deepcam-cn/yolov5-face
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv5s_face
- Repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv
