# AbrahamPJ/facefusion-mobile-models

## Resumen
FaceFusion Mobile model sets es una colección de pesos convertidos para FaceFusion Mobile, un port a Android de la ruta por defecto de face-swap de FaceFusion que se ejecuta íntegramente en el teléfono. El repositorio lo mantiene AbrahamPJ y no contiene modelos de lenguaje, sino una cadena de visión por computador formada por detector de caras, landmarker 2D, reconocedor facial, swapper, enhancer, lip syncer y un modelo de edición y animación facial basado en LivePortrait, junto con un clasificador de contenido obligatorio.

La colección se organiza en dos conjuntos según el hardware: cuatro niveles de context binaries compilados para NPU de Qualcomm (arquitecturas Hexagon v68, v73, v79 y v81) y un conjunto ncnn para el resto de teléfonos, que se ejecuta en GPU mediante Vulkan con fallback a CPU. Los pesos se han convertido con QAIRT 2.49.0 usando cuantización W8A16 por canal en el caso de la NPU, mientras que el conjunto ncnn se almacena en fp16.

Es relevante porque muestra un patrón de despliegue en dispositivo realista: el modelo se elige dinámicamente en el arranque según la arquitectura del SoC, el conjunto se descarga bajo demanda y cada archivo se valida con SHA256 antes de cargarse. El repositorio ocupa 6,2 GB y la aplicación selecciona automáticamente el nivel correspondiente, sin intervención del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cadena de modelos convolucionales y de red facial: detector tipo YOLO (YOLOFace), landmarker 2D FAN, reconocedor ArcFace, swapper HyperSwap, enhancer GPEN, lip syncer Wav2Lip y módulos LivePortrait. Las figuras QAIRT son grafos compilados, no modelos entrenados por el autor |
| Parametros totales | No disponible (el repositorio publica tamaños de archivo y cargas por etapa, no recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de visión, sin contexto textual) |
| Tipos de cuantizacion | W8A16 por canal en los context binaries de NPU; fp16 en el conjunto ncnn; builds fp32 puntuales de compilación (por ejemplo, nsfw v79) |
| Idiomas soportados | No disponible |
| Licencia | other, "mixed-per-model"; enlace a la licencia de FaceFusion |
| Formato de pesos | Context binaries de QAIRT para Hexagon (v68/v73/v79/v81) y pares .param/.bin de ncnn |

Tamaños de los conjuntos publicados:

| Conjunto | Descarga | Hardware destino |
|---|---:|---|
| v68 | 360,1 MB | Snapdragon 888 y anteriores, 8 Gen 1 o partes con menos de 8 MB de VTCM |
| v73 | 360,6 MB | 8 Gen 2, 8 Gen 3 y partes v79 distintas del SM8750 |
| v79 | 361,1 MB | Snapdragon 8 Elite (SM8750) |
| v81 | 355,4 MB | Snapdragon 8 Elite Gen 5 |
| ncnn/ | 604,1 MB | Cualquier otro teléfono, incluidos los no Qualcomm |

## Arquitectura y entrenamiento
El conjunto no entrena modelos nuevos: convierte y empaqueta redes ya existentes de FaceFusion para ejecución en dispositivo. La ruta de inferencia encadena detección facial YOLOFace a 640x640, landmarks 2D con FAN, reconocimiento facial ArcFace con embedding de 512 dimensiones, intercambio de cara con HyperSwap a 256x256 y etapas opcionales de enhancer GPEN a 256x256, lip syncing Wav2Lip a 96x96 y edición/animación facial LivePortrait (cuatro módulos: feature, motion, gencut y mlp). Se incluye además un clasificador de contenido obligatorio con variantes nsfw v79, nsfwq y nsfwq2.

