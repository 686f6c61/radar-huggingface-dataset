# mrabdennourad/facefusion-mobile-models

## Resumen

FaceFusion Mobile model sets es una coleccion de modelos convertidos para FaceFusion Mobile, un port Android de FaceFusion que ejecuta el pipeline de face-swap integramente en el telefono. No se trata de un modelo unico, sino de un conjunto de siete redes (detector facial, landmarker 2D, reconocedor facial, swapper, enhancer, lip-syncer y editor/animador facial basado en LivePortrait) empaquetadas en dos formatos de despliegue: binarios de contexto compilados para NPU Hexagon de Qualcomm y modelos ncnn para el resto de telefonos. El autor es mrabdennourad y el repositorio ocupa 5,7 GB.

La relevancia actual del conjunto reside en su caracter on-device: demuestra que un pipeline completo de intercambio facial con multiples etapas puede ejecutarse en un movil con latencias de decenas de milisegundos por fotograma, sin depender de la nube. La cuantizacion W8A16 por canal y el uso de QAIRT 2.49.0 para las NPU Hexagon, junto con fp16 en ncnn, son las decisiones tecnicas centrales que permiten ese rendimiento.

Cada modelo se compila por separado para arquitecturas Hexagon especificas (v68, v73, v79, v81), de modo que un binario no carga en otra arquitectura. El conjunto incluye ademas un verificador de contenido obligatorio y modelos opcionales de mejora facial, sincronizacion labial y animacion facial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples redes: YOLOFace (detector), FAN 2D (landmarker), ArcFace (reconocedor), HyperSwap (swapper), GPEN (enhancer), Wav2Lip (lip-syncer), LivePortrait (editor/animador) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, modelos de vision) |
| Tipos de cuantizacion | W8A16 por canal (QAIRT) y fp16 (ncnn); nsfw_v79 en fp32 |
| Idiomas soportados | no disponible (no aplica, modelos de imagen) |
| Licencia | other, nombre mixed-per-model, enlace a la licencia de FaceFusion |
| Formato de pesos | binarios de contexto QAIRT (.bin) y pares .param/.bin de ncnn |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de las redes originales; se limita a describir el proceso de conversion y despliegue. El pipeline consta de siete etapas: deteccion facial con YOLOFace a 640x640, landmarks 2D con FAN (grafo cortado en la salida `heatmaps`), reconocimiento facial con ArcFace generando embeddings de 512 dimensiones, intercambio facial con HyperSwap a 256x256 (convertido a fp32 antes de la cuantizacion), mejora de detalle con GPEN a 256x256, sincronizacion labial con Wav2Lip a 96x96 y edicion/animacion facial con LivePortrait (cuatro subgrafos: feature, motion, gen cut y MLP).

La innovacion tecnica destacable esta en la conversion: los binarios Hexagon se compilan con QAIRT 2.49.0 y cuantizacion W8A16 por canal, mientras que el conjunto ncnn almacena en fp16, lo que explica que ocupe aproximadamente el doble (604,1 MB frente a unos 360 MB por tier Hexagon). En el enhancer, la fusion de 18 bloques de desenfoque en una convolucion agrupada redujo la latencia de 23,35 ms a 2,45 ms por cara en v79 sin perdida de precision. El lip-syncer, con un grafo de 143 nodos de solo convoluciones, ReLU y sumas, alcanza un SNR de despliegue de 44,30 dB, el mejor del repositorio.

## Capacidades

- Deteccion facial sobre imagenes de 640x640 (YOLOFace).
- Extraccion de landmarks faciales 2D (FAN).
- Reconocimiento facial mediante embeddings de 512 dimensiones (ArcFace).
- Intercambio facial imagen a imagen a 256x256 (HyperSwap).
- Mejora de detalle del rostro intercambiado (GPEN, opcional).
- Sincronizacion labial condicionada por audio: acepta una ventana de 200 ms como espectrograma mel de 80x16 y redibuja la boca (Wav2Lip, opcional).
- Edicion y animacion facial con LivePortrait (cuatro subgrafos, opcionales y deben usarse juntos).
- Verificador de contenido NSFW obligatorio, con variantes fp32 y cuantizadas.
- Ejecucion on-device con aceleracion NPU Hexagon o GPU Vulkan con fallback a CPU.

## Casos de uso

