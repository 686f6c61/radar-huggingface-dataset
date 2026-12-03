# litert-community/NVIDIA-Nemotron-Parse-2.0

## Resumen

NVIDIA Nemotron Parse 2.0 es un modelo de visión-lenguaje especializado en el análisis de documentos (document parsing). Convierte la imagen de una página en texto estructurado con clases de layout, cajas delimitadoras (bounding boxes) y orden de lectura. Lo desarrolla NVIDIA y este repositorio lo distribuye la comunidad litert-community como una conversión cuantizada a LiteRT/TFLite para ejecutarse en la CPU de un móvil Android o de un Mac arm64, además de una ruta híbrida que usa la GPU del Galaxy S26 (Snapdragon SM8850) para el codificador de imagen.

La arquitectura combina un codificador visual ViT-H basado en NVIDIA C-RADIO con un adaptador que comprime su salida, y un decodificador de texto mBART de 10 bloques. La conversión se distribuye como tres grafos `.tflite` en fp32 (E2, codificador más adaptador; X, que calcula claves y valores una vez por página; D, el decodificador autorregresivo, un token por llamada) junto con un runner en C++ y el runtime LiteRT 2.3.0.

Es relevante para quien necesite ejecutar OCR estructurado y parsing de documentos en local sobre hardware móvil o Apple Silicon, sin depender de la nube. Los pesos se empaquetan en fp32 porque en fp16 las diferencias al cuadrado dentro de LayerNorm desbordan por encima de 65.504 (el mayor número representable en fp16) y alteran la salida. El modelo base del que se deriva es nvidia/NVIDIA-Nemotron-Parse-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder ViT-H (basado en NVIDIA C-RADIO) + adaptador + decoder mBART de 10 bloques |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite de generacion de 1.024 tokens nuevos por pagina en esta release) |
| Tipos de cuantizacion | fp32 (unica precision distribuida; fp16 descartado por desbordamiento en LayerNorm) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | TFLite (.tflite), tres grafos fp32; tokenizer.json; runner C++ |
| Tamano del repo | 7,2 GB |
| Codificador de imagen (E2) | 2.633.075.168 bytes |
| Proyeccion de claves/valores (X) | 83.982.532 bytes |
| Decoder de texto (D) | 884.053.756 bytes |
| Runtime | LiteRT 2.3.0 (libLiteRt.so, libLiteRtClGlAccelerator.so) |
| Plataformas | Android arm64 (API 28+), macOS arm64; ruta GPU en Galaxy S26 |
| Entrada del runner | tensor de pagina de 40.894.464 bytes (no imagen directa) |
| Salida del runner | token IDs (la decodificacion a texto se hace en Mac) |

## Arquitectura y entrenamiento

El modelo es un pipeline visión-lenguaje de dos etapas. El grafo E2 ejecuta el codificador ViT-H (C-RADIO) y su adaptador una sola vez sobre el tensor de pagina, comprimiendo la representacion visual. El grafo X se ejecuta una vez sobre la salida de E2 y calcula las claves y valores que atienden los 10 bloques del decodificador. El grafo D es el decodificador mBART: cada llamada recibe un token y su posicion y devuelve las puntuaciones del siguiente token. El runner `parse_cpu` invoca D una vez por token, selecciona el token de mayor puntuacion con una penalizacion de repeticion de 1.1 (igual que los ajustes de generacion del publicador) y se detiene en el token de fin.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable de esta distribucion es la conversion a LiteRT con separacion en tres grafos para permitir la ejecucion en CPU movil y una ruta hibrida que descarga el codificador de imagen en la GPU del Galaxy S26 mediante el acelerador OpenCL/GL de LiteRT. La verificacion reportada indica que la salida es identica token a token a la del modelo original de NVIDIA en las ocho paginas de prueba, tanto en CPU de Mac arm64, como en CPU de Galaxy S26 y Pixel 11 Pro, como en la ruta GPU del Galaxy S26.

## Capacidades

- Conversion de imagenes de paginas de documento en texto estructurado con clases de layout (titulos, parrafos, tablas, etc.).
- Prediccion de cajas delimitadoras (bounding boxes) para cada elemento detectado.
- Determinacion del orden de lectura del contenido de la pagina.
- Ejecucion local en dispositivo (on-device) en Android arm64 y macOS arm64, sin conexion a servicios en la nube.
- Ruta hibrida con codificador de imagen en GPU en Galaxy S26 (Snapdragon SM8850).
- Salida determinista y fiel al modelo original en las pruebas realizadas (identica token a token).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en movil sin conexion: una aplicacion Android puede invocar `parse_cpu` con el tensor de pagina preparado y obtener los token IDs para reconstruir el texto con layout y orden de lectura, util en entornos sin red o con requisitos de privacidad.
- Procesamiento de facturas y albaranes en campo: tecnicos que capturan documentos con el movil y necesitan extraer campos estructurados en el propio dispositivo, evitando enviar imagenes a servidores externos.
- Archivado y busqueda documental: convertir lotes de paginas escaneadas en texto con bounding boxes permite indexar contenido y conservar la geometria para resaltados o visores de documentos.
- Extraccion de tablas y estructura de informes: las clases de layout y las cajas delimitadoras facilitan reconstruir tablas y secciones en pipelines posteriores de analisis.
- Accesibilidad: generar una representacion textual con orden de lectura correcto de documentos impresos para lectores de pantalla o sintesis de voz en dispositivos moviles.
- Prototipado e investigacion en parsing de documentos: la distribucion LiteRT permite medir latencia y consumo en hardware movil real (Galaxy S26, Pixel 11 Pro) sin infraestructura de servidor.
- Automatizacion en macOS arm64: usar los scripts `preprocess.py` y `decode.py` junto con el runner para procesar paginas en local en un Mac, integrable en flujos de preproduccion o validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente reporta medidas de latencia y fidelidad de salida:

