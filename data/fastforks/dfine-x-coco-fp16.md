# fastforks/dfine-x-coco-fp16

## Resumen

dfine-x-coco-fp16 es una conversión a float16 de los pesos del modelo de detección de objetos D-FINE-X (variante xlarge) entrenado sobre COCO 2017, publicado por el colectivo ustc-community en Hugging Face. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo checkpoint de D-FINE, con los mismos nombres de claves y formas de tensor, pero con los pesos de coma flotante almacenados en media precisión. El autor de la conversión es fastforks, un proyecto de utilidades de carga de pesos que no tiene relación con los autores originales del modelo.

D-FINE (Fine-grained Distribution Refinement) se presentó en ICLR 2025 por Peng et al. y redefine la tarea de regresión de los DETR: en lugar de predecir directamente las coordenadas de las cajas, el modelo refina iterativamente una distribución de probabilidad sobre los desplazamientos de las cajas, lo que mejora la localización y acelera la convergencia. La arquitectura combina un backbone convolucional HGNetv2 (preentrenado en ImageNet con PaddlePaddle) con un decoder tipo transformer.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes, y el propio autor indica que fastforks todavía no usa estos pesos por defecto. Su interés práctico es reducir a la mitad el espacio en disco (de 251,6 MB a 126,5 MB) y el ancho de banda de carga para quien ya utilice el ecosistema fastforks, manteniendo el modelo en float32 donde la conversión introduciría error apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-X: backbone convolucional HGNetv2 + decoder transformer DETR con refinamiento de distribucion (fine-grained distribution refinement) |
| Parametros totales | no disponible (pesos float16 de 126,5 MB; el checkpoint float32 original ocupa 251,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos, no generativo) |
| Tipos de cuantizacion | float16 (329 de 1373 tensores float en fp16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`dfine-xlarge-coco-fp16.safetensors`, 126 548 536 bytes, SHA-256 `c28cc572ebc9c0e2dd5c2fcc0d16a463ca18ac990cf22db61aebcc56dd13ea93`) |

## Arquitectura y entrenamiento

El modelo subyacente es D-FINE-X, un detector de objetos de la familia DETR. Su innovación principal es el *fine-grained distribution refinement*: el decoder predice distribuciones de probabilidad sobre los cuatro bordes de cada caja y las refina en varias etapas, en lugar de regresar coordenadas absolutas de forma directa. Esto reduce el ruido de la regresión y acelera el entrenamiento. El backbone es HGNetv2, una red convolucional ligera preentrenada en ImageNet con PaddlePaddle (licencia Apache-2.0).

Los pesos originales se entrenaron sobre COCO 2017 train; el autor de la conversión especifica que se trata de los checkpoints `-coco` y no de los `obj2coco`, es decir, sin datos de Objects365. No se dispone de información sobre el número de tokens o imágenes vistas, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales más allá de lo publicado en el paper de ICLR 2025.

La conversión a float16 es puramente numérica y determinista: cada valor fp16 es el redondeo del fp32 original. Se conservan en float32 444 tensores por nombre (estadísticas de normalización, embeddings de posición y de token), 600 tensores de 0 y 1 dimensiones (sesgos, afines de normalización, escalas) y cualquier matriz que float16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo superior a 1e-3; en este fichero, ninguno). Los nombres de claves, las formas y los tensores enteros no cambian.

## Capacidades

- Detección de objetos en imágenes: devuelve cajas delimitadoras y etiquetas de clase para las 80 categorías de COCO.
- Localización de alta precisión gracias al esquema de refinamiento de distribuciones del decoder.
- Inferencia en dos modos dentro de fastforks: `portable` y `kernels`, ambos verificados con el fichero convertido.
- Carga como safetensors estándar mediante `load_state_dict`, que convierte los tensores fp16 al dtype del modelo original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo de razonamiento (thinking), visión-lenguaje, audio ni otras modalidades.

## Casos de uso

- Detección de objetos en pipelines de visión por computador: el modelo identifica y localiza las 80 clases de COCO en imágenes, adecuado para tareas de etiquetado automático o preanotación de datasets.
- Sistemas de videovigilancia y conteo: al ser un detector DETR con decoder transformer, maneja escenas con múltiples objetos sin necesidad de supresión no máxima agresiva, lo que simplifica el postprocesado en tiempo real.
- Automoción y análisis de escenas urbanas: detección de peatones, vehículos y señales de tráfico dentro de las clases de COCO, útil como componente de percepción en prototipos.
- Moderación de contenido visual: localización de personas, objetos y elementos relevantes en imágenes subidas por usuarios antes de aplicar políticas de contenido.
- Robótica y manipulación: detección de objetos sobre superficies de trabajo para tareas de agarre, donde la precisión de las cajas importa más que la velocidad bruta.
- Despliegue con requisitos de memoria ajustados: la versión fp16 reduce el peso del checkpoint a la mitad, lo que facilita su distribución en entornos con ancho de banda limitado o su inclusión en imágenes de contenedor pequeñas.
- Evaluación comparativa de precisión numérica: sirve como referencia para medir el impacto de la cuantización fp16 en un detector DETR, con métricas de error de cajas ya publicadas por el autor.