- Filtros y efectos de video en tiempo real en aplicaciones moviles: el pipeline completo se ejecuta en el telefono con latencias de 75 ms por fotograma 720p en Snapdragon 8 Elite con NPU, lo que permite procesar video en directo sin subir contenido a servidores.
- Aplicaciones de entretenimiento con intercambio facial: el swapper HyperSwap a 256x256 y el enhancer GPEN opcional permiten generar retratos o clips con el rostro sustituido, con la etapa de mejora activable solo cuando se necesita detalle.
- Doblaje y sincronizacion labial de clips: Wav2Lip redibuja la boca a partir del audio del propio clip (ventana de 200 ms como mel de 80x16), util para doblar videos cortos en el dispositivo; requiere un clip con audio y no funciona sobre fotos ni videos mudos.
- Animacion de retratos: los cuatro subgrafos de LivePortrait permiten animar una cara estatica, adecuado para avatares o contenido generado por el usuario dentro de una app.
- Despliegue en dispositivos de gama alta y media: la seleccion automatica de tier (v68 para Snapdragon 888 y anteriores, v73 para 8 Gen 2/3, v79 para 8 Elite, v81 para 8 Elite Gen 5, ncnn para el resto) permite cubrir un parque amplio de telefonos con una sola app.
- Moderacion de contenido integrada: el verificador NSFW obligatorio bloquea la inicializacion si falta, lo que facilita cumplir requisitos de contenido en aplicaciones publicadas en tiendas.
- Procesamiento offline y privacidad: al no requerir red, encaja en escenarios donde el material no puede salir del dispositivo, como edicion personal de video o prototipos de investigacion sobre face-swap.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia del pipeline (720p, Snapdragon 8 Elite con NPU) | ~75 ms por fotograma |
| Latencia del pipeline (720p, mismo chip sin NPU, ncnn) | ~325 ms por fotograma |
| Concordancia NPU frente a ncnn | 42,7 dB |
| Latencia del enhancer GPEN (v79) | 2,45 ms por cara (build anterior: 23,35 ms) |
| Coste del enhancer | 8,57 GMAC por cara (swapper: 31,93 GMAC) |
| Latencia del lip-syncer Wav2Lip (v79) | 1,03 ms; primera carga 13 ms |
| SNR de despliegue del lip-syncer | 44,30 dB (peor de 6 casos; build float: 47,61 dB) |
| SNR del swapper | 30,87 dB |
| SNR del enhancer | 38,23 dB |
| Coste de preparacion de audio | ~28 ms por segundo de audio, una vez por clip |
| Desplazamiento del estadistico del verificador cuantizado | +0,087 hacia el flagging |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Telefonos con NPU Hexagon de Qualcomm: tiers v68 (360,1 MB), v73 (360,6 MB), v79 (361,1 MB) y v81 (355,4 MB). Cada binario esta fijado a su arquitectura y no carga en otra.
- Telefonos sin NPU Hexagon utilizable: conjunto ncnn de 604,1 MB, que se ejecuta en GPU mediante Vulkan con fallback a CPU.
- VRAM o memoria: no disponible de forma explicita; el tamano de descarga por conjunto (355-604 MB) da una idea del espacio de almacenamiento necesario.
- GPU de escritorio: no aplica; el conjunto esta disenado para moviles. No se documentan requisitos para A100, H100 o RTX 4090.
- Opciones de despliegue: aplicacion FaceFusion Mobile (APK) con QAIRT runtime para Hexagon y ncnn con Vulkan para el resto. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos de vision.
- Throughput: aproximadamente 13,3 fotogramas por segundo a 720p en Snapdragon 8 Elite con NPU y unos 3,1 fotogramas por segundo con ncnn, segun las latencias indicadas.

## Comparativa con modelos similares

| Modelo | Enfoque | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|
| FaceFusion Mobile model sets | Pipeline completo de face-swap on-device (7 redes) | NPU Hexagon y ncnn/Vulkan en Android | mixed-per-model | Hugging Face, 5,7 GB |
| FaceFusion (escritorio) | Mismo pipeline en Python/ONNX para PC | GPU de escritorio | licencia de FaceFusion | GitHub |
| Wav2Lip original | Solo sincronizacion labial | GPU, con extractor de voz separado | no disponible en esta informacion | Repositorio original |
| LivePortrait original | Animacion facial | GPU | no disponible en esta informacion | Repositorio original |

No se dispone de datos de benchmarks comparativos con estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los binarios Hexagon estan fijados a una arquitectura concreta; mezclar tiers o cargar un binario en otra arquitectura provoca fallo de carga.
- El tier de contexto no equivale a la arquitectura de runtime: un 8 Gen 3 usa el tier v68 pero necesita el runtime V73 incluido en el APK.
- El lip-syncer funciona sobre el audio tal como se grabo; no se ha convertido el extractor de voz de 66,8 MB del pipeline original, por lo que un clip con musica de fondo recibe una entrada distinta a la prevista y puede degradarse. Solo se garantiza equivalencia con voz limpia.
- El verificador de contenido es obligatorio: si falta el binario, la aplicacion trata la ausencia como fallo de inicializacion. La version cuantizada desplaza el estadistico +0,087 hacia el flagging, de modo que los tiers inferiores rechazan algo mas facilmente que v79.
- La version `nsfwq_<tier>.bin` esta calibrada sobre un rango de entrada incorrecto y solo se mantiene por compatibilidad con la app 0.2.1; no debe usarse en instalaciones nuevas.
- El conjunto ncnn consume mas almacenamiento (604,1 MB) y es unas cuatro veces mas lento que la NPU en el mismo chip (325 ms frente a 75 ms por fotograma 720p).
- La licencia es mixta por modelo y remite a la licencia de FaceFusion; es necesario revisar las condiciones de uso comercial de cada red por separado.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica porque son modelos de imagen; el riesgo principal es el uso indebido de face-swap y la precision del verificador NSFW.
- La informacion disponible no detalla el entrenamiento de las redes originales ni sus metricas de calidad fuera del pipeline movil.

## Enlaces

- Hugging Face: https://huggingface.co/mrabdennourad/facefusion-mobile-models
- FaceFusion Mobile (repositorio Android): https://github.com/AbrahamPaulJ/facefusion-mobile
- FaceFusion (proyecto original): https://github.com/facefusion/facefusion
- Licencia de FaceFusion: https://github.com/facefusion/facefusion/blob/master/LICENSE.md
