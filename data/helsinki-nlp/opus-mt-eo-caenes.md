# Helsinki-NLP/opus-mt-eo-caenes

## Resumen

`Helsinki-NLP/opus-mt-eo-caenes` es un modelo de traduccion automatica neuronal de la familia OPUS-MT, desarrollado por el grupo de investigacion en NLP de la Universidad de Helsinki. Concretamente es un modelo MarianMT multilingue que traduce desde esperanto hacia tres idiomas destino: ingles, espanol y catalan, seleccionables mediante etiquetas de idioma en la propia frase de entrada (`>>eng<<`, `>>spa<<`, `>>cat<<`).

El modelo resuelve el problema de la traduccion desde una lengua de bajos recursos como el esperanto hacia lenguas de mayor difusion. Al agrupar tres pares de traduccion en un unico modelo multilingue se reduce el coste de despliegue frente a mantener tres modelos separados, manteniendo un tamano de pesos de aproximadamente 76,9 millones de parametros y un repositorio de 0,2 GB.

Es relevante ahora porque forma parte de la linea actualizada de modelos OPUS-MT publicada en diciembre de 2025, entrenada con datos paralelos de Tatoeba y evaluada sobre FLORES-200, con licencia doble Apache 2.0 / CC-BY 4.0 que facilita su uso comercial. Su tamano reducido permite inferencia en CPU o en GPU de consumo, lo que lo hace adecuado para pipelines de traduccion ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) |
| Parametros totales | 76.939.521 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas en el repo) |
| Idiomas soportados | eo (origen); en, es, ca (destino) |
| Licencia | Apache 2.0 OR CC-BY 4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Pipeline | translation |
| Descargas (Hub) | 90 |
| Likes (Hub) | 1 |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder de tipo MarianMT, la arquitectura estandar de la familia OPUS-MT, con 76.939.521 parametros en total. El modelo es multilingue en el lado destino: la lengua de salida se controla anteponiendo a la frase origen una etiqueta (`>>eng<<` para ingles, `>>spa<<` para espanol, `>>cat<<` para catalan).

El entrenamiento se realizo con datos paralelos de Tatoeba y FLORES-200 como conjunto de desarrollo. Los recuentos de pares de frases indicados son: 672.931 pares ca-eo, 4.677.945 pares es-eo y 5.000.000 pares eo-en. No se detalla en la model card informacion sobre tecnicas de alineacion, RLHF, DPO ni otros ajustes posteriores; la model card unicamente indica los datos y el conjunto de desarrollo. Se recomienda citar el articulo de Tiedemann et al. (2024) sobre OPUS-MT si se emplea el modelo.

## Capacidades

- Traduccion automatica desde esperanto hacia ingles, espanol y catalan.
- Seleccion explicita del idioma destino mediante etiquetas de prefijo (`>>eng<<`, `>>spa<<`, `>>cat<<`).
- Procesamiento por lotes de frases: la API de `MarianTokenizer` acepta listas de textos con padding y truncation.
- Traduccion de texto plano; no se indica soporte para HTML, Markdown u otro formato estructurado.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada a los cuatro idiomas listados (eo como origen y en, es, ca como destino).

## Casos de uso

- Traduccion de contenido en esperanto a espanol: articulos, entradas de blog o documentacion escritos en esperanto pueden convertirse a castellano usando la etiqueta `>>spa<<`, aprovechando que es uno de los pares con mas datos de entrenamiento (4.677.945 pares es-eo).
- Traduccion al catalan de material en esperanto: con 672.931 pares ca-eo es el par con menos datos, pero apto para contenidos generales; util en proyectos editoriales o de localizacion hacia catalan.
- Traduccion al ingles como paso intermedio de pipelines multilingues: la etiqueta `>>eng<<` permite obtener una version en ingles de textos en esperanto, util como "pivote" antes de traducir a otros idiomas no soportados directamente.
- Procesado por lotes de corpus: el ejemplo de la model card muestra el uso con `batch` y `padding=True`, por lo que es adecuado para traducir grandes colecciones de frases cortas o medianas en entornos de investigacion.
- Normalizacion de datasets de investigacion: por ejemplo, convertir frases en esperanto de un corpus paralelo a espanol o catalan para tareas de alineacion o evaluacion.
- Despliegue ligero en entornos sin GPU: con 76,9 millones de parametros y 0,2 GB de pesos, el modelo puede ejecutarse en CPU o en una GPU de consumo para servicios de traduccion de baja latencia y bajo volumen.
- Integracion en aplicaciones educativas o de aprendizaje de idiomas: traduccion de frases cortas desde esperanto hacia los tres idiomas destino para ejercicios o glosarios automaticos.

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 (BLEU y ChrF++):

