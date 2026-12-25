# litert-community/TwinLiteNet-LiteRT

## Resumen

TwinLiteNet-LiteRT es una conversion a LiteRT/TFLite del modelo TwinLiteNet (2023), una red CNN ultraligera orientada a la segmentacion simultanea de area transitable y lineas de carril para sistemas ADAS. Lo publica la organizacion comunitaria litert-community en Hugging Face, con licencia MIT y un unico artefacto de 3,1 MB que ejecuta completamente sobre el delegado GPU de LiteRT `CompiledModel` (270 de 270 nodos en GPU, sin fallback a CPU).

El modelo resuelve dos tareas de percepcion vehicular en una sola pasada de inferencia: "por donde puedo circular" y "donde estan los carriles", con entrada fija de 360x640 RGB y dos cabeceras de segmentacion binaria. Su relevancia actual radica en que funciona en dispositivo (Android, Raspberry Pi 5, navegador con WebGPU) y, segun la model card, tambien sobre NPU Hexagon de Qualcomm sin cuantizacion int8, con latencias medidas de 13,7 ms en un Snapdragon 8 Elite Gen 5 y 19,3 ms p50 en WebGPU sobre un M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura: encoder ESPNet-C + dos decoders de segmentacion |
| Parametros totales | no disponible (tamano del artefacto: 3,1 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija [1, 3, 360, 640] NCHW RGB normalizada x/255) |
| Tipos de cuantizacion | fp16 (artefacto publicado); sin cuantizacion int8 necesaria para NPU |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | TFLite / LiteRT (`.tflite`) |

## Arquitectura y entrenamiento

TwinLiteNet es una red convolucional ultraligera basada en un encoder ESPNet-C y dos cabeceras de segmentacion independientes: una para area transitable (`drivable_area`) y otra para lineas de carril (`lane_line`). Cada cabecera emite un mapa de logits de forma `[1, 2, 360, 640]`, del que se obtiene la mascara binaria mediante `argmax` sobre la dimension de clase (2). Los pesos originales provienen del repositorio chequanghuy/TwinLiteNet, entrenados sobre BDD100K y distribuidos con licencia MIT.

La adaptacion a LiteRT introduce una unica modificacion estructural: los upsamplers `ConvTranspose2d` se sustituyen por `ZeroStuffConvT2d` (upsample por vecino mas proximo + mascara de zero-stuff por stride + convolucion con kernel invertido), porque el delegado Mali rechaza la operacion `TRANSPOSE_CONV`. La conversion se realizo con `litert-torch` (`build_twinlite.py`) y produce un grafo de dos cabeceras que los autores reportan como exacto en CPU frente a PyTorch (correlacion 1.0) y con correlacion de 0,99997 / 0,99998 en dispositivo con respecto a los dos heads. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni datos adicionales de entrenamiento mas alla de BDD100K.

## Capacidades

- Segmentacion de area transitable (drivable area) con salida binaria a resolucion 360x640.
- Segmentacion de lineas de carril (lane line) con salida binaria a resolucion 360x640.
- Inferencia de una sola pasada con dos cabeceras: ambas tareas en un unico grafo.
- Ejecucion completamente en GPU mediante el delegado de LiteRT `CompiledModel` (270/270 nodos, una sola particion).
- Ejecucion en NPU Hexagon (v73, v75, v79, v81) compilando en dispositivo y cacheando el resultado.
- Ejecucion en navegador con WebGPU mediante LiteRT.js.
- Ejecucion en CPU con XNNPACK (4 hilos) para entornos sin acelerador.
- API de bajo nivel: buffers de entrada y salida explicitos en Kotlin (Android) y en Python via `ai_edge_litert.interpreter`.
- No soporta texto, tool calling, agentes, vision general ni capacidades multilingues: es exclusivamente un modelo de segmentacion de imagen.

## Casos de uso

