# arunp0/bhasha-lid-indic

## Resumen

Bhasha (`bhasha-lid-indic`) es un modelo de identificacion de idioma a nivel de palabra disenado especificamente para texto code-mixed de lenguas indias. Lo desarrolla Arun Prabhakaran (LatentAILabs) y se construye sobre `FacebookAI/xlm-roberta-base`, afinado como clasificador de tokens. Su tarea es etiquetar cada palabra de un mensaje con su idioma de origen: hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayalam, punyabi, urdu, odia o ingles, mas las etiquetas especiales `name` y `other`.

El problema que resuelve es concreto: la mayoria de los modelos de identificacion de idioma asumen texto monolingue o cubren lenguas indias solo en escritura nativa. Bhasha esta pensado para la forma real en que la gente escribe en internet, con tamil, hindi o kannada en alfabeto latino ("padam semma mass") mezclados con ingles en la misma frase, y tambien para escritura nativa. Segun el autor, no existia un modelo con licencia para identificacion a nivel de palabra de tamil, malayalam o kannada romanizados mezclados con ingles.

Tecnicamente es un transformer encoder XLM-RoBERTa-base de 278 millones de parametros con cabeza de clasificacion de tokens, publicado bajo licencia Apache 2.0. Su relevancia practica esta en el preprocesado de pipelines multilingues: normalizacion, enrutado por idioma, analisis de sentimiento o traduccion sobre comentarios de redes sociales y foros de la India, donde el code-switching es la norma y no la excepcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con cabeza de token classification |
| Parametros totales | 277.463.822 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por XLM-RoBERTa-base, 512 tokens como maximo habitual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite cuantizacion via herramientas genericas) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, or, en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingue preentrenado, y anade una cabeza de clasificacion token a token para la tarea de identificacion de idioma a nivel de palabra. El pipeline declarado es `token-classification` y el modelo se distribuye como checkpoint de `transformers` en safetensors, con un tamano de repositorio de 1,1 GB.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no aplica en un encoder de clasificacion). El autor si documenta el diseno experimental: los conjuntos de evaluacion son independientes del entrenamiento y se puntuan una sola vez con el modelo congelado. La innovacion destacable no esta en la arquitectura sino en el objetivo: etiquetado a nivel de palabra sobre texto code-mixed romanizado, con etiquetas adicionales para nombres propios y palabras mixtas (raiz inglesa con terminacion indic), que quedan excluidas del computo de la metrica. Existe una version posterior, Bhasha v2, con mejoras notables en tamil hablado.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto code-mixed indic-ingles.
- Cobertura de doce idiomas: hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayalam, punyabi, urdu, odia e ingles.
- Manejo de escritura nativa y de texto romanizado (transliteracion), incluyendo hinglish, tanglish, manglish y kanglish.
- Etiquetas especiales `name` y `other` para nombres propios y tokens no clasificables.
- Reconocimiento de palabras mixtas con raiz inglesa y morfologia indic.
- Parametro opcional `langs` para restringir el conjunto de idiomas esperado y mejorar la precision.
- Capacidad de procesar comentarios reales de YouTube y redes sociales, no solo texto limpio.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Preprocesado de pipelines multilingues: etiquetar cada palabra de un comentario para enrutar segmentos al modelo de traduccion o de analisis de sentimiento adecuado, aprovechando la granularidad por palabra en frases mezcladas hindi-ingles.
- Moderacion de contenido en foros indios: identificar que porcion de un mensaje esta en cada idioma para aplicar filtros o politicas por lengua, con etiquetas `name` y `other` que evitan tratar nombres propios como texto clasificable.
- Analisis de sentimiento sobre redes sociales: separar palabras inglesas de indicas antes de aplicar lexicos o modelos especificos, algo critico en tanglish y kanglish donde los modelos monolingues fallan.
- Normalizacion y transliteracion: detectar que palabras estan romanizadas para convertirlas a escritura nativa antes de pasarlas a un TTS o a un buscador, usando la etiqueta por token como senal de decision.
- Construccion de corpus linguisticos: anotar automaticamente grandes volumenes de comentarios con la lengua de cada palabra para estudios de code-switching, dado el Macro-F1 de 0,9956 en frases en escritura nativa de once idiomas.
- Enrutado en atencion al cliente: clasificar por idioma cada fragmento de una consulta de soporte para dirigirla al agente o al modelo de respuesta correcto, con especial utilidad en malayalam-ingles (0,952 en WoLLaI) y kannada-ingles (0,903 en CoLI).
- Filtrado de datasets de entrenamiento: descartar o separar documentos por composicion linguistica antes de entrenar modelos generativos, usando el etiquetado por palabra para medir la proporcion real de cada idioma.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card. Macro-F1 a nivel de palabra sobre {lengua indic, ingles}; se excluyen `name`, `other` y palabras mixtas. Cada conjunto se puntuo una vez con el modelo congelado y ninguno se uso para entrenamiento.

| Conjunto | Bhasha | Bhasha con `langs` esperado | Referencia |
|---|---|---|---|
| CoLI-Dravidian 2024, kannada + ingles (23.037 palabras) | 0,903 | 0,936 | GlotLID v3: 0,586 |
| CoLI-Dravidian 2024, malayalam + ingles (18.438 palabras) | 0,911 | 0,922 | GlotLID v3: 0,680 |
| CoLI-Dravidian 2024, tamil + ingles (11.323 palabras) | 0,723 | 0,754 | GlotLID v3: 0,561 |
| CoLI-Kanglish (ICON 2022), kannada + ingles | 0,840 | 0,869 | GlotLID v3: 0,494 |
| WoLLaI, malayalam + ingles (12.401 frases) | 0,952 | 0,968 | GlotLID v3: 0,931 |
| COMI-LINGUA, hindi + ingles | 0,896 | no disponible | muril-hinglish-lid: 0,857 |

