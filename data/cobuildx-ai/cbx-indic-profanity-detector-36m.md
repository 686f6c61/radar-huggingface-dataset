# CobuildX-AI/cbx-indic-profanity-detector-36M

## Resumen

cbx-indic-profanity-detector-36M es un clasificador de contenido ofensivo desarrollado por CobuildX-AI, disenado para detectar lenguaje obsceno, insultos, discurso de odio y contenido sexual en 12 idiomas de la India (hindi, bengali, marathi, tamil, telugu, kannada, malayalam, gujarati, punyabi, odia, assames y urdu) ademas de ingles. El modelo acepta texto en escritura nativa, en transliteracion latina (romanizado) y en formato code-mixed, un escenario muy comun en redes sociales del subcontinente.

Tecnicamente es un fine-tuning de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT multilingue, del que conserva 11 de sus 22 capas originales. El resultado son 36,5 millones de parametros (frente a los 58M del modelo base completo), lo que lo hace extremadamente ligero: segun la model card procesa un comentario corto en unos 8 ms en CPU con 8 hilos y fp32, y un fragmento completo de 256 tokens en unos 27 ms.

El modelo devuelve cuatro etiquetas independientes (profanity, insult, hate, sexual) mas una quinta cabecera agregada (offensive) que actua como el indicador mas fiable. Se distribuye bajo licencia Apache-2.0 y esta pensado como herramienta de apoyo para moderacion humana, no como juez automatico. Su relevancia actual radica en cubrir un hueco poco atendido: la moderacion de contenido en idiomas indicos con soporte real para code-mixing y transliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), mmBERT-small destilado a 11 de 22 capas |
| Parametros totales | 36.456.965 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens por pasada (textos mas largos se truncan; `classify_document` trocea en bloques de 256) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar via transformers) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en (escritura nativa, romanizada y code-mixed) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder multilingue de la familia ModernBERT. La version publicada elimina una de cada dos capas (11 de las 22 originales), quedando en 36,5M de parametros, y se ha destilado a partir de un mmBERT-base afinado previamente para la misma tarea. La model card menciona otras variantes de tamano: 58M (el small completo) y 17M.

La tarea es clasificacion multi-etiqueta: cinco cabeceras (profanity, insult, hate, sexual y offensive) que se activan de forma independiente. Los umbrales publicados, elegidos sobre validacion para maximizar F1, son: profanity 0.85, insult 0.51, hate 0.44, sexual 0.94 y offensive 0.41. El conjunto de evaluacion ("gold test set") consta de 3.980 textos nunca vistos en entrenamiento: unos 300 comentarios de redes sociales por idioma (procedentes de los splits de test de los datasets de origen; sin datos para gujarati, punyabi, odia y assames, que carecen de comentarios etiquetados) y unos 107 pasajes web por idioma indico extraidos de FineWeb-2 y reservados del entrenamiento. El etiquetado del gold se realizo con dos LLM de forma independiente (Gemma 4 31B y Claude Haiku 5.5) siguiendo una guia de anotacion escrita, con Claude Sonnet 5.5 resolviendo desacuerdos; ningun humano reviso las etiquetas. La model card no detalla el volumen total de tokens de entrenamiento ni si hubo RLHF o DPO (no aplicable en un encoder de clasificacion).

## Capacidades

- Clasificacion multi-etiqueta de contenido ofensivo con cinco salidas: profanity, insult, hate, sexual y offensive.
- Soporte nativo de 12 idiomas indicos mas ingles, en escritura nativa, romanizada y code-mixed.
- Procesamiento por lotes: `classify()` acepta una lista de textos y devuelve una lista de resultados.
- Procesamiento de documentos largos mediante `classify_document()`, que trocea en bloques de 256 tokens y devuelve la puntuacion maxima por etiqueta y el numero de bloques marcados.
- Umbrales configurables por etiqueta para ajustar el equilibrio precision/recall.
- Distincion semantica entre uso literal y mencion: noticias sobre crimenes, educacion sexual, medicina o criticas politicas se consideran limpias.
- Inferencia en CPU y GPU; el paquete inicializa en `meta` y asigna pesos en CPU antes de mover a dispositivo.
- No soporta tool calling, agentes ni generacion de texto: es un encoder de clasificacion, no un modelo generativo.

## Casos de uso

