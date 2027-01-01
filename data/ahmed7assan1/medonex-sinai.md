# ahmed7assan1/medonex-sinai

## Resumen

MedOneX SINAI v4 es un adaptador LoRA publicado por ahmed7assan1 (MedOneX) sobre el modelo base Qwen/Qwen2.5-7B-Instruct, orientado a responder preguntas de opcion multiple (MCQ) de un curriculo de medicina y explicar brevemente el razonamiento. Se distribuye como pesos PEFT en safetensors (161 MB en float32, 392 tensores) con licencia Apache-2.0 y soporte declarado de ingles y arabe. El adaptador aplica LoRA de rango 16 y alpha 32 sobre todas las proyecciones lineales del transformer.

El modelo resuelve un problema acotado: servir de tutor medico para el producto SINAI de MedOneX, devolviendo respuestas en un formato fijo ("Answer: <letra> - <texto>" mas una explicacion de dos a cuatro frases). Es relevante porque demuestra que un ajuste con QLoRA de bajo coste (473 pasos, unas 2 h 18 min en una Colab T4 gratuita, sobre 1,5 M de tokens) mejora de forma medible al modelo base en un dominio concreto: 78,04 % frente a 70,38 % en un conjunto congelado de 601 preguntas, con una diferencia emparejada de +7,65 puntos (IC 95 % +4,8 a +10,5; p = 4,9e-7).

El repositorio mantiene siempre la ultima version en `main` y etiqueta cada release (`v4`), de modo que se puede fijar una version concreta. No es un modelo de proposito general: su rendimiento cae frente a modelos frontera en MCQ medico general (72,03 % frente a 89,83 % de Gemini 3.1 Flash-Lite en 118 preguntas comunes) y la recuperacion de contexto no aporta ganancia sobre el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA/PEFT sobre todas las proyecciones lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) |
| Parametros totales | No disponible para el adaptador (392 tensores, 161 MB en float32); el modelo base es de 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | El adaptador se guarda en float32; el entrenamiento uso QLoRA 4-bit NF4. El modelo base admite las cuantizaciones habituales de la familia Qwen2.5 (no detalladas en la model card) |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

Hiperparametros del adaptador: LoRA rank 16, alpha 32, dropout 0,05, 392 tensores, guardado en float32. Entrenamiento: QLoRA con cuantizacion 4-bit NF4, *completion-only loss*, learning rate 1e-4 con decaimiento coseno, 120 pasos de warmup, longitud maxima 768 tokens, batch 2 con 8 pasos de acumulacion, 473 pasos, una sola pasada sobre un segmento de 1,5 M de tokens.

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5, y modifica todas las matrices lineales de atencion y de la MLP mediante LoRA de rango 16. Los pesos se almacenan en safetensors con formato PEFT y libreria `peft`, por lo que la inferencia requiere cargar primero el modelo base y despues aplicar el adaptador con `PeftModel.from_pretrained`.

El conjunto de entrenamiento completo suma 27.909 filas y 5,31 M de tokens, de los que solo se entrenaron los primeros 1,5 M en una unica pasada. La composicion es: MCQ del curriculo con explicaciones duplicadas (14.794 filas, 2,84 M tokens, 54 %), secciones de lecturas con notas y texto de diapositivas (5.929 filas, 1,30 M tokens, 25 %), flashcards (4.101 filas, 0,53 M tokens, 10 %), filas del mapa del curriculo (206 filas, 0,05 M tokens, 1 %), datasets publicos como MedQA, MedMCQA, MMLU medical, PubMedQA, MedExpQA y MedQuAD (2.354 filas, 0,60 M tokens, 11 %) y filas de identidad SINAI / سينا (469 filas, 0,04 M tokens, 0,7 %). Se anade un tramo separado en arabe de 748 filas y 250k tokens procedente de Shifaa (Apache-2.0), un corpus clinico ingles-arabe y un conjunto de dialogo medico en arabe (ambos MIT). El material de curriculo proviene de 314 lecturas y 556 ficheros con 641.727 palabras; solo se incluyeron fuentes con licencia permisiva declarada. No se menciona RLHF, DPO ni otra alineacion adicional en la informacion disponible. La perdida bajo de 2,85 a 1,33.

## Capacidades

