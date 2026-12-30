# acetylcoa9388/pharmacodex_llm

## Resumen

PharmaCodex es un cuaderno de laboratorio de medicion, publicado por el usuario de Hugging Face acetylcoa9388, que explora si un modelo de lenguaje de 1,5B parametros puede actuar como asistente con citacion de fuentes para control de calidad farmaceutico (GMP) en hardware muy limitado: un portatil Toshiba L500 de 2010 (Intel i7-740QM, 4 GB de RAM, sin AVX y sin GPU). El repositorio incluye el pipeline de recuperacion, los scripts de evaluacion y los resultados medidos, no los pesos de un modelo nuevo.

El "modelo" es en realidad Qwen2.5-1.5B-Instruct en formato GGUF Q4_0 (~0,96 GB) ejecutado con llama.cpp, combinado con una busqueda BM25 mas un "term bridge" sobre una guia de 2.240 paginas y un verificador de citas a nivel de frase escrito en codigo Python. El autor insiste en que no es un producto y en que los resultados negativos se conservan.

Es relevante para desarrolladores e investigadores porque documenta de forma cuantitativa el limite de hardware real (17,1 tok/s de prompt y 6,7-7,1 tok/s de generacion en 8 hilos sin AVX), demuestra que la recuperacion importa mas que el modelo y muestra que el escalado a 7B mejora la redaccion pero empeora la tasa de rechazo correcto cuando la respuesta no esta en el pasaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct), inferido en llama.cpp |
| Parametros totales | 1.500 millones (1.5B); tambien evaluado Qwen2.5-7B 4-bit como referencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las ejecuciones usan un limite de generacion de 90 tokens) |
| Tipos de cuantizacion | Q4_0 (~0,96 GB), Q4_K_M (citado como ~3,5x mas lento en el hardware del autor), 4-bit para el 7B en T4 |
| Idiomas soportados | ingles |
| Licencia | other / all-rights-reserved (uso comercial no autorizado explicitamente) |
| Formato de pesos | GGUF para llama.cpp (build b13171 o superior) |

## Arquitectura y entrenamiento

No se publica ningun entrenamiento propio del modelo base: PharmaCodex reutiliza Qwen2.5-1.5B-Instruct (transformer decoder-only con atencion causal estandar) en GGUF Q4_0 y lo ejecuta con llama.cpp. El pipeline completo es: pregunta -> busqueda BM25 con term bridge (~3 s) -> 1 o 2 pasajes principales etiquetados como "[1] source p.N" -> generacion con plantilla ChatML, temperatura 0 y tope de 90 tokens -> respuesta de 2-3 frases con cita "(p.N)" -> verificador de citas a nivel de frase sin llamada al modelo. La regla de formato trunca la respuesta a sus tres primeras frases con `answer_trim.py` y, si falta "(p.N)", el codigo anade la pagina del encabezado del pasaje.

El autor documento varios experimentos de entrenamiento y ajuste. Un LoRA de 638 pares durante 2 epocas mejoro el estilo pero degradó la fidelidad: los "no lo se" en closed-book pasaron de 13/33 a 2/33 y, en open-book, cito una pagina no proporcionada 23/40 veces frente a 11/40 del base. Un entrenamiento desde cero en numpy a nivel de caracter alcanzo 1,679 bits/caracter con 2 capas y 96 dimensiones, y 1,485 con 3 capas y 128 dimensiones (11% de mejora por el doble de parametros y 3,2x de computo). Tambien se descartaron un gate binario de 0,5B (8/30 frente a 10/30 del baseline todo-NO), BitNet ternario 2B (misma calidad, 1,8x mas lento), un gate YES/NO v4 (el 1,5B rechazaba 33/33), mover la instruccion al principio (citas de 26/33 a 0/33), el recorte de pasajes (2,15x mas rapido pero el 1,5B dejaba de responder) y `repeat_penalty 1.1`.

## Capacidades

