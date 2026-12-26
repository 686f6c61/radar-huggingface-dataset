# Megiola/albanian-ner-mdeberta-v3-wikiann

## Resumen

`albanian-ner-mdeberta-v3-wikiann` es un modelo de reconocimiento de entidades nombradas (NER) para albanés desarrollado por Megiola Kelaj en el marco de su tesis de máster en la University of New York Tirana (2026), titulada *Named Entity Recognition for Albanian: Modeling Albania-Specific Entities in a Low-Resource Setting*. Se trata de un fine-tuning de `microsoft/mdeberta-v3-base` sobre la partición albanesa del corpus WikiANN (`unimelb-nlp/wikiann`), orientado a etiquetar entidades de tipo persona (PER), organización (ORG) y localización (LOC) en textos en albanés (código de idioma `sq`).

El modelo resuelve la tarea de token classification en un idioma de bajos recursos como el albanés, donde los recursos anotados son escasos. Con 278.224.135 parámetros y un contexto de entrenamiento de 256 subtokens, es un encoder de tamaño base con licencia MIT, lo que facilita su integración en pipelines de transformers y su uso en producción sin restricciones comerciales.

Es relevante ahora porque el autor documenta tanto el rendimiento en el dominio de entrenamiento (Wikipedia) como su degradación en texto administrativo y parlamentario, y publica un test set anotado específicamente para entidades albanesas administrativas. Esa transparencia sobre las convenciones de anotación y la variabilidad entre semillas lo convierte en una referencia útil para quien necesite evaluar si un NER entrenado en WikiANN sirve para texto real de gobierno o prensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (mDeBERTa-v3-base), encoder transformer con atención desenredada y embeddings de posición mejorados |
| Parametros totales | 278.224.135 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 subtokens (longitud máxima usada durante el entrenamiento; no se especifica la ventana nativa ampliada del encoder) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en safetensors; no se documentan conversiones a GGUF, int8 ni int4) |
| Idiomas soportados | albanés (`sq`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un encoder multilingüe de la familia DeBERTa-v2 con atención desenredada (contenido y posición calculados por separado) y embeddings de posición relativos mejorados. Sobre esa base se añade una cabeza de token classification para las etiquetas PER, ORG y LOC, entrenada con etiquetado por primer subtoken (*first-subword labelling*) y precisión fp32.

El entrenamiento se realizó sobre WikiANN-sq con particiones de 5.000 / 1.000 / 1.000 frases (Rahimi et al. 2019). Hiperparámetros: learning rate 3e-05, batch size 16, 5 épocas, planificador lineal con 10% de warm-up, weight decay 0.01, longitud máxima de 256 subtokens, semilla 3 (de tres semillas evaluadas en la tesis) y una única NVIDIA T4. La selección del mejor checkpoint se hizo por F1 de validación en WikiANN. No se reporta RLHF, DPO ni datos sintéticos adicionales; el proceso es un fine-tuning supervisado convencional.

## Capacidades

- Reconocimiento de entidades nombradas en albanés con las etiquetas PER (persona), ORG (organización) y LOC (localización).
- Agregación de subtokens en entidades completas mediante `aggregation_strategy="first"`, tal y como se muestra en la model card.
- Integración directa con la librería `transformers` mediante el pipeline `token-classification`.
- Compatible con inferencia en endpoints propios (`endpoints_compatible` en los metadatos).
- No soporta la categoría MISC ni otras etiquetas fuera de PER, ORG y LOC.
- No se documentan capacidades de tool calling, comportamiento agéntico, razonamiento multi-paso, visión ni audio; es un modelo puramente discriminativo de etiquetado por token.

## Casos de uso

- Extracción de entidades en artículos de Wikipedia y textos enciclopédicos en albanés: es el dominio de entrenamiento, donde el modelo alcanza exactamente la F1 reportada en la tabla de benchmarks, por lo que es adecuado para enriquecer corpus de texto enciclopédico con anotaciones PER/ORG/LOC.
- Preprocesado de corpus para estudios lingüísticos o digital humanities sobre albanés: permite generar anotaciones automáticas de personas, organizaciones y lugares en colecciones documentales antes de una revisión manual.
- Construcción de grafos de conocimiento a partir de noticias o blogs en albanés: el modelo puede servir como extractor inicial de entidades para alimentar un enlazador a Wikidata, siempre que se valide en el dominio concreto.
- Indexación y búsqueda semántica de documentos albaneses: las etiquetas generadas por token classification permiten construir filtros facetados por persona, organización o lugar en un motor de búsqueda.
- Prototipado rápido en el pipeline de `transformers`: la API mostrada en la model card (`pipeline("token-classification", ...)`) permite integrar el modelo en unos minutos para demos o pruebas de concepto.
- Investigación sobre NER en idiomas de bajos recursos: el modelo y su test set administrativo asociado sirven como línea base reproducible para trabajos académicos sobre albanés o sobre la brecha entre WikiANN y texto real.
- Anonimización asistida de documentos administrativos: aunque la precisión en dominio administrativo es limitada (F1 global de 0,684 en el test set administrativo), el modelo puede usarse como primer filtro de nombres de personas antes de una pasada de revisión humana.

## Benchmarks y rendimiento

Resultados reportados por el autor (micro F1, coincidencia exacta de entidad):

| Conjunto de test | PER | ORG | LOC | Global |
|---|---|---|---|---|
| WikiANN-sq test (Wikipedia, 1.000 frases) | 0,963 | 0,914 | 0,937 | 0,937 |
| Test set de NER administrativo albanés (parlamento y gobierno, 691 frases) | 0,898 | 0,566 | 0,858 | 0,684 |

Resumen de variabilidad entre las tres semillas evaluadas en la tesis:

| Conjunto de test | F1 medio | Rango entre semillas | Checkpoint publicado |
|---|---|---|---|
| WikiANN-sq test | 0,935 ± 0,002 | 0,933 – 0,937 | semilla 3 (0,937) |
| Test set administrativo | 0,630 ± 0,071 | 0,550 – 0,684 | semilla 3 (0,684) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Un checkpoint de 278 millones de parámetros en fp32 ocupa aproximadamente 1,1 GB en disco, tal y como refleja el tamaño del repositorio; la inferencia en fp32 en GPU requiere del orden de 1,1 GB de VRAM más los estados de activación, dentro del rango habitual de cualquier GPU consumer.
- GPU de investigación citada en el entrenamiento: una única NVIDIA T4, lo que indica que el fine-tuning es asequible en una GPU de gama media.
- Cabe en GPU consumer como RTX 3090, RTX 4090 o RTX 4060 Ti, así como en GPUs de datacenter (A100, H100) sin necesidad de paralelismo de modelo.
- También es viable la inferencia en CPU para lotes pequeños, dado el tamaño base del encoder, aunque no se documentan cifras de latencia.
- Opciones de despliegue documentadas: pipeline de `transformers` (model card) e integración con endpoints propios por la etiqueta `endpoints_compatible`. No se proporcionan guías para vLLM, llama.cpp, Ollama ni TGI; el formato safetensors en fp32 permite cargarlo directamente con `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura base | Parámetros | Contexto | F1 WikiANN-sq | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Megiola/albanian-ner-mdeberta-v3-wikiann` | mDeBERTa-v3-base | 278 M | 256 subtokens | 0,937 | MIT | Hugging Face (31 descargas) |
| `microsoft/mdeberta-v3-base` | mDeBERTa-v3-base | 278 M | no disponible | no disponible (modelo base sin fine-tuning de NER) | MIT | Hugging Face |
| NER albanés estándar en WikiANN (p. ej. modelos xlm-roberta-base entrenados en WikiANN-sq) | XLM-RoBERTa-base | ~278 M | no disponible | no disponible en la información proporcionada | MIT | no disponible |

No se dispone de resultados de benchmarks de alternativa alguna en la información proporcionada, por lo que la comparativa cuantitativa con otros NER albaneses queda pendiente de publicación.

## Limitaciones y advertencias

- Dominio: entrenado exclusivamente sobre Wikipedia. En texto parlamentario y administrativo pierde aproximadamente 30 puntos de F1 global (0,937 en WikiANN frente a 0,684 en el test set administrativo).
- Convenciones de anotación: las etiquetas de WikiANN provienen de enlaces de Wikipedia, de modo que el modelo suele marcar como entidades documentos (leyes, estrategias), cargos laborales y palabras genéricas de institución que los manuales de NER tratan como palabras corrientes, y corta incorrectamente nombres largos de instituciones albanesas con artículos de enlace (*e, i, të, së*).
- La caída no es solo de dominio: según el análisis del autor, la mayor parte se manifiesta ya en el test set AlbNER (también Wikipedia), por lo que procede principalmente de diferencias de convención de anotación.
- No cubre la categoría MISC; solo PER, ORG y LOC.
- Alta variabilidad entre semillas en texto nuevo: las tres semillas puntúan 0,656, 0,550 y 0,684 en el test set administrativo frente a 0,933–0,937 en WikiANN, por lo que no es recomendable usarlo en producción sin evaluación propia en el dominio objetivo y sin revisión humana.
- Riesgo de fragmentación de entidades largas por la heurística de etiquetado del primer subtoken.
- Licencia MIT: permite uso comercial sin restricción documentada, con obligación de mantener el aviso de copyright y de atribución al autor.
- No se documenta el rendimiento en otros idiomas; la etiqueta de idioma es exclusivamente `sq`.
- El modelo tiene un número muy bajo de descargas (31) y ningún like, por lo que no cuenta con validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Megiola/albanian-ner-mdeberta-v3-wikiann
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Dataset de entrenamiento: https://huggingface.co/datasets/unimelb-nlp/wikiann
- Test set administrativo albanés: https://huggingface.co/datasets/Megiola/albanian-admin-ner-test
- Tesis citada: Kelaj, M. (2026). *Named Entity Recognition for Albanian: Modeling Albania-Specific Entities in a Low-Resource Setting.* MSc thesis, University of New York Tirana.
