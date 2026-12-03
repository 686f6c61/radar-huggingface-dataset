# JobSeekers/rc-policy-weights-settle213

## Resumen

`rc-policy-weights-settle213` es un checkpoint de pesos publicado por el usuario JobSeekers bajo el identificador interno `perception-fixture-v1`. No es un modelo de lenguaje: es una red de deteccion de keypoints orientada a robotica, concretamente a la estimacion de la pose de un fixture (utilaje) en imagenes de muneca de un brazo robotico. El modelo localiza 10 keypoints en la cara superior del fixture (3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloques) y, a partir de ellos, ajusta una pose rigida 2D sobre el plano superior de 115 mm.

La arquitectura es una ResNet-18 con cabecera FPN y regresion de keypoints mediante DSNT (soft-argmax diferenciable), con entrada de 480x270 pixeles. El checkpoint corresponde a la epoca 28 de entrenamiento. El dato de "49 parametros totales" que reporta el repositorio en safetensors es inconsistente con una ResNet-18 (que ronda los 11 millones de parametros); lo mas probable es que el recuento automatico solo detecte tensores sueltos de la cabecera o metadatos, y debe interpretarse como no fiable.

La relevancia es acotada: se trata de un artefacto de un pipeline de robotica concreto (el motor `rc_engine`, pack de concursante a4979fcf), con 97 descargas y sin likes. Su interes esta en la validacion reportada (error mediano de 0,19 mm en XY y 0,02 grados en yaw sobre 930 muestras) y en que ejemplifica el patron de "fixture de percepcion" para tareas de manipulacion precisa. No sirve como modelo general y su uso fuera de ese pipeline requiere adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabecera de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 segun safetensors (no fiable; ResNet-18 ronda 11 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

La red parte de una ResNet-18 inicializada con pesos ImageNet de torchvision (licencia BSD-3-Clause) y anade un cuello FPN para combinar caracteristicas multiescala. La cabecera de keypoints usa DSNT, que produce mapas de calor por keypoint y aplica soft-argmax para obtener coordenadas subpixel diferenciables, lo que explica la precision sub-milimetrica reportada. La entrada es de 480x270 y la salida son 10 keypoints que se retroproyectan sobre el plano superior de 115 mm para ajustar una pose rigida 2D (traslacion XY y yaw).

Los datos de entrenamiento son renders sinteticos generados por el motor `rc_engine` (pack de concursante a4979fcf) con `record_gt` de B35, cubriendo 31 tareas publicas mas `tasks_extra`, cuatro habitaciones y perfiles de evaluacion publicos y ampliados, incluyendo `real_cell`. No se documenta numero de tokens (no aplica), composicion exacta del dataset ni uso de RLHF/DPO (no aplica a un modelo de vision). El checkpoint publicado corresponde a la epoca 28. La validacion sobre semillas de entrenamiento reservadas reporta 930 de 930 fixtures encontrados (tasa 1,0), error XY mediano de 0,188 mm, p95 de 0,570 mm y maximo de 0,895 mm; error de yaw mediano de 0,022 grados, p95 de 0,158 grados y maximo de 0,208 grados; cero casos "confidently wrong".

## Capacidades

- Deteccion de 10 keypoints en la cara superior de un fixture: 3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque.
- Estimacion de pose rigida 2D (XY + yaw) por retroproyeccion sobre un plano de 115 mm.
- Procesamiento de imagenes de muneca de 480x270 pixeles.
- Salida con mapas de calor DSNT y coordenadas subpixel.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Localizacion de fixtures en celdas de montaje: el modelo estima la pose del utilaje a partir de una unica imagen de muneca, lo que permite al robot corregir la aproximacion antes de insertar piezas en los alojamientos hexagonales.
- Calibracion mano-ojo en laboratorio: al retroproyectar keypoints sobre un plano conocido de 115 mm, se puede verificar la matriz de calibracion camara-robot comparando la pose estimada con la ground truth.
- Deteccion de piezas en lineas de ensamblaje de pequena serie: con error mediano de 0,19 mm, es adecuado para tareas de insercion que toleren holguras de decimas de milimetro.
- Generacion de datos sinteticos de percepcion: el pipeline `rc_engine` con `record_gt` permite aumentar el dataset con nuevas habitaciones y perfiles de evaluacion para reentrenar el estimador.
- Validacion de pipelines de robotica en simulacion: el checkpoint sirve como referencia de "fixture de percepcion" para comparar contra versiones posteriores o contra metodos clasicos de vision.
- Control de calidad en celdas de ensamblaje: la tasa de fixtures encontrados (1,0 sobre 930 muestras) y la ausencia de casos "confidently wrong" permiten usarlo como gate de seguridad antes de mover el brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no es un modelo de lenguaje. La unica metrica publicada es la validacion interna sobre semillas reservadas:

| Metrica | Valor |
|---|---|
| Muestras de validacion | 930 |
| Fixtures encontrados | 930 (tasa 1,0) |
| Error XY mediano | 0,188 mm |
| Error XY p95 | 0,570 mm |
| Error XY maximo | 0,895 mm |
| Error yaw mediano | 0,022 grados |
| Error yaw p95 | 0,158 grados |
| Error yaw maximo | 0,208 grados |
| Casos "confidently wrong" | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una ResNet-18 con entrada 480x270; en FP16 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: inferencia directa con PyTorch/TorchScript; ONNX Runtime; TensorRT para latencia minima. No aplica vLLM, llama.cpp ni TGI (no es un LLM).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de la red, se espera del orden de milisegundos por imagen en GPU moderna, pero no se confirma con datos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (estimadores de pose de fixtures con ResNet-18 + DSNT). Como referencia cualitativa, los metodos clasicos de vision (deteccion de circulos con Hough, plantillas) no alcanzan la precision sub-milimetrica reportada, pero no se dispone de una comparativa cuantitativa publicada.

## Limitaciones y advertencias

- El recuento de parametros reportado por safetensors (49) es incoherente con la arquitectura descrita; no debe usarse para estimar requisitos de computo.
- Modelo altamente especializado: solo funciona con el fixture y la camara de muneca del pipeline `rc_engine`; no generaliza a otras piezas ni a otras configuraciones opticas sin reentrenamiento.
- La validacion se realizo sobre semillas de entrenamiento reservadas, no sobre datos reales de celda; el propio autor menciona `real_cell` en el entrenamiento, pero no se aportan metricas separadas para dominio real.
- Riesgo de alucinacion en el sentido de detecciones falsas: aunque la validacion reporta cero casos "confidently wrong", no se documenta comportamiento fuera de distribucion (iluminacion, oclusiones, cambios de fixture).
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero los renders de entrenamiento usan "SimReady Hardware" de projectsim (tambien CC BY 4.0) y el backbone viene de torchvision (BSD-3-Clause); hay que respetar ambas atribuciones.
- No hay informacion sobre sesgos, idiomas ni contexto porque no es un modelo de lenguaje.
- Para produccion: verificar la calibracion de la camara y el plano de 115 mm, ya que la retroproyeccion depende de ellos; un error de calibracion se propaga directamente al error de pose.

## Enlaces

- Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-settle213
- Dataset de renders de entrenamiento (SimReady Hardware): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (ResNet-18, BSD-3-Clause): no disponible como enlace directo en la informacion proporcionada