Los context binaries son grafos QAIRT compilados por arquitectura Hexagon, por lo que un binario no se carga en hardware distinto. La cuantización es W8A16 por canal, con la etapa HyperSwap degradada a fp32 antes de cuantizar. En el conjunto ncnn se almacena en fp16 y se ejecuta en GPU vía Vulkan con fallback a CPU. Detalles técnicos publicados: GPEN consume 8,57 GMAC por cara frente a 31,93 del swapper, y el lip syncer es un grafo de 143 nodos con convoluciones, ReLU y sumas.

## Capacidades
- Intercambio de caras (face-swap) en imagen y vídeo, como tarea principal de image-to-image.
- Detección de caras en imagen a resolución 640x640 con YOLOFace.
- Extracción de landmarks faciales 2D con FAN y reconocimiento facial con embedding ArcFace de 512 dimensiones.
- Mejora de detalle de la cara intercambiada con GPEN (etapa opcional) a 256x256.
- Sincronización de labios con Wav2Lip: redibuja la boca a partir de una ventana de 200 ms de audio del propio clip, en forma de espectrograma mel 80x16, junto con el recorte facial.
- Edición y animación facial mediante LivePortrait (cuatro módulos opcionales, usados en conjunto).
- Comprobación de contenido obligatoria antes de producir la salida; un gate ausente es un fallo de inicialización para la aplicación.
- Ejecución local en teléfono, con dos back-ends alternativos (NPU Qualcomm o ncnn/Vulkan).
- No incluye generación de texto, razonamiento, código, tool calling ni capacidades multilingües.

## Casos de uso
- Filtros de cámara en tiempo real en Android: la aplicación mide la arquitectura del chip al arrancar y descarga el nivel v68/v73/v79/v81 adecuado, ejecutando el intercambio completo en el dispositivo sin subir vídeo a la nube.
- Procesado de vídeo local para apps de edición: el conjunto ncnn permite ejecutar la misma cadena en teléfonos no Qualcomm mediante Vulkan, con fallback a CPU para las etapas que no admiten GPU.
- Reemplazo de rostros en producción de contenidos sin salida de imágenes a servidores: el gate de contenido obligatorio descarta material no permitido antes de devolver el resultado.
- Sincronización de labios automática en doblaje amateur: Wav2Lip redibuja la boca usando el audio del propio clip; el coste dominante es el preprocesado de audio, unos 28 ms por segundo de audio, no la inferencia (1,03 ms en v79).
- Animación de retratos a partir de una fotografía: los cuatro módulos LivePortrait permiten aplicar movimiento facial sobre una imagen estática en el teléfono.
- Investigación y benchmarking de cuantización en NPU: las métricas publicadas (SNR de despliegue de 44,30 dB para Wav2Lip, 30,87 dB para el swapper, 38,23 dB para el enhancer) sirven de referencia reproducible para comparar convertidores QAIRT.
- Integración en pipelines de CI de aplicaciones Android: manifest.json con tamaño y SHA256 de cada archivo permite validar las descargas y detectar context binaries truncados antes de cargarlos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia por fotograma 720p en Snapdragon 8 Elite con NPU | 75 ms |
| Latencia por fotograma 720p en Snapdragon 8 Elite sin NPU (ncnn) | 325 ms |
| Concordancia entre rutas NPU y ncnn | 42,7 dB |
| SNR de despliegue Wav2Lip (peor de 6 held-out) | 44,30 dB (build float: 47,61 dB) |
| Latencia Wav2Lip en v79 | 1,03 ms |
| Primera carga Wav2Lip | 13 ms |
| SNR de despliegue del swapper | 30,87 dB |
| SNR de despliegue del enhancer | 38,23 dB |
| GPEN por cara | 2,45 ms y 8,57 GMAC en v79 |
| Swapper por cara | 31,93 GMAC |
| Desplazamiento del estadístico del gate cuantizado | +0,087 hacia marcar contenido |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks de modelos de lenguaje, porque el repositorio no contiene modelos de lenguaje.