- Asistencia de mantenimiento de carril en ADAS embarcado: el modelo produce la mascara de carril a 360x640 con latencias de 13-14 ms en movil de gama alta, adecuado para bucles de percepcion a 30-60 fps en Android dentro del vehiculo.
- Deteccion de area transitable para navegacion de bajo coste: sobre Raspberry Pi 5 con CPU/XNNPACK a 261 ms p50, sirve para prototipos de robot o vehiculo lento donde no hay GPU disponible.
- Prototipado rapido en navegador: con LiteRT.js y WebGPU (19,3 ms p50 en un M4 Max) permite validar pipelines de segmentacion y visualizar resultados sin instalar toolchain nativo.
- Huella minima en dispositivos con almacenamiento restringido: 3,1 MB de artefacto y sin dependencias de runtime pesadas lo hacen viable en sistemas embebidos con flashes pequenos.
- Aceleracion en NPU Qualcomm en moviles de gama alta: con load cacheado de 121 ms frente a 1401 ms de la GPU, el arranque repetido en aplicaciones Android se beneficia de un coste de inicializacion 11,6x menor.
- Baseline academico y de benchmarks de delegados: sirve para medir la cobertura de nodos en GPU/NPU y comparar `LITERT_CL` frente a `TfLiteGpuDelegateV2` en un grafo pequeno y reproducible.
- Pipeline de vision para simulacion o analisis offline de videos de dashcam: con la API de Python via Interpreter se procesan fotogramas en lote con control total sobre los buffers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mIoU, accuracy) en la informacion disponible. La model card solo reporta mediciones de latencia y compatibilidad de delegados:

| Plataforma / runtime | Backend | Latencia p50 | Notas |
|---|---|---|---|
| Raspberry Pi 5, LiteRT 2.2.0.dev20260804 | CPU / XNNPACK, 4 hilos | 261 ms | Medido el 2026-08-31 |
| Chromium 151 en M4 Max, LiteRT.js 2.5.3 | WebGPU | 19,3 ms | Salida distinta a CPU, diff relativa maxima 0,005 |
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5), LiteRT `CompiledModel` 2.2.0 | NPU Hexagon, primer arranque | 13,81 ms (min 13,65 ms) | Carga inicial 17003 ms, headroom 0,58 |
| Samsung Galaxy S26, LiteRT `CompiledModel` 2.2.0 | NPU Hexagon, cacheado | 13,72 ms (min 13,55 ms) | Carga 121 ms, headroom 0,61 |
| Samsung Galaxy S26, LiteRT `CompiledModel` 2.2.0 | GPU Adreno | 13,82 ms (min 13,31 ms) | Carga 1401 ms, headroom 0,61 |

