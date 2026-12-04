# ColdTensor/Moonlight-16B-FLOE-01-GGUF

## Resumen

Moonlight-16B-FLOE-01 es una versión comprimida y cuantizada del modelo MoE Moonlight-16B-A3B-Instruct de Moonshot AI, publicada por ColdTensor. El objetivo no es crear un modelo más capaz, sino hacer que un MoE de 16B totales y 3B activos quepa en una sola GPU de consumo sin perder calidad de forma medible. Para ello combinan tres técnicas: poda de expertos enrutados (se eliminan el 25%, pasando de 64 a 48 expertos por capa MoE), cuantización mixta en formato GGUF (expertos en Q3_K/Q4_0/Q5_0, embeddings en 8 bits) y entrenamiento consciente de cuantización (QAT) con destilación desde el modelo completo.

El resultado es un fichero de 6,71 GB (frente a los 31,93 GB del original en F16) con 12.360.544.992 parámetros efectivos según el recuento de llama.cpp. En una prueba de retención de 500 problemas de matemáticas de nivel escolar nunca vistos durante el desarrollo, el modelo acierta 427 frente a los 432 del original completo, una diferencia no significativa (p=0,60). En cambio, el autor reconoce una degradación clara en código: perdió las 3 preguntas de programación de una prueba ciega frente al original.

