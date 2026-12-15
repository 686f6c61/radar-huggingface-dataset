# alphaedge-ai/siglip2-so400m-patch16-512-kaz-16384

## Resumen

`siglip2-so400m-patch16-512-kaz-16384` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por alphaedge-ai. El modelo conserva la arquitectura SigLIP 2 original pero reduce el vocabulario de 256.000 a 16.384 tokens para optimizarlo en kazajo (codigo de idioma `kk`), lo que se traduce en un 24,29% menos de parametros (860,5 millones frente a 1.136,5 millones) y una huella de memoria notablemente menor.

El recorte se realizo con el metodo de trimming documentado por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para seleccionar los tokens mas frecuentes en kazajo. El resultado es un modelo de clasificacion de imagenes zero-shot y de similitud texto-imagen que deberia comportarse de forma similar al original en kazajo, pero que pierde capacidad en otros idiomas porque los tokens poco frecuentes en kazajo se han eliminado del vocabulario.

Es relevante para despliegues en produccion con restricciones de memoria o de latencia en entornos de habla kazaja, y como ejemplo practico de como el trimming de vocabulario permite adaptar codificadores multilingues grandes a un idioma concreto sin reentrenar desde cero. El modelo se distribuye bajo licencia Apache 2.0 y esta integrado en las librerias `transformers` y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje basado en transformer, patch size 16, resolucion 512) |
| Parametros totales | 860.518.066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | kazajo (`kk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.4 GB |
| Vocabulario | 16.384 tokens (reduccion del 93,60% frente a los 256.000 del original) |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un codificador de imagenes y un codificador de texto entrenados de forma conjunta con una funcion de perdida sigmoidea (sigmoide contrastiva) en lugar de softmax, lo que permite escalar el entrenamiento a lotes mas grandes y mejorar la calidad de los embeddings. El modelo base `so400m-patch16-512` corresponde a la variante de 400 millones de parametros con parches de 16x16 y resolucion de entrada de 512 pixeles.

La innovacion principal de esta version es el trimming de vocabulario: en lugar de reentrenar el modelo, se eliminan los tokens del vocabulario original que no son frecuentes en kazajo, reduciendo el vocabulario de 256.000 a 16.384 tokens. Para seleccionar los tokens se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se documenta en la informacion disponible si hubo ajuste fino adicional tras el recorte, ni detalles sobre el dataset de entrenamiento original de SigLIP 2, ni si se aplicaron tecnicas como RLHF o DPO (no aplicables a un modelo de embeddings).

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar etiquetas candidatas en kazajo a una imagen sin entrenamiento previo.
- Similitud texto-imagen: genera embeddings de imagenes y de textos en un espacio compartido, util para busqueda y recuperacion multimodal.
- Codificacion de imagenes: extraccion de representaciones vectoriales de imagenes para tareas de recuperacion, clustering o deteccion de duplicados.
- Codificacion de textos en kazajo: representaciones vectoriales de descripciones y etiquetas en kazajo.
- Capacidad multilingue limitada: el vocabulario reducido esta optimizado para kazajo, por lo que el rendimiento en otros idiomas puede degradarse.
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de vision generativo ni de salida de texto libre; solo produce embeddings y puntuaciones de similitud.

## Casos de uso

- Clasificacion automatica de imagenes en kazajo: en un catalogo de productos o un archivo fotografico, el modelo puede asignar etiquetas candidatas escritas en kazajo a cada imagen sin necesidad de entrenar un clasificador especifico, gracias a su pipeline de zero-shot-image-classification.
- Busqueda multimodal en kazajo: indexar imagenes mediante embeddings y permitir consultas en texto kazajo para recuperar imagenes relevantes, usando la similitud texto-imagen del modelo.
- Moderacion de contenido visual: clasificar imagenes en categorias definidas en kazajo (por ejemplo, contenido sensible) en plataformas dirigidas a usuarios kazajos, con un coste de memoria reducido frente al modelo original.
- Organizacion de archivos y bibliotecas de imagenes: agrupar y etiquetar automaticamente imagenes por similitud semantica en entornos donde el idioma de trabajo es el kazajo.
- Deteccion de duplicados y near-duplicates: comparar embeddings de imagenes para identificar copias o imagenes muy similares en grandes conjuntos de datos.
- Despliegue en entornos con memoria limitada: al tener un 24,29% menos de parametros que el original, es adecuado para servir en GPUs de gama media o en entornos con restricciones de VRAM donde el modelo completo no cabria con holgura.
- Investigacion en adaptacion de modelos multilingues: sirve como referencia para estudiar el impacto del trimming de vocabulario en un idioma concreto frente al modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con 860,5 millones de parametros en precision FP32 se requeririan aproximadamente 3,4 GB solo para pesos; en FP16/BF16, unos 1,7 GB; en cuantizacion de 8 bits, alrededor de 0,9 GB. Estas cifras son estimaciones basadas en el numero de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es manejable en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) y en GPUs de datacenter como A100 o H100, aunque no hay recomendaciones oficiales.
- Cabe en consumer GPU: si, segun las estimaciones de VRAM anteriores, cabe en GPUs consumer con al menos 4 GB de VRAM en FP16/BF16, aunque no se confirma en la documentacion.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification) y `sentence-transformers` (codificacion de imagenes y textos). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de embeddings de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-kaz-16384` | 860,5 M | 16.384 | kazajo | Apache 2.0 | Version trimmed para kazajo |
| `google/siglip2-so400m-patch16-512` | 1.136,5 M | 256.000 | multilingue | Apache 2.0 | Modelo base original |
| Otras variantes trimmed de SigLIP 2 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa se limita al modelo base original, del que esta version deriva. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del kazajo: al eliminar tokens poco frecuentes en kazajo, el modelo puede comportarse peor en otros idiomas, incluido el espanol.
- No es un modelo generativo: no puede generar texto, responder preguntas ni ejecutar tareas de razonamiento o agentes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las puntuaciones de similitud y las clasificaciones zero-shot pueden ser erroneas si las etiquetas candidatas no estan bien formuladas en kazajo.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero el modelo hereda los sesgos del modelo base y del dataset de mineria utilizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de mineria.
- Caveat para produccion: el modelo no ha sido evaluado en benchmarks publicados en la informacion disponible, por lo que su rendimiento real en kazajo frente al original no esta cuantificado.
- Vocabulario reducido: cualquier texto fuera del vocabulario de 16.384 tokens se tokenizara de forma suboptima, lo que puede afectar a la calidad de los embeddings de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-kaz-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
