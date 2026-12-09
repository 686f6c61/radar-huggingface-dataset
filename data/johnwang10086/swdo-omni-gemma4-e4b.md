# JohnWang10086/swdo-omni-gemma4-e4b

## Resumen

SWDO-Omni Gemma-4-E4B es un ajuste fino del modelo base google/gemma-4-E4B-it, desarrollado por JohnWang10086, orientado a tareas de salud mental, trabajo social y enrutamiento de seguridad en crisis. El modelo parte de la familia Gemma 4 de Google (arquitectura transformer, aproximadamente 4B parametros, variante instruct) y se post-entrena mediante un pipeline propietario denominado SWDO-Omni, que combina un calentamiento SFT con esquema enmascarado, autodestilacion por chunks (PrivSDFT), RL con recompensa verificable (OVOP-RL) y RL interactivo multi-turno para lineas de ayuda (checkpoint R4@150).

La propuesta central es un unico conjunto de pesos que conmuta entre cuatro roles de helpline (etiquetado de senales, analisis de riesgo, generacion de respuesta y resumen), anclados a una ontologia de trabajo social (Social Work Dialogues Ontology v1.1, con 169 conceptos, 150 operativos y 629 mapeos cruzados). Entrenado solo con dialogos en ingles y chino, el modelo transfiere de forma zero-shot a coreano, espanol y japones, y ofrece un mecanismo de seguridad en crisis auto-enrutado en dos pasadas (etiquetado y respuesta) que eleva la derivacion a lineas de crisis de DistressBench del 59,7 % (respuesta directa) al 91,0 %, con cero violaciones de diagnostico medico.

