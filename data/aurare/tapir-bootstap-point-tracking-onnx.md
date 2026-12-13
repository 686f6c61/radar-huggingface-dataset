# aurare/tapir-bootstap-point-tracking-onnx

## Resumen

BootsTAPIR es un modelo de seguimiento de puntos (point tracking) en vídeo desarrollado originalmente por Google DeepMind dentro del proyecto TapNet. Esta ficha describe una conversión comunitaria publicada por el usuario aurare, que exporta el checkpoint BootsTAPIR a formato ONNX en precisión fp16 con el objetivo explícito de ejecutarlo en el navegador mediante onnxruntime-web y WebGPU. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador especializado en estimar la trayectoria de puntos concretos a lo largo de una secuencia de fotogramas.

La conversión está especializada y limitada: acepta un único punto de consulta y exactamente 24 fotogramas de 256×256 píxeles. Para lograr la compatibilidad con el runtime web, el autor reescribió operaciones como el grid sampling, el pooling 3D y los slices inversos usando operadores estándar, manteniendo supuestamente los mismos resultados, y almacenó los pesos en coma flotante de 16 bits. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0, heredada del proyecto original.

Su relevancia es acotada pero concreta: permite llevar seguimiento de puntos denso a aplicaciones web sin backend, algo útil para demos interactivas, edición de vídeo ligera o prototipos de investigación que necesiten inferencia en cliente. No hay información sobre descargas, idiomas ni pipeline declarado, lo que sugiere un artefacto experimental de uso muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para point tracking, derivado de TapNet/BootsTAPIR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 24 fotogramas de 256×256 |
| Tipos de cuantizacion | fp16 (pesos en coma flotante de 16 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información proporcionada. La model card indica únicamente que se trata de una conversión del checkpoint BootsTAPIR de google-deepmind/tapnet, un proyecto de seguimiento de puntos en vídeo. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste supervisado o refuerzo, ya que estos conceptos no aplican directamente a este tipo de modelo.

La innovación técnica documentada es la adaptación para ejecución web: exportación a ONNX para un único punto de consulta y 24 imágenes de 256×256, reescritura del grid sampling, el pooling 3D y los slices inversos con operadores planos (preservando resultados según el autor) y almacenamiento de pesos en fp16. Las entradas son `video` [1,24,256,256,3] y `ref` [1,1,256,256,3] con valores en el rango -1..1, y `point` [1,1,3] con coordenadas (0, y, x) sobre la imagen de referencia de 256×256. Las salidas son `tracks` [24,2] con coordenadas (x, y) y `visible` [24] con valores entre 0 y 1.

## Capacidades

- Seguimiento de un único punto de consulta a lo largo de una secuencia fija de 24 fotogramas.
- Estimación de visibilidad por fotograma mediante la salida `visible` (0..1), útil para detectar oclusiones.
- Ejecución en navegador con onnxruntime-web y WebGPU, sin necesidad de servidor.
- Procesamiento de vídeo de resolución fija 256×256 y ventana temporal fija de 24 imágenes.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del point tracking.

## Casos de uso

- Demos interactivas en navegador: permite seleccionar un punto en un fotograma de referencia y visualizar su trayectoria en 24 fotogramas directamente en el cliente con WebGPU, sin infraestructura de backend.
- Edición de vídeo ligera: seguimiento de un objeto o rasgo concreto (por ejemplo, una marca o un rostro) para aplicar efectos o correcciones fotograma a fotograma en clips cortos de 256×256.
- Prototipado de investigación: validación rápida de algoritmos de seguimiento de puntos en entornos web antes de escalar a implementaciones nativas con TapNet completo.
- Herramientas educativas: visualización del comportamiento de un tracker de puntos en tiempo real dentro de un cuaderno o página web interactiva.
- Análisis de movimiento en clips cortos: estimación de desplazamiento de un punto de interés en secuencias de 24 imágenes para estudios preliminares de cinemática o biomecánica a baja resolución.
- Pruebas de integración de ONNX Runtime Web: referencia práctica para desarrolladores que quieran evaluar el rendimiento de modelos de visión en WebGPU con un caso de uso acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB y los pesos están en fp16, por lo que la huella de memoria es reducida y compatible con GPUs integradas o discretas de gama baja.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (por ejemplo, integradas de Intel/AMD recientes o discretas NVIDIA/AMD); no se especifican modelos concretos como A100 o H100 porque el objetivo es ejecución en cliente.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs de consumo con WebGPU, dado el tamaño reducido del modelo y la resolución fija de 256×256.
- Opciones de despliegue: onnxruntime-web con WebGPU (objetivo principal); también podría ejecutarse con otros runtimes compatibles con ONNX, aunque no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| BootsTAPIR ONNX (esta ficha) | Point tracking, conversión ONNX fp16 | 24 fotogramas de 256×256, 1 punto | Apache 2.0 | Hugging Face (aurare) |
| google-deepmind/tapnet (BootsTAPIR original) | Point tracking, checkpoint original | Configurable, múltiples puntos | Apache 2.0 | GitHub DeepMind |
| Otros trackers de puntos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo realiza seguimiento de un único punto en 24 fotogramas de 256×256; no admite otras resoluciones ni ventanas temporales sin reexportar.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir trayectorias erróneas o visibilidades incorrectas en oclusiones o movimientos rápidos.
- Sesgos conocidos: no documentados; al derivar de un checkpoint de DeepMind, podría heredar sesgos del dataset original de entrenamiento, no especificado aquí.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del proyecto TapNet original y citar adecuadamente a DeepMind.
- Conversión comunitaria con 0 descargas y 0 likes: no hay validación externa de que los resultados coincidan exactamente con el modelo original, pese a la afirmación del autor.
- Sin información sobre idiomas, pipeline ni métricas de calidad; uso en producción desaconsejado sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/aurare/tapir-bootstap-point-tracking-onnx
- Repositorio original TapNet: https://github.com/google-deepmind/tapnet
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
