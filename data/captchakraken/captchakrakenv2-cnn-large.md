# CaptchaKraken/CaptchaKrakenV2-CNN-large

## Resumen

CaptchaKrakenV2-CNN-large es un detector de objetos basado en Mask R-CNN con backbone ResNet-18, desarrollado por CaptchaKraken. Su funcion no es resolver captchas, sino localizar y marcar los elementos interactivos de un tablero de captcha (rejillas, celdas, elementos arrastrables, zonas de destino, deslizadores, campos de texto, botones, areas de clic y elementos de relleno) para que los modelos pointer de la familia V2 (SunlightV2-0.8B, TwilightV2-2B, MidnightV2-4B) puedan leer esas marcas numeradas y decidir la accion.

El modelo se distribuye en dos artefactos dentro del mismo repositorio: un checkpoint de entrenamiento en PyTorch (`detector_r18.pt`) con 10 clases y un export ONNX (`detector.onnx`) con una clase adicional, `checkbox`, destinado a ejecutarse en CPU mediante onnxruntime en el cliente `captchakraken`. Este segundo artefacto es el que se usa en produccion para localizar rejillas y casillas de verificacion.

La relevancia del modelo radica en su papel como componente de vision de bajo coste dentro de un pipeline de resolucion de captchas: al ejecutarse en CPU y con un backbone ligero, permite separar la deteccion de elementos (barata) del razonamiento del modelo de lenguaje (caro). El repositorio ocupa 0,3 GB y el autor lo etiqueta como build de prueba, aun no promocionado a serving.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN con backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (export ONNX en float32; el checkpoint PyTorch se distribuye sin cuantizar) |
| Idiomas soportados | no disponible (el modelo no procesa texto; la clase `checkbox` se entreno con widgets en varios idiomas, con uno reservado para validacion) |
| Licencia | LGPL-3.0 |
| Formato de pesos | PyTorch (`detector_r18.pt`) y ONNX (`detector.onnx`, opset 17) |

## Arquitectura y entrenamiento

El modelo es una Mask R-CNN con backbone ResNet-18, una arquitectura de deteccion de instancias que produce simultaneamente cajas delimitadoras, etiquetas de clase, puntuaciones y mascaras de segmentacion. El checkpoint de entrenamiento contiene un diccionario con `state_dict`, `classes`, `min_size` y `max_size`, y se carga mediante `src/detector.py`. El export ONNX tiene como entrada `image` un tensor float de forma (3, H, W) con valores en el rango 0-1, y como salidas boxes, labels, scores y masks; los nombres de clase se guardan en los metadatos del modelo bajo la clave `classes`.

El checkpoint `detector_r18.pt` se entreno el 2026-10-30 durante 12 epocas sobre 44.565 tableros generados a partir de 149 generadores, con 10 clases. El export `detector.onnx` se entreno el 2026-10-31 durante 6 epocas sobre 46.065 tableros (los 149 generadores mas widgets de casilla de verificacion), e incorpora una clase 11, `checkbox`, aprendida a partir de widgets reales de reCAPTCHA, hCaptcha, Turnstile, CaptchaFox y GeeTest v4 fotografiados en todos los temas, tamanos, idiomas y ratios de pixel, con un idioma reservado para validacion. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion y segmentacion de instancias de elementos interactivos en tableros de captcha: `grid`, `cell`, `item`, `draggable`, `drop_target`, `slider`, `text_input`, `button`, `click_area` y `fill` en el checkpoint de 10 clases.
- Deteccion adicional de la clase `checkbox` (casilla de verificacion de widgets de proveedor) en el export ONNX de 11 clases.
- Generacion de mascaras de segmentacion por instancia, ademas de cajas y puntuaciones de confianza.
- Dibujo de marcas numeradas sobre el tablero, que los modelos pointer V2 leen para seleccionar la accion.
- Ejecucion en CPU mediante onnxruntime con kernels de CPU, sin necesidad de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector visual.
- No procesa lenguaje natural ni audio; su unica entrada es la imagen del tablero.

## Casos de uso

