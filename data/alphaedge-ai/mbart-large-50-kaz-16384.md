# alphaedge-ai/mbart-large-50-kaz-16384

## Resumen

`alphaedge-ai/mbart-large-50-kaz-16384` es una version recortada ("trimmed") de `facebook/mbart-large-50`, el modelo multilingue seq2seq de traduccion y generacion de texto de Meta AI presentado en 2020. El recorte se ha realizado mediante reduccion del vocabulario: se pasa de 250.054 tokens a 16.384 tokens, lo que elimina el 93,45 % del vocabulario y reduce el numero de parametros un 39,19 %, de 611.129.542 a 371.617.792. El modelo resultante esta orientado al kazajo (`kk`) y conserva los 52 codigos de idioma originales de mBART-50 y el token `<mask>`.

La relevancia practica esta en la huella de memoria: al eliminar la matriz de embeddings de un vocabulario de 250.000 tokens, el checkpoint baja a unos 3,2 GB en el repositorio y puede ejecutarse en GPU de consumo con cuantizacion. El coste es que los tokens poco frecuentes en kazajo han desaparecido, por lo que el rendimiento en otros idiomas del conjunto original no esta garantizado. La licencia es MIT, lo que facilita su uso comercial y su integracion en pipelines de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, familia mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo publica pesos safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | kazajo (`kk`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo seq2seq, heredado de `facebook/mbart-large-50`, entrenado originalmente con preentrenamiento multilingue y ajuste fino supervisado sobre pares de traduccion en 50 idiomas. La innovacion de esta version no esta en el entrenamiento, sino en el post-procesado: se aplica la tecnica de *trimming* descrita en el blog de Hugging Face, que consiste en puntuar la frecuencia de uso de cada token del vocabulario sobre un corpus del idioma objetivo y conservar solo los 16.384 mas relevantes, reindexando las matrices de embeddings y de proyeccion de salida.

El corpus de minado empleado para decidir que tokens conservar consta de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se ha realizado ningun reentrenamiento adicional ni ajuste fino tras el recorte: los pesos de las capas internas se mantienen y solo se truncan las filas y columnas correspondientes a los tokens eliminados. El tokenizador conserva el formato original `[lang_code] X [eos]` y los 52 codigos de idioma, lo que permite seguir invocando el modelo con la misma interfaz que el original.

## Capacidades

- Generacion de texto y traduccion seq2seq (text-to-text) con el formato `[lang_code] ... [eos]` de mBART-50.
- Traduccion entre kazajo y los idiomas cubiertos por los codigos de idioma conservados, siempre que el vocabulario recortado contenga los subword tokens necesarios.
- Generacion condicionada con token `<mask>` para tareas de denoising y relleno de texto.
- Uso como encoder para extraccion de representaciones y clasificacion de secuencias tras ajuste fino.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo seq2seq, no un modelo conversacional con modo de razonamiento).
- Capacidades multilingues: limitadas al kazajo; el autor advierte explicitamente de que el rendimiento en otros idiomas puede degradarse.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Traduccion kazajo-espanol o kazajo-ingles en pipelines de contenido: el modelo acepta el prefijo de idioma de destino y genera la traduccion en una sola pasada; su tamano reducido permite desplegarlo en una unica GPU sin necesidad de infraestructura de gran escala.
- Normalizacion y reescritura de texto en kazajo: tareas de correccion, parafraseo o generacion de resumenes sobre articulos en kazajo, aprovechando el vocabulario adaptado al idioma.
- Etiquetado y clasificacion de documentos en kazajo: usando el encoder de mBART-50 recortado como base para ajuste fino en tareas de clasificacion de noticias, moderacion o analisis de sentimiento, con un coste de entrenamiento menor que el modelo completo.
- Generacion aumentada por recuperacion (RAG) en kazajo: el modelo puede reformular consultas o generar respuestas a partir de contexto recuperado, siempre que la longitud de entrada se mantenga dentro de los limites del modelo (no documentados en la ficha).
- Traduccion por lotes en entornos con recursos limitados: al ocupar aproximadamente un 39 % menos de parametros que el original, es viable ejecutar el modelo en una RTX 4090 o incluso en GPU de 16 GB con cuantizacion, para procesar volumenes medios de documentos.
- Prototipado de sistemas de traduccion automatica para investigacion en lenguas turquicas: sirve como linea base ligera para comparar frente a modelos multilingues mas grandes sin necesidad de cluster.
- Denoising y reconstruccion de texto con `<mask>`: util en tareas de preprocesado donde se necesita completar fragmentos ocultos en corpus kazajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas BLEU, chrF ni evaluaciones comparativas frente al modelo original en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo de pesos (371,6 M de parametros a 4 bytes), mas overhead de activaciones y del tokenizador; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,75 GB de pesos, con un pico total de 1,5-2 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas. En consumer GPU el modelo es totalmente viable.
- Opciones de despliegue: `transformers` con `AutoModel` y `AutoTokenizer` (forma documentada por el autor); tambien es compatible con servidores de inferencia tipo TGI o vLLM si se exporta a los formatos soportados, aunque no se documenta en la ficha. No se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-kaz-16384` | 371,6 M | no disponible | kazajo (52 codigos conservados) | MIT | Hugging Face, safetensors |
| `facebook/mbart-large-50` | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face, safetensors |
| `facebook/mbart-large-50-many-to-many-mmt` | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face, safetensors |
| `Helsinki-NLP/opus-mt-kk-en` | no disponible | no disponible | kazajo-ingles | no disponible | Hugging Face |

La ventaja del modelo recortado frente al original es el menor tamano (39,19 % menos parametros) y una huella de memoria proporcionalmente menor; la desventaja es la perdida de cobertura lexica fuera del kazajo. Frente a modelos de traduccion especializados como los de Helsinki-NLP, el recorte mantiene la arquitectura mBART-50 completa y los codigos de idioma, lo que facilita reutilizar el mismo pipeline para varios pares de idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de mBART-50, hereda los sesgos del corpus original de Meta.
- Riesgo de alucinacion: presente como en cualquier modelo generativo seq2seq; en traduccion puede producir omisiones o invenciones cuando el texto de entrada contiene tokens fuera del vocabulario recortado.
- Limitaciones de contexto o idioma: el vocabulario se ha recortado a 16.384 tokens, por lo que el rendimiento en idiomas distintos del kazajo puede degradarse notablemente; el autor lo advierte de forma explicita.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial; se recomienda conservar el aviso de copyright y las citas de mBART y del blog de trimming.
- Caveats para produccion: el modelo no ha sido reentrenado tras el recorte, por lo que no hay garantia de que la calidad de traduccion se mantenga en todos los dominios; no se han publicado evaluaciones cuantitativas; la longitud de contexto no esta documentada en la ficha; la ausencia de pesos GGUF obliga a convertir el modelo si se quiere desplegar con llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-kaz-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
