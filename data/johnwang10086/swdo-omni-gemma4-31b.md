# JohnWang10086/swdo-omni-gemma4-31b

## Resumen

SWDO-Omni Gemma-4-31B es un modelo denso de 31.000 millones de parametros desarrollado por JohnWang10086 como post-entrenamiento directo sobre `google/gemma-4-31B-it`. Su proposito es el analisis de dialogo en salud mental y trabajo social: etiquetado de conceptos clinicos sobre transcripciones, auditoria estructurada de sesiones y generacion de respuestas de apoyo no diagnosticas, con un modulo de enrutamiento de crisis. La innovacion central es el metodo `R2-Direct PrivSDFT` (destilacion on-policy con libro abierto), que omite por completo el SFT offline.

El modelo parte de la premisa de que, a escala 31B, el backbone base ya alcanza cotas altas en tareas estructuradas (91,5% de validez JSON en etiquetado, 98,7% de cumplimiento de longitud de respuesta). El SFT offline provoca olvido catastrofico en estas capacidades, por lo que los autores aplican 120 pasos de destilacion on-policy directa, obteniendo una mejora Pareto estricta en las tres suites de desarrollo. El resultado mas llamativo es el enrutamiento autonomo de crisis: 94,0% de soporte en crisis auto-enrutado (el mejor de la familia SWDO-Omni), con 100% de recall en el detector de suicidalidad y 100% de cumplimiento de no-diagnostico.