| Par de idiomas | BLEU | ChrF++ |
|---|---:|---:|
| epo-spa | 19,98 | 49,11 |
| epo-cat | 28,35 | 55,42 |
| epo-eng | 37,47 | 63,09 |

No se han publicado en la informacion disponible resultados de comparacion con otros modelos en MMLU, HumanEval, GSM8K u otros benchmarks no relacionados con traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP32 si se redondea al peso del modelo (76,9 M parametros * 4 bytes ~ 0,31 GB) mas overhead de activaciones y KV cache, por lo que en la practica puede requerir entre 0,5 y 1 GB en funcion de la longitud y el tamano del lote.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; no requiere A100 ni H100. Funciona en GPU de consumo de gama baja y media (por ejemplo, GTX 1050, RTX 2060, RTX 3060, RTX 4090).
- Cabe en GPU de consumo: si, con amplio margen; tambien es viable en CPU.
- Opciones de despliegue: `transformers` con `MarianMTModel` y `MarianTokenizer` es la via documentada. No se confirma en la informacion disponible soporte especifico de vLLM, llama.cpp, Ollama ni TGI; al ser un modelo MarianMT con pesos safetensors, lo habitual es servirlo con `transformers` o con el servidor de inferencia de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-eo-caenes` (este) | 76,9 M | eo -> en, es, ca | Apache 2.0 OR CC-BY 4.0 | Hub | BLEU FLORES: epo-eng 37,47; epo-spa 19,98; epo-cat 28,35 |
| Otros modelos OPUS-MT de la familia | no disponible | pares bilingues individuales | Apache 2.0 / CC-BY 4.0 | Hub | no disponible |
| Modelos NMT genericos multilingues (p. ej. NLLB) | no disponible | cientos de idiomas | no disponible en esta ficha | Hub | no disponible |

La informacion disponible no incluye comparativas publicadas con modelos alternativos para el par esperanto -> en/es/ca; la unica referencia de rendimiento son los valores FLORES de la model card.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado con Tatoeba y FLORES-200, puede reflejar los sesgos de esos corpus.
- Riesgo de alucinacion: propio de modelos NMT; en frases muy largas o con vocabulario fuera de dominio puede generar traducciones incorrectas o truncadas.
- Limitaciones de idioma: unicamente se soportan esperanto como lengua origen y en/es/ca como destino; el tag `eo` en el apartado de idiomas no implica traduccion hacia esperanto.
- El par eo-ca tiene considerablemente menos datos de entrenamiento (672.931 pares) que eo-es (4.677.945) y eo-en (5.000.000), lo que se traduce en un BLEU mas bajo en FLORES para epo-cat (28,35) frente a epo-spa (19,98) y epo-eng (37,47).
- La model card no detalla la longitud de contexto; para frases largas conviene trocear el texto manualmente.
- Restricciones de licencia: se puede usar bajo Apache 2.0 o CC-BY 4.0 a eleccion; si se usa CC-BY 4.0 es necesario dar atribucion. No se indica ninguna restriccion de uso comercial en la informacion proporcionada.
- Es necesario aplicar correctamente las etiquetas de idioma destino (`>>eng<<`, `>>spa<<`, `>>cat<<`); sin la etiqueta correspondiente el comportamiento puede no estar definido.
- En produccion conviene validar la salida en pares de bajos recursos (eo-ca) con metricas propias y revision humana para contenido sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-eo-caenes
- Articulo de OPUS-MT (Tiedemann et al., 2024): https://doi.org/10.1007/s10579-023-09704-w
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Tatoeba (datos de entrenamiento): https://tatoeba.org
- FLORES-200 (conjunto de desarrollo): https://github.com/facebookresearch/flores
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT-train
