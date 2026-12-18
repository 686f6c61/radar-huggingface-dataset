# i4ds/AlemanicWikiPublishedTranslator

## Resumen

AlemanicWikiPublishedTranslator es un repositorio de seis checkpoints T5-base desarrollados por i4ds (Institute for Data Science, FHNW) para la traduccion de aleman estandar a aleman suizo (swiss-german, codigo gsw). El modelo resuelve un problema concreto: la traduccion automatica a variantes dialectales del aleman suizo, incluyendo la verbalizacion de numeros (convertir cifras como "12,50" en formas escritas dialectales), un aspecto habitualmente ignorado por los sistemas de traduccion genericos.

El repositorio no contiene un unico modelo, sino seis variantes entrenadas con diferentes combinaciones de datos: SD (SwissDial), AW (AlemannicWiki-CH) y sus combinaciones, en versiones con objetivos originales o con numeros verbalizados. Cada checkpoint se selecciona mediante un subdirectorio al cargar el modelo con `transformers`. La arquitectura subyacente es T5-base (encoder-decoder transformer), con aproximadamente 220 millones de parametros y una longitud de contexto de 512 tokens.

La relevancia actual reside en su enfoque especializado: es uno de los pocos recursos publicos para traduccion aleman-aleman suizo con evaluacion sistematica por dialecto y soporte explicito de conversion numerica, acompanado de datasets abiertos y una licencia mixta que permite uso comercial en tres de los seis checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5-base (encoder-decoder transformer) |
| Parametros totales | ~220 millones (T5-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite de T5-base; en inferencia se trunca a 256 tokens de entrada y 128 de salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | aleman (de) y aleman suizo (gsw) |
| Licencia | alemannicwiki-ch-mixed-model-license-1.0 (mixta: investigacion para checkpoints con SwissDial; uso general y comercial con citacion obligatoria para checkpoints sin SwissDial) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB (seis checkpoints) |
| Pipeline | translation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de google-t5/t5-base, un transformer encoder-decoder con 220 millones de parametros. Cada uno de los seis checkpoints se ha fine-tuneado durante diez epocas, seleccionando el checkpoint final por validacion. Las variantes se diferencian por los datos de entrenamiento: SD usa 30.080 pares de SwissDial, AW usa 294.682 pares de AlemannicWiki-CH, SD+AW combina ambos (324.762 pares), y las versiones "written" emplean objetivos con numeros verbalizados. La variante `aw_numbers` anade 295.000 pares adicionales de traduccion numerica de Commons y sinteticos, alcanzando 587.907 pares.

La innovacion tecnica principal es el tratamiento de numeros: los modelos con objetivos "originales" conservan la representacion numerica de la fuente, mientras que los modelos "written" generan formas escritas en aleman suizo. El prompt de inferencia debe seguir exactamente el formato `translate German to <region> Swiss German: <text>`, donde las regiones con soporte de conversion numerica son Basel, Bern, Lucerne, St. Gallen y Zurich; Graubunden, Valais y Aargau tienen prompts regionales adicionales, y la entrada generica usa `translate German to Swiss German: <text>`. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Traduccion de aleman estandar a aleman suizo en multiples variantes dialectales (SD y AW).
- Verbalizacion de numeros: conversion de cifras a formas escritas dialectales en cinco regiones (Basel, Bern, Lucerne, St. Gallen, Zurich).
- Traduccion con prompts regionales especificos para Graubunden, Valais y Aargau (con cobertura de entrenamiento desigual).
- Generacion de texto condicionada a prompt de traduccion con `num_beams=4` y hasta 128 tokens nuevos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues limitadas al par de-aleman suizo (de a gsw).

## Casos de uso

- Traduccion de articulos de Wikipedia alemana a aleman suizo: el modelo se entreno sobre AlemannicWiki-CH (294.682 pares) y puede traducir contenido enciclopedico manteniendo estilo y terminologia del corpus, adecuado para plataformas regionales suizas.
- Localizacion de interfaces y textos administrativos: con el prompt regional adecuado (por ejemplo, `translate German to Bern Swiss German:`), se pueden generar versiones dialectales de avisos, formularios y comunicaciones oficiales.
- Verbalizacion de precios y cifras en contextos comerciales: la variante `aw_numbers` convierte "12,50 Franken" en la forma escrita dialectal correspondiente, util para etiquetas, tickets y material impreso en dialecto.
- Generacion de contenido editorial en dialecto: medios locales suizos pueden producir versiones en aleman suizo de noticias y reportajes a partir de originales en aleman estandar.
- Investigacion en traduccion dialectal: los seis checkpoints y los datasets asociados permiten reproducir y comparar enfoques de fine-tuning (SD, AW, combinados, con y sin verbalizacion numerica) en estudios academicos.
- Sistemas de atencion ciudadana regional: el modelo puede integrarse en flujos de respuesta automatizada donde el ciudadano escribe en aleman estandar y necesita recibir la informacion en su dialecto local.
- Evaluacion de calidad de traduccion dialectal: los prompts regionales permiten generar variantes para comparar cobertura y fidelidad entre dialectos en tareas de benchmarking.

## Benchmarks y rendimiento

Los resultados se evaluan con predicciones brutas, cuatro beams, 256 tokens de entrada y 128 de salida. WER es porcentaje tras normalizacion NFC, minusculas, eliminacion de apostrofes, conversion de puntuacion a espacio y normalizacion de espacios. BLEU y chrF usan SacreBLEU 2.6.0.

### Comparativa con referencia original

| Modelo | SD chrF | SD BLEU | SD WER | AW chrF | AW BLEU | AW WER |
|---|---:|---:|---:|---:|---:|---:|
| SD | 83,94 | 58,92 | 24,01 | 66,58 | 28,14 | 48,93 |
| AW | 62,57 | 19,45 | 57,51 | 79,52 | 51,85 | 31,27 |
| SD+AW | 83,13 | 56,86 | 25,86 | 79,50 | 51,64 | 31,22 |

### Comparativa con referencia escrita

| Modelo | SD chrF | SD BLEU | SD WER | AW chrF | AW BLEU | AW WER |
|---|---:|---:|---:|---:|---:|---:|
| SD written | 84,23 | 59,03 | 23,99 | 61,48 | 22,90 | 54,16 |
| AW written | 62,93 | 19,47 | 57,01 | 78,20 | 49,60 | 33,49 |
| AW written + N | 62,75 | 19,18 | 57,29 | 78,80 | 50,65 | 32,48 |

SD usa 316 ejemplos de test de SwissDial con referencias escritas en aleman suizo (22 entradas alemanas contienen digitos). AW usa 700 ejemplos fijos de test de AlemannicWiki-CH con referencias escritas. El modelo SD written corregido produce salida sin digitos en 289/293 entradas de Wikipedia con digitos, frente a 293/293 de los dos modelos AW con objetivos escritos. La ausencia de digitos no garantiza la preservacion del valor numerico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 para un checkpoint T5-base de 220 millones de parametros; en fp16 o cuantizacion de 8 bits, alrededor de 0,5-0,8 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repositorio completo ocupa 6,2 GB, pero solo se carga el subdirectorio del checkpoint elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlemanicWikiPublishedTranslator (T5-base) | ~220 M | 512 tokens | Traduccion de a gsw con verbalizacion numerica | Mixta (investigacion o comercial segun checkpoint) | Hugging Face |
| google-t5/t5-base | ~220 M | 512 tokens | Modelo base multilingue generico | Apache-2.0 | Hugging Face |
| NLLB-200 (variantes pequenas) | 300 M - 600 M | 512 tokens | Traduccion multilingue generica | CC-BY-NC 4.0 | Hugging Face |
| Helsinki-NLP opus-mt-de-* | ~70-300 M | 512 tokens | Traduccion de a idiomas especificos | Apache-2.0 / MIT | Hugging Face |

La comparativa se basa en caracteristicas conocidas de los modelos alternativos; no se dispone de resultados de benchmarks directos entre ellos y este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explicitamente; el rendimiento depende del corpus de entrenamiento (SwissDial y AlemannicWiki-CH) y puede reflejar sesgos de esas fuentes.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; en traduccion, el riesgo se manifiesta como sustituciones o perdida de contenido, especialmente en entradas con numeros.
- Limitaciones de contexto: 512 tokens maximos en T5-base; en inferencia se trunca a 256 tokens de entrada, lo que limita documentos largos.
- Cobertura regional desigual: el soporte de prompts regionales no implica igual cobertura de entrenamiento ni soporte de conversion numerica en todas las regiones; Graubunden, Valais y Aargau tienen cobertura documentada como desigual.
- Restricciones de licencia: los checkpoints `sd`, `sd_aw` y `sd_written` incluyen SwissDial y son solo para investigacion; `aw`, `aw_written` y `aw_numbers` permiten uso general y comercial con citacion obligatoria del paper. No debe tratarse la etiqueta de licencia de nivel superior como permiso uniforme.
- Caveat de produccion: la ausencia de digitos en la salida no garantiza la preservacion del valor numerico; se recomienda validacion adicional en casos con cifras.
- Evaluacion con una sola semilla y presupuestos de pasos diferentes; los resultados pueden variar.
- SwissDial incluye reutilizacion de fuentes entre dialectos; el paper distingue el test completo de un diagnostico con fuentes no vistas.
- El modelo no aplica procesamiento de texto a nivel de aplicacion; el prompt debe construirse exactamente con el formato indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i4ds/AlemanicWikiPublishedTranslator
- Dataset AlemannicWiki-CH: https://huggingface.co/datasets/i4ds/AlemannicWiki-CH-Published
- Dataset SwissDial: https://huggingface.co/datasets/i4ds/swissdial
- Pares de traduccion numerica: https://huggingface.co/datasets/i4ds/german_numbers_labeled_published
- Modelo base T5-base: https://huggingface.co/google-t5/t5-base
- Licencia: https://huggingface.co/i4ds/AlemannicWiki-CH-Published-Translator/blob/main/LICENSE
