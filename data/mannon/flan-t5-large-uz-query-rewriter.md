# Mannon/flan-t5-large-uz-query-rewriter

## Resumen

`Mannon/flan-t5-large-uz-query-rewriter` es un modelo de reescritura de consultas (query rewriting) en uzbeko, obtenido mediante fine-tuning con LoRA de `google/flan-t5-large`. Su funcion es transformar transcripciones ruidosas de ASR (reconocimiento automatico del habla) de llamadas telefonicas en preguntas limpias y completas, listas para alimentar un sistema de recuperacion (RAG) en un pipeline de voz a voz de baja latencia. Forma parte del trabajo "Enhancing Retrieval Robustness through ASR-Aware Query Rewriting in Low-Latency Voice-to-Voice RAG for Uzbek".

El modelo se distribuye en la raiz del repositorio como un checkpoint completo de flan-t5-large con el adaptador LoRA fusionado (safetensors en fp32), listo para `AutoModelForSeq2SeqLM`, y en la carpeta `adapter/` como adaptador LoRA original (r=16, alpha=32, dropout 0.05, modulos objetivo `q` y `v`, 4,7 M de parametros). El tokenizador es el de flan-t5-large sin cambios. El autor lo marca explicitamente como version de prueba, entrenada y evaluada unicamente con datos sinteticos.