- Generacion de texto en formato conversacional con plantilla de chat de Qwen2.5.
- Respuesta a preguntas de opcion multiple de medicina con salida estructurada: `Answer: <letra> - <texto>` seguida de una explicacion de dos a cuatro frases.
- Razonamiento explicativo breve sobre el por que de la respuesta correcta.
- Capacidad de tutor dentro del dominio del curriculo de ciencias medicas de MedOneX (modulos GIT, Block 1, Block 2, Respiratory, Community, Forensic, Semester 3, ENR, entre otros).
- Identidad personalizada (SINAI / سينا) cuando se usa con el prompt de sistema de entrenamiento.
- Soporte multilingue limitado a ingles y arabe, con un tramo de entrenamiento especifico en arabe.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio.
- No se declara modo de razonamiento extenso ni etiquetas think.

## Casos de uso

- Evaluacion formativa de asignaturas de medicina: el adaptador responde MCQ directamente sobre el formato en que fue entrenado y devuelve explicaciones de pocas frases, lo que permite generar bancos de preguntas comentadas a partir del curriculo propio con un modelo autoalojado de 7B.
- Tutor academico integrado en una plataforma: dado un prompt de sistema que identifica el modulo, la asignatura y la leccion, el modelo actua como tutor de asignatura y mantiene el formato de salida esperado por la interfaz.
- Despliegue educativo en recursos limitados: al ser un adaptador LoRA de 161 MB sobre un 7B con licencia Apache-2.0, se puede servir en una GPU de consumo con una cuantizacion del modelo base, sin depender de APIs externas.
- Generacion de explicaciones a partir de bancos de preguntas ya existentes: se convierte cada MCQ en un turno de usuario y se obtiene respuesta mas justificacion, util para enriquecer materiales docentes con texto revisable por un docente.
- Entrenamiento y comparacion en docencia e investigacion: los resultados de la model card incluyen un analisis emparejado con McNemar, desempeno por modulo e impacto de la recuperacion (RAG), lo que lo convierte en un ejemplo reproducible para cursos sobre fine-tuning con QLoRA.
- Coexistencia con un modelo base en la misma infraestructura: como el adaptador no mejora al modelo base cuando se anade recuperacion (78,40 % sin contexto frente a 76,80 % con contexto), se puede usar el adaptador para preguntas que el modelo memorizo y recurrir al base con RAG para material fuera del curriculo.
- Despliegue region en arabe para material medico: se reserva para los casos limitados al tramo de entrenamiento en arabe documentado (748 filas, 250k tokens), sin garantias fuera de ese ambito.

## Benchmarks y rendimiento

Todos los resultados son del conjunto congelado de evaluacion de 601 preguntas del curriculo, retenidas fuera del entrenamiento (las preguntas de evaluacion y sus casi duplicados se eliminaron del set de entrenamiento).

| Modelo | Precision | n | IC 95 % |
|---|---|---|---|
| SINAI v4 (este adaptador) | 78,04 % | 601 | 74,6 - 81,2 |
| Qwen2.5-7B-Instruct, base sin tocar | 70,38 % | 601 | 66,6 - 73,9 |
| Ronda anterior de MedOneX (Mistral-7B, 700k tokens) | 63,7 % | 601 | 59,9 - 67,6 |

Comparacion emparejada frente al propio modelo base: +7,65 puntos, IC 95 % +4,8 a +10,5, chi-cuadrado de McNemar 25,3, p = 4,9e-7. Corrigio 63 preguntas falladas por el base y rompio 17 que el base acerto. Cero respuestas sin parsear.

Desempeno por modulo (base a adaptador; n entre parentesis): GIT 187, 0,71 a 0,79; Block 2 103, 0,76 a 0,83; Block 1 78, 0,76 a 0,83; Respiratory 71, 0,63 a 0,75; Community 43, 0,63 a 0,70; Forensic 35, 0,60 a 0,63; Semester 3 30, 0,63 a 0,77; ENR 21, 0,62 a 0,67. Research, CNS, BMS y ECE quedan planos. Ningun modulo empeoro.

Frente a Gemini 3.1 Flash-Lite (nivel gratuito), en las 118 preguntas de evaluacion que ambos respondieron:

| Modelo | Precision |
|---|---|
| Gemini 3.1 Flash-Lite | 89,83 % |
| SINAI v4 | 72,03 % |
| Qwen2.5-7B base | 65,25 % |

La diferencia es de -17,8 puntos, IC 95 % -26,3 a -9,3, frente al modelo frontera.