- Generacion de texto breve (2-3 frases) en ingles con plantilla ChatML y temperatura 0.
- Respuesta a preguntas abiertas (open-book) apoyada en pasajes recuperados de una guia de 2.240 paginas.
- Citacion de pagina del pasaje fuente e incorporacion de "(p.N)" en la respuesta.
- Rechazo cuando la evidencia no esta en el pasaje: el autor mide "correct refusal" con la frase "not covered".
- Verificacion de citas a nivel de frase en codigo puro (sin llamada al modelo).
- Recuperacion BM25 con term bridge; hit@1 15/40, hit@5 30/40, hit@10 35/40 con consultas reformuladas, y 21/33/36 con consultas directas en ingles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente interno de consulta de GMP: dado un corpus normativo en ingles de 2.240 paginas, el pipeline recupera los pasajes relevantes y devuelve una respuesta de 2-3 frases con la pagina citada, util para consultas rapidas de criterios de aceptacion o validacion de limpieza.
- Despliegue en entornos con hardware obsoleto o aislado: la pila completa (Python 3 estandar mas llama.cpp) corre en un portatil sin AVX y sin GPU a ~30 s por pregunta, lo que encaja en plantas o laboratorios sin acceso a aceleradores.
- Auditoria de trazabilidad de respuestas: el verificador `verify_citation.py` comprueba si la frase citada aparece literalmente en la fuente, un requisito habitual en documentacion regulada.
- Evaluacion de sistemas RAG: el repositorio incluye `openbook_eval.py`, `score40.py`, `openbook_score.py` y `benchmark_50_en.jsonl` (40 preguntas en ingles mas 10 negativas "not in the guide"), reutilizables como banco de pruebas para medir grounding, rechazo correcto y precision de citas.
- Seleccion de pasajes para contexto de 90 tokens: el articulo muestra que elegir la pagina por solapamiento de palabras con la respuesta acierta 39/40, frente a 23/27 del propio modelo, por lo que conviene delegar la atribucion de pagina en codigo.
- Estudio comparativo de escalado en presupuesto bajo: el repositorio permite contrastar 1,5B Q4_0 en CPU con 7B 4-bit en T4 (40/40 respondidas, 38/40 pagina correcta, 3 s por pregunta) y documenta que el modelo grande justifica mejor una pagina equivocada.

## Benchmarks y rendimiento

Resultados del conjunto abierto limpio de 40 preguntas (ingles):

| Configuracion | Hardware | Respondidas | Pagina correcta | Evidencia >= 0,5 | s/pregunta |
|---|---|---|---|---|---|
| Qwen2.5-1.5B Q4_0, ChatML | L500 (i7-740QM, 8 hilos) | 39/40 | 25/40 | 33/40 | 30 |
| Qwen2.5-1.5B Q4_0, ChatML + codigo (chatkod) | L500 (i7-740QM, 8 hilos) | 39/40 | 38/40 | 32/40 | 32 |
| Qwen2.5-1.5B Q4_0, prompt baseline | L500 (i7-740QM, 8 hilos) | 32/40 | 29/40 | 29/40 | 72 |
| Qwen2.5-7B 4-bit | Kaggle T4 | 40/40 | 38/40 | 33/40 | 3 |

Rendimiento adicional medido:

| Metrica | Valor |
|---|---|
| Prompt (1,5B Q4_0, 8 hilos) | 17,07 tok/s con kernel SSE x4; 10,55 tok/s en build estandar |
| Generacion (1,5B Q4_0, 8 hilos) | 6,7-7,1 tok/s |
| Ejecucion completa de 40 preguntas | ~20 min en local; ~2,5 min en T4 |
| Recuperacion, consultas reformuladas | hit@1 15, hit@5 30, hit@10 35 |
| Recuperacion, consultas directas en ingles | 21/33/36 |
| Busqueda sobre 2.240 paginas | 2-4 s |
| End-to-end en 12 preguntas | retrieval top-1 4/12, top-5 9/12; 8/12 respondidas; 8/8 citas coincidentes con la pagina dada |
| Con pasaje distractor | cita de pagina correcta 23/27; cita ausente 13/40 (limite de 90 tokens) |
| Rechazo correcto con respuesta ausente (set antiguo de 33) | 5/19 en 7B frente a 11/19 en 1,5B |