Es relevante ahora porque demuestra que la combinación poda + cuantización mixta + QAT permite desplegar un MoE de calidad razonable en hardware de una sola tarjeta, algo que hasta hace poco requería 30 GB o más de VRAM. La licencia MIT heredada del modelo base facilita su uso comercial, aunque las limitaciones en código y el sesgo hacia el inglés deben tenerse en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención completa, derivada de Moonlight-16B-A3B-Instruct |
| Parametros totales | 12.360.544.992 (recuento de llama.cpp tras poda; el base tiene 15,96B) |
| Parametros activos | 3B en el modelo base (no se especifica el recuento activo tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: expertos enrutados gate/up en Q3_K, down en Q4_0 (20 capas) o Q5_0 (6 capas), embeddings en 8 bits; QAT sobre esos tipos exactos |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF (fichero único Moonlight-16B-FLOE-01.gguf, 6.705.647.520 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Moonlight-16B-A3B-Instruct, un transformer MoE con 16B parámetros totales y 3B activos por token. El proceso de compresión de ColdTensor sigue un esquema tipo Nemotron Bolt en tres fases. Primero se podan los expertos enrutados menos utilizados: se eliminan 16 de los 64 expertos por capa MoE (25%), quedando 48. Después se aplica cuantización mixta en GGUF con tipos distintos según la capa y el tensor, calibrada con datos de chat de OASST (sin GSM8K para evitar contaminación). Finalmente se ejecuta un entrenamiento QAT breve (102 minutos, 158 pasos en una RTX PRO 6000 Blackwell) con destilación desde el modelo completo, de modo que el modelo pequeño aprende a imitar las respuestas del profesor a los tipos de cuantización exactos que usará en inferencia.

El autor documenta varias iteraciones intermedias (S4, S5.4, L1, v16, Loop 5) que muestran el efecto de cada técnica. La destilación matemática (L1) mejoró GSM8K pero degradó MMLU, IFEval y HumanEval de forma significativa, por lo que se descartó. La versión final FLOE-01 combina la poda, el reajuste de bits y el QAT para recuperar calidad sin sacrificar otras capacidades. No se detalla la composición exacta del dataset de destilación ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Razonamiento matemático de nivel escolar: 427/500 en un conjunto de retención de GSM8K, prácticamente igual al modelo completo.
- Conocimiento general: MMLU-500 con 303 aciertos frente a 311 del Q8 sin podar (diferencia dentro del ruido estadístico).
- Seguimiento de instrucciones: IFEval-300 con 134 aciertos, idéntico al modelo Q8 de referencia.
- Razonamiento y generación de código: capacidad degradada; perdió las 3 preguntas de código de una prueba ciega frente al original. No recomendado para programación.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información disponible.
- Compatible con endpoints y con llama.cpp para despliegue local.

## Casos de uso

- Asistente conversacional local en una sola GPU: el fichero de 6,71 GB cabe en tarjetas de 8-12 GB y permite desplegar un chatbot en inglés con contexto multi-turno sin depender de la nube.
- Resolución de problemas matemáticos de nivel educativo: útil para tutores automáticos o generación de ejercicios resueltos, dado su rendimiento casi idéntico al original en GSM8K.
- Prototipado e investigación sobre compresión de MoE: sirve como caso de estudio reproducible de poda + cuantización mixta + QAT para quienes investigan eficiencia de modelos.
- Evaluación de pipelines de cuantización en llama.cpp: el autor documenta el harness (build b12128, decodificación greedy), lo que facilita comparar recetas.
- Respuesta a preguntas de conocimiento general: con MMLU-500 en 303 aciertos, es adecuado para tareas de QA no críticas donde la latencia y el coste de hardware importan.
- Despliegue en entornos con restricciones de memoria: al necesitar unos 7 GB de VRAM, encaja en estaciones de trabajo modestas o en instancias cloud de gama baja.
- Filtrado y clasificación de texto en inglés: tareas de etiquetado o moderación ligera donde no se requiere el máximo rendimiento.

## Benchmarks y rendimiento

Conjunto de retención GSM8K de 500 problemas nunca vistos (aciertos sobre 500):

| Modelo | Tamano | Aciertos | p vs FLOE-01 |
|---|---:|---:|---:|
| Original F16 | 31,93 GB | 432 | 0,60 |
| FLOE-01 (QAT) | 6,71 GB | 427 | — |
| Q8_0 propio | 16,97 GB | 421 | 0,51 |
| Loop 5 | 6,71 GB | 401 | 0,0007 |
| v16 | 6,71 GB | 397 | 0,0004 |

GSM8K-200 (200 problemas, usado durante el desarrollo):

| Modelo | Tamano | GSM8K-200 | PPL |
|---|---:|---:|---:|
| Original F16 | 31,93 GB | 178 | 4,76 |
| Q8_0 | 16,97 GB | 169 | 4,76 |
| Q4_K_M + imatrix | 10,54 GB | 168 | 4,84 |
| Q3_K_M + imatrix | 8,29 GB | 154 | no registrado |
| Q2_K + imatrix | 6,58 GB | 26 | no registrado |
| 25% podado, Q8 | 13,15 GB | 162 | 4,89 |
| FLOE-01 (QAT) | 6,71 GB | 169 | 4,92 |

Panel de regresión (habilidades no entrenadas):

| Modelo | MMLU-500 | IFEval-300 | HumanEval-164 | Chat-30 (W/T/L) | Rechazos de 30 |
|---|---:|---:|---:|---|---:|
| 25% podado Q8 (referencia) | 303 | 134 | 121 | — | 2 |
| Q8 sin podar | 311 | 134 | 126 | — | no registrado |
| L1 destilación matemática | 285 (p=0,04) | 116 (p=0,03) | 100 (p=0,001) | — | no registrado |
| Loop 5 | 295 (p=0,38) | 125 (p=0,24) | 122 (p=1,0) | 3/21/6 (p=0,51) | 1 |
| FLOE-01 (QAT) | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 7 GB según el autor (fichero de 6,71 GB más overhead de contexto y KV cache).
- GPU probada: una RTX PRO 6000 Blackwell (96 GB) para el entrenamiento QAT y la evaluación.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, 4060 Ti, 3070, 4070, etc.), siempre que se limite la longitud de contexto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extensión Ollama o servidores compatibles con endpoints. No se documenta soporte de vLLM o TGI para este fichero GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-500 | Licencia | Formato |
|---|---|---|---|---|---|
| FLOE-01 (este) | 12,36B (3B activos en base) | no disponible | 427/500 | MIT | GGUF 6,71 GB |
| Moonlight-16B-A3B-Instruct original | 15,96B (3B activos) | no disponible | 432/500 | MIT | safetensors F16 31,93 GB |
| Q4_K_M + imatrix del mismo base | ~16B | no disponible | no disponible (168/200 en GSM8K-200) | MIT | GGUF 10,54 GB |
| Q3_K_M + imatrix del mismo base | ~16B | no disponible | no disponible (154/200 en GSM8K-200) | MIT | GGUF 8,29 GB |

## Limitaciones y advertencias

- Degradación en código: perdió las 3 preguntas de programación de una prueba ciega frente al original; no debe usarse para generación de código en producción.
- Solo inglés: la model card declara únicamente el idioma inglés, sin soporte multilingüe documentado.
- Contexto no especificado: no se indica la longitud de contexto soportada, lo que dificulta planificar despliegues con ventanas largas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad; como todo modelo generativo, puede inventar datos.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda los del base Moonlight, no caracterizados en esta ficha.
- Los p-values de GSM8K-200 son optimistas porque el conjunto se usó seis veces para decisiones; el autor recomienda guiarse por el holdout de 500.
- Reproducibilidad limitada: los scripts de evaluación no están publicados todavía.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de calibración (OASST).
- El proceso QAT se ejecutó en una sola GPU de 96 GB; replicar el entrenamiento en hardware menor no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ColdTensor/Moonlight-16B-FLOE-01-GGUF
- Modelo base: https://huggingface.co/moonshotai/Moonlight-16B-A3B-Instruct
- Licencia del base: https://huggingface.co/moonshotai/Moonlight-16B-A3B-Instruct (MIT)
- llama.cpp: no se proporciona enlace directo en la información disponible
- Paper o blog técnico del autor: no disponible en la información proporcionada
