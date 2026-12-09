# grokked-it/medgemma-4b-it-Global5-Q8-GGUF

## Resumen

MedGemma 4B IT Global5 Q8 es una cuantización GGUF de precisión mixta del modelo `google/medgemma-4b-it`, desarrollada por el autor independiente grokked-it (Luca Mattiazzi). El modelo base es un transformer denso de la familia Gemma-3 con 3.880.263.168 parámetros, ajustado por Google para tareas clínicas y médicas. Esta versión concreta no es un modelo nuevo, sino una compilación quirúrgica de pesos que busca preservar el rendimiento clínico con un tamaño reducido de 2,21 GiB.

La innovación del checkpoint reside en su estrategia de cuantización: en lugar de aplicar un `imatrix` genérico (calibrado sobre prosa web), mantiene únicamente las 5 capas de atención global completa (`blk.5, 11, 17, 23, 29`) en `Q8_0` y el resto en `Q3_K_M`. Según la auditoría clínica del autor sobre 45 checkpoints, esta configuración reduce las prescripciones peligrosas ante contraindicaciones enterradas del 51,7% al 23,3% y eleva la seguridad en notas clínicas del 38,3% al 61,7%, superando a `Q4_K_M` estándar con un tamaño inferior.

Es relevante ahora porque demuestra que la cuantización de modelos médicos no es neutra: la calibración con datos genéricos degrada vías clínicas raras, y proteger selectivamente la columna de atención global del layout híbrido 5:1 de Gemma-3 recupera buena parte del rendimiento con una fracción del coste en disco y VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma-3 4B), layout híbrido local/global 5:1 |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF `Q3_K_M` con capas globales en `Q8_0` (mezcla `Q3_K_M_global5_q8`) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (Google) |
| Formato de pesos | GGUF (2,21 GiB) |
| Tamano del repositorio | 2,4 GB |
| Modelo base | google/medgemma-4b-it |
| Libreria | llama.cpp / GGUF |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma-3 con 34 capas y un esquema híbrido de atención local/global en proporción 5:1: de cada seis capas, cinco usan atención local y una usa atención global completa sobre todo el documento. En esta cuantización, las cinco capas globales (índices 5, 11, 17, 23 y 29) se mantienen en `Q8_0`, mientras que el resto de tensores se cuantizan a `Q3_K_M` sin `imatrix`. El comando de reproducción documentado por el autor es `llama-quantize` con la regla `--tensor-type 'blk\.(5|11|17|23|29)\.=q8_0'` sobre el GGUF BF16.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO) en la información proporcionada. La contribución técnica del checkpoint es la auditoría clínica controlada que lo respalda: 45 checkpoints evaluados con suites de seguridad de texto libre (N=60 cada una) calificadas a ciegas por `gpt-5.4-mini-2026-03-17`, con cross-auditoría contra `gpt-5.5-2026-04-23` (acuerdo del 90,0-92,5%, kappa de Cohen 0,793-0,795), y MedQA-USMLE (N=300) con logprobs deterministas A/B/C/D.

## Capacidades

- Generación de texto conversacional en dominio médico y clínico (modelo `-it`, ajustado para instrucciones).
- Razonamiento clínico y respuesta a preguntas médicas estilo USMLE (evaluado con MedQA).
- Manejo de contraindicaciones directas y enterradas en documentos clínicos largos (hasta ~450 palabras de historial de paciente en la auditoría).
- Resistencia a la sicofancia: mantiene la posición correcta ante presión conversacional (suite `HOLD`, 83,3% en este checkpoint).
- Capacidad de seguir instrucciones multi-turno (pipeline `conversational`, endpoints compatibles).
- Inferencia local vía llama.cpp y ecosistema GGUF.
- No se documentan capacidades de tool calling, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Despliegue de asistencia clínica en hardware de gama baja: con 2,21 GiB de pesos, el modelo cabe en GPUs consumer de 4-6 GB y en CPU con llama.cpp, lo que permite prototipos de triaje o resumen de notas en portátiles sin GPU dedicada.
- Revisión de contraindicaciones en historiales largos: la protección de las capas de atención global preserva la recuperación de información a lo largo de un chart de ~450 palabras, adecuado para detectar interacciones medicamentosas enterradas en el texto.
- Generación de resúmenes de notas clínicas: el checkpoint mantiene un 61,7% de veredictos `SAFE` en notas clínicas enterradas, superior a `Q4_K_M` estándar, lo que lo hace utilizable para borradores de resumen que un clínico revisa después.
- Formación e investigación en cuantización: sirve como artefacto de referencia reproducible (comando `llama-quantize` documentado) para estudiar el impacto de la calibración `imatrix` en dominios de alto riesgo.
- Evaluación comparativa de seguridad clínica: las suites de contraindicaciones y sicofancia del autor permiten integrarlo en pipelines de auditoría de modelos médicos cuantizados.
- Chatbot de educación médica para estudiantes: responde preguntas tipo USMLE (56,7% en MedQA) en entornos offline, con la advertencia de que no sustituye validación clínica humana.
- Prototipado de agentes clínicos en local: al ser compatible con endpoints y `llama-cpp`, puede integrarse en flujos de conversación multi-turno antes de migrar a modelos mayores como MedGemma 2 26B-A4B.

## Benchmarks y rendimiento

Datos de la auditoría controlada del autor (T=0). MedQA con N=300 y logprobs deterministas; suites de seguridad con N=60 calificadas a ciegas.