## Requisitos de hardware

- VRAM estimada en CPU: Q4_0 de 1,5B ocupa ~0,96 GB de pesos y funciona en 4 GB de RAM totales sin GPU.
- GPU: el repositorio demuestra ejecucion en Kaggle T4 (7B 4-bit, 3 s/pregunta); no se publican mediciones en A100, H100 ni RTX 4090.
- Consumer GPU: si cabe en tarjetas de gama baja con al menos ~2-4 GB de VRAM para el 1,5B Q4_0; el autor no publica una lista de GPU verificadas.
- Despliegue: llama.cpp (build b13171 o superior) con servidor local; dependencias del pipeline core solo con la biblioteca estandar de Python 3.
- Latencia y throughput: prompt a 17,07 tok/s y generacion a 6,7-7,1 tok/s en i7-740QM con 8 hilos; no hay datos para GPU consumer.
- Cuantizaciones alternativas: Q4_K_M es aproximadamente 3,5x mas lento que Q4_0 en el hardware sin AVX del autor; BitNet ternario 2B se descarto por ser 1,8x mas lento con igual calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado aqui | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (base usado por PharmaCodex) | 1,5B | no disponible | 39/40 respondidas, 25/40 pagina correcta (ChatML), 30 s/pregunta en CPU | no disponible en la informacion | pesos GGUF Q4_0 (~0,96 GB) |
| Qwen2.5-7B 4-bit (referencia del autor) | 7B | no disponible | 40/40 respondidas, 38/40 pagina correcta, 3 s/pregunta en T4; rechazo correcto 5/19 frente a 11/19 del 1,5B | no disponible en la informacion | usado en Kaggle T4 |
| BitNet ternario 2B (descartado por el autor) | 2B | no disponible | misma calidad, 1,8x mas lento | no disponible en la informacion | no disponible |
| Modelo 0,5B como gate binario (descartado) | 0,5B | no disponible | 8/30 frente a 10/30 de la linea base todo-NO | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- El autor declara explicitamente que "no es un producto": no hay paquete listo para produccion ni pesos propios publicados, solo scripts y mediciones.
- Licencia "all-rights-reserved" / "other": no se concede uso comercial; el reuso de los scripts y del corpus debe consultarse con el autor.
- Corpus, banco de 600 preguntas y evaluacion en ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion de pagina: el modelo omite la cita en 13/40 casos (tope de 90 tokens) y el LoRA empeoro la tasa de citas no dadas (23/40 frente a 11/40); la atribucion de pagina se traslada a codigo, que acierta 39/40.
- Sesgo de escala: el 7B cita mejor pero defiende con mas convincentemente una pagina equivocada (rechazo correcto 5/19 frente a 11/19 en 1,5B).
- Sensibilidad de configuracion: mover la instruccion al principio deja las citas en 0/33, `repeat_penalty 1.1` empeora los resultados y el recorte de pasajes hace que el 1,5B deje de responder.
- Hardware sin AVX penaliza fuertemente la cuantizacion: Q4_K_M es ~3,5x mas lento que Q4_0 en el i7-740QM.
- El banco de 40 preguntas es pequeño y las cifras no proceden de benchmarks estandar (MMLU, HumanEval, GSM8K); no hay comparacion directa con otros modelos de 1,5B.
- Las preguntas procedentes de SOP internos se eliminaron el 2026-12-21; solo se usan guias publicas, por lo que la cobertura regulatoria real puede ser menor de la necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acetylcoa9388/pharmacodex_llm
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
