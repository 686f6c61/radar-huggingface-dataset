# kushal-sathyanarayan/Sirigannada-2B-Grounded-QA

## Resumen
Sirigannada-2B-Grounded-QA es un adaptador LoRA PEFT sobre el modelo base Sirigannada-2B, una continuacion de Gemma 2 2B entrenada para kannada. Lo desarrolla kushal-sathyanarayan y resuelve un problema concreto: hacer que un modelo pequeno responda preguntas unicamente a partir de un pasaje proporcionado y que sea capaz de rechazar la respuesta cuando el pasaje no la contiene. El modelo base, sin el adaptador, tiende a responder siempre (un 98% de las veces en preguntas trampa), lo que lo hace poco fiable para tareas de question answering con grounding documental.

El adaptador anade la capacidad de abstenerse con dos etiquetas fijas: "Not in the passage" en ingles y "ಸಂದರ್ಭದಲ್ಲಿ ಉತ್ತರ ಇಲ್ಲ" en kannada. Esta pensado para aplicaciones de pregunta-respuesta sobre documentos propios (estilo NotebookLM) que corren en local, con un consumo de memoria que cabe en un portatil de 16 GB. El adaptador ocupa 83 MB en float32 y suma 20,7 millones de parametros al modelo base de 2,6 mil millones.

Es relevante porque demuestra que el ajuste fino supervisado ligero puede corregir un comportamiento de alucinacion sistematico en un modelo pequeno y en un idioma de bajos recursos como el kannada, con una evaluacion preinscrita y conjuntos de test sellados. La licencia es la de Gemma, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2 2B continuado en kannada) con adaptador LoRA PEFT |
| Parametros totales | 2,6 mil millones (modelo base); adaptador: 20.766.720 parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en float32, 83 MB) |
| Idiomas soportados | kannada (kn) e ingles (en); pregunta y pasaje deben estar en el mismo idioma |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre Sirigannada-2B, que a su vez es Gemma 2 2B con entrenamiento continuado en kannada. La tarea es extractiva: dado un pasaje y una pregunta, el modelo debe copiar el span de respuesta del pasaje o emitir la etiqueta de rechazo. Se usa un prompt fijo de tres ejemplos (three shot) por idioma, con etiquetas de campo ("Passage", "Question", "Answer" en ingles; equivalentes en kannada).

El entrenamiento consistio en ajuste fino supervisado sobre 31.997 ejemplos procedentes de SQuAD 2.0 e IndicSQuAD, con 60 minutos de entrenamiento en una unica A100. La evaluacion fue preinscrita: los hiperparametros se eligieron sobre conjuntos de desarrollo y los conjuntos de test en ingles y kannada se abrieron una sola vez. No se menciona RLHF ni DPO en la informacion disponible. La innovacion principal no es arquitectonica sino de comportamiento: ensenar la abstencion calibrada en un modelo que por defecto responde siempre.

## Capacidades
- Question answering extractivo sobre un pasaje dado, en ingles y kannada.
- Abstencion explicita cuando el pasaje no contiene la respuesta, con etiquetas fijas por idioma.
- Copia de spans literales del pasaje (no genera respuestas libres).
- Manejo de preguntas sin respuesta (trampa) y de pasajes que no corresponden a la pregunta.
- Funcionamiento en local en hardware de consumo (portatil de 16 GB).
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso.
- No soporta pregunta en un idioma sobre pasaje en otro.

