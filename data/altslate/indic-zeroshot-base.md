# altslate/indic-zeroshot-base

## Resumen

indic-zeroshot-base es un clasificador de texto zero-shot para lenguas de la India, hinglish e ingles, desarrollado por el usuario altslate. Se construye sobre jhu-clsp/mmBERT-base y se publica como un modelo NLI (inferencia de lenguaje natural) compatible con el pipeline `zero-shot-classification` de Hugging Face: se le pasa un texto y una lista de etiquetas candidatas en ingles, y devuelve una puntuacion de pertenencia para cada una sin necesidad de reentrenar. Cuenta con 307.531.778 parametros y un repositorio de 0,6 GB.

El modelo aborda un problema concreto: la mayoria de los clasificadores zero-shot multilingues disponibles rinden de forma irregular en lenguas indias y practicamente no cubren el hinglish escrito en alfabeto latino, habitual en la atencion al cliente telefonica en la India. Segun la model card, supera en su rango de tamano a alternativas como mDeBERTa-v3-base-xnli y xlm-roberta-large-xnli en la media de sus pruebas (0,732 frente a 0,610 y 0,607), y es especialmente fuerte en emocion del interlocutor (0,879) y en hinglish (0,900).

Su relevancia actual radica en la combinacion de licencia Apache-2.0 para uso comercial, un tamano contenido (308M) que permite despliegue en hardware modesto y una cobertura de 13 idiomas (12 lenguas indias mas ingles). No obstante, la model card reconoce que alternativas mas grandes como bge-m3-zeroshot-v2.0 (568M) obtienen mejores resultados globales, sobre todo en intencion y en temas de SIB-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), base jhu-clsp/mmBERT-base |
| Parametros totales | 307.531.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, pa, or, as, ur, en (mas hinglish en alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, inicializado desde jhu-clsp/mmBERT-base y afinado como modelo NLI para clasificacion zero-shot. La cabeza de clasificacion sigue el esquema de dos etiquetas habitual en los modelos zeroshot-v2.0 de MoritzLaurer: indice 0 corresponde a `entailment` e indice 1 a `not_entailment`. El pipeline de Hugging Face transforma cada par (texto, etiqueta candidata) en una hipotesis mediante una plantilla en ingles y puntua la probabilidad de implicacion.

El entrenamiento combina texto abierto de la web (con licencia ODC-By) y mensajes sinteticos etiquetados por un modelo con licencia MIT. Segun la model card, no se utilizaron datos de test ni para el entrenamiento ni para la seleccion del checkpoint; esta se hizo sobre splits de desarrollo separados. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot de texto con etiquetas candidatas arbitrarias definidas en el momento de la inferencia.
- Clasificacion de temas sobre textos en 12 lenguas indias y en ingles (evaluado con SIB-200).
- Deteccion de emocion del interlocutor en conversaciones de atencion al cliente (enfado, calma, confusion, alegria).
- Clasificacion de intencion y de tipo de llamada en contextos de soporte telefonico.
- Procesamiento de hinglish escrito en alfabeto latino, con rendimiento destacado (0,900 en las pruebas de llamadas).
- Analisis de sentimiento multilingue.
- Funciona con el pipeline `zero-shot-classification` de transformers sin modificaciones, con plantillas de hipotesis personalizables.
- No dispone de tool calling, capacidades de agente, vision ni audio: es exclusivamente un clasificador de texto.

## Casos de uso

- Triaje de llamadas de atencion al cliente: el modelo clasifica cada transcripcion o linea de llamada en categorias como "refund delay", "new connection" o "password reset" sin reentrenar, lo que permite enrutar tickets a la cola adecuada en 9 lenguas indias y en hinglish.
- Deteccion de emocion en tiempo real: con la plantilla "The caller sounds {}.", permite marcar conversaciones con clientes enfadados (0,879 de precision media en lenguas indias) para escalarlas a un agente humano.
- Moderacion y clasificacion de contenido en foros y redes: etiquetado de publicaciones en hindi, tamil, bengali o urdu por tema (deportes, politica, salud, viajes) usando SIB-200 como referencia de rendimiento.
- Analisis de encuestas y feedback abierto: agrupacion de respuestas de clientes en categorias de sentimiento y tema sin disponer de un conjunto etiquetado previo para cada lengua.
- Clasificacion de intencion en chatbots: el modelo puntua la intencion del usuario antes de derivar a un flujo conversacional, con especial utilidad en despliegues donde no hay datos etiquetados por idioma.
- Enrutamiento de correos y mensajes de soporte: clasificacion de mensajes entrantes en categorias operativas definidas por el negocio, aprovechando que las etiquetas se escriben en ingles aunque el texto este en una lengua india.
- Investigacion en linguistica computacional: evaluacion rapida de tecnicas de clasificacion zero-shot en lenguas de bajos recursos, dado que el modelo es pequeno (308M) y de licencia permisiva.

## Benchmarks y rendimiento

Resultados de la model card: precision de etiqueta unica sobre los splits de test. MAIN es la media de SIB-200 Indic y llamadas Indic.

| Modelo | Tamano | SIB-200 Indic (12) | SIB-200 en | Llamadas Indic (9) | Llamadas Hinglish | Llamadas en | Sentimiento (12) | MAIN |
|---|---|---|---|---|---|---|---|---|
| indic-zeroshot-base | 308M | 0,623 | 0,824 | 0,840 | 0,900 | 0,892 | 0,841 | 0,732 |
| mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 | 279M | 0,590 | 0,686 | 0,630 | 0,627 | 0,723 | 0,881 | 0,610 |
| xlm-roberta-large-xnli | 560M | 0,513 | 0,593 | 0,702 | 0,701 | 0,723 | 0,849 | 0,607 |
| bge-m3-zeroshot-v2.0 | 568M | 0,770 | 0,819 | 0,844 | 0,793 | 0,938 | 0,943 | 0,807 |

Llamadas por tarea (media sobre los 9 conjuntos de lenguas indias):

| Modelo | Intencion | Emocion | Tipo de llamada |
|---|---|---|---|
| indic-zeroshot-base | 0,776 | 0,879 | 0,868 |
| mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 | 0,725 | 0,667 | 0,513 |
| xlm-roberta-large-xnli | 0,901 | 0,620 | 0,587 |
| bge-m3-zeroshot-v2.0 | 0,926 | 0,729 | 0,870 |

Llamadas por idioma (indic-zeroshot-base / mDeBERTa / bge-m3-zeroshot): hindi 0,901 / 0,663 / 0,867; hinglish 0,900 / 0,627 / 0,793; bengali 0,808 / 0,681 / 0,851; marati 0,837 / 0,543 / 0,837; tamil 0,779 / 0,584 / 0,792; telugu 0,847 / 0,612 / 0,871; kannada 0,734 / 0,562 / 0,859; malayalam 0,851 / 0,642 / 0,821; gujarati 0,903 / 0,758 / 0,903; ingles 0,892 / 0,723 / 0,939.

SIB-200 por idioma (indic-zeroshot-base / mDeBERTa / bge-m3-zeroshot): hindi 0,755 / 0,686 / 0,794; urdu 0,711 / 0,574 / 0,774; marati 0,681 / 0,564 / 0,794; tamil 0,667 / 0,652 / 0,789; assames 0,652 / 0,515 / 0,662; bengali 0,632 / 0,632 / 0,765; telugu 0,627 / 0,657 / 0,809; punyabi 0,608 / 0,574 / 0,735; malayalam 0,559 / 0,647 / 0,760; kannada 0,549 / 0,632 / 0,809; gujarati 0,539 / 0,613 / 0,784; odia 0,495 / 0,333 / 0,765; ingles 0,824 / 0,686 / 0,819.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,2 GB en precision fp32 (308M parametros), y menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El modelo cabe tambien en CPU para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: pipeline `zero-shot-classification` de transformers (requiere transformers >= 4.48 y torch), servidores de inferencia compatibles con transformers como TGI; no se documenta soporte especifico para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAIN (zero-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-zeroshot-base | 308M | no disponible | 0,732 | Apache-2.0 | Hugging Face |
| mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 | 279M | no disponible | 0,610 | MIT | Hugging Face |
| xlm-roberta-large-xnli | 560M | no disponible | 0,607 | MIT | Hugging Face |
| bge-m3-zeroshot-v2.0 | 568M | no disponible | 0,807 | MIT | Hugging Face |

indic-zeroshot-base es el mas preciso de su rango en emocion y hinglish, y el mejor en SIB-200 en ingles (0,824). bge-m3-zeroshot-v2.0, casi el doble de grande, lidera en la media global, en temas Indic y en intencion. mDeBERTa y xlm-roberta-large quedan por detras en la mayoria de las pruebas de llamadas, aunque xlm-roberta-large destaca en intencion (0,901).

## Limitaciones y advertencias

- En temas de SIB-200 en lenguas indias (0,623) queda por detras de bge-m3-zeroshot-v2.0 (0,770); en gujarati, kannada, malayalam y telugu es superado por mDeBERTa.
- En clasificacion de intencion (0,776) es inferior a xlm-roberta-large-xnli (0,901) y a bge-m3-zeroshot-v2.0 (0,926).
- En sentimiento, mDeBERTa obtiene mejor resultado (0,881 frente a 0,841).
- Las etiquetas y las plantillas deben escribirse en ingles, incluso para texto en lenguas indias; usar etiquetas en el idioma del texto puede degradar el rendimiento.
- El rendimiento en odia es bajo (0,495 en SIB-200), por lo que no es recomendable como clasificador principal en esa lengua.
- El modelo es un clasificador NLI: no genera texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se traduce en asignaciones erroneas de etiqueta cuando el texto es ambiguo o el dominio se aleja de los datos de entrenamiento (web abierta y mensajes sinteticos).
- Los datos de llamadas de prueba son sinteticos, generados por un modelo y filtrados por una pasada ciega; el rendimiento en llamadas reales puede diferir.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes (ODC-By) si se redistribuye el modelo.
- No se documentan sesgos especificos ni la longitud maxima de contexto; conviene validar ambos aspectos antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-zeroshot-base
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- mDeBERTa-v3-base-xnli-multilingual-nli-2mil7: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7
- xlm-roberta-large-xnli: https://huggingface.co/joeddav/xlm-roberta-large-xnli
- bge-m3-zeroshot-v2.0: https://huggingface.co/MoritzLaurer/bge-m3-zeroshot-v2.0
