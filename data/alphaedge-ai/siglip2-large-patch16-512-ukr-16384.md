# alphaedge-ai/siglip2-large-patch16-512-ukr-16384

## Resumen

`siglip2-large-patch16-512-ukr-16384` es un encoder vision-lenguaje de tipo SigLIP 2 desarrollado por `alphaedge-ai` a partir de `google/siglip2-large-patch16-512`. Su particularidad es que aplica la tecnica de *trimming* de vocabulario para el idioma ucraniano: reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens, lo que elimina un 93,60 % de las entradas del vocabulario y reduce el numero de parametros del modelo de 882.313.218 a 636.946.434 (un 27,81 % menos). El resultado es un modelo mas ligero en memoria, pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen en ucraniano.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con `sentence-transformers` y `transformers`. Por su tarea (zero-shot-image-classification) y su arquitectura, no es un modelo generativo de texto, sino un encoder de doble torre que proyecta imagenes y textos a un espacio vectorial comun. Es relevante para quienes despliegan busqueda multimodal o etiquetado de imagenes en ucraniano con restricciones de memoria, ya que mantiene el comportamiento del modelo original con una huella notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje de doble torre, transformer) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion no especificada) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-large-patch16-512`, un encoder de doble torre con parches de 16x16 y resolucion de entrada de 512. SigLIP 2 introduce mejoras sobre SigLIP original en comprension semantica, localizacion y rasgos densos, segun el paper arXiv:2502.14786. La modificacion aplicada aqui es exclusivamente de vocabulario: se redujo el tokenizador de 256.000 a 16.384 tokens mediante *trimming*, una tecnica que elimina los tokens menos relevantes para el idioma objetivo.

El proceso de seleccion de tokens se realizo con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al ucraniano. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal, ya que el modelo no es generativo.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna etiquetas candidatas en ucraniano a una imagen sin reentrenamiento.
- Similitud texto-imagen: genera embeddings de imagenes y textos en un espacio comun para busqueda y recuperacion.
- Recuperacion multimodal (image-text retrieval) mediante similitud coseno entre embeddings.
- Procesamiento de imagenes a resolucion 512 con parches de 16x16.
- Soporte de la libreria `sentence-transformers` para codificacion por lotes.
- Integracion con el pipeline `zero-shot-image-classification` de `transformers`.
- Capacidad multilingue limitada: el modelo esta optimizado para ucraniano y puede degradarse en otros idiomas.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Etiquetado automatico de imagenes en ucraniano: clasificar fotos de un catalogo o archivo con etiquetas candidatas definidas por el usuario, sin necesidad de un modelo entrenado especificamente para esas clases.
- Busqueda visual en ucraniano: indexar imagenes como embeddings y recuperarlas mediante consultas de texto en ucraniano usando similitud coseno.
- Moderacion de contenido visual: filtrar imagenes frente a categorias candidatas en ucraniano con un modelo de menor huella de memoria que el original.
- Organizacion de bibliotecas multimedia: agrupar imagenes por similitud semantica con descripciones en ucraniano.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones de producto en ucraniano para sugerir articulos relacionados.
- Clasificacion en entornos con memoria limitada: desplegar el modelo en GPUs de gama media o en CPU gracias a la reduccion del 27,81 % de parametros respecto al original.
- Anotacion asistida de datasets: preetiquetar imagenes en ucraniano para acelerar la revision humana en proyectos de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 636.946.434 parametros en fp32 se situaria en torno a 2,5 GB de pesos, y en fp16 alrededor de 1,3 GB, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-ukr-16384` | 636.946.434 | 16.384 | ucraniano | apache-2.0 | zero-shot-image-classification |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | multilingue | no disponible en la informacion | zero-shot-image-classification |
| Otros modelos SigLIP 2 trimmed | no disponible | no disponible | no disponible | no disponible | zero-shot-image-classification |

## Limitaciones y advertencias

- El modelo esta optimizado para ucraniano; el autor advierte de que puede rendir mal en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en etiquetas fuera de dominio.
- No se han publicado benchmarks que confirmen el rendimiento frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/siglip2-large-patch16-512`.
- El proceso de trimming puede degradar el rendimiento en tareas que requieran tokens eliminados del vocabulario.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas.
- El modelo no es generativo: no debe usarse para tareas de generacion de texto, agentes o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-ukr-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