- Deteccion de rejillas en captchas de tipo grid: el modelo localiza la rejilla y sus celdas con AP de 0,999 y 0,955 respectivamente en el export ONNX, lo que permite al cliente `captchakraken` numerar las celdas antes de que el modelo pointer decida cuales seleccionar.
- Localizacion de casillas de verificacion en widgets reales: la clase `checkbox` alcanza una mascara AP50 de 1,000 y AP de 0,936, y se encontraron las 96 casillas de widgets reservadas para validacion, lo que lo hace adecuado para identificar el punto de clic en reCAPTCHA, hCaptcha, Turnstile, CaptchaFox y GeeTest v4.
- Preprocesado para modelos pointer en produccion: el detector dibuja marcas numeradas que los modelos SunlightV2-0.8B, TwilightV2-2B y MidnightV2-4B leen; en tableros marcados, el 2B resuelve el 70,5% y el 4B el 71,6% frente al 50,2% del 0,8B, lo que demuestra el valor del marcado del detector en el pipeline.
- Despliegue en entornos con CPU limitada: al ejecutarse en onnxruntime sobre CPU, puede integrarse en servicios sin GPU; para una o dos vCPU existe la variante lite con MobileNetV3-Large en el repositorio CaptchaKrakenV2-CNN-lite.
- Automatizacion de pruebas de accesibilidad y QA sobre formularios con widgets de terceros: el detector identifica botones, campos de texto, deslizadores y areas de clic, lo que permite verificar que los elementos interactivos se renderizan en las posiciones esperadas en distintos temas y ratios de pixel.
- Extraccion de estructura de tableros para analisis de datos: las cajas y mascaras permiten reconstruir la geometria del tablero (numero de celdas, posicion de elementos arrastrables y zonas de destino) para tareas de monitorizacion o generacion de datasets sinteticos.

## Benchmarks y rendimiento

Resultados del checkpoint `detector_r18.pt` (validacion sobre 4.456 tableros generados reservados):

| Metrica | Valor |
|---|---|
| Mask mAP@0.5 | 0,917 |
| Box mAP@0.5 | 0,922 |
| Clase `fill` (mask AP50) | 0,317 (clase debil) |

Resultados del export `detector.onnx` (validacion sobre 4.606 tableros):

| Metrica | Valor |
|---|---|
| Mask mAP@0.5 | 0,919 |
| Box mAP@0.5 | 0,922 |
| `checkbox` mask AP50 | 1,000 |
| `checkbox` AP | 0,936 |
| `grid` AP | 0,999 |
| `cell` AP | 0,955 |

Pruebas sobre capturas reales del export ONNX:

| Prueba | Resultado |
|---|---|
| Tableros reCAPTCHA/hCaptcha leidos con el numero exacto de celdas | 252/252 |
| Otros tableros leidos erroneamente como uno solo | 0/1095 |
| Casillas de verificacion de widgets reservadas encontradas | 96/96 |

Rendimiento de los modelos pointer V2 sobre 1.067 tableros reales etiquetados a mano (porcentaje de tableros resueltos, servidos con vLLM 0.25.1 en una RTX 5080):

| Modelo | Todos (plain) | Click | Grid | Video | Type |
|---|---|---|---|---|---|
| 0.8B | 53,5% | 60,4 | 31,8 | 56,3 | 33,3 |
| 0.8B q4 | 53,9% | 61,6 | 29,6 | 57,0 | 33,3 |
| 2B | 72,6% | 76,3 | 75,8 | 54,4 | 50,0 |
| 4B | 75,4% | 78,3 | 78,9 | 59,5 | 50,0 |
| 4B q4 | 75,1% | 77,9 | 78,9 | 59,5 | 50,0 |

En tableros marcados por el detector CNN (solo imagenes fijas, sobre los tableros que los cinco runs marcaron):