Su relevancia radica en el nicho: muy pocos modelos publicos abordan la reescritura de consultas en uzbeko para RAG vocal, y este ejemplo documenta de forma transparente el pipeline completo (generacion de datos, entrenamiento, evaluacion y codigo de inferencia), lo que lo hace util como referencia metodologica ademas de como componente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer), base `google/flan-t5-large` |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado; el adaptador LoRA tiene 4,7 M de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens de entrada (truncado al final); 64 tokens de salida |
| Tipos de cuantizacion | no disponible (pesos en fp32; al ser safetensors estandar es convertible a GGUF/8-bit/4-bit con herramientas externas) |
| Idiomas soportados | uzbeko (`uz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo con LoRA fusionado) + adaptador PEFT en `adapter/` |
| Tamano del repo | 3,2 GB |
| Pipeline | text2text-generation (etiquetado como text-generation en el Hub) |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-large`, un transformer encoder-decoder de la familia T5 afinado con instrucciones. Sobre el se aplico un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo `q` y `v` (4,7 M de parametros entrenables). La configuracion de entrenamiento fue: learning rate 5e-5, batch 8 con acumulacion de gradientes 4, weight decay 0,01, label smoothing 0,1, schedule coseno con warmup del 10 %, optimizador Adafactor, 5 epocas y seleccion del mejor checkpoint por ROUGE-L en validacion. El adaptador se fusiono posteriormente en los pesos base para publicar el modelo completo en la raiz.

Los datos son completamente sinteticos: se parte de preguntas limpias en uzbeko de un conjunto de dominio legal (CQA-Lex, mas algunas frases convertidas en preguntas) y se corrompen con reglas para simular ASR: muletillas de apertura de llamada ("alo, eshitilyaptimi, haligi ..."), muletillas intermedias, una palabra repetida, sustituciones foneticas ("qanday" -> "qanaqa", "kredit" -> "kiredit") y variantes de apostrofes. No se uso audio ni un sistema ASR real. De un pool de 15.200 pares se usaron 5.000 para reescritura (4.000 entrenamiento / 500 validacion / 500 test) mas 110 pares de evaluacion reservados (4 de ellos alargados deliberadamente por encima de 128 tokens). El formato de registro es JSON con `call_id`, `instruction`, `input` y `output`; la entrada es el prefijo de instruccion mas la transcripcion normalizada en apostrofes, con maximo 128 tokens.

## Capacidades

- Reescritura de consultas: convierte transcripciones ruidosas de ASR en preguntas limpias y completas en uzbeko.
- Eliminacion de ruido de ASR simulado: muletillas, palabras repetidas, sustituciones foneticas y variantes de apostrofes.
- Normalizacion de apostrofes uzbekos (`oʻ`, `gʻ` -> `o'`, `g'`) como paso previo recomendado en el pipeline de inferencia.
- Generacion condicionada por instruccion textual (prefijo fijo "Rewrite the noisy Uzbek ASR transcript into a clean, complete Uzbek question:").
- Integracion en pipelines RAG: la salida esta pensada para alimentar un recuperador (el paper usa ModernUzBERT + BM25 + RRF, no incluido en el repo).
- No soporta tool calling, function calling ni uso como agente multi-paso.
- No tiene modo de razonamiento extendido, vision ni audio.
- Multilingue: solo uzbeko; no se documenta comportamiento en otros idiomas.

## Casos de uso

- Atencion al cliente con IVR vocal en uzbeko: la transcripcion ASR de la llamada se pasa al modelo para obtener una pregunta limpia que se envia al recuperador de la base de conocimiento; el limite de 128 tokens encaja con consultas habladas cortas.
- RAG de voz a voz de baja latencia: el modelo se situa entre el ASR y el retriever; con ~232 ms por consulta (beam search 4, batch 20 en V100S) es viable en un bucle conversacional de turnos rapidos.
- Normalizacion de consultas para buscadores internos en uzbeko: limpiar entradas de usuario con ruido tipico de dictado por voz antes de la busqueda lexica o vectorial.
- Prototipado academico de query rewriting para idiomas de bajos recursos: el repo incluye pipeline de datos, entrenamiento, evaluacion (ROUGE, exact match, Recall@k, MRR@k, BERTScore) y tests unitarios, util como plantilla reproducible.
- Generacion de datos sinteticos de ruido ASR: el script `build_real_uzbek_dataset.py` sirve para construir pares ruido/pregunta limpia en otros dominios legales o administrativos.
- Filtro de preprocesado en sistemas de transcripcion de reuniones o llamadas: convertir fragmentos hablados en preguntas formuladas antes de indexarlos o responderlos.
- Evaluacion comparativa de tecnicas de adaptacion eficiente (LoRA) sobre modelos T5 en un idioma especifico, con configuracion y metricas publicadas.

## Benchmarks y rendimiento

Metricas reportadas por el autor (ROUGE a nivel de palabra sobre texto en minusculas y con apostrofes normalizados):

| Conjunto | n | ROUGE-1 | ROUGE-L | Exact match |
|---|---|---|---|---|
| Split de test de reescritura | 500 | 88,41 | 88,41 | 9,2 % |
| 110 pares reservados (sinteticos, mismo procedimiento) | 110 | 83,57 | 83,57 | 5,45 % |

Comprobaciones adicionales (NVIDIA V100S):

| Metrica | Valor |
|---|---|
| Tokens `<unk>` en test tras normalizar apostrofes | 0 |
| Tokens por palabra de transcripcion | 4,75 |
| Entradas de test truncadas por superar 128 tokens | 29,0 % |
| Latencia por consulta (beam search 4, batch 20) | ~232 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint completo se publica en fp32 y el repo ocupa 3,2 GB. Como referencia orientativa, un T5-large (~770 M de parametros) en fp32 ronda los 3 GB de pesos, por lo que la inferencia cabe con holgura en GPU de 8-16 GB; en cuantizaciones de 8 o 4 bits (convertibles con herramientas externas, no publicadas en el repo) el consumo baja a ~1-2 GB.
- GPU recomendadas: el autor midio latencia en NVIDIA V100S; cualquier GPU con >=8 GB (RTX 3060/4060/4090, A10, L4, A100, H100) es suficiente para inferencia.
- Cabe en GPU de consumo: si, en tarjetas consumer de 8 GB o mas en fp32, y en 4-6 GB con cuantizacion.
- Opciones de despliegue: `transformers` (`AutoModelForSeq2SeqLM`), text-generation-inference (el Hub lo marca como `endpoints_compatible`), y conversion a GGUF/llama.cpp/Ollama o vLLM/TGI segun soporte de T5 en cada runtime (no documentado en el repo).
- Latencia y throughput: ~232 ms por consulta con beam search de 4 y batch 20 en V100S; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| `Mannon/flan-t5-large-uz-query-rewriter` | base flan-t5-large (no verificado) + LoRA 4,7 M | 128 tokens entrada / 64 salida | Reescritura de consultas uzbeko | Apache 2.0 | Version de prueba, datos sinteticos |
| `google/flan-t5-large` (base) | ~780 M (dato externo, no en la ficha) | 512 tokens (dato externo) | Instrucciones generales multilingues | Apache 2.0 | Modelo base; no especializado en uzbeko ni en reescritura ASR |
| `google/flan-t5-base` / `small` | no disponible en la informacion | no disponible | Instrucciones generales | Apache 2.0 | Alternativas mas ligeras del mismo linaje, sin fine-tuning uzbeko |

No se dispone de otros modelos comparables de query rewriting en uzbeko en la informacion proporcionada; la comparativa con alternativas especificas de la misma tarea queda como "no disponible".

## Limitaciones y advertencias

- Todos los pares de entrenamiento y evaluacion son sinteticos (ruido por reglas sobre preguntas limpias); el modelo no se ha entrenado ni evaluado con salida ASR real de llamadas reales, a diferencia del corpus del paper.
- Sesgo de plantillas: cuatro plantillas de preguntas sobre normas legales cubren aproximadamente el 72 % de las 15.200 salidas, y muchas respuestas citan fragmentos de documento entre comillas angulares («...»). En preguntas libres fuera de esas plantillas el modelo puede distorsionar palabras o insertar citas «...» incorrectas (el autor da un ejemplo de "nafaqaga chiqmoqchi edim..." deformado).
- El ruido de entrada es limitado: muletillas ("alo", "haligi", "eee", "a-a-a"), palabras repetidas y variantes ortograficas; no cubre errores ASR mas severos.
- Truncamiento: el 29 % de las entradas de test superan los 128 tokens y se cortan al final (habitualmente una formula de cortesia), lo que puede perder informacion de la consulta.
- Exact match bajo (9,2 % en test, 5,45 % en reservados): las salidas son parafrasis, no copias literales; no usar donde se exija fidelidad exacta.
- Solo uzbeko; no hay garantia de comportamiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor marca el modelo como version de prueba y advierte de su naturaleza sintetica.
- El script de evaluacion de recuperacion del repo usa TF-IDF sobre las propias preguntas de referencia y no reproduce el retriever del paper (ModernUzBERT + BM25 + RRF); los numeros de recuperacion del paper no son directamente verificables con el codigo publicado.
- No se proporcionan datos de sesgos sociales ni de seguridad; al ser un modelo pequeno de reescritura, el riesgo principal es la deformacion de la consulta, no la generacion de contenido danino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mannon/flan-t5-large-uz-query-rewriter
- Modelo base: https://huggingface.co/google/flan-t5-large
- Paper citado en la model card: "Enhancing Retrieval Robustness through ASR-Aware Query Rewriting in Low-Latency Voice-to-Voice RAG for Uzbek" (no se proporciona URL en la informacion disponible)
- Repositorio de codigo: incluido en la carpeta `code/` del propio repo de Hugging Face (no se proporciona URL independiente)
- Resultado de busqueda web proporcionado: https://stackoverflow.com/questions/26714426/what-is-the-meaning-of-google-translate-query-params (no relacionado con el modelo; se incluye por ser el unico enlace de la busqueda)
