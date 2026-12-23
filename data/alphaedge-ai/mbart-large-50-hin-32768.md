# alphaedge-ai/mbart-large-50-hin-32768

## Resumen

mbart-large-50-hin-32768 es una version recortada (trimmed) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para hindi mediante reduccion del vocabulario. El recorte reduce el vocabulario de 250.054 a 32.768 tokens (un 86,90% menos) y el total de parametros de 611.129.542 a 388.411.392 (un 36,44% menos), manteniendo la arquitectura seq2seq original de mBART-50.

El modelo conserva los 52 codigos de idioma de mBART-50 y el token `<mask>`, con el formato de tokenizer original `[lang_code] X [eos]`. La reduccion de vocabulario se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar los tokens relevantes en hindi.

Es relevante porque permite desplegar un modelo de traduccion y generacion seq2seq multilingue con una huella de memoria notablemente menor, a costa de degradar el rendimiento en idiomas distintos del hindi cuyos tokens hayan sido eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), base mBART-50 |
| Parametros totales | 388.411.392 (original: 611.129.542) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag "quantized" se refiere al recorte de vocabulario, no a cuantizacion numerica) |
| Idiomas soportados | hindi (hi); conserva los 52 codigos de idioma de mBART-50 pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (original: 250.054) |
| Tamano del repo | 3,5 GB |
| Libreria | transformers |
| Pipeline | text2text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de mBART-50 (Tang et al., 2020), un transformer seq2seq preentrenado de forma multilingue con denoising objectives sobre texto en 50 idiomas. La modificacion aplicada por alphaedge-ai no altera la arquitectura interna, sino que recorta el vocabulario del tokenizer y, en consecuencia, las matrices de embeddings y de proyeccion de salida, lo que explica la reduccion del 36,44% en parametros totales.

El proceso de trimming consistio en minar 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes en hindi y retener un vocabulario de 32.768 tokens. Se mantienen los 52 codigos de idioma originales y el token `<mask>`, preservando el formato `[lang_code] X [eos]`. No se dispone de informacion sobre reentrenamiento adicional, fine-tuning especifico ni datos de RLHF o DPO.

## Capacidades

- Generacion de texto y tareas seq2seq (traduccion, resumen, parafraseo) mediante el pipeline text2text-generation.
- Traduccion multilingue con hindi como idioma principal optimizado; dispone de los codigos de idioma de mBART-50 para el resto de idiomas.
- Generacion condicionada por idioma usando el prefijo `[lang_code]` en la entrada.
- Capacidad de enmascarado y reconstruccion de texto (token `<mask>` conservado).
- No dispone de soporte documentado de tool calling, function calling ni modo agente.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas en la practica: el recorte de vocabulario puede degradar el rendimiento fuera del hindi.

## Casos de uso

- Traduccion hindi a otros idiomas y viceversa: el modelo conserva los codigos de idioma de mBART-50 y un vocabulario optimizado para hindi, por lo que es adecuado para pipelines de traduccion donde el hindi sea el idioma dominante y se necesite una huella de memoria reducida.
- Generacion de resumenes en hindi: al ser un modelo seq2seq, puede recibir documentos en hindi y producir resumenes condensados, con un coste de memoria un 36,44% inferior al modelo original.
- Parafraseo y reescritura de texto en hindi: util en sistemas de normalizacion de contenido o generacion de variantes textuales para entrenamiento de datos.
- Servicio de traduccion en entornos con recursos limitados: al reducir el tamano del vocabulario y de los embeddings, cabe en GPU de menor capacidad que el mBART-50 original, lo que facilita el despliegue en infraestructura modesta.
- Procesamiento por lotes de corpus en hindi: adecuado para tareas offline de traduccion o generacion masiva donde el throughput importa mas que la latencia interactiva.
- Integracion en pipelines de transformers: al cargarse con AutoModel y AutoTokenizer, puede integrarse en flujos existentes basados en la libreria transformers sin cambios de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 388,4 millones de parametros, en precision fp32 los pesos ocupan aproximadamente 1,55 GB, y en fp16/bf16 alrededor de 0,78 GB, a lo que hay que sumar la memoria de activaciones y del vocabulario reducido.
- GPU recomendadas: no disponible; por tamano, el modelo es compatible con GPU consumer de gama media y alta (por ejemplo, RTX 3060, RTX 4090) y con GPU de datacenter (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU consumer: si, dado que el modelo tiene menos de 400 millones de parametros y un vocabulario de 32.768 tokens.
- Opciones de despliegue: transformers (AutoModel y AutoTokenizer), con endpoints compatibles segun los tags del Hub; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-hin-32768 | 388.411.392 | 32.768 | hindi (optimizado), 52 codigos conservados | MIT | Version recortada del mBART-50 |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | 50 idiomas | MIT | Modelo base original, mayor huella de memoria |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | 50 idiomas | MIT | Variante fine-tuned para traduccion multilingue |
| facebook/m2m100_418M | no disponible | no disponible | 100 idiomas | MIT | Alternativa multilingue de tamano similar |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en hindi, por lo que el rendimiento en otros idiomas puede degradarse respecto al mBART-50 original.
- La model card advierte explicitamente de que el modelo puede no funcionar bien en otros idiomas distintos del hindi.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq, especialmente en tareas de generacion libre.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base facebook/mbart-large-50, tambien MIT.
- No se documentan longitudes de contexto maximas ni resultados de benchmarks, lo que dificulta evaluar su calidad frente al original.
- El tag "quantized" en los metadatos del Hub se refiere al recorte de vocabulario, no a una cuantizacion numerica de los pesos; los pesos se distribuyen en safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-hin-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