| Modelo | Todos (904) | Click (673) | Grid (223) | Type (8) |
|---|---|---|---|---|
| 0.8B | 50,2% | 58,5 | 26,0 | 25,0 |
| 0.8B q4 | 49,8% | 58,8 | 22,9 | 37,5 |
| 2B | 70,5% | 73,3 | 62,3 | 62,5 |
| 4B | 71,6% | 73,7 | 65,5 | 62,5 |
| 4B q4 | 71,0% | 73,6 | 63,7 | 62,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el export ONNX esta disenado para ejecutarse en CPU con onnxruntime, por lo que no requiere GPU.
- GPU recomendadas: no aplica para el export ONNX; el checkpoint PyTorch puede ejecutarse en GPU convencional, pero no se documentan requisitos.
- Cabe en GPU de consumo: si, al ser un detector con backbone ResNet-18; no se especifican modelos concretos.
- Opciones de despliegue: onnxruntime con kernels de CPU (via cliente `captchakraken`); el checkpoint PyTorch se carga con `src/detector.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Variante lite: `detector-lite.onnx` con MobileNetV3-Large, pensada para una o dos vCPU, en el repositorio CaptchaKrakenV2-CNN-lite.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| CaptchaKrakenV2-CNN-large | Mask R-CNN + ResNet-18 | 10 (checkpoint) / 11 (ONNX, incluye `checkbox`) | PyTorch + ONNX | LGPL-3.0 | Detector de elementos de tableros de captcha |
| CaptchaKrakenV2-CNN-lite | Mask R-CNN + MobileNetV3-Large | no disponible | ONNX | LGPL-3.0 (presumible, mismo autor) | Detector lite para 1-2 vCPU |
| SunlightV2-0.8B | Modelo pointer (LLM) | no aplica | no disponible | no disponible | Resolucion de tableros marcados, 50,2% en tableros marcados |
| TwilightV2-2B | Modelo pointer (LLM) | no aplica | no disponible | no disponible | Resolucion de tableros marcados, 70,5% en tableros marcados |

No se dispone de informacion sobre otros detectores de captchas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no resuelve captchas por si mismo: solo localiza y marca elementos; necesita un modelo pointer V2 para completar la tarea.
- Clase `fill` debil: mask AP50 de 0,317 en el checkpoint de entrenamiento, muy por debajo del resto de clases.
- El autor etiqueta el repositorio como build de prueba, aun no promocionado a serving, por lo que su uso en produccion no esta validado por el autor.
- Las metricas de validacion proceden de tableros generados sinteticamente (4.456 y 4.606 tableros); las pruebas con capturas reales se limitan a reCAPTCHA/hCaptcha (252 tableros) y a casillas de widgets (96), sin cobertura documentada para otros tipos reales.
- La comparativa entre tamanos de los modelos pointer tiene sesgos reconocidos por el autor: el 0.8B se entreno con una version anterior de los datos, los tableros marcados dependen del checkpoint del detector y el 4B uso un checkpoint distinto al del 0.8B y el 2B; las filas de `Type` tienen solo 12 tableros plain y 8 marcados.
- Licencia LGPL-3.0: el uso comercial exige cumplir las obligaciones de la licencia (entre ellas, permitir la sustitucion de la biblioteca y liberar las modificaciones de la misma), lo que conviene revisar antes de integrarlo en productos propietarios.
- No se documentan sesgos demograficos ni de otro tipo, pero al entrenarse con tableros generados y widgets reales, su rendimiento puede degradarse ante nuevos proveedores de captcha o variaciones de renderizado no vistas.
- Riesgo de falsos positivos o negativos en capturas reales fuera de las condiciones de entrenamiento (temas, tamanos, ratios de pixel e idiomas no cubiertos).
- No se dispone de informacion sobre latencia, throughput ni requisitos de memoria en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CaptchaKraken/CaptchaKrakenV2-CNN-large
- Variante lite: https://huggingface.co/CaptchaKraken/CaptchaKrakenV2-CNN-lite
- Modelo pointer SunlightV2-0.8B: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- Modelo pointer TwilightV2-2B: https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Modelo pointer MidnightV2-4B: https://huggingface.co/CaptchaKraken/MidnightV2-4B
- Resultados por tablero 0.8B: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B/blob/main/eval/serve_1030_0.8b.jsonl
- Resultados por tablero 0.8B q4: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-q4/blob/main/eval/serve_1030_0.8b.w4a16-gptq.jsonl
- Resultados por tablero 2B: https://huggingface.co/CaptchaKraken/TwilightV2-2B/blob/main/eval/serve_1102_2b.jsonl
- Resultados por tablero 4B: https://huggingface.co/CaptchaKraken/MidnightV2-4B-q4/blob/main/eval/served_bf16.jsonl
- Resultados por tablero 4B q4: https://huggingface.co/CaptchaKraken/MidnightV2-4B-q4/blob/main/eval/served_q4.jsonl