## Requisitos de hardware
- Descarga por conjunto: 360,1 MB (v68), 360,6 MB (v73), 361,1 MB (v79), 355,4 MB (v81) y 604,1 MB (ncnn).
- Hardware NPU compatible: Snapdragon 888 y anteriores, 8 Gen 1 y partes con menos de 8 MB de VTCM (v68); 8 Gen 2, 8 Gen 3 y partes v79 distintas del SM8750 (v73); Snapdragon 8 Elite SM8750 (v79); Snapdragon 8 Elite Gen 5 (v81).
- Resto de teléfonos, incluidos los no Qualcomm: conjunto ncnn sobre Vulkan con fallback a CPU; dos etapas quedan fijadas en CPU independientemente del teléfono según la model card.
- No se publican requisitos de VRAM ni GPUs de escritorio; los binarios Hexagon son específicos de arquitectura y no se cargan en otro hardware.
- Despliegue: aplicación FaceFusion Mobile (APK con el runtime V73 incluido) y, para el conjunto alternativo, ncnn. No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 75 ms por fotograma 720p en el NPU del Snapdragon 8 Elite y 325 ms con ncnn; enhancer a 2,45 ms por cara; Wav2Lip a 1,03 ms, más unos 28 ms por segundo de audio en el preprocesado.
- Relación entre nivel de contexto y arquitectura de runtime: un 8 Gen 3 es silicio v73 que usa el nivel v68 pero necesita el runtime V73 que va en el APK.

## Comparativa con modelos similares

| Modelo | Tipo | Ejecucion | Licencia | Notas |
|---|---|---|---|---|
| FaceFusion Mobile model sets (este) | Cadena de visión facial para Android | NPU Hexagon o ncnn/Vulkan | other, mixed-per-model | Incluye gate de contenido obligatorio y lip syncer; pesos en context binaries y ncnn |
| FaceFusion upstream | Cadena facial de escritorio y servidor | GPU de escritorio | Enlazada en el repositorio | Usado como referencia de pipeline; el autor no publica numeros comparables de rendimiento |
| Wav2Lip original | Lip syncer | GPU | No disponible | Requiere espectrograma mel de voz aislada; aqui se usa el audio tal cual se grabó |
| ArcFace y GPEN originales | Reconocimiento facial y restauracion | GPU | No disponible | Integrados como etapas de la cadena, cuantizados en este repositorio |

## Limitaciones y advertencias
- El lip syncer se ejecuta sobre el audio tal como está grabado: upstream calcula el mel de la voz aislada tras un extractor de voz de 66,8 MB que no se ha convertido. En clips con música de fondo la entrada difiere de la que espera el modelo; con voz limpia ambos caminos coinciden.
- Los context binaries están atados a la arquitectura Hexagon; cargar un binario en otro silicio falla, y un archivo truncado puede parecer válido hasta el momento de carga. Hay que verificar el SHA256 de manifest.json.
- No se deben mezclar niveles; la aplicación selecciona el nivel midiendo el chip al arranque.
- El gate cuantizado desplaza el estadístico unos +0,087 hacia marcar contenido, de modo que los niveles inferiores rechazan marginalmente más casos que v79.
- La licencia es "mixed-per-model": cada modelo convertido puede tener su propia licencia, y no se detallan condiciones comerciales por etapa en la información disponible.
- nsfw_v79.bin solo se compila para v79; nsfwq es una build superseded calibrada con un rango de entrada incorrecto y solo se mantiene para la app 0.2.1.
- El conjunto ncnn triplica la latencia por fotograma respecto a la NPU (325 ms frente a 75 ms) y dos etapas permanecen fijadas en CPU.
- El lip syncer no se ofrece para fotos ni clips sin audio, al no haber audio en el que condicionar.
- No hay datos sobre sesgos demográficos, idiomas soportados ni resultados de calidad en condiciones reales más allá de las métricas de SNR de cuantización publicadas.

## Enlaces
- https://huggingface.co/AbrahamPJ/facefusion-mobile-models
- https://github.com/AbrahamPaulJ/facefusion-mobile
- https://github.com/facefusion/facefusion
- https://github.com/facefusion/facefusion/blob/master/LICENSE.md