Efecto de la recuperacion (250 preguntas emparejadas): el adaptador obtiene 78,40 % sin contexto recuperado y 76,80 % con los 6 pasajes de curriculo mas relevantes (-1,60, IC 95 % -6,4 a +3,2). La recuperacion ayuda al modelo base sin ajustar (+2,80), y las mejoras del adaptador (+6,00 sin recuperacion) y de la recuperacion no se suman (+1,60 con recuperacion, IC -3,2 a +6,4).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. El adaptador ocupa 161 MB en float32; el peso lo determina el modelo base Qwen2.5-7B-Instruct, cuyo tamano concreto de VRAM segun precision no se documenta en la informacion disponible.
- El entrenamiento completo se ejecuto en una Colab T4 gratuita durante unas 2 h 18 min con QLoRA 4-bit NF4, batch 2 y 8 pasos de acumulacion, lo que indica viabilidad en una GPU consumer de gama media con cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada (ni A100, ni H100, ni RTX 4090 se mencionan).
- Opciones de despliegue documentadas: carga mediante `transformers` con `torch_dtype="bfloat16"` y `device_map="auto"` mas `peft.PeftModel.from_pretrained`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion de ejemplo usa `max_new_tokens=200` y decodificacion greedy (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (601 MCQ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SINAI v4 (adaptador sobre Qwen2.5-7B-Instruct) | LoRA sobre 7B (161 MB en fp32) | No disponible | 78,04 % | Apache-2.0 | Hugging Face, repo publico con tags de version |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible en la informacion disponible | 70,38 % | Apache-2.0 | Hugging Face, Qwen/Qwen2.5-7B-Instruct |
| Ronda anterior de MedOneX (Mistral-7B, 700k tokens) | 7B + ajuste | No disponible | 63,7 % | No disponible | No disponible |
| Gemini 3.1 Flash-Lite (nivel gratuito) | Cerrado | No disponible | 89,83 % (118 preguntas comunes) | Propietaria | API de Google |

## Limitaciones y advertencias

- Rendimiento acotado al curriculo de MedOneX: el entrenamiento efectivo cubre solo los primeros 1,5 M de tokens de un conjunto de 5,31 M, con una unica pasada y 473 pasos. El desempeno fuera de ese ambito no esta garantizado.
- Brecha frente a modelos frontera: -17,8 puntos (IC 95 % -26,3 a -9,3) frente a Gemini 3.1 Flash-Lite en 118 preguntas comunes; la propia model card reconoce que un 7B entrenado con 1,5 M de tokens no iguala a un modelo frontera en MCQ medico general.
- La recuperacion (RAG) no mejora al adaptador: -1,60 puntos con los 6 pasajes mas relevantes, y el efecto no es aditivo con el fine-tuning. Para ambitos fuera del curriculo conviene usar el modelo base con recuperacion.
- Cobertura en arabe muy limitada: solo 748 filas y 250k tokens de material en arabe anadidos de forma separada; el grueso del entrenamiento es en ingles.
- Riesgo de alucinacion no evaluado: no hay estudios de calibracion, tasas de alucinacion ni evaluacion de seguridad clinica en la informacion disponible.
- Sesgos conocidos: no documentados.
- Sin un conjunto de evaluacion independiente: la evaluacion de 601 preguntas proviene del mismo curriculo que el entrenamiento, aunque se filtraron las preguntas y sus casi duplicados. No hay resultados en MedQA, MedMCQA, HumanEval, GSM8K ni MMLU general.
- El adaptador depende del prompt de sistema y del formato de usuario usados en entrenamiento para mantener la salida `Answer: <letra>`; otros formatos pueden degradar el rendimiento o producir salidas sin parsear.
- Uso clinico: se trata de un modelo de apoyo educativo, no de un dispositivo medico; no debe usarse para decisiones diagnosticas o terapeuticas.
- Licencia Apache-2.0 sobre el adaptador y sobre el modelo base; no se declaran restricciones adicionales para uso comercial, pero tampoco se describen condiciones de uso por parte de MedOneX en la informacion disponible.
- Versionado: `main` apunta siempre a la ultima release; para reproducibilidad debe fijarse la etiqueta `v4`.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ahmed7assan1/medonex-sinai
- Etiqueta de version v4: https://huggingface.co/ahmed7assan1/medonex-sinai/releases/tag/v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Sitio del autor del modelo: https://www.medonex.me
- Paper, blog y repositorio de codigo: no disponibles en la informacion proporcionada.