## Benchmarks y rendimiento

El autor no publica métricas estándar de detección (AP, AP50, AP75) para este fichero. Lo que sí incluye es una verificación numérica del error de las coordenadas de caja frente a la salida de referencia del modelo original, ejecutada en una RTX 5060 Ti con torch 2.14.1+cu130 el 7 de diciembre de 2026:

| Modo | Este fichero (media / max error, px) | Original float32 (media / max error, px) | Cota | Este fichero vs original (media / max) | Resultado |
|---|---|---|---|---|---|
| portable | 0,0344 / 0,0863 | 0,0527 / 0,119 | 0,2 / 1 | 0,0381 / 0,115 | PASS |
| kernels | 0,0407 / 0,105 | 0,0453 / 0,0833 | 0,2 / 1 | 0,0213 / 0,0464 | PASS |

No se han publicado resultados de benchmarks estándar (COCO AP) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 126,5 MB en fp16 y 251,6 MB en fp32, por lo que el modelo cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre, incluyendo las integradas modernas.
- GPU recomendadas: el autor verificó la conversión en una RTX 5060 Ti. Cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente; también A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas de los últimos años y en muchas iGPU.
- Opciones de despliegue: el camino documentado es `fastforks.detection.load("dfine-x-coco", weights=path)`. Como safetensors estándar, también puede cargarse con `load_state_dict` en el modelo de los autores. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles. El autor solo reporta que la verificación se ejecutó en una RTX 5060 Ti, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfine-x-coco-fp16 (este) | no disponible (126,5 MB fp16) | Imagen; 80 clases COCO | Error de cajas verificado frente a fp32 (ver tabla) | Apache-2.0 | Hugging Face, 0 descargas |
| ustc-community/dfine-xlarge-coco | no disponible (251,6 MB fp32) | Imagen; 80 clases COCO | Referencia original | Apache-2.0 | Hugging Face |
| D-FINE variantes S/M/L | no disponible | Imagen; 80 clases COCO | No disponible en esta ficha | Apache-2.0 | Hugging Face, GitHub |

Las alternativas de la misma categoría (otros detectores DETR como RT-DETR o DEIM) no se detallan aquí porque no se dispone de datos verificados en la información proporcionada. La comparación más directa es con el checkpoint float32 del que deriva, que ofrece idéntica arquitectura y licencia con el doble de tamaño en disco.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; cualquier objeto fuera de ese vocabulario no se reconocerá.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural.
- Riesgo de alucinación en el sentido de falsos positivos y cajas mal localizadas en escenas con oclusión, objetos pequeños o clases poco representadas en COCO.
- La conversión a fp16 introduce un error numérico pequeño pero medible en las coordenadas de caja (hasta 0,105 px de máximo en modo kernels frente a la referencia); para aplicaciones que exijan precisión subpíxel estricta, conviene usar el checkpoint float32.
- El autor advierte de que fastforks no utiliza este repositorio por defecto: la model card de `dfine-x-coco` sigue apuntando al fichero float32 original, por lo que hay que descargar y cargar los pesos manualmente.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 7 de diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales (Peng et al.); la conversión es de los mantenedores de fastforks.
- Los datos de entrenamiento (COCO 2017 train e ImageNet para el backbone) se indican a título informativo y no forman parte de los términos de licencia de los pesos.
- No se dispone de información sobre sesgos demográficos o geográficos del detector; como todo modelo entrenado en COCO, hereda los sesgos de ese dataset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/dfine-x-coco-fp16
- Modelo base: https://huggingface.co/ustc-community/dfine-xlarge-coco
- Revisión concreta del modelo base: https://huggingface.co/ustc-community/dfine-xlarge-coco/tree/ea4f6be7350bbe3c199ec6febc74168346cb5a68
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Código de D-FINE: https://github.com/Peterande/D-FINE
- Licencia de D-FINE: https://github.com/Peterande/D-FINE/blob/master/LICENSE
