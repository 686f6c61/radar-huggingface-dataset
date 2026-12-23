# alphaedge-ai/mbart-large-50-ben-32768

## Resumen

mbart-large-50-ben-32768 es una version recortada (trimmed) de facebook/mbart-large-50, el modelo multilingue de traduccion secuencia a secuencia publicado por Meta AI en 2020. El autor del repositorio, alphaedge-ai, ha aplicado la tecnica de trimming descrita por Hugging Face para reducir el vocabulario del modelo de 250.054 a 32.768 tokens, especializandolo en bengali (codigo de idioma bn). El resultado es un modelo un 36,44% mas pequeno en parametros que el original, pasando de 611.129.542 a 388.411.392 parametros.

La motivacion es practica: el vocabulario de mBART-50 esta disenado para 50 idiomas y ocupa una parte enorme del total de parametros (las matrices de embedding). Al eliminar los tokens poco relevantes para bengali, se obtiene un modelo con menor huella de memoria y, previsiblemente, un rendimiento similar en ese idioma. Es relevante para quienes despliegan traduccion o generacion de texto en bengali en entornos con recursos limitados, ya que reduce el coste de inferencia sin cambiar la arquitectura base.

Se trata de un modelo de tipo encoder-decoder (text2text-generation) con licencia MIT, distribuido en formato safetensors y compatible con la libreria transformers. El contexto y la arquitectura son los heredados de mBART-50; el recorte solo afecta al vocabulario y, por tanto, a las dimensiones de las capas de embedding y de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | bengali (bn) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 y el token de mascara |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de mBART-50: un transformer encoder-decoder preentrenado con denoising multilingue y posteriormente afinado para traduccion entre 50 idiomas. El modelo base fue entrenado por Meta AI y descrito en el paper "Multilingual Translation with Extensible Multilingual Pretraining and Finetuning" (arXiv:2008.00401). La innovacion concreta de esta version no esta en el entrenamiento, sino en el recorte del vocabulario: se reduce el vocabulario de 250.054 a 32.768 tokens (una reduccion del 86,90%), lo que reduce el numero de parametros en un 36,44%.

El proceso de trimming se realizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes para bengali. Se conservan los 52 codigos de idioma de mBART-50 y el token de mascara, manteniendo el formato original del tokenizer ([lang_code] X [eos]). No se documenta en la informacion disponible si hubo reentrenamiento adicional, RLHF, DPO ni ajuste fino tras el recorte; el autor indica que el modelo recortado deberia comportarse de forma similar al original en bengali, pero puede degradarse en otros idiomas.

## Capacidades

- Generacion de texto y traduccion secuencia a secuencia (text2text-generation), orientada principalmente a bengali.
- Traduccion entre bengali y otros idiomas, siempre que los tokens necesarios para el otro idioma no hayan sido eliminados del vocabulario recortado; el autor advierte que el rendimiento en otros idiomas puede ser inferior.
- Soporte de los 52 codigos de idioma de mBART-50 y del token de mascara, con el formato de tokenizer original.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidades multilingues limitadas por el recorte: el vocabulario esta optimizado para bengali, por lo que la cobertura de otros idiomas es parcial.

## Casos de uso

- Traduccion bengali a ingles y viceversa en aplicaciones web: el modelo puede integrarse en un pipeline de text2text-generation con transformers para traducir articulos, correos o documentacion, aprovechando que el vocabulario recortado reduce el coste de memoria frente al mBART-50 completo.
- Localizacion de contenido para el mercado de Bangladesh: traduccion de fichas de producto, menus o textos de interfaz al bengali en entornos con GPU modestas, donde el modelo original de 611 millones de parametros resultaria mas pesado.
- Procesamiento de resenas y comentarios en bengali: generacion de resumenes o reescritura de texto en bengali para plataformas de comercio electronico, usando el modelo como base de text2text sin necesidad de fine-tuning adicional.
- Atencion al cliente en bengali: generacion de respuestas o parafraseo de mensajes en bengali en sistemas de chat, aunque sin soporte documentado de tool calling ni de agentes.
- Investigacion sobre trimming de vocabularios: el modelo sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en un modelo multilingue, dado que se documentan las estadisticas de reduccion y el dataset de minado.
- Despliegue en entornos con memoria limitada: al ser un 36,44% mas pequeno que el original, es adecuado para servir en GPUs de gama media o en CPU con cuantizacion, siempre que se acepte la perdida de cobertura en idiomas distintos del bengali.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 388 millones de parametros en fp32 se situaria en torno a 1,5 GB de pesos, y en fp16 alrededor de 0,8 GB, sin contar activaciones ni cache de atencion.
- GPU recomendadas: no se documentan; por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090, y tambien en A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM en fp16, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: transformers (documentado en la model card con AutoModel y AutoTokenizer); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-ben-32768 | 388.411.392 | no disponible | bn (con codigos de 52 idiomas) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| mbart-large-50 original (recorte 32k) | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |

La comparativa principal es con el modelo base facebook/mbart-large-50: el recortado tiene un 36,44% menos de parametros y un vocabulario un 86,90% menor, a cambio de una cobertura de idiomas reducida en la practica a bengali. No se dispone de datos de benchmarks para comparar el rendimiento real entre ambos.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco usados en bengali, por lo que el rendimiento en otros idiomas puede degradarse notablemente; el autor lo advierte explicitamente.
- No hay resultados de benchmarks publicados que confirmen el rendimiento en bengali frente al modelo original.
- Riesgo de alucinacion: no documentado, pero es un riesgo inherente a los modelos generativos de este tipo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo tiene solo 30 descargas y 0 likes, sin senales de validacion comunitaria; conviene evaluar su calidad antes de desplegarlo. Ademas, la model card usa AutoModel en el ejemplo de uso, pero el pipeline declarado es text2text-generation, por lo que habria que verificar la clase correcta (AutoModelForSeq2SeqLM) en la practica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-ben-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
