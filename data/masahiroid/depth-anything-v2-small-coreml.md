# masahiroid/depth-anything-v2-small-coreml

## Resumen

depth-anything-v2-small-coreml es una conversion no oficial a Core ML del modelo Depth Anything V2 Small, desarrollado originalmente por TikTok y el equipo de Hugging Face. El modelo resuelve la estimacion de profundidad monoculo (depth estimation) a partir de una unica imagen RGB, una tarea fundamental para realidad aumentada, robotica, fotografia computacional y generacion de contenido 3D. La conversion la firma el desarrollador independiente masahiroid y esta pensada para ejecutarse en el ecosistema Apple (iOS y macOS) mediante Core ML.

Arquitectonicamente, el modelo hereda el backbone DINOv2-Small del original, con 24,8 millones de parametros y una unica pasada forward sin decodificador autorregresivo. La conversion a Core ML se realizo con `torch.jit.trace` y `coremltools`, en precision float16 y con una entrada fija de 518x518 pixeles en formato NCHW. El resultado es un paquete `.mlpackage` que puede integrarse directamente en aplicaciones nativas de Apple.

Su relevancia actual radica en que permite llevar estimacion de profundidad de calidad a dispositivos Apple sin depender de frameworks de Python en produccion, con una fidelidad numerica muy alta respecto al modelo original (similitud coseno de 0,999998 y error absoluto relativo medio del 0,14%). La licencia Apache 2.0 facilita su uso comercial, aunque se trata de una conversion de la comunidad y no de un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone DINOv2-Small) para estimacion de profundidad monoculo |
| Parametros totales | 24,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 (unica precision publicada) |
| Idiomas soportados | en, ja (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (`mlprogram`, `minimum_deployment_target=macOS14`) |

## Arquitectura y entrenamiento

El modelo base Depth Anything V2 Small emplea un backbone DINOv2-Small con un cabezal de estimacion de profundidad, entrenado sobre datos de profundidad sintetica y real. La conversion a Core ML no reentrena ni modifica los pesos: se limita a trazar el grafo con `torch.jit.trace` y convertirlo con `coremltools`. Al ser una tarea de una sola pasada forward, no requiere gestion de KV-cache ni decodificacion autoregresiva, lo que simplifica enormemente la conversion.

La unica adaptacion tecnica documentada es la omision de la interpolacion de posiciones de DINOv2 (`interpolate_pos_encoding`), que bajo trazado fuerza un interpolado bicubico no soportado por coremltools. En la resolucion nativa de entrenamiento de 518x518, esa interpolacion es matematicamente una operacion nula, algo que el autor verifico numericamente antes de omitirla. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens de imagen ni si hubo RLHF o DPO (no aplicable a un modelo de vision de este tipo).

## Capacidades

- Estimacion de profundidad monoculo a partir de una imagen RGB de entrada.
- Salida de un mapa de profundidad denso de 518x518 pixeles.
- Inferencia en una sola pasada forward, sin decodificador autorregresivo.
- Ejecucion nativa en iOS y macOS mediante Core ML (`mlprogram`).
- Precision float16 con fidelidad practicamente identica al modelo PyTorch fp32 de referencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision general, audio ni modo thinking; su unica tarea es la profundidad.
- Capacidades multilingues no aplicables: no procesa texto.

## Casos de uso

- Realidad aumentada en iOS: integrar el `.mlpackage` en una app ARKit para estimar la profundidad de la escena y colocar objetos virtuales con oclusion coherente, aprovechando la inferencia nativa en Core ML.
- Fotografia computacional en macOS: generar mapas de profundidad para aplicar desenfoque de fondo (efecto bokeh) o retoques selectivos por profundidad en apps de edicion.
- Robotica y navegacion: usar la profundidad estimada como senal auxiliar en drones o robots de bajo coste que operen con camaras monoculares, reduciendo la dependencia de sensores LiDAR.
- Escaneo 3D y modelado: convertir imagenes en nubes de puntos o mallas aproximadas para pipelines de reconstruccion 3D en dispositivos Apple.
- Accesibilidad: estimar la distancia a obstaculos en apps de asistencia visual para personas con discapacidad, ejecutandose localmente en el dispositivo.
- Procesamiento de video en tiempo real: al ser un modelo pequeno (24,8 M de parametros) y una sola pasada, puede ejecutarse por frame en dispositivos Apple para generar mapas de profundidad de video.
- Previsualizacion en apps de diseno: generar mapas de profundidad rapidos para composicion de capas y efectos en herramientas creativas nativas de macOS.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), ya que no es un modelo de lenguaje. El unico dato de rendimiento disponible es la comparacion de fidelidad frente a la referencia PyTorch fp32 sobre una imagen de validacion de COCO:

| Metrica | Resultado |
|---|---|
| Similitud coseno | 0,999998 |
| Error absoluto relativo medio | 0,14% |

No se han publicado resultados de benchmarks de profundidad (como AbsRel o delta1 sobre datasets estandar) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en Core ML sobre GPU o Neural Engine de Apple, no en CUDA.
- GPU recomendadas: no aplica en el sentido tradicional; esta optimizado para Apple Silicon y dispositivos iOS con Neural Engine.
- Cabe en GPU de consumo: si, en cualquier dispositivo Apple compatible con Core ML (macOS 14 o superior); el modelo es muy pequeno (24,8 M de parametros en float16).
- Opciones de despliegue: Core ML (`coremltools`), integracion nativa en apps iOS/macOS; no esta pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-anything-v2-small-coreml (este) | 24,8 M | Depth estimation | Core ML | Apache 2.0 | Hugging Face (18 descargas) |
| Depth-Anything-V2-Small-hf (base) | 24,8 M | Depth estimation | PyTorch (safetensors) | Apache 2.0 | Hugging Face (oficial) |
| Depth Anything V2 (variantes mayores) | no disponible en esta informacion | Depth estimation | PyTorch | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion no oficial de la comunidad; no cuenta con el respaldo de los autores originales de Depth Anything.
- Entrada fija de 518x518: no soporta resolucion dinamica, por lo que imagenes de otras dimensiones deben redimensionarse.
- Solo precision float16 publicada; no se documentan variantes int8 u otras cuantizaciones.
- Al ser un modelo de vision, no tiene capacidades de texto, tool calling ni agentes; no debe evaluarse como un LLM.
- Riesgo de alucinacion no aplicable en el sentido de texto, pero la profundidad estimada puede ser imprecisa en escenas fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y citar correctamente a los autores originales.
- Requiere macOS 14 o superior para el target de despliegue declarado.
- El repo tiene 0,0 GB de tamano reportado y solo 18 descargas, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/masahiroid/depth-anything-v2-small-coreml
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Documentacion de Core ML: https://developer.apple.com/documentation/coreml
- Herramienta de auditoria del autor: https://github.com/masahiroid/model-audit-lite
