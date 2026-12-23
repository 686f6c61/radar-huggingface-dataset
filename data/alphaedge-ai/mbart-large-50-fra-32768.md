# alphaedge-ai/mbart-large-50-fra-32768

## Resumen

`alphaedge-ai/mbart-large-50-fra-32768` es una version podada (trimmed) de `facebook/mbart-large-50`, un modelo seq2seq basado en BART disenado para traduccion multilingue y generacion de texto condicionada por codigo de idioma. El autor, alphaedge-ai, aplica una reduccion de vocabulario orientada al frances: el tokenizer pasa de 250.054 a 32.768 tokens, lo que reduce el numero de parametros de 611.129.542 a 388.411.392 (un 36,44% menos) y el tamano del repositorio a 1,6 GB.

El modelo conserva los 52 codigos de idioma originales de mBART-50 y el token `<mask>`, manteniendo el formato de tokenizer `[lang_code] X [eos]`, pero el vocabulario se ha minado y recortado para frances con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. La consecuencia practica es un modelo mas ligero y rapido de cargar, adecuado para tareas en frances, aunque con rendimiento degradado en otros idiomas.

Es relevante porque demuestra una tecnica de compresion sencilla y reproducible (trimming de vocabulario) que reduce huella de memoria sin reentrenar los pesos del transformer, y porque la licencia MIT facilita su uso comercial. El modelo se publica en formato transformers/safetensors, es compatible con endpoints y tiene un uso muy bajo en el Hub (37 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, familia mBART-50) |
| Parametros totales | 388.411.392 (original: 611.129.542) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior no documentada) |
| Idiomas soportados | frances (optimizado); se conservan los 52 codigos de idioma de mBART-50, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder de estilo BART con atencion bidireccional en el encoder y autorregresiva en el decoder, preentrenado con objetivos de denoising y traduccion multilingue. El articulo de referencia es Tang et al. (2020), *Multilingual Translation with Extensible Multilingual Pretraining and Finetuning* (arXiv:2008.00401).

La modificacion respecto al modelo base es exclusivamente de vocabulario: se aplica el metodo de trimming descrito en el blog de Hugging Face "Introduction to Trimming". Se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en frances, se recorta la matriz de embeddings y la capa de salida a 32.768 entradas y se conservan los 52 codigos de idioma y el token `<mask>` con el formato de tokenizer original. No se documenta reentrenamiento adicional, ajuste fino, RLHF ni DPO; la reduccion afecta a la matriz de embeddings y a la proyeccion de salida, que son las componentes que concentran la mayor parte de la diferencia de parametros.

## Capacidades

- Generacion de texto condicionada por codigo de idioma en formato seq2seq (`[lang_code] X [eos]`).
- Traduccion automatica y parafraseo, especialmente en la direccion con frances como lengua de origen o destino.
- Resumen y reescritura de texto en frances.
- Conserva los 52 codigos de idioma de mBART-50, aunque con calidad reducida fuera del frances.
- Soporte de token `<mask>` para tareas de denoising y relleno.
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Traduccion frances-espanol y espanol-frances en pipelines de contenido: el modelo acepta el codigo de idioma de destino en el prefijo y genera la traduccion en una sola pasada, con un modelo de 388 millones de parametros que cabe en GPU de gama media.
- Localizacion de documentacion tecnica al frances: al estar optimizado el vocabulario para frances, la tokenizacion es mas eficiente y el modelo reduce el numero de tokens por frase, lo que abarata el coste por documento.
- Resumen de articulos y actas en frances: el encoder-decoder permite generar resumenes condicionados por `fr_XX`, util en flujos de boletines internos o revistas de prensa.
- Normalizacion y reescritura de textos en frances para sistemas de atencion al cliente: reescribir respuestas o reformular consultas de usuario antes de pasarlas a un clasificador o a un LLM mayor.
- Generacion de variantes de copy en frances para marketing: producir varias reformulaciones de un mismo mensaje con el token `<mask>` o con prefijos de idioma.
- Prototipado en entornos con poca VRAM: al ocupar 1,6 GB en safetensors, sirve para experimentar con traduccion y generacion seq2seq en una RTX 3060 o incluso en CPU con cuantizacion.
- Filtrado y aumento de datos en frances: generar traducciones sinteticas o parafrasis para ampliar datasets de entrenamiento de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de compresion (vocabulario de 250.054 a 32.768 tokens, reduccion del 86,90%; parametros de 611.129.542 a 388.411.392, reduccion del 36,44%) y afirma que el modelo podado "deberia comportarse de forma similar al original" en frances, sin cifras de BLEU, MMLU ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos mas activaciones; en fp16/bf16 alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; A100, H100 o RTX 4090 quedan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; tambien en CPU con cuantizacion o en fp32 si hay RAM suficiente.
- Opciones de despliegue: `transformers` (libreria declarada), servidores de inferencia compatibles con transformers como TGI o vLLM; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-fra-32768 | 388.411.392 | no disponible | frances (optimizado), 52 codigos conservados | MIT | Hugging Face, transformers |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face, transformers |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | multilingue | MIT | Hugging Face, transformers |
| Helsinki-NLP/opus-mt-fr-es | no disponible en la informacion | no disponible | par frances-espanol | no disponible en la informacion | Hugging Face, transformers |

La ventaja principal frente a `facebook/mbart-large-50` es el menor tamano (36,44% menos parametros) y una tokenizacion mas eficiente en frances; la contrapartida es la perdida de calidad fuera de ese idioma. Frente a modelos de traduccion dedicados como los de Helsinki-NLP, mBART-50 ofrece una arquitectura seq2seq generica con soporte de multiples tareas, no solo traduccion.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en frances; el rendimiento en los otros 51 idiomas de mBART-50 puede degradarse de forma significativa.
- No se han publicado evaluaciones cuantitativas que confirmen la afirmacion de la model card sobre el rendimiento similar al original en frances.
- Riesgo de alucinacion y de traducciones literales o incorrectas en textos tecnicos con terminologia fuera del dominio de fineweb-2.
- La longitud maxima de contexto no esta documentada en la informacion disponible; conviene verificar la configuracion del tokenizer y del modelo antes de usarlo en produccion.
- La licencia MIT permite uso comercial, pero el modelo base y el dataset de minado tienen sus propias condiciones que conviene revisar.
- El uso en el Hub es muy bajo (37 descargas, 0 likes); no hay evidencia de comunidad ni de mantenimiento continuado.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-fra-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mbart-large-50-32768.png
