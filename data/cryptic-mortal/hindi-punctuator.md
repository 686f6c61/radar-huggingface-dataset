# cryptic-mortal/hindi-punctuator

## Resumen

hindi-punctuator es un modelo de clasificacion de tokens basado en MuRIL (google/muril-base-cased) que restaura la puntuacion en transcripciones de voz en hindi escritas en devanagari. Lo desarrolla el usuario cryptic-mortal como componente del pipeline de datos de Syrinx-3B (Inter IIT Tech Meet 15.0, Sarvam). El problema que resuelve es concreto: los sistemas ASR producen texto sin puntuacion, lo que degrada la legibilidad y complica tareas posteriores de procesamiento del lenguaje.

El modelo no modifica ninguna palabra del transcript: elimina la puntuacion existente y asigna a cada palabra una de seis etiquetas (`O`, `COMMA`, `DANDA`, `QUESTION`, `EXCLAIM`, `HYPHEN`), es decir, nada, coma, danda (।), interrogacion, exclamacion o guion. Con 237 millones de parametros y una ventana de 160 sub-tokens por fragmento, se entrena en unos 6 minutos en una GPU de portatil de 6 GB y requiere aproximadamente 1 GB de memoria en inferencia.

Es relevante ahora porque demuestra que un modelo pequeno, afinado sobre etiquetas destiladas de un profesor LLM, supera en micro-F1 a sistemas ancorados en audio como SCRIBE (0.846) y a modelos generativos como Gemma 3 4B (0.777), con un coste computacional muy inferior. Advertencia importante: segun la model card, los pesos no estan publicados en el repositorio; solo se distribuye el codigo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertForTokenClassification sobre MuRIL base (12 capas, hidden size 768, 12 cabezas de atencion, vocabulario de 197.285 tokens) |
| Parametros totales | 237 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 sub-tokens por ventana; entradas mas largas se dividen en ventanas solapadas alineadas por palabras mediante `punctuate.py` |
| Tipos de cuantizacion | no disponible (pesos en float16 safetensors; se cargan en float32 y se ejecuta bajo autocast bfloat16) |
| Idiomas soportados | hindi (hi), escritura devanagari |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float16, 474 MB); pesos no publicados en el repositorio |

## Arquitectura y entrenamiento

El modelo es un `BertForTokenClassification` construido sobre `google/muril-base-cased`, un encoder transformer con 12 capas, hidden size de 768, 12 cabezas de atencion y un vocabulario de 197.285 tokens disenado para lenguas indias. La cabeza de clasificacion predice una de seis etiquetas por token, y la etiqueta de cada palabra se lee del primer sub-token de la misma.

El entrenamiento consiste en un ajuste fino completo sobre 3.115 frases etiquetadas por un profesor LLM, con datos de texto de entrenamiento de Rasa en hindi y transcripciones web de estilo conversacional (IndicVoices, Lahaja, TED2020, QED), no prosa editada. Cada etiqueta sigue una unica guia de estilo y una linea de etiquetas solo se acepta si sus palabras coinciden exactamente con la entrada. El preprocesado elimina la puntuacion existente salvo las marcas dentro de numeros (como `4,000` o `10:30`). El entrenamiento se completo en aproximadamente 6 minutos en una GPU de portatil de 6 GB.

## Capacidades

- Restauracion de puntuacion en transcripciones ASR en hindi: inserta coma, danda, interrogacion, exclamacion o guion tras cada palabra, o ninguna marca.
- Preservacion exacta de las palabras: el modelo solo coloca marcas entre palabras, por lo que el texto del transcript no se altera.
- Procesamiento de entradas largas: el wrapper de referencia `punctuate.py` divide transcripts de mas de 160 sub-tokens en ventanas alineadas por palabras con solapamiento de aproximadamente un cuarto; cada palabra toma su etiqueta de la ventana donde esta mas lejos del borde.
- Manejo de numeros y horas: conserva marcas internas como `4,000`, `5.0` o `10:30` durante la limpieza previa.
- Clasificacion de tokens por palabra: la etiqueta se asigna a partir del primer sub-token de cada palabra.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni modo de pensamiento; su unica tarea es la clasificacion de puntuacion.

## Casos de uso

