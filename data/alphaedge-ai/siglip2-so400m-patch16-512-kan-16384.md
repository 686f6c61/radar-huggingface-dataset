# alphaedge-ai/siglip2-so400m-patch16-512-kan-16384

## Resumen

`siglip2-so400m-patch16-512-kan-16384` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens para optimizarlo en kannada, lo que disminuye el numero de parametros en un 24,29% (de 1.136.555.698 a 860.518.066) y el huella de memoria del repositorio a 3,4 GB.

La tarea principal es la clasificacion de imagenes zero-shot y el calculo de similitud imagen-texto mediante embeddings, con soporte de la libreria `sentence-transformers`. La relevancia practica reside en que permite desplegar un SigLIP 2 de tamano SO400M en entornos con restricciones de memoria para aplicaciones en kannada, manteniendo el comportamiento esperado del modelo original en ese idioma.

El recorte se realizo con el metodo de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los tokens a conservar. La licencia es Apache 2.0 y el modelo esta etiquetado con la region EU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje transformer de pares imagen-texto) |
| Parametros totales | 860.518.066 (original: 1.136.555.698) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | kannada (kn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,4 GB |
| Tamano de vocabulario | 16.384 tokens (original: 256.000; reduccion del 93,60%) |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2, un codificador vision-lenguaje de tipo transformer con emparejamiento imagen-texto entrenado con una funcion de perdida sigmoide (en lugar de softmax contrastivo) que permite manejar pares imagen-texto de forma independiente. El checkpoint base es `google/siglip2-so400m-patch16-512`, con parches de 16x16 y resolucion de entrada de 512 pixeles.

El proceso de trimming no reentrena el modelo: reduce el vocabulario del tokenizador y recorta las matrices de embedding correspondientes a los tokens eliminados. Los tokens conservados se seleccionaron minando 200.000 textos en kannada del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion completa del dataset de preentrenamiento ni si se aplico RLHF o DPO, ya que SigLIP 2 es un modelo de representacion y no un modelo generativo.

## Capacidades

- Clasificacion de imagenes zero-shot: dado un conjunto de etiquetas candidatas, el modelo devuelve probabilidades de pertenencia para cada etiqueta.
- Similitud imagen-texto: genera embeddings de imagen y de texto en un espacio comun para calcular similitudes coseno.
- Recuperacion multimodal: permite buscar imagenes a partir de descripciones textuales en kannada y viceversa.
- Representacion de imagenes para tareas downstream (clasificacion, deteccion de duplicados, clustering visual).
- Soporte de la libreria `sentence-transformers` y del pipeline `zero-shot-image-classification` de Transformers.
- Capacidad multilingue limitada: el modelo esta optimizado exclusivamente para kannada; el rendimiento en otros idiomas puede degradarse porque los tokens no usados en kannada fueron eliminados del vocabulario.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de imagenes en aplicaciones en kannada: el modelo puede etiquetar imagenes con categorias definidas en kannada sin necesidad de entrenamiento adicional, usando el pipeline `zero-shot-image-classification`.
- Moderacion de contenido visual: permite filtrar imagenes contra un conjunto de etiquetas candidatas (por ejemplo, contenido sensible) definidas en kannada, con un coste de memoria reducido respecto al modelo original.
- Busqueda semantica de imagenes en catalogo: generando embeddings de imagen y de texto en kannada, se puede construir un indice vectorial para recuperar imagenes a partir de consultas textuales.
- Organizacion de archivos fotograficos: clasificacion automatica de imagenes en carpetas tematicas etiquetadas en kannada, aprovechando la ventana de contexto visual de 512 pixeles por parche.
- Deteccion de duplicados o imagenes similares: el modelo genera embeddings de imagen que permiten calcular similitud coseno para agrupar imagenes visualmente parecidas.
- Etiquetado asistido en plataformas de comercio electronico: clasificacion de productos a partir de imagenes con categorias en kannada, reduciendo el coste de despliegue al usar el modelo recortado (3,4 GB frente a los ~4,5 GB del original).
- Integracion en pipelines de datos para investigacion en vision-lenguaje en kannada: el modelo sirve como extractor de caracteristicas para tareas downstream como deteccion, segmentacion o captioning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion (MMLU, ImageNet, COCO, etc.) ni comparaciones numericas con el modelo original; solo indica que el modelo recortado "deberia rendir de forma similar al original" en kannada, sin cuantificar la diferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de 860 millones de parametros en precision fp32 ocupa aproximadamente 3,4 GB de pesos; en fp16/bf16, unos 1,7 GB; en int8, unos 0,9 GB. A esto hay que sumar el coste de activaciones y del procesador de imagenes.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) en fp16, y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, en tarjetas con al menos 4-6 GB de VRAM en fp16 (estimacion basada en el tamano de pesos, no confirmada por el autor).
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y potencialmente `vLLM` o `TGI` si se soporta el modelo (no confirmado en la informacion disponible). No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-kan-16384 | 860.518.066 | 16.384 | kannada | Apache 2.0 | Hugging Face (27 descargas) |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingue | Apache 2.0 | Hugging Face |
| SigLIP 2 base (otras variantes) | no disponible | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo recortado reduce un 24,29% los parametros y un 93,60% el vocabulario respecto al original, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo entre ambas versiones.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para kannada; el rendimiento en otros idiomas puede degradarse significativamente porque los tokens no usados en kannada fueron eliminados del vocabulario.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas incorrectas cuando las categorias candidatas no se corresponden con el contenido visual.
- Sesgos: no se documentan sesgos especificos en la model card; al heredar el preentrenamiento de SigLIP 2, puede reflejar los sesgos de los datos de entrenamiento originales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minado.
- Caveat de produccion: el proceso de trimming no reentrena el modelo, por lo que la calidad en kannada depende de que los 200.000 textos usados para el minado sean representativos del dominio de aplicacion.
- No se han publicado benchmarks que confirmen el rendimiento real del modelo recortado frente al original.
- El modelo tiene muy pocas descargas (27) y 0 likes, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-kan-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
