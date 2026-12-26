# Lopinx2/geograph-dinov2-s14

## Resumen
GeoGraph DINOv2 ViT-S/14 es un adaptador LoRA que convierte el backbone DINOv2 ViT-S/14 (timm) en un extractor de correspondencias densas entre imágenes, con el objetivo de estimar la posición de cámara a partir de varias fotos de una misma escena. Lo desarrolla el usuario Lopinx2 y se publica bajo licencia MIT. El modelo no se entrena para clasificar ni para describir imágenes, sino para localizar el mismo punto en vistas distintas y emitir, por celda de una rejilla 48x48, un descriptor unitario de 128 dimensiones junto a una confianza de emparejamiento.

La relevancia es acotada: es un experimento de código abierto e independiente, con 1000 pasos de entrenamiento sobre escenas sintéticas de cuatro vistas, publicado con pesos en formato `adapter.safetensors` y código de carga no público. No funciona directamente con `transformers` ni con `peft`, lo que limita su adopción inmediata. Su interés técnico está en la pérdida utilizada (combinación de correspondencias verdaderas con el error de pose de las cuatro cámaras, propagado a través de un solver de grafo de cámaras diferenciable) y en su evaluación sobre escenas sintéticas con profundidad exacta.

El backbone tiene 21,4 M de parámetros (ViT-S/14), y el modelo base se mantiene congelado en sus cinco primeros bloques; los bloques 10 y superiores no se usan. La entrada son imágenes RGB de 336x336 px normalizadas con media y desviación típica de ImageNet.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/14 (DINOv2, timm) congelado en 5 bloques + LoRA rango 8 en atención de bloques 6-9 + layer norm + cabeza convolucional |
| Parametros totales | Backbone ViT-S/14: 21,4 M (dato del modelo base, no indicado en la model card); parámetros del adaptador: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 336x336 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión sin salida textual) |
| Licencia | MIT (adaptador); pesos del backbone Apache-2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`), librería pytorch |

## Arquitectura y entrenamiento
El modelo parte de DINOv2 ViT-S/14 con resolución de ajuste 142 y lo adapta mediante LoRA de rango 8 aplicado a las capas de atención de los bloques 6 a 9. Los cinco primeros bloques permanecen congelados y los bloques posteriores al 9 no se utilizan, de modo que la representación se forma con un prefijo reducido del ViT. Sobre esa representación se añade una layer norm y una pequeña cabeza convolucional que proyecta la salida a una rejilla 48x48 con un descriptor unitario de 128 dimensiones y una confianza de emparejamiento por celda.

El entrenamiento consta de 1000 pasos sobre escenas generadas por ordenador, cada una con cuatro vistas. La función de pérdida combina los emparejamientos verdaderos entre vistas con el error de pose de las cuatro cámaras, y este último se propaga hacia atrás mediante un solver de grafo de cámaras diferenciable. No se indica el número de tokens, la composición detallada del dataset ni el uso de RLHF o DPO, que en este dominio no aplican. La model card indica que el código que carga el adaptador aún no es público, por lo que el archivo no es usable directamente con `transformers` o `peft`.

## Capacidades
- Extracción de descriptores densos por celda: salida de rejilla 48x48 con vector unitario de 128 dimensiones por celda.
- Emparejamiento de imágenes (image matching): localización del mismo punto en varias fotos de una escena.
- Estimación de confianza de emparejamiento por celda de la rejilla.
- Soporte de estimación de pose de cámara a partir de correspondencias, con precisión dependiente de la profundidad disponible.
- Extracción de características de imagen mediante el backbone DINOv2 ViT-S/14 adaptado.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, capacidades de agente ni salida multimodal textual.
- Entrada fija de RGB a 336x336 px con normalización ImageNet.

## Casos de uso
- Reconstrucción de escenas con Structure from Motion: las correspondencias densas y su confianza por celda alimentan un pipeline SfM para triangular puntos de la escena y estimar poses de cámara; el modelo está entrenado precisamente para emparejar vistas de una misma escena.
- Registro de nubes de puntos o mallas capturadas desde varios puntos de vista: los descriptores 48x48 sirven para establecer correspondencias iniciales entre imágenes y luego transferirlas a geometría 3D, siempre que se disponga de profundidad razonablemente precisa.
- Generación de datos de entrenamiento para otros modelos de correspondencia: al ser un adaptador MIT sobre un backbone público, puede servir como docente o como punto de partida en un pipeline de destilación sobre escenas sintéticas con verdad fundamental de pose.
- Validación de pipelines de fotogrametría en entornos simulados: la salida de confianza por celda permite analizar qué regiones de la imagen aportan emparejamientos fiables antes de pasar al solver de pose.
- Prototipos de localización visual en interiores generados por ordenador: con una base de datos de vistas sintéticas con profundidad conocida, el modelo puede alimentar una etapa de estimación de pose relativa entre la imagen de consulta y las vistas de referencia.
- Investigación en aprendizaje con supervisión geométrica diferenciable: el modelo y la pérdida descrita sirven de base reproducible para estudiar la retropropagación del error de pose a través de un solver de grafo de cámaras, aunque el código de carga no está publicado.
- Fine-tuning sobre dominios sintéticos propios: el adaptador LoRA de rango 8 y bajo coste de entrenamiento (1000 pasos) permite readaptarlo a escenas generadas con otras distribuciones de cámara y textura.

## Benchmarks y rendimiento
Evaluación sobre 100 escenas sintéticas de test no usadas en entrenamiento, resolviendo las poses con la profundidad exacta de la simulación.

| Medida | Este modelo | Media ± desviación de tres entrenamientos |
|---|---|---|
| Correspondencias correctas (dentro de 7 px) | 66,5 % | 66,5 ± 0,1 % |
| Pares de cámaras dentro de 1° y 2 cm | 74,8 % | 73,6 ± 1,2 % |

La model card advierte de que esta publicación corresponde a la primera de las tres ejecuciones y se eligió por ese motivo, no por su puntuación, por lo que debe esperarse un rendimiento cercano a la media. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Para referencia, un ViT-S/14 con entrada de 336x336 px en fp32 ocupa del orden de cientos de MB de pesos y una fracción de GB de activaciones; el adaptador LoRA añade una cantidad marginal.
- GPU recomendadas: no especificadas. Cualquier GPU con más de 2 GB de VRAM debería poder ejecutar el backbone ViT-S/14 a 336x336 px en fp32.
- GPU de consumo: cabe en tarjetas de gama media y baja (por ejemplo, series GTX 16xx o RTX 30xx/40xx con 4 GB o más), con la salvedad de que el código de carga no es público y no se publica una medición de memoria real.
- Opciones de despliegue: no hay soporte directo de `transformers` ni de `peft` según la model card; vLLM, llama.cpp, Ollama y TGI no aplican a un modelo de visión de este tipo. La única vía documentada es cargar `adapter.safetensors` junto con `config.json` mediante código propio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto / entrada | Emparejamiento y pose | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoGraph DINOv2 ViT-S/14 | Backbone 21,4 M + adaptador (tamaño no disponible) | Imagen 336x336 px, salida 48x48x128 | 66,5 % de correspondencias correctas a 7 px; 74,8 % de pares de cámara a 1° y 2 cm (sintético) | MIT (adaptador), Apache-2.0 (backbone) | Pesos en `adapter.safetensors`, sin código de carga público |
| DINOv2 ViT-S/14 (timm/vit_small_patch14_dinov2.lvd142m) | 21,4 M | Entrada variable, ajuste a 142 px | Extracción de características genérica; la model card indica que en fotos reales este adaptador encuentra más correspondencias correctas que el base sin adaptar | Apache-2.0 | Ampliamente disponible en timm y Hugging Face |
| Otros métodos de emparejamiento local (SuperPoint, LightGlue, LoFTR) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

## Limitaciones y advertencias
- En fotos reales el modelo encuentra más correspondencias correctas que el backbone sin entrenar, pero las poses de cámara no son claramente mejores; subestima el desplazamiento de la cámara.
- La estimación de pose requiere profundidad y pierde gran parte de su precisión cuando esta se desvía unos pocos puntos porcentuales.
- Entrenado exclusivamente a 336 px y sobre escenas sintéticas; se desconoce su comportamiento con otras resoluciones o dominios fotográficos.
- El código que carga el adaptador no es público, por lo que el archivo no funciona directamente con `transformers` ni con `peft` sin implementar la integración.
- Las métricas publicadas corresponden a la primera de tres ejecuciones, elegida por orden y no por puntuación; el rendimiento esperado es el de la media.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe riesgo de correspondencias falsas; el modelo emite una confianza por celda que conviene umbralizar.
- Restricciones de licencia: el adaptador es MIT, pero los pesos del backbone DINOv2 conservan su licencia Apache-2.0 y no se incluyen en el repositorio.
- Para producción: el repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta; conviene tratarlo como un experimento reproducible más que como un componente listo para desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lopinx2/geograph-dinov2-s14
- Sitio web con ejemplos almacenados: https://yasssssssserrr.github.io/geograph/
- Modelo base: https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m
