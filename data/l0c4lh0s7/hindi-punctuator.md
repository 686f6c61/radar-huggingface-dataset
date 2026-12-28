# l0c4lh0s7/hindi-punctuator

## Resumen

hindi-punctuator es un modelo de clasificacion de tokens en hindi (devanagari) que restaura la puntuacion de transcripciones de voz sin modificar ninguna palabra. Esta desarrollado por l0c4lh0s7 como componente del pipeline de datos de Syrinx-3B, y se obtiene mediante fine-tuning completo de google/muril-base-cased, un transformer BERT multilingue de 12 capas y 237 millones de parametros.

Su proposito es corregir uno de los problemas clasicos de los sistemas ASR en hindi: las transcripciones salen sin puntuacion, lo que dificulta la lectura, la segmentacion en frases y el entrenamiento posterior de modelos de lenguaje. El modelo recibe palabras separadas por espacios, elimina la puntuacion existente (salvo la interna en numeros como `4,000` o `10:30`) y asigna a cada palabra una de seis etiquetas: nada, coma, danda (।), interrogacion, exclamacion o guion.

Es relevante porque aborda la tarea con un modelo pequeno y barato: entrenamiento en unos 6 minutos en una GPU de portatil de 6 GB e inferencia con aproximadamente 1 GB de memoria. Con 160 sub-tokens por ventana y una F1 micro de 0,879 sobre 600 clips de test de Rasa, ofrece un coste computacional muy inferior al de alternativas basadas en LLM o en modelos anclados al audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertForTokenClassification sobre MuRIL base (12 capas, hidden size 768, 12 cabezas de atencion, vocabulario de 197.285 tokens) |
| Parametros totales | 237 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 160 sub-tokens por ventana (los textos largos se dividen en ventanas solapadas alineadas a palabras) |
| Tipos de cuantizacion | Pesos en float16 safetensors; la inferencia de referencia se ejecuta en float32 con autocast bfloat16. No se documentan otras cuantizaciones |
| Idiomas soportados | hindi (devanagari) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16, 474 MB). Nota: el repositorio publica codigo y model card, pero los pesos no son publicos |

## Arquitectura y entrenamiento

El modelo es un BertForTokenClassification construido sobre google/muril-base-cased. Cada palabra recibe la etiqueta de su primer sub-token, y las etiquetas posibles son seis: `O` (sin marca), `COMMA` (,), `DANDA` (।), `QUESTION` (?), `EXCLAIM` (!) y `HYPHEN` (-). La entrada son palabras hindi separadas por espacios con la puntuacion eliminada, conservando los signos internos de numeros.

El entrenamiento consistio en un fine-tuning completo sobre 3.115 frases etiquetadas por un profesor LLM, con datos de texto de entrenamiento de Rasa Hindi y transcripciones web de estilo conversacional (IndicVoices, Lahaja, TED2020 y QED). Todas las etiquetas siguen una misma guia de estilo y una linea de etiquetas solo se acepta si sus palabras coinciden exactamente con la entrada, lo que garantiza que el texto no se altere. Para entradas largas, el wrapper de referencia `punctuate.py` divide la transcripcion en ventanas alineadas a palabras con solapamiento de aproximadamente un cuarto, y cada palabra toma su etiqueta de la ventana en la que queda mas lejos del borde.

## Capacidades

- Restauracion de puntuacion en transcripciones ASR en hindi escritas en devanagari, eligiendo entre nada, coma, danda, interrogacion, exclamacion o guion tras cada palabra.
- Preservacion estricta del texto: nunca modifica, inserta ni elimina palabras; solo coloca marcas entre ellas.
- Eliminacion de puntuacion preexistente en la entrada, con excepcion de los signos internos en numeros (`4,000`, `5.0`, `10:30`).
- Procesamiento de transcripciones largas mediante ventanas solapadas alineadas a palabras (wrapper `punctuate.py`), con hasta 160 sub-tokens por ventana.
- Clasificacion a nivel de palabra tomando la etiqueta del primer sub-token de cada palabra.
- Inferencia rapida y ligera: aproximadamente 1 GB de memoria GPU, con soporte de autocast bfloat16.
- No dispone de tool calling, modo de razonamiento, vision, audio ni otras capacidades generativas: es un clasificador de tokens de una sola tarea.

## Casos de uso