- Postprocesado de transcripts ASR en hindi: tras la salida de un sistema de reconocimiento de voz, el modelo anade puntuacion sin tocar las palabras, lo que mejora la legibilidad del transcript para revision humana o para su publicacion.
- Preparacion de datos para entrenamiento de LLM: el modelo forma parte del pipeline de datos de Syrinx-3B; se usa para puntuar transcripciones de Rasa, IndicVoices, Lahaja, TED2020 y QED antes de incorporarlas a un corpus de entrenamiento.
- Subtitulado y transcripcion de video: se aplica sobre transcripts de audio en hindi para segmentar frases con dandas y signos de interrogacion, facilitando la division en subtitulos legibles.
- Sistemas de atencion al cliente con ASR: en un flujo de voz a texto, el modelo restaura la puntuacion para que las respuestas del agente o los resumenes posteriores trabajen con texto bien delimitado.
- Indexacion y busqueda sobre transcripciones: al insertar dandas y comas, las transcripciones se pueden dividir en frases para indexado, recuperacion o resumen sin cambiar el contenido textual.
- Evaluacion comparativa de sistemas de puntuacion: sirve como referencia ligera (1 GB de VRAM, inferencia en bfloat16) frente a enfoques ancorados en audio o modelos generativos de mayor tamano en tareas de restauracion de puntuacion en hindi.
- Normalizacion de texto para pipelines NLP: la eliminacion controlada de puntuacion previa (conservando marcas en numeros) y la reasignacion uniforme de etiquetas permiten homogeneizar transcripts de distintas fuentes bajo una unica guia de estilo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 600 clips de test de Rasa no vistos:

| Metrica | Valor |
|---|---|
| micro-F1 | 0.879 |
| core-F1 | 0.869 |
| Salida identica a la referencia | 480 de 600 clips |
| F1 en `।` (danda) | 0.952 |
| F1 en `,` (coma) | 0.815 |
| F1 en `?` (interrogacion) | 0.839 |

Comparacion con otros sistemas en la misma tarea (micro-F1):

| Sistema | micro-F1 |
|---|---|
| hindi-punctuator (este modelo) | 0.879 |
| SCRIBE ancorado (usa audio) | 0.846 |
| Gemma 3 4B ancorado | 0.777 |
| Puntuacion propia de Rasa | 0.762 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB de memoria GPU segun la model card.
- Precision de ejecucion: el modelo se carga en float32 y se ejecuta bajo autocast bfloat16, tanto en CPU como en GPU.
- Entrenamiento: aproximadamente 6 minutos en una GPU de portatil de 6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, series RTX 20/30/40) e incluso en CPU con autocast bfloat16.
- Opciones de despliegue: libreria `transformers` (`AutoTokenizer`, `AutoModelForTokenClassification`); el wrapper de referencia `punctuate.py` admite uso por linea de comandos con `--text` o con ficheros de entrada y salida (un transcript por linea). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | micro-F1 (test Rasa) | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| hindi-punctuator | 237 M | Clasificacion de tokens sobre MuRIL, solo texto | 0.879 | apache-2.0 | No publicados en el repositorio (solo codigo) |
| SCRIBE ancorado | no disponible | Ancorado en audio | 0.846 | no disponible | no disponible |
| Gemma 3 4B ancorado | 4 B (aproximado, segun nombre) | Modelo generativo ancorado | 0.777 | no disponible | no disponible |
| Puntuacion propia de Rasa | no disponible | Sistema integrado en Rasa | 0.762 | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio: la model card indica que solo se distribuyen el codigo y la tarjeta del modelo; los fragmentos que cargan `cryptic-mortal/hindi-punctuator` requieren los pesos, que no son publicos. El repositorio aparece como privado en el ejemplo de uso.
- Solo soporta hindi en devanagari; no hay soporte multilingue declarado.
- La ventana de inferencia del ejemplo es de 160 sub-tokens; los transcripts mas largos dependen del wrapper `punctuate.py` para dividirse en ventanas solapadas alineadas por palabras.
- El modelo no modifica palabras por diseno, por lo que no corrige errores del ASR ni normaliza el texto; solo inserta marcas.
- Las etiquetas de entrenamiento provienen de un profesor LLM destilado, por lo que los sesgos o errores de ese profesor pueden reflejarse en la puntuacion predicha.
- El modelo se entrena con transcripciones de estilo conversacional (Rasa, IndicVoices, Lahaja, TED2020, QED), no con prosa editada; su rendimiento en texto formal o de otros dominios no esta documentado.
- No se han publicado datos sobre sesgos, tasas de alucinacion (no aplica en sentido generativo, pero si errores de etiquetado) ni evaluaciones fuera de los 600 clips de test de Rasa.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de pesos publicos limita su uso practico en produccion sin acceso al repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cryptic-mortal/hindi-punctuator
- Modelo base: https://huggingface.co/google/muril-base-cased
- Proyecto Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
- Dataset Rasa (ai4bharat/Rasa): https://huggingface.co/datasets/ai4bharat/Rasa
- Paper de MuRIL (arXiv:2103.10730): https://arxiv.org/abs/2103.10730
