# dunyaapni/video-tools

## Resumen

`dunyaapni/video-tools` no es un modelo de lenguaje, sino un paquete de artefactos de inferencia en el navegador (ONNX, TFLite y WASM) publicado por el usuario `dunyaapni` para alimentar el editor de video gratuito on-device de dunyaapni.com. El repositorio agrupa pesos int8 de LivePortrait (MIT, KwaiVGI) convertidos a ONNX para ejecutarse con ONNX Runtime Web 1.22.0, junto con tareas y modelos TFLite de Google MediaPipe (Apache 2.0) y el runtime WASM correspondiente.

El objetivo es permitir que el visitante procese video localmente en su navegador sin enviar datos a un servidor: reanimacion de retratos, seguimiento de movimiento y estimacion de apariencia, entre otras utilidades. Es relevante para desarrolladores que quieran integrar efectos de video generativos en el cliente con privacidad por diseno y sin coste de GPU en servidor.

El repositorio ocupa aproximadamente 0,3 GB, tiene licencia MIT y no registra descargas ni likes en el momento de la consulta. No se proporcionan idiomas soportados ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un LLM: modelos de vision (LivePortrait para reanimacion de retratos y modelos MediaPipe para vision) empaquetados como ONNX y TFLite |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | int8 (pesos q8 en los ONNX de LivePortrait) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT (repositorio); componentes derivados bajo MIT (LivePortrait, ONNX Runtime Web) y Apache 2.0 (MediaPipe) |
| Formato de pesos | ONNX (`warp_decode_q8*.onnx`, `motion_q8.onnx`, `appearance.onnx`), TFLite (`*.tflite`), tareas MediaPipe (`*.task`) y WASM (`vision_wasm_internal.wasm`, `ort-wasm-simd-threaded.jsep.wasm`) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: redistribuye modelos preentrenados de terceros convertidos para su ejecucion en el navegador. Los ficheros `warp_decode_q8*.onnx`, `motion_q8.onnx` y `appearance.onnx` corresponden a LivePortrait de KwaiVGI, un sistema de reanimacion de retratos que descompone el movimiento facial en senales de movimiento y apariencia y aplica un modulo de warp y decodificacion para generar el fotograma animado. Los pesos se han cuantizado a int8 para reducir el tamano y acelerar la inferencia en CPU/WASM.

Los ficheros `*.task`, `*.tflite` y `vision_wasm_internal.wasm` provienen de Google MediaPipe (Apache 2.0), que aporta las tareas de vision (deteccion y seguimiento de puntos faciales, segmentacion y utilidades similares) ejecutadas mediante el runtime WASM de MediaPipe. El fichero `ort-wasm-simd-threaded.jsep.wasm` es el backend de ONNX Runtime Web 1.22.0 con SIMD, multihilo y soporte JSEP (WebGPU/WebGL) para ejecutar los ONNX en el navegador. No se documentan datos de entrenamiento, tokens, ni tecnicas de RLHF/DPO, porque no aplica a este tipo de artefactos.

## Capacidades

- Reanimacion de retratos en el navegador mediante LivePortrait (motion + appearance + warp/decode).
- Seguimiento y deteccion de puntos faciales y otras tareas de vision con MediaPipe.
- Ejecucion 100% on-device: los datos del usuario no salen del navegador.
- Inferencia acelerada con ONNX Runtime Web (WASM SIMD multihilo y JSEP para WebGPU/WebGL).
- Integracion en flujos de edicion de video en cliente (efectos sobre fotogramas).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Editor de video en navegador: el paquete alimenta el editor gratuito de dunyaapni.com, aplicando reanimacion de retratos y efectos de vision sobre el video del usuario sin subir archivos a un servidor.
- Animacion de fotos para avatares: a partir de una imagen fija y un video de referencia, LivePortrait genera un clip animado localmente, util para avatares o presentaciones.
- Privacidad en aplicaciones de salud o educacion: al ejecutarse en el cliente, se pueden procesar caras de menores o pacientes sin transmitir video a terceros.
- Filtros y efectos en tiempo real: MediaPipe permite detectar puntos faciales y aplicar filtros o segmentacion en la webcam o en video grabado.
- Prototipado de demos sin backend: desarrolladores pueden incrustar los modelos en una pagina web estatica y ofrecer demos de reanimacion facial sin infraestructura GPU.
- Procesado por lotes en el cliente: usuarios pueden aplicar efectos a varios clips en su propio equipo, evitando costes de computo en servidor y colas de procesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en el navegador con WASM/WebGPU, el consumo depende del backend y del dispositivo. El repositorio completo ocupa unos 0,3 GB.
- GPU recomendadas: no disponible; el backend JSEP de ONNX Runtime Web puede aprovechar WebGPU/WebGL en GPUs integradas o dedicadas compatibles con el navegador.
- Cabe en GPU consumer: si, siempre que el navegador soporte WebGPU/WebGL y WASM SIMD multihilo; en equipos sin aceleracion, la inferencia recae en CPU.
- Opciones de despliegue: ONNX Runtime Web 1.22.0 (WASM SIMD multihilo, JSEP) y MediaPipe Tasks en el navegador; tambien puede ejecutarse en servidor con ONNX Runtime o TFLite Runtime si se desea.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Ejecucion | Notas |
|---|---|---|---|---|---|
| dunyaapni/video-tools | Paquete ONNX/TFLite/WASM (LivePortrait + MediaPipe) | ~0,3 GB | MIT (repo), MIT + Apache 2.0 (componentes) | Navegador (ONNX Runtime Web, MediaPipe WASM) | Pesos int8, orientado a edicion de video on-device |
| LivePortrait (KwaiVGI) | Modelo de reanimacion de retratos | No disponible en esta ficha | MIT | Servidor (PyTorch) o convertido a ONNX | Modelo original del que derivan los ONNX del repo |
| MediaPipe (Google) | Suite de tareas de vision | No disponible en esta ficha | Apache 2.0 | Navegador, movil y escritorio | Origen de los `*.task`, `*.tflite` y WASM de vision |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- No se documentan sesgos, tasas de alucinacion ni metricas de calidad de los modelos subyacentes en la informacion disponible.
- La reanimacion facial puede producir artefactos en perfiles extremos, oclusiones o iluminacion adversa; no hay datos publicados de robustez.
- Requiere un navegador con soporte de WASM SIMD multihilo y, para aceleracion, WebGPU/WebGL; en navegadores antiguos puede fallar o degradar el rendimiento.
- Riesgo legal y etico en deepfakes: el uso de reanimacion facial exige consentimiento de las personas retratadas y cumplimiento de normativa sobre imagen y datos personales.
- Licencias combinadas: el repositorio es MIT, pero los componentes derivados conservan MIT (LivePortrait, ONNX Runtime Web) y Apache 2.0 (MediaPipe); conviene revisar atribuciones al redistribuir.
- El repositorio no registra descargas ni likes y no incluye model card detallada, por lo que la trazabilidad de versiones de los modelos subyacentes es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/dunyaapni/video-tools
- LivePortrait (KwaiVGI, MIT): https://github.com/KwaiVGI/LivePortrait
- Google MediaPipe (Apache 2.0): https://github.com/google-ai-edge/mediapipe
- ONNX Runtime Web 1.22.0 (MIT): https://github.com/microsoft/onnxruntime
- Editor de video de dunyaapni.com: https://dunyaapni.com