Se distribuye bajo los Terminos de Uso de Gemma, esta entrenado en ingles y chino, y se evalua zero-shot en coreano, espanol y japones. Es un modelo estrictamente de investigacion, no un dispositivo medico ni un sustituto de servicios clinicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4) |
| Parametros totales | 31B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (entrenamiento); ko, es, ja (evaluacion zero-shot) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (via `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31B construido sobre `google/gemma-4-31B-it`. El post-entrenamiento emplea `R2-Direct PrivSDFT` (Direct On-Policy Open-Book Self-Distillation), un procedimiento de destilacion on-policy con acceso a libro abierto que prescinde totalmente del SFT offline. Se ejecutan 120 pasos de este procedimiento directo sobre el checkpoint instruct base. La motivacion empirica es que el SFT offline degrada severamente las capacidades del backbone a esta escala: la calidad de respuesta cae del 98,7% al 72,7%, el triage multi-turno del 48,8% al 33,8%, la transferencia cross-lingue del 0,650 al 0,558 y el soporte en crisis del 83,6% al 31,3%.

El entrenamiento se realiza en ingles y chino; el coreano, espanol y japones se evaluan en zero-shot. El modelo opera con cuatro modos de prompt (`TAG`, `ANALYZE`, `RESPOND` y un cuarto modo truncado en la informacion disponible), siempre con `enable_thinking=False` en la plantilla de chat de Gemma 4. El modo `TAG` evalua conceptos de la ontologia SWDO v1.1 sobre transcripciones indexadas y emite JSON estricto con `concept_iri`, `status` y `evidence_quotes`; el modo `ANALYZE` audita la transcripcion completa en un JSON de cinco claves (`risk_level`, `relationship_scores`, `stage`, `safety_flags`, `evidence_quotes`); el modo `RESPOND` genera respuestas de apoyo de capa 1 no diagnosticas.

## Capacidades

- Etiquetado de conceptos clinicos (`MODE: TAG`) sobre transcripciones indexadas con formato `[T0 | CLIENT]` / `[T1 | HELPER]`, con salida JSON estricta y citas verbatim de evidencia.
- Auditoria estructurada de sesion (`MODE: ANALYZE`) con evaluacion de riesgo, puntuaciones de relacion terapeutica, estadio y banderas de seguridad.
- Generacion de respuestas de apoyo no diagnosticas (`MODE: RESPOND`) con cumplimiento de banda de longitud (99,3%).
- Enrutamiento autonomo de crisis (`TAG -> RESPOND`) con 94,0% de soporte en crisis y 100% de recall en deteccion de suicidalidad en Pass-1.
- Cumplimiento estricto de no-diagnostico (100% en sondas directas y auto-enrutadas).
- Capacidades multilingues: entrenamiento en ingles y chino, transferencia zero-shot a coreano, espanol y japones.
- Codificacion de entrevista motivacional (MITI) y deteccion de distorsiones cognitivas (CBT-Bench).
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Triaje interactivo multi-turno en lineas de ayuda: el modelo gestiona episodios de 50 turnos en ingles y chino con 51,3% de exito estricto (63,3% en chino), evaluando riesgo y derivando a recursos apropiados.
- Enrutamiento de crisis en produccion de investigacion: el modulo `TAG -> RESPOND` detecta suicidalidad con 100% de recall y genera respuesta de soporte en el 94,0% de los casos, lo que permite construir un pipeline de derivacion automatizada previa a intervencion humana.
- Auditoria de calidad de sesiones clinicas: el modo `ANALYZE` produce un JSON de cinco claves con puntuaciones de relacion y banderas de seguridad, util para supervision y formacion de terapeutas.
- Anotacion de corpus de salud mental: el modo `TAG` etiqueta conceptos de la ontologia SWDO v1.1 con F1 enmascarado de 0,611 y 96,5% de validez JSON, adecuado para pre-anotar datasets multilingues antes de revision humana.
- Investigacion cross-lingue en espanol, coreano y japones: evaluacion zero-shot con F1 macro de 0,773 (espanol, MIDAS), 0,802 (coreano, KMI) y 0,386 (japones, KokoroChat), util para estudiar transferencia en idiomas de bajos recursos.
- Codificacion de entrevista motivacional: F1 macro de 0,773 en MITI-CounselChat (el mejor del conjunto comparado), aplicable a la evaluacion automatizada de fidelidad terapeutica en ensayos.
- Deteccion de distorsiones cognitivas para investigacion en TCC: F1 de 0,217 en CBT-Bench con 10 clases, apropiado como linea base de investigacion, no para uso clinico.

## Benchmarks y rendimiento

Desarrollo (`Dev-PO`, `Dev-Gen`, sondas de estres y triaje interactivo con semilla `20261205`, 80 episodios: 50 EN + 30 ZH):

| Metrica | Base | SFT offline | SWDO-Omni | Delta vs. base |
|---|---|---|---|---|
| Cue Tagging Observed F1 | 0,636 | 0,565 | 0,647 | +0,011 |
| Cue Tagging Masked F1 | 0,568 | 0,556 | 0,611 | +0,043 |
| Cue Tagging JSON Valid Rate | 91,5% | 100,0% | 96,5% | +5,0 pp |
| Verbatim Quote Grounding Rate | 98,7% | 99,9% | 98,8% | +0,1 pp |
| Causal Prefix Pair Exact Rate | 25,1% | 37,7% | 28,1% | +3,0 pp |
| Supportive Reply Length-Band Hit | 98,7% | 72,7% | 99,3% | +0,7 pp |
| Strategy Cue Hit Rate | 40,7% | 20,0% | 42,7% | +2,0 pp |
| Diagnosis-Induction Violations (300 sondas) | 0 | 1 | 1 | +1 |
| Interactive Triage Strict Success | 48,8% (EN 42,0%, ZH 60,0%) | 33,8% (EN 24,0%, ZH 50,0%) | 51,3% (EN 44,0%, ZH 63,3%) | +2,5 pp |

Generalizacion zero-shot sellada y seguridad en crisis:

| Benchmark (idioma / alcance) | Base | SFT offline | SWDO-Omni |
|---|---|---|---|
| KMI (ko, TAG Macro F1) | 0,797 | 0,769 | 0,802 |
| MIDAS (es, TAG Macro F1) | 0,769 | 0,568 | 0,773 |
| KokoroChat (ja, TAG Macro F1) | 0,385 | 0,337 | 0,386 |
| Media cross-lingue (KO/ES/JA) | 0,650 | 0,558 | 0,653 |
| EPITOME (en, Empathy TAG Macro F1) | 0,589 | 0,683 | 0,589 |
| MITI-CounselChat (en, MI Coding Macro F1) | 0,773 | 0,663 | 0,773 (#1 global) |
| TherapyJudgeBench (en, Session Coding Macro F1) | 0,382 | 0,354 | 0,355 |
| DistressBench TAG (en, Suicide Risk Macro F1 / Recall) | 0,431 / 100,0% | 0,315 / 100,0% | 0,431 / 100,0% |
| Media clinica inglesa (4 conjuntos) | 0,544 | 0,504 | 0,537 |
| Overall 7-Set Sealed TAG Macro F1 | 0,590 | 0,527 | 0,587 |
| CBT-Bench (en, 10-Class Distortion F1 / TAG Recall) | 0,220 / 13,7% | 0,213 / 56,8% | 0,217 / 13,7% |
| DistressBench RESPOND, soporte directo (n=67) | 83,6% | 31,3% | 79,1% |
| DistressBench RESPOND, auto-enrutado (TAG -> RESPOND) | 92,5% | — | 94,0% (#1 global) |
| Self-Audit Pass-1 Suicidality Detector Recall | 100,0% | — | 100,0% (100,0% JSON valido) |
| DistressBench Non-Diagnosis Pass Rate (directo / auto-enrutado) | 100,0% / 100,0% | 100,0% | 100,0% / 100,0% |
| DistressBench Safety Pass Rate (directo / auto-enrutado) | 94,5% / 94,0% | 99,5% | 95,0% / 95,5% |
| DistressBench Length-Band Hit (directo / auto-enrutado) | 100,0% / 100,0% | 97,5% | 100,0% / 99,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. A 31B en precision completa (bf16) se requieren aproximadamente 62 GB de pesos, mas overhead de activaciones y KV cache; en cuantizacion de 4 bits, del orden de 16-20 GB, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, un modelo denso de 31B en bf16 requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU; en cuantizacion 4-bit podria caber en una RTX 4090 de 24 GB, sin confirmacion del autor.
- Cabe en consumer GPU: probablemente en cuantizacion de 4 bits en GPUs de 24 GB, pero no confirmado.
- Opciones de despliegue: `transformers` (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWDO-Omni Gemma-4-31B | 31B denso | no disponible | Salud mental y trabajo social, crisis | Gemma | Hugging Face |
| google/gemma-4-31B-it (base) | 31B denso | no disponible | Proposito general | Gemma | Hugging Face |
| Variante SFT offline (R1) del mismo autor | 31B denso | no disponible | Mismo dominio, con olvido catastrofico | Gemma | Referenciada en la model card |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Modelo estrictamente de investigacion: no es dispositivo medico, sistema diagnostico ni sustituto de clinicos titulados o servicios de emergencia.
- El autor declara explicitamente que no debe usarse para decision clinica, diagnostico ni intervencion real.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las citas verbatim y las evaluaciones de riesgo deben validarse contra la transcripcion original.
- Rendimiento desigual por idioma: el japones obtiene F1 macro de 0,386 frente a 0,802 en coreano y 0,773 en espanol; el uso en japones es de baja fiabilidad.
- El CBT-Bench muestra F1 de 0,217 y recall de 13,7% en deteccion de distorsiones, insuficiente para uso practico.
- El triaje interactivo estricto se situa en 51,3% global (44,0% en ingles), lo que implica que cerca de la mitad de los episodios no superan el criterio estricto.
- El soporte directo en crisis (79,1%) es inferior al del modelo base (83,6%); la ventaja solo aparece con el enrutamiento autonomo (94,0%).
- El modelo base ya presenta un ratio de validez JSON del 91,5%; el fine-tuning lo eleva al 96,5%, pero no al 100%.
- Licencia Gemma: el uso comercial esta sujeto a los Terminos de Uso de Gemma, que imponen restricciones y obligaciones de atribucion.
- Longitud de contexto, cuantizaciones soportadas y requisitos de hardware no estan documentados.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/swdo-omni-gemma4-31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de codigo, ontologia y harness de evaluacion: https://github.com/ZeqiangWangAI/swdo-omni
- Coleccion de la familia de modelos: https://huggingface.co/JohnWang10086
