# Karthikinnovate17/shuttleai-weights

## Resumen

ShuttleAI weights es un repositorio de pesos en formato ONNX orientado al análisis de vídeo de bádminton. Lo publica el usuario Karthikinnovate17 en Hugging Face como espejo (mirror) de pesos de terceros con licencias abiertas, reempaquetados sin modificaciones para garantizar compilaciones reproducibles. No es un modelo entrenado por el autor, sino un agregado de dos componentes: por un lado, exportaciones ONNX de YOLOX y RTMPose procedentes de OpenMMLab a través de la librería rtmlib; por otro, los checkpoints de TrackNetV3 e InpaintNet del proyecto qaz812345/TrackNetV3.

El objetivo práctico del paquete es cubrir el pipeline completo de seguimiento de volante (shuttlecock tracking) y estimación de pose de jugadores en vídeos de bádminton: detección de personas, estimación de puntos clave corporales y localización del volante fotograma a fotograma, con un módulo adicional de reconstrucción (inpainting) para oclusiones. Su relevancia es limitada pero concreta: ofrece un artefacto único, con licencia MIT a nivel de repositorio, listo para desplegarse con `onnxruntime` sin depender de PyTorch en producción.

El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta (creado el 27 de diciembre de 2026 y actualizado el 28 de diciembre de 2026). No hay información sobre arquitectura lingüística, parámetros, contexto ni idiomas porque no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de visión por computador: YOLOX (detección) + RTMPose (pose estimation) + TrackNetV3 e InpaintNet (seguimiento de volante e inpainting) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX sin cuantización declarada |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT a nivel de repositorio; componentes YOLOX/RTMPose declaran Apache-2.0 según la model card |
| Formato de pesos | ONNX (ejecutado con onnxruntime) |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias de modelos. La carpeta `rtmlib/` contiene exportaciones ONNX de YOLOX, un detector single-stage anchor-free con cabeza desacoplada, y RTMPose, un estimador de pose top-down basado en transformer que predice puntos clave sobre los recortes de persona devueltos por el detector. Ambos provienen de OpenMMLab y se han exportado mediante rtmlib, con la advertencia de la model card de que su licencia original es Apache-2.0 aunque la etiqueta del repositorio indique MIT.

La carpeta `tracknetv3/` incluye los checkpoints de TrackNetV3, una red convolucional que opera sobre secuencias cortas de fotogramas para generar mapas de calor del volante, y de InpaintNet, un módulo que reconstruye trayectorias cuando el volante queda ocluido o fuera de cuadro. Ambos proceden de qaz812345/TrackNetV3 y se distribuyen con licencia MIT. No se indica ningún dato de entrenamiento nuevo: el repositorio es un espejo sin reentrenamiento ni ajuste fino.

## Capacidades

- Detección de personas en fotogramas de vídeo de bádminton mediante YOLOX exportado a ONNX.
- Estimación de pose corporal (puntos clave) con RTMPose sobre las detecciones del paso anterior.
- Seguimiento del volante fotograma a fotograma mediante mapas de calor de TrackNetV3.
- Reconstrucción de trayectorias ocluidas del volante con InpaintNet.
- Ejecución con `onnxruntime` sin necesidad de PyTorch en el entorno de inferencia.
- Empaquetado reproducible para builds con dependencias fijas.
- No incluye generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Análisis de partidos de bádminton: extracción automática de la trayectoria del volante a lo largo del vídeo para generar estadísticas de puntos, duración de rallies y zonas de caída. TrackNetV3 está pensado específicamente para este dominio.
- Evaluación biomecánica de jugadores: combinando RTMPose con las detecciones de YOLOX se obtienen puntos clave corporales que permiten calcular ángulos de codo, rodilla o posición del pie en el momento del golpeo.
- Arbitraje asistido y revisión de jugadas: la trayectoria reconstruida con InpaintNet ayuda a verificar si un volante cayó dentro o fuera de la pista cuando atraviesa zonas de baja visibilidad.
- Herramientas de entrenamiento para clubes: generación de informes de movimiento y mapas de calor de desplazamiento del jugador a partir de la pose estimada.
- Investigación en visión por computador deportiva: el paquete sirve como baseline reproducible para comparar algoritmos de tracking de objetos pequeños y rápidos en `onnxruntime`.
- Despliegue en dispositivos de borde: al ser un único artefacto ONNX se puede integrar en pipelines de vídeo en CPU o GPU sin entorno PyTorch, lo que simplifica contenedores de producción.
- Prototipado de retransmisión en directo: el pipeline se puede conectar a un flujo RTSP para superponer la posición del volante y el esqueleto del jugador sobre la señal de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El peso total del repositorio es de 0,3 GB, por lo que la huella en memoria de los ONNX es acotada y compatible con GPUs de gama media y CPU.
- GPU recomendadas: no disponible; al ejecutarse con `onnxruntime` puede usar el proveedor CUDA, TensorRT o CPU según el entorno.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido del paquete, aunque no hay cifras oficiales de consumo.
- Opciones de despliegue: `onnxruntime` (Python, C++, C#), y runners ONNX como parte de pipelines propios. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Karthikinnovate17/shuttleai-weights | YOLOX + RTMPose + TrackNetV3 + InpaintNet (espejo) | ONNX | MIT (repo) | Hugging Face |
| qaz812345/TrackNetV3 | TrackNetV3 + InpaintNet originales | PyTorch | MIT | Repositorio del autor |
| OpenMMLab / rtmlib | YOLOX + RTMPose | PyTorch y ONNX | Apache-2.0 | Repositorios oficiales |

La ventaja del espejo es que agrupa componentes de dos proyectos distintos en un único artefacto ONNX; el inconveniente es la ambigüedad de licencias entre MIT y Apache-2.0 según el componente.

## Limitaciones y advertencias

- Es un repositorio espejo sin mantenimiento declarado; la model card no documenta versiones, cambios ni procedencia exacta de cada archivo.
- Conflicto de licencias: la etiqueta del repositorio declara MIT, pero la model card indica que los pesos de `rtmlib/` (YOLOX y RTMPose) provienen de OpenMMLab con licencia Apache-2.0. Para uso comercial conviene revisar ambas licencias por separado.
- No hay información sobre sesgos, rendimiento, métricas ni condiciones de entrenamiento de los modelos subyacentes.
- Los modelos están especializados en vídeo de bádminton; su uso en otros dominios deportivos puede degradarse.
- Riesgo de falsos positivos en el seguimiento del volante en escenas con fondos complejos, iluminación adversa o volantes de color claro sobre pista clara, muy habituales en TrackNetV3.
- No se ha publicado ninguna validación ni reporte de rendimiento en el propio repositorio; el uso en producción requiere medir latencia y precisión con datos propios.
- Los autores del paquete no ofrecen soporte; conviene fijar la revisión de commit para builds reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Karthikinnovate17/shuttleai-weights
- Repositorio original de TrackNetV3 (referenciado en la model card): https://github.com/qaz812345/TrackNetV3
- rtmlib (referenciado en la model card): https://github.com/Tau-J/rtmlib
- OpenMMLab (proveedor original de YOLOX y RTMPose): https://github.com/open-mmlab/mmpose
- ONNX Runtime: https://onnxruntime.ai
