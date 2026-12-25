# litert-community/NVIDIA-Nemotron-Parse-2.0

## Resumen

NVIDIA Nemotron Parse 2.0 es el parser de documentos de NVIDIA, un modelo de vision-lenguaje (`image-text-to-text`) que convierte la imagen de una pagina en texto estructurado con clases de layout, cajas delimitadoras y orden de lectura. Este repositorio, publicado por `litert-community`, no contiene el modelo original, sino su conversion a LiteRT para ejecutar la inferencia sobre CPU en un telefono Android o en un Mac arm64, junto con un runner en C++ y las instrucciones de compilacion.

La arquitectura subyacente combina un codificador visual ViT-H basado en NVIDIA C-RADIO, un adaptador que comprime su salida y un decodificador de texto mBART de 10 bloques. La conversion se reparte en tres grafos `.tflite` en FP32: E2 (codificador de imagen y adaptador, 2,63 GB), X (calculo de claves y valores por pagina, 84 MB) y D (decodificador, un token por llamada, 884 MB).

Es relevante porque demuestra que un parser de documentos de varios miles de millones de parametros puede ejecutarse sin GPU en hardware movil, con salida identica token a token a la del modelo original en las ocho paginas de prueba. El modelo se distribuye bajo licencia OpenMDW-1.1 y la conversion a partir de `nvidia/NVIDIA-Nemotron-Parse-2.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual ViT-H (basado en NVIDIA C-RADIO) + adaptador + decodificador mBART de 10 bloques |
| Parametros totales | no disponible (se desprende de los pesos: ~3,6 GB en FP32, cifra no publicada) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; el generador de este repositorio corta a 1.024 tokens nuevos por pagina (el modelo base admite 9.000 por defecto) |
| Tipos de cuantizacion | FP32 unicamente (los grafos `.tflite` se publican en FP32; en FP16 las diferencias al cuadrado en LayerNorm se desbordan por encima de 65.504) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | LiteRT/TFLite (`.tflite`), tres grafos: E2, X y D; runner en C++ y librerias `libLiteRt.so` y `libLiteRtClGlAccelerator.so` |

## Arquitectura y entrenamiento

El modelo es un sistema encoder-decoder para analisis de documentos. El codificador visual ViT-H, derivado de NVIDIA C-RADIO, procesa el tensor de la pagina y un adaptador comprime su salida (grafo E2). Sobre esa representacion, el grafo X calcula una sola vez por pagina las claves y valores a los que atienden los 10 bloques del decodificador mBART. El grafo D implementa el decodificador de forma autorregresiva y devuelve las puntuaciones del siguiente token; el runner `parse_cpu` selecciona el token de mayor puntuacion con penalizacion de repeticion de 1,1, igual que los ajustes de generacion del autor original, y se detiene en el token de fin.

No se proporcionan datos de entrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF o DPO) en la informacion disponible. La particularidad tecnica de esta publicacion es la exportacion a LiteRT 2.3.0 para Android (arm64, API 28 o superior) y macOS arm64, con una ruta hibrida para Galaxy S26 (Snapdragon SM8850) que reparte el codificador E2 en nueve grafos (`E2p31.tflite` a `E2p39.tflite`) y lo ejecuta en GPU via OpenCL/GL, manteniendo el decodificador en CPU. El tensor de entrada es una pagina preprocesada de 40.894.464 bytes, no una imagen; la conversion de imagen a tensor y la decodificacion de IDs a texto se realizan con `scripts/preprocess.py` y `scripts/decode.py` en un Mac.

## Capacidades

- Conversion de la imagen de una pagina de documento en texto con clases de layout, cajas delimitadoras y orden de lectura.
- Reconocimiento optimizado para paginas densas de documentos (formularios, facturas, articulos), con estructura espacial preservada.
- Ejecucion en inferencia pura sobre CPU (Android arm64, macOS arm64) y ruta adicional con el codificador en GPU en Galaxy S26.
- Fidelidad numerica: salida identica token a token a la del modelo de NVIDIA en las ocho paginas de prueba en CPU de Mac arm64, CPU de Galaxy S26, CPU de Pixel 11 Pro y ruta GPU del S26.
- Soporte en la muestra de aplicacion (Nemotron Parse sample app) para preprocesado y decodificacion en el propio telefono.
- No dispone de tool calling, function calling, modo de razonamiento explicito ni soporte audio/vision adicional declarados en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en movil sin conexion: el runner `parse_cpu` procesa una pagina localmente en Android con un unico comando (`parse_cpu GRAPH_DIR PAGE.f32 CACHE_DIR IDS.json`), lo que permite digitalizar formularios o facturas en campo sin enviar imagenes a un servidor.
- Extraccion de layout para pipelines RAG: el modelo produce bounding boxes y orden de lectura, de modo que un posterior troceado de texto puede respetar la estructura del documento en lugar de fragmentarlo por caracteres.
- Automatizacion de archivo documental en escritorio Mac: `scripts/preprocess.py` y `scripts/decode.py` convierten lotes de imagenes en texto e IDs, apto para back office en equipos Apple Silicon sin GPU dedicada.
- Validacion de calidad en dispositivos de bajo recurso: los investigadores pueden verificar equivalencia token a token con el modelo de NVIDIA en si mismo dispositivo antes de desplegar en produccion.
- Prototipado de aplicaciones Android de accesibilidad: lectura de paginas para usuarios con discapacidad visual, ejecutando el grafo D en el telefono y gestionando toda la inferencia en local.
- Benchmarks comparativos de LiteRT frente a PyTorch/ONNX: la publicacion expone los tamanos de los grafos (2,63 GB E2, 84 MB X, 884 MB D) y los tiempos en un dispositivo concreto, lo que sirve como referencia reproducible para medir el coste de portar un VL a LiteRT.
- Procesado de documentos en entornos aislados: la ausencia de dependencia de nube y el uso de un runner compilado con LiteRT 2.3.0 enlazado estaticamente facilitan despliegues en entornos sin navegador ni conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento publicados son latencias de inferencia en Galaxy S26: 58 a 81 segundos por pagina con la ruta GPU y 3,3 a 4,5 minutos en CPU (cifras iniciales, en ajuste).

## Requisitos de hardware

- VRAM: no aplica a la ruta CPU; la ruta GPU del S26 comparte memoria del sistema y la asignacion de memoria depende de cada uno de los nueve grafos de E2 via `admissions.tsv`.
- Espacio en disco: la descarga ronda 7,2 GB; la ruta GPU del Galaxy S26 anade 3,52 GB adicionales distribuidos en 12 archivos.
- CPU soportada: Android arm64 con API 28 o superior (probado en Galaxy S26 Snapdragon SM8850 y Pixel 11 Pro) y macOS arm64.
- GPU recomendadas: no disponible; solo se hace referencia explicita a la aceleracion OpenCL/GL en el Galaxy S26, y las NPU de los telefonos no se han probado.
- Opciones de despliegue: runner `host/android/parse_cpu` (CPU, Android), `host/android/parse_gpu` y `host/android/page_guard` (ruta hibrida Galaxy S26), `libLiteRt.so` y `libLiteRtClGlAccelerator.so` de LiteRT 2.3.0, y compilacion en Mac arm64 con `host/build.sh` y `host/build_s26_hybrid.sh`.
- Latencia y throughput estimados: 58-81 s/pagina con GPU y 3,3-4,5 min/pagina en CPU en Galaxy S26; no se publican cifras para Mac arm64.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Dispositivo objetivo |
|---|---|---|---|---|---|
| NVIDIA Nemotron Parse 2.0 (LiteRT, este repo) | ViT-H + mBART, conversion TFLite FP32 | no disponible publicado | corte a 1.024 tokens nuevos (base: 9.000) | OpenMDW-1.1 | Android y Mac arm64, CPU (y GPU S26) |
| nvidia/NVIDIA-Nemotron-Parse-2.0 | Mismo modelo base | no disponible publicado | 9.000 por defecto | no disponible | Servidor con GPU |
| nvidia/Nemotron-3.5-Parse | Version posterior citada por el autor | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El corte a 1.024 tokens generados en este runner puede truncar paginas densas; el modelo original admite 9.000.
- Los grafos son FP32; en FP16 el calculo cuadrado en LayerNorm desborda el maximo representable (65.504) y altera la salida. No existe cuantizacion cuantizada (INT8/INT4) publicada.
- El runner Android recibe un tensor preparado de 40.894.464 bytes, no una imagen, y escribe IDs de token, no texto; el preprocesado y la decodificacion solo se aportan como scripts de Python para Mac. La aplicacion de muestra cubre ambos pasos en telefono.
- Las NPUs de los dispositivos no se han probado y el rendimiento de la ruta GPU es lento y aun objeto de optimizacion.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; no se ofrece resumen de restricciones en la informacion disponible.
- Los idiomas soportados no se declaran; no es posible asumir cobertura multilingue mas alla de la del modelo base.
- No hay datos de sesgos ni de tasa de alucinacion; la salida del modelo es texto con layout y no debe tratarse como verificacion documental sin postprocesado.
- La conversion se basa en 2.0 y existe ya una version posterior (Nemotron-3.5-Parse) que este repositorio no cubre.
- Riesgo operativo bajo en cuanto a reproducibilidad: se incluyen `SHA256SUMS` (44 archivos) y `S26-HYBRID-SHA256SUMS`, pero las dependencias de compilacion Android y las versiones de CPython 3.12 deben respetarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-Parse-2.0
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-2.0
- Revision fijada del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-2.0/tree/4e021c03edc92e715d5d788921a927d0cbb4b4d1
- Instrucciones de ejecucion (HOST.md): https://huggingface.co/litert-community/NVIDIA-Nemotron-Parse-2.0/blob/main/HOST.md
- Aplicacion de muestra Android: https://github.com/john-rocky/hfmodels-android/tree/main/samples/nemotron-parse
- Modelo posterior citado por el autor: https://huggingface.co/nvidia/Nemotron-3.5-Parse
