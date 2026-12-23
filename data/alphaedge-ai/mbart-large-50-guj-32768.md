# alphaedge-ai/mbart-large-50-guj-32768

## Resumen

`alphaedge-ai/mbart-large-50-guj-32768` es una version recortada (trimmed) del modelo multilingue `facebook/mbart-large-50`, especializada en guyaratí (codigo de idioma `gu`). El autor, alphaedge-ai, aplica la tecnica de trimming de vocabulario para reducir el tamano del modelo un 36,44 %, pasando de 611.129.542 a 388.411.392 parametros y de un vocabulario de 250.054 tokens a 32.768 tokens (una reduccion del 86,90 %).

El modelo conserva la arquitectura seq2seq de mBART-50, los 52 codigos de idioma originales (`ar_AR` ... `sl_SI`) y el token `<mask>`, manteniendo el formato de tokenizer `[lang_code] X [eos]`. El recorte se realizo a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando los tokens poco frecuentes en guyaratí.

Es relevante porque permite desplegar un modelo de traduccion y generacion de texto para guyaratí con una huella de memoria significativamente menor que el modelo base, manteniendo, segun el autor, un rendimiento similar en ese idioma. La licencia es MIT y los pesos estan en formato safetensors para la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | gu (guyaratí); se conservan los 52 codigos de idioma de mBART-50, aunque el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder de tipo seq2seq con 12 capas en encoder y 12 en decoder, entrenado originalmente por Meta con preentrenamiento multilingue y fine-tuning sobre pares de traduccion en 50 idiomas (ver paper arXiv:2008.00401). El modelo base tiene 611.129.542 parametros y un vocabulario de 250.054 tokens.

La modificacion de alphaedge-ai consiste en un trimming de vocabulario: se seleccionan los tokens mas relevantes para guyaratí mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, reduciendo el vocabulario a 32.768 tokens. Esto reduce la matriz de embeddings compartida y, con ello, el numero total de parametros en un 36,44 %. No se documenta reentrenamiento adicional ni fine-tuning tras el recorte; el autor indica que el modelo recortado deberia comportarse de forma similar al original en guyaratí. Se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>`, con el formato de tokenizer original `[lang_code] X [eos]`.

## Capacidades

- Generacion de texto y traduccion automatica seq2seq (text2text-generation) para guyaratí.
- Traduccion entre guyaratí y los demas idiomas cubiertos por los codigos de mBART-50 (con rendimiento potencialmente degradado fuera de guyaratí).
- Generacion condicionada por codigo de idioma mediante el formato `[lang_code] X [eos]`.
- Relleno de texto enmascarado mediante el token `<mask>` (capacidad heredada de mBART).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas en la practica al idioma objetivo del recorte (guyaratí), segun advierte el propio autor.

## Casos de uso

- Traduccion automatica guyaratí-ingles y ingles-guyaratí: el modelo puede integrarse en un pipeline de traduccion usando el codigo de idioma `gu_IN` como prefijo y el formato `[lang_code] X [eos]`, aprovechando que conserva los codigos de idioma originales de mBART-50.
- Localizacion de contenido web y aplicaciones para el mercado de Gujarat: generacion de traducciones de interfaz, descripciones de producto y documentacion con un modelo de 388 M de parametros, mas ligero que el mBART-50 completo.
- Procesamiento de documentos en guyaratí en entornos con recursos limitados: al reducirse el tamano del repositorio a 3,5 GB y los parametros un 36,44 %, es viable desplegarlo en infraestructura modesta frente al modelo base.
- Generacion aumentada por recuperacion (RAG) en guyaratí: el modelo puede reformular o resumir respuestas en guyaratí a partir de contexto recuperado, siempre que se valide su calidad en tareas generativas.
- Normalizacion y reescritura de texto en guyaratí: tareas de text2text como correccion, parafraseo o simplificacion de frases en ese idioma.
- Investigacion sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en modelos multilingues seq2seq, con dataset y metodo documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,55 GB solo para pesos (388 M de parametros), mas overhead de activaciones y tokenizer; en FP16/BF16, alrededor de 0,78 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precision reducida; tarjetas como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (libreria indicada en la model card); no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-guj-32768 | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |

El modelo recortado ofrece un 36,44 % menos de parametros y un vocabulario un 86,90 % menor que `facebook/mbart-large-50`, a cambio de un rendimiento potencialmente peor fuera del guyaratí. No se dispone de datos de benchmarks que permitan comparar la calidad de traduccion entre ambos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en guyaratí; el propio autor advierte que el modelo puede no funcionar bien en otros idiomas aunque conserve sus codigos.
- Riesgo de alucinacion y errores de traduccion no cuantificado: no hay benchmarks publicados que validen la calidad frente al modelo base.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo esta orientado a guyaratí; su uso como modelo multilingue general no esta respaldado por el autor.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion del modelo base `facebook/mbart-large-50` y del dataset utilizado.
- El modelo no incluye capacidades de tool calling, agentes ni vision; no es adecuado para tareas de razonamiento complejo o generacion de codigo.
- El numero de descargas (30) y likes (0) indica un modelo poco validado por la comunidad; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.
- La model card muestra un ejemplo de uso con `AutoModel` en lugar de `AutoModelForSeq2SeqLM`; para generacion seq2seq es necesario cargar la clase adecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-guj-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
