# arunp0/bhasha-lid-indic-v2

## Resumen

Bhasha v2 (`bhasha-lid-indic-v2`) es un modelo de identificacion de idioma a nivel de palabra (word-level language identification) especializado en texto code-mixed de lenguas indias con ingles. Lo desarrolla Arun Prabhakaran (LatentAILabs) y resuelve un problema concreto: etiquetar cada palabra de un mensaje con su idioma de origen (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayu, punyabi, urdu, odia o ingles, mas las etiquetas `name` y `other`), tanto en escritura nativa como en transliteracion romana (hinglish, tanglish, manglish, kanglish).

El modelo parte de XLM-RoBERTa-base (277 millones de parametros) reentrenado como clasificador de tokens. Su relevancia actual radica en que la mayoria de sistemas de language ID fallan con texto conversacional code-mixed: la version 1 del modelo, entrenada solo con texto tipo noticia convertido a caracteres romanos, clasificaba aproximadamente un tercio de las palabras de tamil hablado como telugu. La version 2 incorpora 51.071 comentarios reales de YouTube en tamil, malayu y kannada, lo que eleva el macro-F1 en tamil hablado de 0,72 a 0,94 sobre comentarios etiquetados por humanos.

Se distribuye con licencia Apache-2.0, en formato safetensors, con un tamano de repositorio de 1,1 GB y etiqueta de pipeline `token-classification`. No es un modelo generativo: es un componente de preprocesado para pipelines de NLP multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con cabeza de clasificacion de tokens |
| Parametros totales | 277.463.822 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa-base soporta hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion no documentada) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, or, en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/xlm-roberta-base` como clasificador de etiquetas a nivel de token (token classification). La salida asigna a cada palabra una de las etiquetas de idioma del conjunto {hi, bn, ta, te, mr, gu, kn, ml, pa, ur, or, en}, mas `name` y `other`. El modelo procesa tanto escritura nativa como transliteracion romana y mezclas de ambas en el mismo mensaje.

El cambio principal respecto a la version 1 es la composicion del dataset: v2 anade 51.071 comentarios reales de YouTube en tamil, malayu y kannada procedentes de DravidianCodeMix (CC-BY-4.0), etiquetados a nivel de palabra por un modelo de pesos abiertos (Gemma 4 26B, Apache-2.0). La model card no detalla el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO (no procede en un clasificador). El autor reporta que, sobre ventanas sin solapamiento de 5 palabras con el nuevo conjunto de entrenamiento, las puntuaciones se mantienen (tamil: 0,718 en v1 frente a 0,935 en v2 sobre 1.219 ventanas; malayu: 0,912 frente a 0,967 sobre 939 ventanas).

## Capacidades

- Identificacion de idioma a nivel de palabra en texto code-mixed y code-switched.
- Etiquetado de palabras en escritura nativa y en transliteracion romana (romanized).
- Manejo de hinglish, tanglish, manglish y kanglish (mezclas hindi-ingles, tamil-ingles, malayu-ingles y kannada-ingles).
- Etiquetas adicionales `name` (nombres propios) y `other` (elementos no linguisticos).
- Deteccion del idioma principal del mensaje (reportado con macro-F1 de 0,828 sobre 425 comentarios en v2).
- Soporte de 11 lenguas indias mas ingles.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador de tokens.

## Casos de uso

- Preprocesado para traduccion automatica: segmentar cada mensaje code-mixed por idioma antes de enviarlo a un traductor, de modo que el motor reciba tramos homogeneos y reduzca errores de traduccion en frases mezcladas.
- Moderacion de contenido en plataformas sociales indias: clasificar el idioma de cada palabra permite aplicar filtros y politicas por lengua en comentarios que mezclan hindi, tamil o ingles en la misma frase.
- Analitica de opiniones multilingue: enrutar resenas y comentarios de YouTube o comercio electronico al modelo de sentimiento adecuado segun el idioma detectado por palabra.
- Normalizacion de texto para TTS y ASR: identificar que tramos estan en escritura nativa y cuales en transliteracion romana para aplicar la pronunciacion correcta.
- Construccion de corpus y etiquetado linguistico: generar anotaciones a nivel de palabra para entrenar otros modelos de NLP en lenguas indias con bajo nivel de recursos.
- Enrutamiento en asistentes conversacionales: detectar el idioma dominante de la consulta del usuario (reportado con F1 de 0,828) para seleccionar el modelo de respuesta o la voz de sintesis adecuada.
- Investigacion en linguistica de contacto: cuantificar la proporcion de code-mixing por comunidad o plataforma a partir del etiquetado por palabra.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (macro-F1 a nivel de palabra sobre {lengua india, ingles}; `name`, `other` y palabras mixtas excluidas del computo). Ningun conjunto se uso para entrenamiento salvo donde se indica.

| Conjunto | v1 | v2 | GlotLID v3 por palabra + lexico ingles | Mejor otro modelo publicado |
|---|---|---|---|---|
| CoLI-Dravidian 2024, tamil + ingles | 0,723 | 0,936 | 0,561 | no disponible |
| CoLI-Dravidian 2024, malayu + ingles (no independiente para v2) | 0,911 | 0,967 | 0,680 | 0,682 (Malayalam XLM-R, Anjana2002) |
| CoLI-Dravidian 2024, kannada + ingles | 0,903 | 0,937 | 0,586 | 0,954 (distilka, ganador Kanglish 2022) |
| CoLI-Kanglish (ICON 2022), kannada + ingles | 0,840 | 0,864 | 0,494 | distilka entrenado en el |
| WoLLaI, malayu + ingles | 0,952 | 0,970 | 0,931 | 0,952 (Malayalam XLM-R) |
| COMI-LINGUA, hindi + ingles | 0,896 | 0,901 | no disponible | 0,857 (muril-hinglish-lid) |
| Escritura nativa, 11 lenguas, nivel de frase (Bhasha-Abhijnaanam) | 0,9956 | 0,9950 | 0,9958 | 0,9916 (MixLID) |

Comprobaciones adicionales (reportadas, no independientes para v2):

| Comprobacion | v1 | v2 | Nota |
|---|---|---|---|
| 425 comentarios DravidianCodeMix, ta / ml / kn | 0,873 / 0,888 / 0,888 | 0,968 / 0,957 / 0,939 | Misma coleccion que el entrenamiento nuevo; favorece a v2 |
| Idioma principal de cada mensaje (mismos 425 comentarios) | 0,706 | 0,828 | GlotLID v3: 0,528 |
| LinCE hindi + ingles (dev) | 0,922 | 0,945 | Usado como comprobacion de desarrollo; muril-hinglish-lid: 0,952 |
| IndicTriMix ingles + hindi + bengali | 0,968 | 0,968 | no disponible |
| IndicTriMix ingles + hindi + gujarati | 0,67... | (truncado en la informacion disponible) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,1 GB de pesos (277 M de parametros); con overhead de activaciones y batch pequeno, entre 1,5 y 2,5 GB. En fp16, alrededor de 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 de 12 GB o superior permite lotes grandes; una RTX 4090 o A100/H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe holgadamente en GPU consumer (GTX 1650 4 GB o superior) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, ONNX Runtime, o exportacion a GGUF para llama.cpp. No se documenta soporte nativo en vLLM ni TGI (no confirmado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (encoder de 277 M), se espera inferencia de decenas de milisegundos por frase en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bhasha-lid-indic-v2 | 277 M | no disponible | Clasificador de tokens XLM-R, word-level, code-mixed indic | Apache-2.0 | Hugging Face |
| GlotLID v3 (uso por palabra + lexico ingles) | no disponible | no disponible | Deteccion de idioma, adaptado a nivel de palabra | no disponible | no disponible |
| distilka | no disponible | no disponible | Word-level LID para kanglish | no especificada (la model card indica que no declara licencia) | no disponible |
| Malayalam XLM-R (Anjana2002) | no disponible | no disponible | Word-level LID malayu-ingles | no especificada (sin licencia declarada) | no disponible |
| muril-hinglish-lid | no disponible | no disponible | Word-level LID hindi-ingles | no disponible | no disponible |

En los conjuntos independientes, bhasha v2 supera a GlotLID v3 por amplio margen en CoLI-Dravidian (0,936 frente a 0,561 en tamil) y a muril-hinglish-lid en COMI-LINGUA (0,901 frente a 0,857). Solo distilka le supera en CoLI Kannada (0,954 frente a 0,937), un conjunto de la misma serie de tareas que sus datos de entrenamiento.

## Limitaciones y advertencias

- Sesgos de dominio: el entrenamiento se apoya en comentarios de YouTube y texto tipo noticia; el rendimiento puede degradarse en generos muy distintos (legal, clinico, literario).
- Riesgo de confusion entre lenguas dravidicas: la propia model card documenta que v1 confundia tamil con telugu; aunque v2 lo corrige en gran medida, persiste riesgo en variedades muy cercanas o en transliteraciones ambiguas.
- Solapamiento de datos: parte de CoLI Malayalam y algo de CoLI Tamil se solapan con el conjunto de entrenamiento DravidianCodeMix; el autor lo reconoce y excluye CoLI Malayalam como prueba independiente.
- Etiquetado de entrenamiento generado por un LLM (Gemma 4 26B): puede introducir ruido o sesgos sistematicos en las etiquetas, no verificadas palabra por palabra por humanos.
- No es un modelo generativo: no sirve para traduccion, resumen ni generacion; su uso esta limitado al etiquetado de tokens.
- Cobertura limitada a 11 lenguas indias mas ingles; otras lenguas (incluidas lenguas indias no listadas) caeran probablemente en `other` o se clasificaran erroneamente.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias de rendimiento en produccion ni en dominios no evaluados.
- El model-index declara `verified: false` en las metricas: los resultados son autodeclarados y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arunp0/bhasha-lid-indic-v2
- Version 1 del modelo: https://huggingface.co/LatentAILabs/bhasha-lid-indic
- Articulo en Towards AI ("My Model Thought Tamil Was Telugu"): https://pub.towardsai.net/my-model-thought-tamil-was-telugu-open-source-language-id-for-hinglish-tanglish-and-kanglish-604547310cd0
- Resumen y FAQ: https://latentailabs.github.io/bhasha-language-id/
- Canal de YouTube del autor: https://www.youtube.com/@LatentAILabs
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
