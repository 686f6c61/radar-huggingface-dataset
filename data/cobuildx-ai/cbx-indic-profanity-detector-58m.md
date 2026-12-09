# CobuildX-AI/cbx-indic-profanity-detector-58M

## Resumen

cbx-indic-profanity-detector-58M es un clasificador de contenido ofensivo desarrollado por CobuildX-AI, diseñado para detectar lenguaje soez, insultos, discurso de odio y contenido sexual en 12 lenguas de la India y en inglés. El modelo parte de jhu-clsp/mmBERT-small, al que se le ha podado el vocabulario a los 40.000 tokens realmente utilizados por estas lenguas y se ha destilado desde un mmBERT-base afinado, dando como resultado un encoder de 57,6 millones de parametros con licencia Apache-2.0.

El modelo resuelve un problema concreto de moderacion de contenido en entornos multilingues y de code-mixing: comentarios escritos en escritura nativa, en alfabeto latino romanizado o mezclando idiomas dentro de la misma frase. Devuelve cuatro etiquetas independientes (`profanity`, `insult`, `hate`, `sexual`) mas un indicador global `offensive`, lo que permite distinguir no solo si un texto es ofensivo sino por que lo es.

Su relevancia practica esta en el coste: con 57,6 millones de parametros y latencias de 14 ms por comentario corto en CPU (8 hilos, fp32) y 51 ms por bloque de 256 tokens, es viable como primera capa de filtrado en pipelines de moderacion de alto volumen antes de recurrir a modelos generativos mas caros. Existe en tres tamanos (58M, 36M y 17M), lo que permite ajustar el equilibrio entre precision y coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base mmBERT-small con vocabulario podado a 40.000 tokens |
| Parametros totales | 57.551.621 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens por fragmento; `classify_document` encadena bloques de 256 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de tipo `feature-extraction`/`text-classification` con 57,6 millones de parametros, derivado de jhu-clsp/mmBERT-small. La innovacion principal es la poda del vocabulario original a los 40.000 tokens que efectivamente cubren las 12 lenguas indicas y el ingles, lo que reduce el tamano del embedding y acelera la inferencia. Sobre esa base se aplico destilacion desde un mmBERT-base previamente afinado para la tarea, y se anaden cinco cabezas de clasificacion multi-etiqueta (cuatro etiquetas especificas mas la bandera global `offensive`), cada una con su propio umbral calibrado sobre validacion para maximizar F1.

El entrenamiento se apoya en un conjunto de datos compuesto por comentarios de redes sociales (aproximadamente 300 por lengua en el split de test) y pasajes web de FineWeb-2, con etiquetado realizado por dos LLM de forma independiente (Gemma 4 31B y Claude Haiku 5.5) siguiendo una guia de anotacion escrita, y un tercer LLM (Claude Sonnet 5.5) resolviendo desacuerdos. No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de un clasificador discriminativo, el ajuste fino supervisado es el mecanismo principal. Es destacable que el modelo no procesa contexto conversacional ni imagenes: juzga exclusivamente el texto de entrada.

## Capacidades