| Medicion | Resultado |
|---|---|
| Latencia por pagina en Galaxy S26 (ruta GPU) | 58 a 81 s |
| Latencia por pagina en Galaxy S26 (solo CPU) | 3,3 a 4,5 min (primeras mediciones) |
| Fidelidad de salida vs. modelo original | identica token a token en 8 paginas de prueba |
| Plataformas verificadas | CPU de Mac arm64, CPU de Galaxy S26, CPU de Pixel 11 Pro, GPU de Galaxy S26 |

## Requisitos de hardware

- Almacenamiento: descarga de aproximadamente 7,2 GB; la ruta GPU del Galaxy S26 anade unos 3,5 GB en `s26-gpu/`.
- Memoria: el grafo E2 (2,63 GB) es el de mayor huella; la ruta GPU incluye `admissions.tsv` con la memoria libre que necesita cada uno de los nueve grafos E2 parciales.
- Android: arm64 con API level 28 o superior; runner `parse_cpu` de 6,9 MB mas LiteRT 2.3.0 (5,6 MB).
- macOS: arm64 con CPython 3.12 para los scripts de preprocesado y decodificacion; se incluye LiteRT 2.3.0 para arm64 macOS.
- GPU: la ruta GPU solo esta documentada para Galaxy S26 (Snapdragon SM8850); no se probaron las NPU de los telefonos.
- No se documenta compatibilidad con GPU de escritorio (A100, H100, RTX 4090) ni con vLLM, llama.cpp, Ollama o TGI; el despliegue es mediante el runtime LiteRT y los runners C++ incluidos.
- Throughput: no disponible mas alla de las latencias por pagina indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron Parse 2.0 (esta conversion LiteRT) | no disponible | no disponible (1.024 tokens nuevos por pagina) | Parsing de documentos on-device en Android y macOS arm64 | openmdw-1.1 | Hugging Face (litert-community) |
| nvidia/NVIDIA-Nemotron-Parse-2.0 (original) | no disponible | no disponible (permite hasta 9.000 tokens nuevos por pagina) | Parsing de documentos en servidor/GPU | openmdw-1.1 | Hugging Face (nvidia) |
| nvidia/Nemotron-3.5-Parse | no disponible | no disponible | Parsing de documentos (version mas reciente segun el publicador) | no disponible | Hugging Face (nvidia) |

La informacion disponible no incluye datos de rendimiento comparativo entre estos modelos; solo se indica que esta conversion reproduce la salida del original token a token en las paginas de prueba.

## Limitaciones y advertencias

- Limite de generacion: una pagina termina a los 1.024 tokens nuevos, frente a los 9.000 que permite el modelo original, por lo que una pagina densa puede quedar truncada.
- Precision forzada a fp32: en fp16 las diferencias al cuadrado dentro de LayerNorm desbordan por encima de 65.504 y la salida cambia, lo que impide reducir el tamano de los grafos con esa precision.
- Flujo incompleto en Android: el runner recibe un tensor de pagina ya preparado y devuelve token IDs; el preprocesado de imagen (`preprocess.py`) y la decodificacion a texto (`decode.py`) solo estan disponibles para Mac, no para Android en esta release.
- Rendimiento aun en ajuste: las latencias indicadas son las primeras mediciones y el autor senala que la velocidad sigue optimizandose.
- Cobertura de hardware limitada: la ruta GPU solo se valido en Galaxy S26; no se probaron las NPU ni otras GPU moviles.
- Idiomas soportados no documentados: no se especifica que lenguas cubre el modelo ni su calidad por idioma.
- Sin datos de sesgos ni de tasa de alucinacion en la informacion disponible; al ser un modelo de OCR y parsing, los errores de reconocimiento pueden propagarse al texto extraido.
- Licencia openmdw-1.1: conviene revisar los terminos antes de uso comercial; el repositorio incluye textos de licencia y avisos en `licenses/`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo esta orientado exclusivamente al parsing de documentos.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/litert-community/NVIDIA-Nemotron-Parse-2.0
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-2.0
- Version concreta referenciada del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-2.0/tree/4e021c03edc92e715d5d788921a927d0cbb4b4d1
- Modelo mas reciente del publicador: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Instrucciones de uso del runner: https://huggingface.co/litert-community/NVIDIA-Nemotron-Parse-2.0/blob/main/HOST.md
- LiteRT en Google Maven: https://maven.google.com/web/index.html (artefactos `com.google.ai.edge.litert:litert:2.3.0` y `com.google.ai.edge.litert:litert-gpu:2.3.0`)