- Normalizacion de salidas ASR en hindi: tras un sistema de reconocimiento de voz, el modelo inserta comas, dandas y signos de interrogacion en la transcripcion sin alterar las palabras, lo que mejora la legibilidad de subtitulos y actas.
- Preparacion de datos para entrenar modelos de lenguaje: las transcripciones sin puntuacion de corpus de voz (IndicVoices, Lahaja, TED2020, QED) se segmentan en frases correctamente delimitadas antes de entrar en pipelines de preentrenamiento o fine-tuning, como ocurre en el pipeline de Syrinx-3B.
- Subtitulado y transcripcion de contenido audiovisual en hindi: segmentacion en frases de transcripciones de video o podcast para generar subtitulos legibles con delimitadores de frase correctos.
- Busqueda y recuperacion sobre transcripciones: la puntuacion restaurada permite dividir documentos en frases y mejorar la indexacion y el chunking en sistemas RAG sobre audio transcrito.
- Atencion al cliente basada en voz: limpieza de transcripciones de llamadas para almacenarlas en bases de conocimiento o resumenes posteriores, con coste de inferencia minimo (1 GB de GPU).
- Evaluacion y postprocesado de sistemas ASR: comparar transcripciones punctuadas frente a referencias para medir calidad de segmentacion, o como paso de postprocesado en pipelines de evaluacion de reconocimiento de voz en hindi.
- Prototipado en hardware modesto: al entrenarse en unos 6 minutos en una GPU de portatil de 6 GB y requerir aproximadamente 1 GB en inferencia, es viable para experimentos academicos o despliegues en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 600 clips de test de Rasa (retenidos):

| Metrica | Valor |
|---|---|
| F1 micro | 0,879 |
| F1 core | 0,869 |
| Coincidencia identica con la referencia | 480 de 600 clips |
| F1 en danda (।) | 0,952 |
| F1 en coma (,) | 0,815 |
| F1 en interrogacion (?) | 0,839 |

Comparativa con otros sistemas en los mismos clips de test:

| Sistema | F1 micro |
|---|---|
| hindi-punctuator | 0,879 |
| SCRIBE anchored (usa tambien el audio) | 0,846 |
| Gemma 3 4B anchored | 0,777 |
| Puntuacion propia de Rasa | 0,762 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB de memoria GPU segun el autor; los pesos en float16 ocupan 474 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizo en una GPU de portatil de 6 GB en unos 6 minutos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo GTX 1650, RTX 3050 o superiores) gracias a su huella de aproximadamente 1 GB.
- Opciones de despliegue: transformers (AutoModelForTokenClassification) con autocast bfloat16; el wrapper de referencia `punctuate.py` gestiona entradas largas y lotes. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un clasificador BERT de este tamano sin conversiones adicionales.
- Latencia y throughput estimados: no disponibles. El autor solo indica el tiempo de entrenamiento (unos 6 minutos) y el requisito de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | F1 micro en test Rasa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hindi-punctuator (l0c4lh0s7) | 237 M | 160 sub-tokens por ventana | Clasificador BERT sobre MuRIL base | 0,879 | Apache 2.0 | Codigo y model card publicos; pesos no publicos |
| SCRIBE anchored | no disponible | no disponible | Modelo anclado al audio | 0,846 | no disponible | no disponible |
| Gemma 3 4B anchored | 4 B (aproximado, segun nombre) | no disponible | LLM generativo anclado | 0,777 | no disponible | no disponible |
| Puntuacion propia de Rasa | no disponible | no disponible | Sistema integrado en Rasa | 0,762 | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio: solo se ofrecen el codigo de entrenamiento y la model card, por lo que el modelo no puede utilizarse directamente sin acceso al repositorio privado.
- Solo cubre hindi en devanagari; no hay soporte documentado para otros idiomas ni para texto en alfabeto latino.
- La ventana de entrada esta limitada a 160 sub-tokens; las transcripciones largas requieren el wrapper `punctuate.py` con ventanas solapadas, lo que anade dependencia de codigo externo.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de errores de puntuacion: la F1 en coma (0,815) es sensiblemente inferior a la de danda (0,952), por lo que las comas son el punto debil.
- El modelo esta entrenado sobre etiquetas destiladas de un profesor LLM con una guia de estilo concreta; puede no coincidir con convenciones editoriales distintas.
- La evaluacion se limita a 600 clips de Rasa; no hay datos sobre dominios muy alejados del estilo conversacional de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos publicos impide verificarlo en la practica sin acceso al autor.
- La inferencia de referencia debe ejecutarse con autocast bfloat16; usar otra precision podria degradar los resultados respecto a las metricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/l0c4lh0s7/hindi-punctuator
- Modelo base: https://huggingface.co/google/muril-base-cased
- Proyecto relacionado (Syrinx-3B): https://huggingface.co/l0c4lh0s7/syrinx-3B
- Dataset de entrenamiento (Rasa): ai4bharat/Rasa
- Paper de referencia (arxiv:2103.10730): https://arxiv.org/abs/2103.10730
