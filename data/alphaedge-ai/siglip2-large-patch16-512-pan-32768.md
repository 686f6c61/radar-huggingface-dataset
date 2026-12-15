# alphaedge-ai/siglip2-large-patch16-512-pan-32768

## Resumen

`siglip2-large-patch16-512-pan-32768` es una version podada (trimmed) del modelo de vision-lenguaje `google/siglip2-large-patch16-512` de Google, publicada por `alphaedge-ai`. Se trata de un encoder SigLIP 2 orientado a tareas de clasificacion de imagenes zero-shot y similitud texto-imagen, en el que se ha reducido el vocabulario del tokenizador de 256.000 a 32.768 tokens para optimizarlo al idioma punyabi (codigo `pa`).

La poda reduce el numero de parametros de 882.313.218 a 653.723.650 (un 25,91% menos) y el tamano del repositorio a 5,2 GB, manteniendo la misma arquitectura ViT con patch de 16x16 y resolucion de 512x512 del modelo original. El modelo se distribuye en formato safetensors y es compatible con las librerias `transformers` y `sentence-transformers`.

Su relevancia radica en que permite desplegar un encoder multimodal de calidad en entornos con menos memoria y con un vocabulario especifico para punyabi, aunque a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados durante la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT con patch 16x16, resolucion 512x512) |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje, sin contexto textual extenso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | punyabi (pa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un encoder vision-lenguaje basado en Vision Transformer (ViT) con patch de 16x16 y resolucion de entrada de 512x512, entrenado con la funcion de perdida sigmoidea de SigLIP en lugar del contraste softmax clasico. El modelo original fue entrenado de forma multilingue con tecnicas mejoradas de comprension semantica, localizacion y caracteristicas densas, segun el paper de SigLIP 2 (arXiv:2502.14786).

Sobre esa base, `alphaedge-ai` aplico el metodo de trimming descrito en el blog de Hugging Face: se minaron 26.653 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en punyabi y se recorto el vocabulario del tokenizador de 256.000 a 32.768 tokens. Esto elimina el 87,20% de las entradas del vocabulario y reduce el numero de parametros en un 25,91%. No se dispone de informacion sobre reentrenamiento adicional, fine-tuning o ajuste con RLHF/DPO tras la poda.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar etiquetas candidatas en punyabi a una imagen y obtener puntuaciones de probabilidad.
- Similitud texto-imagen: genera embeddings de imagen y de texto para calcular similitudes coseno, util para busqueda y recuperacion multimodal.
- Comprension semantica de imagenes y localizacion de objetos (heredada de SigLIP 2, aunque no verificada tras la poda).
- Extraccion de caracteristicas densas de imagen.
- Soporte multilingue limitado al punyabi; el rendimiento en otros idiomas puede degradarse por la eliminacion de tokens.
- No se documenta soporte de tool calling, agentes, generacion de texto libre ni modos de razonamiento, al ser un encoder y no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en punyabi: etiquetar fotos de productos, documentos o escenas con categorias escritas en punyabi mediante zero-shot, sin necesidad de entrenar un clasificador especifico.
- Busqueda multimodal en punyabi: indexar un catalogo de imagenes y recuperarlas mediante consultas de texto en punyabi usando los embeddings de imagen y texto del modelo.
- Moderacion de contenido visual: asignar etiquetas candidatas en punyabi a imagenes subidas por usuarios para detectar categorias sensibles, aprovechando la reduccion de memoria del modelo podado.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones en punyabi para sugerir productos o contenidos relacionados.
- Accesibilidad y descripcion asistida: emparejar imagenes con etiquetas o descripciones breves en punyabi como paso previo a un sistema de narracion o catalogacion.
- Clasificacion en el borde (edge): el modelo reducido a 653 millones de parametros y 5,2 GB permite despliegues con menos VRAM que el original, adecuado para entornos con recursos limitados y foco en punyabi.
- Anotacion semiautomatica de datasets: generar etiquetas preliminares en punyabi para acelerar el etiquetado manual de conjuntos de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 653.723.650 parametros; en precision completa (fp32) requiere aproximadamente 2,6 GB solo de pesos, y en fp16/bf16 alrededor de 1,3 GB, mas memoria para activaciones y procesamiento de imagenes de 512x512.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPUs consumer como RTX 3090, RTX 4090 o superiores, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas de VRAM en fp16, aunque no se aportan mediciones oficiales.
- Opciones de despliegue: compatible con `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-pan-32768` | 653.723.650 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `google/siglip2-large-patch16-512` | 882.313.218 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo podado reduce un 25,91% los parametros y un 87,20% el vocabulario respecto al original de Google, a cambio de perder cobertura multilingue fuera del punyabi. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens no frecuentes en punyabi, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que verifiquen que el rendimiento en punyabi se mantenga respecto al modelo original.
- Riesgo de sesgos heredados del modelo base y de los datos de mineria (`lbourdois/fineweb-2-trimming`).
- Al ser un encoder y no un modelo generativo, no produce texto libre ni razonamiento; su uso se limita a clasificacion y similitud.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de mineria.
- No se documentan requisitos de hardware ni latencias oficiales, por lo que las estimaciones de despliegue deben validarse en el entorno de produccion.
- El modelo tiene pocas descargas (27) y ningun like en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-pan-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