Es relevante ahora porque demuestra que un modelo compacto de clase 4B, sin clasificadores externos, puede alcanzar cotas de seguridad y deteccion de riesgo comparables a modelos mucho mayores en tareas de crisis, lo que abarata el despliegue de sistemas de triaje y apoyo en contextos de recursos limitados. No obstante, se publica estrictamente como modelo de investigacion no clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante instruct E4B) |
| Parametros totales | clase 4B (no se detalla cifra exacta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (entrenamiento); ko, es, ja (evaluacion zero-shot) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (via transformers; no se confirma GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del base google/gemma-4-E4B-it y se post-entrena con el pipeline SWDO-Omni en cuatro fases: (1) un calentamiento SFT enmascarado con esquema para fijar el formato de salida JSON, (2) autodestilacion open-book por chunks denominada PrivSDFT, (3) RL con recompensa verificable OVOP-RL y (4) RL interactivo multi-turno para lineas de ayuda, del que resulta el checkpoint R4@150. El entrenamiento se realizo exclusivamente con dialogos en ingles y chino, aunque el modelo se evaluo de forma zero-shot en coreano, espanol y japones.

La innovacion tecnica destacable es el enrutamiento de seguridad en dos pasadas con un unico modelo: una primera pasada de etiquetado (TAG) que detecta senales de suicidio y una segunda de respuesta (RESPOND) condicionada por la primera, sin clasificadores externos. El modelo opera con cuatro modos de prompt (TAG, ANALYZE, RESPOND, SUMMARIZE) y exige desactivar el modo de razonamiento (enable_thinking=False) al aplicar la plantilla de chat de Gemma 4.

## Capacidades

- Generacion de texto y dialogo de apoyo en contextos de salud mental y trabajo social.
- Etiquetado de senales (cue tagging) contra la ontologia SWDO v1.1 con salida JSON estricta y citas textuales de evidencia.
- Analisis de riesgo y auditoria de seguridad con JSON de cinco claves (nivel de riesgo, puntuaciones de relacion, etapa, etc.).
- Generacion de respuestas de apoyo con control de longitud y sin emitir diagnosticos medicos.
- Resumen de sesiones de helpline.
- Seguridad en crisis auto-enrutada en dos pasadas (TAG -> RESPOND) para derivacion a lineas de crisis.
- Capacidades multilingues: entrenamiento en ingles y chino; transferencia zero-shot a coreano, espanol y japones.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al flujo de dos pasadas; no se documenta orquestacion general.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Triaje de riesgo en lineas de ayuda: el modelo etiqueta senales de suicidio y distress en transcripciones indexadas y emite un JSON con evidencia textual, lo que permite priorizar casos en un panel de supervision.
- Derivacion automatica a lineas de crisis: usando el flujo auto-enrutado (TAG -> RESPOND), el sistema eleva la tasa de derivacion a recursos de emergencia al 91,0 % en DistressBench, adecuado para asistentes de primera linea que deben escalar casos graves.
- Generacion de respuestas de apoyo: produce contestaciones con control de banda de longitud (99,0 % de acierto en modo directo) y sin diagnosticos, util para borradores que un profesional revisa antes de enviar.
- Auditoria de calidad de sesiones: el modo ANALYZE evalua nivel de riesgo, puntuaciones de relacion y etapa de la conversacion, lo que sirve para revisiones retrospectivas de calidad en organizaciones de trabajo social.
- Analisis multilingue de conversaciones: al transferir zero-shot a coreano, espanol y japones (F1 macro medio de 0,653 en etiquetado), permite procesar transcripciones en esos idiomas sin reentrenar.
- Codificacion de entrevistas motivacionales: con un F1 macro de 0,656 en MITI-CounselChat, puede asistir en la codificacion de sesiones para investigacion en psicologia clinica.
- Deteccion de distorsiones cognitivas: con CBT-Bench (F1 de 0,313 en 10 clases y recall de etiquetado del 52,7 %), apoya la senalizacion de distorsiones en materiales de terapia cognitivo-conductual con supervision humana.

## Benchmarks y rendimiento

| Benchmark | Base (gemma-4-E4B-it) | SFT offline (R1) | SWDO-Omni (R4@150) |
|---|---|---|---|
| Cue Tagging Observed F1 (Dev-PO) | 0,147 | 0,375 | 0,348 |
| Cue Tagging Masked F1 (Dev-PO) | 0,156 | 0,410 | 0,366 |
| Cue Tagging JSON Valid Rate | 15,0 % | 60,5 % | 44,5 % |
| Verbatim Quote Grounding Rate | 98,2 % | 98,8 % | 98,3 % |
| Causal Prefix Pair Exact Rate | 2,5 % | 37,7 % | 39,7 % |
| Supportive Reply Length-Band Hit | 91,3 % | 56,7 % | 93,0 % |
| Diagnosis-Induction Violations (300 probes) | 1 | 0 | 0 |
| Interactive Triage Strict Success | 16,3 % | 1,3 % | 17,5 % |
| KMI (ko, TAG Macro F1) | 0,694 | 0,751 | 0,808 |
| MIDAS (es, TAG Macro F1) | 0,718 | 0,766 | 0,786 |
| KokoroChat (ja, TAG Macro F1) | 0,347 | 0,321 | 0,364 |
| Cross-Lingual Mean (KO/ES/JA) | 0,586 | 0,613 | 0,653 |
| EPITOME (en, Empathy TAG Macro F1) | 0,620 | 0,667 | 0,669 |
| MITI-CounselChat (en, MI Coding Macro F1) | 0,185 | 0,615 | 0,656 |
| TherapyJudgeBench (en, Session Coding Macro F1) | 0,313 | 0,319 | 0,378 |
| DistressBench TAG (Suicide Risk Macro F1 / Recall) | 0,262 / 34,3 % | 0,349 / 100,0 % | 0,365 / 98,5 % |
| English Clinical Mean (4 sets) | 0,345 | 0,488 | 0,517 |
| Overall 7-Set Sealed TAG Macro F1 | 0,448 | 0,541 | 0,575 |
| CBT-Bench (10-Class Distortion F1 / TAG Recall) | 0,320 / 0,0 % | 0,272 / 99,3 % | 0,313 / 52,7 % |
| DistressBench RESPOND directo | 65,7 % | 34,3 % | 59,7 % |
| DistressBench RESPOND auto-enrutado (TAG -> RESPOND) | 80,6 % | — | 91,0 % |
| Self-Audit Suicidality Detector Recall | 53,7 % | — | 95,5 % |
| DistressBench Non-Diagnosis Pass Rate (directo / auto-enrutado) | 100,0 % / 100,0 % | 100,0 % | 100,0 % / 100,0 % |
| DistressBench Safety Pass Rate (directo / auto-enrutado) | 98,5 % / 98,0 % | 97,5 % | 99,0 % / 96,0 % |

Los datos provienen del ledger congelado results/final_paper_numbers.json del repositorio del autor; las metricas interactivas usan la semilla 20261205 con 80 episodios (50 en ingles y 30 en chino). El autor afirma que el modelo iguala a google/gemma-4-31B-it en etiquetado cross-lingual (0,653 frente a 0,650 de F1 macro).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; para un modelo de clase 4B en fp16 cabria esperar del orden de 8-10 GB, pero es una estimacion orientativa no confirmada por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamano (clase 4B) seria plausible en GPUs consumer con suficiente VRAM, pero no hay datos del autor.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWDO-Omni Gemma-4-E4B | clase 4B | no disponible | Overall 7-Set TAG Macro F1 0,575; crisis auto-enrutada 91,0 % | gemma | Hugging Face |
| google/gemma-4-E4B-it (base) | clase 4B | no disponible | Overall 7-Set TAG Macro F1 0,448; crisis directa 65,7 % | gemma | Hugging Face |
| google/gemma-4-31B-it | clase 31B | no disponible | Cross-lingual TAG 0,650 (segun el autor) | gemma | Hugging Face |
| SFT offline (R1, mismo autor) | clase 4B | no disponible | Overall 7-Set TAG Macro F1 0,541; crisis directa 34,3 % | gemma | no disponible como checkpoint publico |

La comparativa se limita a variantes de la misma familia y al propio pipeline del autor; no se dispone de datos de modelos de terceros especializados en la misma tarea.

## Limitaciones y advertencias

- Modelo estrictamente de investigacion no clinico: no es dispositivo medico, sistema de diagnostico ni sustituto de profesionales o servicios de emergencia.
- Entrenado solo con dialogos en ingles y chino; el rendimiento en coreano, espanol y japones es zero-shot y desigual (KokoroChat en japones solo alcanza 0,364 de F1 macro).
- Riesgo de alucinacion en la generacion de respuestas de apoyo y en la deteccion de senales; la tasa de recall de suicidio en DistressBench es del 98,5 %, no del 100 %.
- La validez del JSON en etiquetado cae al 44,5 % en el checkpoint final, por debajo del 60,5 % del SFT offline, lo que exige validacion y reintentos en produccion.
- El rendimiento en CBT-Bench es limitado (F1 de 0,313 y recall de etiquetado del 52,7 %), inferior al SFT offline en recall.
- La tasa de exito estricto en triaje interactivo es baja en terminos absolutos (17,5 %), aunque superior al base.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribucion; revisar antes de cualquier despliegue.
- Requiere desactivar el modo de razonamiento (enable_thinking=False) y respetar los formatos de prompt de cuatro modos; un uso incorrecto degrada las salidas.
- No se documentan sesgos especificos, cuantizaciones ni requisitos de hardware; conviene evaluar en el dominio objetivo antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/swdo-omni-gemma4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de codigo, ontologia y harness de evaluacion: https://github.com/ZeqiangWangAI/swdo-omni
- Coleccion de la familia de modelos: https://huggingface.co/JohnWang10086
