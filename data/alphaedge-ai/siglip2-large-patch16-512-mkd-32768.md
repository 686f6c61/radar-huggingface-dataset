# alphaedge-ai/siglip2-large-patch16-512-mkd-32768

## Resumen

`siglip2-large-patch16-512-mkd-32768` es una version podada (trimmed) del modelo de vision-lenguaje `google/siglip2-large-patch16-512`, publicada por el usuario `alphaedge-ai`. Se trata de un encoder SigLIP 2 de tipo dual (imagen y texto) orientado a tareas de clasificacion zero-shot de imagenes y similitud texto-imagen, cuyo vocabulario ha sido reducido de 256.000 a 32.768 tokens para optimizarlo en macedonio (codigo de idioma `mk`).

La poda reduce el numero de parametros un 25,91% (de 882.313.218 a 653.723.650) y el vocabulario un 87,20%, lo que disminuye la huella de memoria y el tamano del repositorio (2,6 GB en safetensors). El modelo se distribuye con licencia Apache 2.0 y se integra en el ecosistema `sentence-transformers` y `transformers` para pipelines de `zero-shot-image-classification`.

Es relevante porque ilustra una tecnica de compresion de vocabulario aplicada a un modelo multimodal moderno, permitiendo desplegar encoders de vision-lenguaje en entornos con recursos limitados y para un idioma concreto, a costa de degradar el rendimiento en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder dual vision-lenguaje, transformer) |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se referencia como quantized) |
| Idiomas soportados | macedonio (`mk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-large-patch16-512`, un encoder SigLIP 2 con parches de 16x16 y resolucion de entrada de 512x512. SigLIP 2 es una familia de encoders vision-lenguaje que combina un encoder de imagenes (ViT) y un encoder de texto, entrenados con una funcion de perdida sigmoide en lugar de softmax, lo que permite representaciones conjuntas de imagen y texto para clasificacion zero-shot y recuperacion multimodal.

La variante publicada aplica el metodo de "trimming" descrito en el blog de Hugging Face: se reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens seleccionando los tokens mas relevantes para macedonio. Para ello se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` como corpus de mineria. Al eliminar tokens poco frecuentes en macedonio, se recorta la matriz de embeddings del encoder de texto y, con ello, el numero total de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot de imagenes mediante etiquetas candidatas en macedonio.
- Calculo de embeddings de imagen y de texto para similitud texto-imagen.
- Recuperacion multimodal (image-text retrieval) basada en similitud coseno.
- Representaciones conjuntas de imagen y texto heredadas de SigLIP 2.
- Soporte de pipelines de `transformers` (`zero-shot-image-classification`) y de `sentence-transformers`.
- Capacidad multilingue limitada: el vocabulario podado esta optimizado para macedonio, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de generacion de texto, razonamiento, codigo ni tool calling: es un encoder, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en macedonio: el modelo permite etiquetar imagenes con categorias definidas en macedonio sin entrenamiento adicional, usando el pipeline de zero-shot-image-classification.
- Busqueda multimodal en macedonio: generando embeddings de imagenes y de consultas textuales en macedonio, se puede construir un motor de recuperacion texto-imagen por similitud coseno.
- Moderacion de contenido visual: clasificacion zero-shot de imagenes en categorias de riesgo definidas en macedonio, con un modelo de menor huella de memoria que el original.
- Organizacion de archivos fotograficos: etiquetado automatico de colecciones de imagenes con etiquetas en macedonio para facilitar la busqueda y el archivado.
- Sistemas de recomendacion visual: calculo de embeddings de imagenes y descripciones en macedonio para emparejar productos o contenidos por similitud semantica.
- Despliegue en entornos con recursos limitados: al reducir un 25,91% los parametros y un 87,20% el vocabulario, el modelo es adecuado para inferencia en hardware con VRAM reducida o en edge computing.
- Prototipado de aplicaciones de vision-lenguaje para el mercado macedonio: integracion rapida en pipelines de `sentence-transformers` para validar casos de uso antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 653.723.650 parametros en precision completa (fp32) se situaria en torno a 2,6 GB solo de pesos; en fp16/bf16 alrededor de 1,3 GB, mas el overhead de activaciones y del encoder de imagen a 512x512.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de gama media; el modelo base de 882 millones de parametros suele ejecutarse en GPU consumer de 8-16 GB.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas de VRAM en fp16, aunque no se aportan datos oficiales.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y exportacion a formatos compatibles con `optimum` si se requiere; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un encoder de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-mkd-32768` | 653.723.650 | 32.768 | macedonio | Apache 2.0 | no disponible |
| `google/siglip2-large-patch16-512` (base) | 882.313.218 | 256.000 | multilingue | Apache 2.0 | no disponible |
| Otros SigLIP 2 trimmed (mismo metodo) | no disponible | variable | segun idioma | Apache 2.0 | no disponible |

El modelo comparado mas directo es su base `google/siglip2-large-patch16-512`: mismo pipeline y licencia, pero con un 25,91% mas de parametros y un vocabulario 87,20% mayor, lo que le da cobertura multilingue a costa de mayor huella de memoria. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens poco frecuentes en macedonio, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un encoder, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas en zero-shot cuando las etiquetas candidatas no estan bien representadas en el vocabulario podado.
- No se han publicado benchmarks que validen la degradacion real frente al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de mineria tienen sus propias condiciones que conviene revisar.
- El modelo tiene pocas descargas (28) y ningun "like", lo que sugiere poca validacion comunitaria.
- La informacion sobre contexto, cuantizacion y requisitos de hardware no esta disponible y debe verificarse antes de usar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-mkd-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
