# alphaedge-ai/siglip2-large-patch16-512-kur-32768

## Resumen

`siglip2-large-patch16-512-kur-32768` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-large-patch16-512`, publicada por `alphaedge-ai`. El modelo se ha optimizado para el idioma kurdo (codigo `ku`) mediante la reduccion del vocabulario de 256.000 a 32.768 tokens, lo que reduce el numero total de parametros un 25,91% (de 882.313.218 a 653.723.650) y disminuye de forma notable la huella de memoria. El repositorio ocupa 2,6 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

Se trata de un modelo de embeddings de imagen y texto orientado a tareas de clasificacion de imagenes zero-shot y similitud texto-imagen, no de un modelo generativo. La reduccion de vocabulario mediante trimming (tecnica descrita en el blog de Hugging Face sobre trimming) permite mantener un comportamiento cercano al modelo original en kurdo con un coste de almacenamiento y computo menor. Es relevante para despliegues multilingues de vision por computador en entornos con recursos limitados y para la investigacion sobre compresion de vocabulario en codificadores multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje tipo transformer, base `google/siglip2-large-patch16-512`) |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes GGUF/cuantizadas) |
| Idiomas soportados | kurdo (`ku`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-large-patch16-512`: un codificador de vision con parches de 16x16 a resolucion 512 y un codificador de texto, entrenados de forma conjunta con la funcion de perdida sigmoidea caracteristica de SigLIP. El modelo base fue desarrollado por Google y presentado en el articulo "SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features" (arXiv:2502.14786).

Sobre esa base, `alphaedge-ai` aplica trimming de vocabulario: se minan 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en kurdo y se recorta el vocabulario de 256.000 a 32.768 tokens (reduccion del 87,20%). No se ha realizado un reentrenamiento completo del modelo; el autor indica que el modelo podado deberia comportarse de forma similar al original en kurdo, pero puede degradarse en otros idiomas cuyos tokens se han eliminado. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO, ya que el modelo no es generativo.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en kurdo.
- Generacion de embeddings de imagen y de texto para calculo de similitud texto-imagen.
- Recuperacion de imagenes por descripcion textual (image-text retrieval) en kurdo.
- Integracion con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers` (`encode` y `similarity`).
- Soporte multilingue limitado al kurdo; el autor advierte de que el rendimiento en otros idiomas puede ser deficiente.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Clasificacion automatica de imagenes en kurdo: el modelo permite etiquetar imagenes con categorias definidas en kurdo sin necesidad de entrenamiento adicional, usando el pipeline de zero-shot image classification.
- Moderacion de contenido visual en plataformas kurdas: se pueden definir etiquetas candidatas sensibles en kurdo y puntuar imagenes para detectar contenido no deseado.
- Busqueda semantica de imagenes en kurdo: generando embeddings de imagen y de consultas textuales en kurdo, se puede construir un indice vectorial para recuperacion por similitud.
- Organizacion de archivos fotograficos o catalogos: clasificacion de imagenes en categorias predefinidas en kurdo para etiquetado automatico de bibliotecas.
- Sistemas de recomendacion visual: calculo de similitud entre imagenes y descripciones textuales en kurdo para sugerir contenido relacionado.
- Investigacion sobre compresion de vocabulario: el modelo sirve como referencia para estudiar el impacto del trimming en codificadores multimodales y en idiomas de bajos recursos.
- Despliegue en entornos con memoria limitada: al reducirse un 25,91% el numero de parametros, es adecuado para servidores modestos o dispositivos con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en precision completa (fp32) para los pesos; en fp16/bf16 se reduce a unos 1,3 GB, y en cuantizacion de 8 bits a unos 0,7 GB (estimacion a partir del tamano del repositorio, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo y no se distribuyen pesos GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-kur-32768` | 653.723.650 | no disponible | kurdo (`ku`) | Apache 2.0 | Hugging Face |
| `google/siglip2-large-patch16-512` | 882.313.218 | no disponible | multilingue | Apache 2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` | no disponible | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo podado reduce un 25,91% los parametros frente al original de Google, a cambio de restringir el soporte linguistico al kurdo. El modelo base de Google mantiene soporte multilingue y mayor numero de parametros. La variante `base` de SigLIP 2 es mas pequena que la `large`, pero no se dispone de datos de parametros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para kurdo; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en kurdo.
- No se han publicado benchmarks que validen la calidad del modelo podado frente al original.
- Al ser un modelo de embeddings y no generativo, no puede usarse para generacion de texto, agentes ni razonamiento.
- Riesgo de sesgos heredados del modelo base y de los datos de minado (`lbourdois/fineweb-2-trimming`).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Google.
- No se proporcionan pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas como llama.cpp u Ollama.
- El autor no documenta latencia, throughput ni requisitos de hardware especificos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-kur-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo SigLIP 2: https://arxiv.org/abs/2502.14786