Cobertura de grafo reportada: `LiteRT CompiledModel` (`LITERT_CL`) en GPU 270/270 nodos; `TfLiteGpuDelegateV2` en GPU OpenCL 270/270 nodos. Ambas rutas coinciden en cobertura pero difieren en velocidad, con el delegado clasico de OpenCL siendo mas lento. Las mediciones se tomaron en estado termico `NONE`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con un artefacto de 3,1 MB en fp16 y resolucion de entrada 360x640, el requisito efectivo es minimo (decenas de MB contando buffers de activacion), pero la model card no publica cifras de memoria.
- GPUs moviles: Adreno en Snapdragon 8 Elite Gen 5 (13,82 ms). Se ha validado la conversion para el delegado Mali (se elimina `TRANSPOSE_CONV` precisamente para que lo acepte), sin mediciones de latencia publicadas para Mali.
- NPUs: Hexagon v81 en Snapdragon 8 Elite Gen 5; el runtime debe emparejarse con la version de Hexagon del dispositivo (SM8550 -> v73, SM8650 -> v75, SM8750 -> v79, SM8850 -> v81). Requiere `libLiteRtDispatch_Qualcomm.so` y `libLiteRtCompilerPlugin_Qualcomm.so` de los releases de google-ai-edge/LiteRT, y las bibliotecas `libQnnHtp.so`, `libQnnSystem.so`, `libQnnHtpV81Stub.so`, `libQnnHtpV81Skel.so`, `libQnnHtpPrepare.so`, `libQnnIr.so` y `libQnnSaver.so` de Qualcomm QAIRT.
- Consumer GPU de sobremesa: no hay mediciones publicadas; si cabe en GPU integrada y discreta, pero no se reportan cifras.
- CPU: Raspberry Pi 5 con XNNPACK a 261 ms p50; no se indican otros CPUs.
- Opciones de despliegue: LiteRT `CompiledModel` (Android/Kotlin), `ai-edge-litert` Interpreter (Python), LiteRT.js (navegador, WebGPU), TFLite `benchmark_model` con `TfLiteGpuDelegateV2` o XNNPACK, y ejecucion en NPU Hexagon con compilacion en dispositivo.
- Latencia y throughput: 13-14 ms en movil de gama alta (NPU o Adreno), 19,3 ms en WebGPU sobre M4 Max, 261 ms en Raspberry Pi 5; no se publica throughput agregado en imagenes por segundo.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada comparativas con modelos de segmentacion de area transitable y carriles equivalentes, ni datos de rendimiento de terceros.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TwinLiteNet-LiteRT | no disponible (artefacto 3,1 MB) | 360x640 RGB | 13,7 ms NPU / 13,8 ms GPU movil; 261 ms RPi5 CPU | MIT | Hugging Face (litert-community) |
| TwinLiteNet original (chequanghuy) | no disponible | 360x640 RGB | no disponible en la informacion proporcionada | MIT | GitHub |
| Alternativas de segmentacion automotriz | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo puramente de vision: no procesa texto, no tiene capacidades multilingues ni de razonamiento, y no debe evaluarse como LLM.
- Resolucion de entrada fija `[1, 3, 360, 640]` en NCHW con normalizacion x/255; cualquier otro tamano o formato requiere preprocesado adicional no incluido en el artefacto.
- La salida son logits: es obligatorio aplicar `argmax` sobre la dimension de clase para obtener las mascaras binarias; usar los logits directamente produce resultados incorrectos.
- En WebGPU la salida difiere de CPU (diferencia relativa maxima 0,005), por lo que hay que asumir pequenas variaciones numericas entre backends.
- La NPU Hexagon exige bibliotecas propietarias de Qualcomm y de Google que no se distribuyen en el repositorio; hay que gestionarlas aparte y emparejar la version con el SoC.
- El primer arranque en NPU paga 17 s de compilacion en dispositivo; solo las ejecuciones posteriores (cacheadas, 121 ms de carga) son rapidas.
- En GPU la carga cuesta 1401 ms porque se recompilan los shaders en cada arranque, lo que penaliza usos con muchas instancias cortas.
- No se han publicado metricas de calidad de segmentacion (mIoU, precision de carril) en la informacion disponible, por lo que no hay evidencia cuantitativa de exactitud en la ficha.
- El rendimiento se ha medido en estado termico `NONE`; en dispositivos sostenidos termicamente la latencia puede degradarse y no se publican datos de thermal throttling.
- La licencia MIT permite uso comercial y modificacion, pero no hay garantia ni soporte del autor original ni del publicador.
- Etiquetas de sistema como las de razonamiento no aplican; no existe modo de pensamiento ni salida textual.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/TwinLiteNet-LiteRT
- Ficha edge-compat con mediciones: https://github.com/john-rocky/edge-compat/blob/main/cards/twinlitenet/CARD.md
- Repositorio original TwinLiteNet: https://github.com/chequanghuy/TwinLiteNet
- LiteRT (releases con runtime NPU): https://github.com/google-ai-edge/LiteRT/releases
- Herramienta de medicion TFLite: https://ai.google.dev/edge/litert/models/measurement