- Moderacion de comentarios en plataformas de redes sociales: el modelo clasifica cada comentario en milisegundos y la cabecera `offensive` (recall 0.91) permite derivar a revision humana solo los casos sospechosos, reduciendo el volumen de la cola de moderacion.
- Filtrado previo en foros y comunidades de habla indico: con soporte para texto romanizado y code-mixed, detecta insultos escritos en alfabeto latino que los filtros basados en escritura nativa no capturan.
- Moderacion de chats en directo: la latencia de 8 ms por comentario corto en CPU permite clasificar en tiempo real sin GPU dedicada.
- Analisis de toxicidad en investigacion social: las cuatro etiquetas independientes permiten medir por separado la prevalencia de obscenidad, insulto, odio y contenido sexual en corpus multilingues.
- Triaje de resenas y comentarios en plataformas de comercio electronico: `classify_document()` procesa resenas largas por bloques y devuelve la puntuacion maxima, util para detectar abusos en textos extensos.
- Deteccion de anuncios sexuales o de escort: la etiqueta `sexual` (precision 0.96, F1 0.83) esta disenada especificamente para publicidad de pornografia, escort y sex-chat.
- Filtrado de datasets de entrenamiento: el modelo puede ejecutarse sobre grandes volumenes de texto para eliminar contenido ofensivo antes de usarlo en el preentrenamiento de otros modelos, gracias a su tamano reducido y su velocidad en CPU.

## Benchmarks y rendimiento

Resultados en el gold test set (3.980 textos) con los umbrales publicados:

| Etiqueta | Precision | Recall | F1 | PR-AUC |
|---|---:|---:|---:|---:|
| profanity | 0.96 | 0.55 | 0.70 | 0.90 |
| insult | 0.87 | 0.58 | 0.70 | 0.83 |
| hate | 0.54 | 0.48 | 0.51 | 0.48 |
| sexual | 0.96 | 0.74 | 0.83 | 0.94 |
| offensive | 0.87 | 0.91 | 0.89 | 0.96 |

La model card incluye ademas una tabla comparativa con las variantes de 58M y 17M y con el recall de `hate` en Hindi HateCheck (Rottger et al. 2022; 2.488 casos de test odiosos), pero los datos de esa tabla no estan completos en la informacion disponible. No se han publicado resultados en benchmarks genericos como MMLU, HumanEval o GSM8K, que no aplican a un encoder de clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (36,5M de parametros, aproximadamente 146 MB de pesos); en fp16 o int8 cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en todas, incluida una GTX 1050 o integradas modernas.
- Opciones de despliegue: transformers (libreria nativa), text-embeddings-inference (el tag `text-embeddings-inference` y `endpoints_compatible` esta presente en el repo), y en general cualquier runtime compatible con safetensors y transformers. No se documenta soporte explicito para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: segun la model card, aproximadamente 8 ms por comentario corto en CPU (8 hilos, fp32) y unos 27 ms por bloque completo de 256 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable. Como referencia cualitativa, la propia model card menciona las variantes de 58M y 17M del mismo autor, que comparten arquitectura y datos de entrenamiento. Cualquier comparacion con clasificadores de toxicidad genericos (por ejemplo, modelos basados en XLM-R o en detoxify) requeriria datos que no estan disponibles en esta ficha.

## Limitaciones y advertencias

- Las etiquetas del gold test set fueron generadas por LLM, no por anotadores humanos, por lo que contienen errores y los benchmarks deben interpretarse con cautela.
- La etiqueta `hate` es la mas debil: F1 0.51 y PR-AUC 0.48, con precision 0.54 y recall 0.48; no es fiable como unico criterio para moderar discurso de odio.
- Las etiquetas `profanity` e `insult` son precisas pero conservadoras (recall 0.55 y 0.58); pierden muchos casos reales. La cabecera `offensive` es la mas fiable (recall 0.91) y deberia usarse para decidir si un texto requiere atencion.
- Bajar los umbrales aumenta el recall pero dispara los falsos positivos: segun la model card, umbrales ajustados sobre una muestra mitad ofensiva elevaron el F1 de profanity/insult en unos 0.05 a costa de triplicar la proporcion de textos limpios marcados.
- El modelo solo ve el texto: no tiene acceso a la conversacion, la imagen ni el video a los que se refiere un comentario, lo que limita la desambiguacion de ironia y contexto.
- Ventana de 256 tokens por pasada; los textos mas largos se truncan si no se usa `classify_document()`.
- No hay datos etiquetados de comentarios para gujarati, punyabi, odia y assames, por lo que el rendimiento en esos idiomas esta menos validado.
- El modelo es una ayuda para revisores humanos, no un juez de contenido ni de personas; no deberia usarse para sanciones automaticas sin supervision.
- Licencia Apache-2.0: permite uso comercial, pero el autor recomienda leer la seccion de uso previsto y descargo de responsabilidad antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indic-profanity-detector-36M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Hindi HateCheck (Rottger et al. 2022): referencia citada en la model card, sin URL directa en la informacion disponible
- FineWeb-2: dataset citado como fuente de pasajes web, sin URL directa en la informacion disponible