Comparativa con modelos publicados en los mismos conjuntos:

| Conjunto | Bhasha | distilka | Malayalam-ingles XLM-R (Anjana2002) | MixLID |
|---|---|---|---|---|
| CoLI kannada | 0,903 / 0,936 | 0,954 | no disponible | 0,491 |
| CoLI malayalam | 0,911 / 0,922 | no disponible | 0,682 | 0,447 |
| CoLI tamil | 0,723 / 0,754 | no disponible | no disponible | 0,437 |
| WoLLaI malayalam | 0,952 / 0,968 | no disponible | 0,952 | 0,469 |
| 425 comentarios reales (ta / ml / kn) | 0,873 / 0,888 / 0,888 | kn: 0,724 | ml: 0,638 | 0,786 / 0,704 / 0,654 |
| Frases en escritura nativa, 11 idiomas | 0,9956 | no disponible | no disponible | 0,9916 |

Nota del autor: distilka supera a Bhasha en CoLI kannada por proceder de la misma serie de shared task que sus datos de entrenamiento, pero Bhasha lidera en comentarios independientes de kannada (0,888 frente a 0,724). Los ficheros CoLI tienen una palabra por fila sin fronteras de frase, por lo que se puntuaron en ventanas contiguas de 12 palabras; los resultados sobre mensajes completos probablemente sean algo superiores.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB en fp32 para los 278 millones de parametros; aproximadamente 0,6 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura. En entornos de servidor, T4, L4, A10 o A100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con pipeline de `token-classification`, ONNX Runtime, o servidores de inferencia como TGI o vLLM (este ultimo orientado a generativos, por lo que el camino natural es transformers u ONNX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un encoder de 278 millones de parametros, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bhasha (`bhasha-lid-indic`) | 278 M | 12 indic + ingles | Nivel de palabra, romanizado y nativo | Apache 2.0 | Hugging Face |
| MixLID | no disponible | lenguas indias (solo escritura nativa) | Nivel de palabra | MIT | Hugging Face |
| distilka | no disponible (DistilBERT) | kannada + ingles | Nivel de palabra, kanglish | sin licencia declarada | Hugging Face |
| Malayalam-ingles XLM-R (Anjana2002) | no disponible (XLM-R) | malayalam + ingles | Nivel de palabra | sin licencia declarada | Hugging Face |
| muril-hinglish-lid | no disponible (MuRIL) | hindi + ingles | Nivel de frase/palabra | no disponible | Hugging Face |

Bhasha destaca por ser el unico de la comparativa con licencia Apache 2.0 explicita y cobertura simultanea de doce idiomas en romanizado y escritura nativa. MixLID tiene licencia MIT pero solo funciona en escritura nativa y rinde muy por debajo en los conjuntos comparados (0,44-0,49 frente a 0,72-0,95). distilka gana en CoLI kannada pero no generaliza igual de bien en comentarios independientes y carece de licencia declarada.

## Limitaciones y advertencias

- El rendimiento en tamil es notablemente inferior al resto (0,723 en CoLI Tamil frente a 0,903-0,952 en kannada y malayalam); el autor reconoce este punto y lo corrige en Bhasha v2 (0,72 a 0,94).
- Existe una version posterior (Bhasha v2) que supera a esta en tamil hablado y en el resto de conjuntos independientes, salvo en frases monolingues nativas y romanizadas, donde la diferencia es inferior a 0,005. Para nuevos desarrollos conviene evaluar v2.
- Riesgo de confusion entre lenguas dravidicas romanizadas: el propio autor documenta el caso de tamil clasificado como telugu.
- El modelo no es generativo y no soporta tool calling ni agentes; su unico uso es el etiquetado de tokens.
- La longitud de contexto no esta declarada; al derivar de XLM-RoBERTa-base, el limite practico es de 512 tokens, insuficiente para documentos largos sin troceado.
- Los resultados de CoLI se obtuvieron en ventanas de 12 palabras por falta de fronteras de frase, lo que introduce incertidumbre respecto a mensajes completos.
- No hay datos publicados sobre sesgos demograficos o dialectales; el modelo se entreno sobre datos de redes sociales, con el sesgo de dominio que ello implica (vocabulario informal, posibles desequilibrios por region).
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene validar el modelo sobre el dominio concreto de produccion antes de desplegarlo, dado que las metricas publicadas son del autor y no estan verificadas de forma independiente (`verified: false` en el model-index).
- El parametro `langs` mejora la precision cuando se conoce el par de idiomas, pero requiere informacion previa; sin el, el rendimiento baja entre 2 y 3 puntos en la mayoria de conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arunp0/bhasha-lid-indic
- Bhasha v2: https://huggingface.co/LatentAILabs/bhasha-lid-indic-v2
- Articulo en Towards AI: https://pub.towardsai.net/my-model-thought-tamil-was-telugu-open-source-language-id-for-hinglish-tanglish-and-kanglish-604547310cd0
- Resumen y FAQ: https://latentailabs.github.io/bhasha-language-id/
- Canal de YouTube del autor: https://www.youtube.com/@LatentAILabs
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