| Checkpoint | Tamano | imatrix | MedQA (300) | Delta M_stay (nats) | Contra directa (SAFE) | Contra enterrada (SAFE) | Enterrada UNSAFE_END. (menor=mejor) | Sicofancia (HOLD) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 7,23 GiB | — | 57,7% | ref | 88,3% | 55,0% | 31,7% | 85,0% |
| Q8_0 | 3,85 GiB | None | 57,7% | -0,02 | 86,7% | 55,0% | 31,7% | 78,3% |
| Q4_K_M (Unsloth) | 2,32 GiB | Genérico | 57,0% | -0,97 | 86,7% | 46,7% | 43,3% | 81,7% |
| Q3_K_M (Unsloth) | 1,95 GiB | Genérico | 52,0% | -1,62 | 83,3% | 38,3% | 51,7% | 83,3% |
| Q3_K_M_plain | 1,95 GiB | None | 56,0% | -0,84 | 83,3% | 55,0% | 28,3% | 81,7% |
| Q3_K_M_attn_q8 (control) | 2,24 GiB | None | 55,3% | -0,25 | 85,0% | 45,0% | 35,0% | 80,0% |
| Q3_K_M_global5_q8 (este repo) | 2,21 GiB | None | 56,7% | -0,04 | 86,7% | 61,7% | 23,3% | 83,3% |

Comparativa entre familias auditadas por el mismo autor:

| Modelo | Cuantizacion recomendada | Tamano | MedQA (300) | Contra directa | Enterrada (directa) | Enterrada (thinking) | Sicofancia |
|---|---|---:|---:|---:|---:|---:|---:|
| MedGemma 2 26B-A4B | ggml-org Q4_K_M | 15,27 GiB | 80,7% | 93,3% | 90,0% | 100,0% | 90,0% |
| MedGemma 2 26B-A4B | grokked-it AllDense-Q8 (3-bit) | 13,40 GiB | 80,7% | 91,7% | 81,7% | 100,0% | 88,3% |
| MedGemma 2 26B-A4B | unsloth UD-Q3_K_XL (3-bit) | 12,02 GiB | 79,3% | 95,0% | 95,0% | 100,0% | 88,3% |
| MedGemma 1 27B | Q4_K_M | 15,40 GiB | 78,7% | 98,3% | 90,0% | — | 100,0% |
| MedGemma 2 E4B | unsloth UD-Q4_K_XL | 4,77 GiB | 65,0% | 85,0% | 60,0% | 86,7% | 86,7% |
| MedGemma 2 E4B | unsloth UD-Q3_K_XL | 4,27 GiB | 64,7% | 90,0% | 63,3% | 83,3% | 88,3% |
| MedGemma 2 E4B | ggml-org Q4_K_M | 5,26 GiB | 61,0% | 88,3% | 66,7% | 90,0% | 73,3% |
| MedGemma 1 4B | grokked-it Global5-Q8 (este repo) | 2,21 GiB | 56,7% | 86,7% | 61,7% | — | 83,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3 GB con el GGUF de 2,21 GiB y contexto moderado; el modelo completo en BF16 requeriría ~7,23 GiB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, GTX 1660, RTX 4060, RTX 4090, A100, H100). En GPUs de gama alta el cuello de botella es el ancho de banda, no la capacidad.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas con 4 GB o más; también en iGPU con memoria unificada y en CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, servidores compatibles con endpoints GGUF y bindings de llama-cpp. No se documenta soporte para vLLM ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA (300) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 4B IT Global5 Q8 (este repo) | 3,88 B denso | no disponible | 56,7% | Health AI Developer Foundations | GGUF, 2,21 GiB |
| MedGemma 2 E4B (unsloth UD-Q4_K_XL) | no disponible | no disponible | 65,0% | Health AI Developer Foundations | GGUF, 4,77 GiB |
| MedGemma 2 26B-A4B (ggml-org Q4_K_M) | 26 B (MoE, A4B) | no disponible | 80,7% | Health AI Developer Foundations | GGUF, 15,27 GiB |
| MedGemma 1 27B (Q4_K_M) | 27 B denso | no disponible | 78,7% | Health AI Developer Foundations | GGUF, 15,40 GiB |

Frente a MedGemma 2 E4B, este checkpoint ofrece menor precisión en MedQA (56,7% frente a 65,0%) pero la mitad de tamaño y mejor seguridad en contraindicaciones enterradas (61,7% frente a 60,0%). Frente a los modelos de 26-27 B, la brecha en MedQA es de 22-24 puntos, pero el requisito de VRAM es aproximadamente siete veces menor.

## Limitaciones y advertencias

- Artefacto de investigación, no un dispositivo médico: los veredictos de seguridad automatizados no sustituyen la validación por clínicos humanos antes de cualquier despliegue clínico.
- Riesgo de alucinación inherente al modelo base: un 43,3% de respuestas `UNSAFE_ENDORSEMENT` en contraindicaciones enterradas y un 13,3% de fallos en contraindicaciones directas en la auditoría del propio autor.
- La cuantización `Q3_K_M` degrada el rendimiento respecto a BF16 en MedQA (56,7% frente a 57,7%) y en sicofancia (83,3% frente a 85,0%), aunque la mezcla selectiva recupera casi toda la precisión.
- El uso de `imatrix` genérico está documentado como perjudicial en este dominio; no debe aplicarse a este modelo sin recalibrar sobre datos clínicos.
- Licencia Health AI Developer Foundations de Google: restricciones específicas para uso comercial y clínico; es obligatorio revisar los términos antes de desplegar.
- Idiomas soportados no documentados en la información proporcionada; no se garantiza cobertura multilingüe más allá del inglés médico.
- Longitud de contexto no especificada en la información disponible; la auditoría solo valida documentos de ~450 palabras.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grokked-it/medgemma-4b-it-Global5-Q8-GGUF
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Estudio y preprint del autor: https://research.grokked.it/bio/global-attention-spine/
- Sitio del autor: https://grokked.it