## Casos de uso
- Pregunta-respuesta sobre documentos propios con recuperacion: se leen los pasajes recuperados uno a uno y se para en la primera respuesta; el adaptador permite descartar pasajes irrelevantes sin inventar.
- Verificacion de si un pasaje responde a una pregunta: util en pipelines de RAG para filtrar candidatos antes de generar la respuesta final.
- Question answering extractivo en kannada: uno de los pocos recursos ajustados para esta tarea en ese idioma, con rechazo calibrado.
- Aplicacion de escritorio tipo NotebookLM: el modelo y el adaptador caben en 16 GB y responden en aproximadamente un segundo en ingles y unos segundos en kannada.
- Investigacion sobre abstencion y grounding en idiomas de bajos recursos: el diseno preinscrito y los test sellados facilitan la reproducibilidad.
- Auditoria de respuestas documentales: el rechazo explicito reduce el riesgo de afirmaciones sin respaldo en entornos donde la trazabilidad es obligatoria.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| SQuAD 2.0, 30 articulos de train reservados | F1 estilo SQuAD 2.0 (answerable + unanswerable) | 80,07 |
| SQuAD 2.0, 30 articulos de train reservados | Exact match | 71,78 |
| SQuAD 2.0, preguntas answerable (HasAns) | F1 | 80,43 |
| SQuAD 2.0, preguntas unanswerable (NoAns) | Precision de rechazo | 79,33 |
| SQuAD 2.0, preguntas answerable | Precision de respuesta correcta | 86,0 |
| MultiWikiQA Kannada, articulos completos | Answerable respondidas bien (juzgado) | 38,4 |
| MultiWikiQA Kannada | Answerable respondidas mal (menor es mejor) | 6,8 |
| MultiWikiQA Kannada | Preguntas con respuesta eliminada, rechazadas | 92,8 |
| MultiWikiQA Kannada | Preguntas de fichero incorrecto, rechazadas | 99,2 |

Comparaciones declaradas en la model card frente al modelo base en el mismo pipeline: en ingles, rechazo de preguntas trampa del 79% frente al 55%, respuestas correctas a answerable del 86% frente al 63%, F1 de 80,1 frente a 57,5. En kannada, respuestas erroneas del 7% frente al 10% y rechazo de preguntas con respuesta eliminada del 93% frente al 89%.

## Requisitos de hardware
- VRAM estimada: el adaptador suma 83 MB en float32; el modelo base de 2,6 mil millones en bfloat16 requiere aproximadamente 5-6 GB, por lo que el conjunto cabe en 16 GB de RAM/VRAM.
- GPU recomendadas: A100 para entrenamiento (60 minutos); para inferencia basta una GPU consumer con 8 GB o mas, o incluso CPU/MPS.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060, 4060, 4090) y en portatiles de 16 GB.
- Opciones de despliegue: transformers con PEFT; el autor usa `attn_implementation="eager"`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia: aproximadamente un segundo por respuesta en ingles y unos segundos en kannada en la aplicacion completa, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Sirigannada-2B-Grounded-QA | 2,6 B + 20,7 M (LoRA) | no disponible | QA extractivo con abstencion en kannada e ingles | Gemma Terms of Use |
| Sirigannada-2B-base | 2,6 B | no disponible | Gemma 2 2B continuado en kannada, sin abstencion | Gemma Terms of Use |
| Gemma 2 2B | 2,6 B | no disponible | Modelo generalista multilingue | Gemma Terms of Use |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias
- No es una base de conocimiento: sin pasaje no puede responder de forma fiable.
- No sirve para respuestas libres largas, resumenes, razonamiento entre pasajes ni chat.
- Requiere que pregunta y pasaje esten en el mismo idioma.
- El prompt es fijo (tres ejemplos por idioma); desviarse de el puede degradar el comportamiento.
- Riesgo de alucinacion residual: aunque reduce los rechazos fallidos, no los elimina por completo.
- Evaluacion declarada por el autor y no verificada de forma independiente; los conjuntos de test son pequenos en algunos casos.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a la Gemma Prohibited Use Policy y a las condiciones de Google.
- Rendimiento en kannada claramente inferior al ingles (38,4% de acierto en answerable en MultiWikiQA).
- No se documentan sesgos especificos ni cuantizaciones validadas.

## Enlaces
- Hugging Face: https://huggingface.co/kushal-sathyanarayan/Sirigannada-2B-Grounded-QA
- Modelo base: https://huggingface.co/kushal-sathyanarayan/Sirigannada-2B-base
- Dataset SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset IndicSQuAD: https://huggingface.co/datasets/l3cube-pune/indic-squad
- Dataset MultiWikiQA: https://huggingface.co/datasets/alexandrainst/multi-wiki-qa
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Paper referenciado (arxiv:2505.03688): https://arxiv.org/abs/2505.03688
- Paper referenciado (arxiv:2408.00118): https://arxiv.org/abs/2408.00118