- Clasificacion multi-etiqueta de contenido ofensivo: `profanity`, `insult`, `hate`, `sexual` y bandera agregada `offensive`.
- Deteccion en escritura nativa (devanagari, bengali, tamil, telugu, kannada, malayalam, gujarati, gurmukhi, oriya, assames, arabe-urdu), en transliteracion latina (romanized) y en texto code-mixed.
- Procesamiento por lotes: `classify` acepta listas y devuelve listas.
- Procesamiento de documentos largos mediante `classify_document`, que fragmenta en bloques de 256 tokens y devuelve la puntuacion maxima por etiqueta y el numero de bloques marcados.
- Umbrales configurables por etiqueta para ajustar el equilibrio precision/recall en produccion.
- Distincion entre palabras malsonantes con sentido sexual literal (etiqueta `profanity`) y contenido sexual explicito o propuestas sexuales (etiqueta `sexual`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de clasificacion, no un modelo generativo.
- No soporta vision, audio ni modo thinking.

## Casos de uso

- Moderacion de comentarios en plataformas de redes sociales: el modelo clasifica cada comentario en 14 ms (CPU) y permite descartar de forma automatica el contenido claramente ofensivo antes de enviarlo a revision humana, usando la bandera `offensive` como disparador y las cuatro etiquetas para priorizar la cola de revision.
- Filtrado de toxicidad en secciones de comentarios de medios digitales en lenguas indicas: al soportar escritura nativa y romanizada, cubre el habito real de los usuarios de escribir hindi o tamil en alfabeto latino sin necesidad de un paso previo de transliteracion.
- Moderacion de chats y foros con code-mixing (hinglish, tanglish, etc.): el modelo esta entrenado explicitamente para texto que mezcla ingles con lenguas indicas dentro de la misma frase, un escenario que los clasificadores anglocentricos suelen fallar.
- Deteccion de discurso de odio por casta, religion, etnia o genero: la etiqueta `hate` permite a equipos de confianza y seguridad localizar ataques dirigidos a grupos protegidos, con la advertencia de que su F1 (0,49) es el mas bajo del conjunto y requiere revision humana.
- Pre-filtrado en pipelines de anotacion: al ser un modelo pequeno y rapido, puede usarse como primera etapa para seleccionar candidatos que luego se etiquetan con LLM o con anotadores humanos, reduciendo el coste de anotacion en corpus multilingues.
- Cumplimiento normativo y auditoria de contenido generado por usuarios: integrado como endpoint compatible con Text Embeddings Inference, permite registrar de forma sistematica que porcentaje de contenido de una plataforma se marca como ofensivo por lengua y por etiqueta.
- Moderacion en aplicaciones de mensajeria y comunidades: con 0,2 GB de repo y pesos safetensors, puede desplegarse en el mismo servidor que la aplicacion sin GPU dedicada, procesando colas de mensajes en CPU.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test gold (3.980 textos, etiquetados por LLM, sin revision humana) a los umbrales publicados:

| Etiqueta | Precision | Recall | F1 | PR-AUC |
|---|---:|---:|---:|---:|
| profanity | 0,92 | 0,70 | 0,80 | 0,91 |
| insult | 0,89 | 0,56 | 0,69 | 0,84 |
| hate | 0,55 | 0,45 | 0,49 | 0,52 |
| sexual | 0,96 | 0,76 | 0,85 | 0,95 |
| offensive (global) | 0,87 | 0,91 | 0,89 | 0,96 |

Umbrales de referencia: profanity 0,50; insult 0,55; hate 0,46; sexual 0,81; offensive 0,42. Sobre textos limpios del gold (1.693), la proporcion marcada por alguna etiqueta no se recoge completa en la informacion disponible. La model card menciona ademas una evaluacion de recall de `hate` sobre Hindi HateCheck (2.488 casos de test), pero el valor numerico queda truncado en la informacion proporcionada. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (57,6M de parametros ocupan aproximadamente 230 MB); en fp16, unos 115 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3060 no aportan ventaja significativa frente a CPU para lotes pequenos.
- Cabe holgadamente en cualquier GPU consumer, e incluso en CPU: la model card reporta 14 ms por comentario corto y 51 ms por bloque de 256 tokens en CPU de 8 hilos en fp32.
- Opciones de despliegue: transformers con el paquete `cbx_profanity` (clase `ProfanityClassifier`), pipeline `text-classification` de transformers y endpoints compatibles con Text Embeddings Inference segun los tags del repositorio.
- Throughput estimado: no disponible de forma agregada; a partir de la latencia por comentario en CPU se puede estimar el orden de decenas de comentarios por segundo por nucleo, pero no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| cbx-indic-profanity-detector-58M | 57,6M | 256 tokens | 12 indicas + en | Apache-2.0 | Multi-etiqueta, code-mixed, disponible en 58M/36M/17M |
| cbx-indic-profanity-detector-36M | no disponible | no disponible | 12 indicas + en | Apache-2.0 | Variante mas pequena del mismo autor |
| cbx-indic-profanity-detector-17M | no disponible | no disponible | 12 indicas + en | Apache-2.0 | Variante mas pequena del mismo autor |
| jhu-clsp/mmBERT-small (modelo base) | no disponible | no disponible | multilingue | no disponible | Encoder base sin cabeza de clasificacion de toxicidad |

No se dispone en la informacion proporcionada de comparaciones con clasificadores de toxicidad alternativos (por ejemplo, modelos tipo HateBERT o clasificadores multilingues de terceros), por lo que la comparativa se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- El conjunto de test gold fue etiquetado por LLM sin revision humana, por lo que las metricas publicadas contienen errores de etiquetado y deben interpretarse como una estimacion.
- El recall de `insult` (0,56) y `hate` (0,45) es bajo: el modelo es preciso pero omite muchos casos reales. La etiqueta `hate` tiene un F1 de 0,49 y no es fiable como unico criterio de decision.
- Los umbrales calibrados sobre una muestra equilibrada pueden comportarse de forma muy distinta en produccion: la model card advierte que bajar umbrales para ganar recall puede triplicar la proporcion de textos limpios marcados.
- El modelo solo lee 256 tokens; los textos mas largos se truncan y requieren `classify_document`, que agrega por maximo y puede perder contexto entre fragmentos.
- No ve la conversacion, la imagen ni el video a los que se refiere un comentario, lo que limita la deteccion de ironia, sarcasmo y ataques contextuales.
- Sesgos no documentados en la informacion disponible; al entrenarse con datos de redes sociales y web, puede heredar sesgos de esos corpus, especialmente en la etiqueta `hate` por casta, religion o region.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si de falsos positivos y falsos negativos; la model card incluye ejemplos de errores propios del modelo.
- La licencia Apache-2.0 permite uso comercial, pero la model card insiste en que es una ayuda para revisores humanos, no un juez del contenido ni de las personas.
- Cobertura desigual: Gujarati, Punjabi, Odia y Assamese no tienen datos de comentarios etiquetados en el test gold, solo pasajes web, por lo que su rendimiento en dominios de redes sociales es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indic-profanity-detector-58M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Referencia citada en la model card: Hindi HateCheck (Röttger et al. 2022), sin enlace directo en la informacion disponible.
