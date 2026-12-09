# chinesepowered-halo/nemotron-3.5-lightning-cite-or-abstain

## Resumen

El modelo `nemotron-3.5-lightning-cite-or-abstain` es un adaptador LoRA entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` de NVIDIA, un transformer de tipo mixture-of-experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Lo desarrolla el usuario `chinesepowered-halo` mediante la herramienta Halo, en el marco de la competicion White Circle Halo, pista `ft-nemotron`. El adaptador pesa solo 0,1 GB, lo que refleja que unicamente se ajustan los pesos de bajo rango y no el modelo completo.

El problema que resuelve es concreto: la cuestion de respuesta fundamentada con citas (grounded question answering). Dada una pregunta y entre uno y cinco documentos fragmentados en pasajes con identificadores como `[D1.P3]`, el modelo debe responder exclusivamente a partir de esos documentos, terminar cada frase con los identificadores de los pasajes que la sustentan, o bien responder literalmente "The documents do not answer this question." cuando la respuesta no figura en el material. Este comportamiento de citar o abstenerse es relevante para sistemas RAG en produccion, donde la trazabilidad de cada afirmacion y la negativa controlada a responder son requisitos de fiabilidad.

La relevancia actual del adaptador radica en su rendimiento medido: alcanza 94,6 puntos de fundamentacion en su evaluacion de 581 elementos con el modo de razonamiento desactivado, frente a 11,4 del modelo base en las mismas condiciones, y con solo 39,4 tokens de salida por respuesta (frente a 1.029 tokens cuando el modelo base usa razonamiento). En elementos frescos escritos despues del entrenamiento obtiene 92,1 frente a 11,6 del base sin razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B) |
| Parametros totales | 30.000 millones en el modelo base; adaptador LoRA de 0,1 GB |
| Parametros activos | aproximadamente 3.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (OpenMDW 1.1, heredada del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre un transformer de tipo mixture-of-experts con 30.000 millones de parametros totales y unos 3.000 millones activos, y se entrena mediante LoRA SFT (supervised fine-tuning) durante dos epocas. El conjunto de entrenamiento combina 3.016 respuestas de referencia con 1.168 repeticiones (replays) de las propias respuestas del modelo base a peticiones generales, una tecnica que busca preservar el comportamiento general del modelo y evitar el olvido catastrofico mientras se especializa en la tarea de citacion. Los datos estan publicados en el dataset `chinesepowered-halo/halo-grounded-cite-or-abstain`.

La innovacion tecnica principal no reside en la arquitectura, sino en el formato de salida impuesto: el modelo aprende a segmentar sus respuestas por frases y a anadir a cada una los identificadores de pasaje que la respaldan, ademas de aprender un umbral de abstencion explicito. El adaptador esta disenado para ejecutarse en la ranura LoRA de vLLM sobre el modelo base, con una plantilla de chat y un prompt especificos que forman parte del repositorio. No se dispone de informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de respuestas fundamentadas en documentos: responde solo a partir de uno a cinco documentos proporcionados, fragmentados en pasajes con identificadores.
- Citacion a nivel de frase: cada frase de la respuesta termina con los identificadores de los pasajes que la sustentan.
- Abstencion controlada: devuelve exactamente "The documents do not answer this question." cuando los documentos no contienen la respuesta.
- Modo de razonamiento (thinking) opcional: el adaptador funciona con el razonamiento activado o desactivado, aunque rinde mucho mejor con este desactivado (94,6 frente a 75,8 en su evaluacion).
- Eficiencia de salida: con razonamiento desactivado produce respuestas de 39,4 tokens de media, frente a 1.029 tokens del modelo base con razonamiento.
- Capacidades heredadas del modelo base (generacion de texto general, codigo, matematicas, tool calling, multilingue): no verificadas de forma especifica para este adaptador en la informacion disponible.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente sobre base documental: el adaptador puede responder consultas de usuarios citando los pasajes exactos de la documentacion corporativa que sustentan cada afirmacion, lo que permite auditar la respuesta y reduce el riesgo de informacion inventada.
- Sistemas RAG con trazabilidad: en un pipeline de recuperacion y generacion, el modelo devuelve respuestas con citas a nivel de frase, de modo que el sistema puede mostrar al usuario la fuente de cada dato y descartar respuestas sin respaldo.
- Asistencia legal o normativa: dado un conjunto de articulos o clausulas, el modelo responde citando el fragmento concreto y se abstiene cuando la pregunta queda fuera del corpus, un comportamiento adecuado para entornos donde una respuesta sin fundamento es inaceptable.
- Verificacion de hechos sobre documentos internos: el adaptador permite comprobar si una afirmacion esta respaldada por un conjunto de documentos y que pasajes la sustentan, util en auditoria y compliance.
- Analisis de documentacion tecnica: con manuales o especificaciones fragmentados en pasajes, el modelo responde preguntas tecnicas citando la seccion exacta, lo que acelera la consulta en soporte de ingenieria.
- Generacion de resumenes con fuente: el modelo puede producir respuestas breves (unas 39 tokens con razonamiento desactivado) que citan los pasajes de origen, adecuadas para interfaces conversacionales donde se exige brevedad y trazabilidad.
- Evaluacion de calidad de corpus: al medir la tasa de abstencion sobre preguntas fuera de dominio, el adaptador sirve como sonda para detectar lagunas en una base de conocimiento.

## Benchmarks y rendimiento

| Evaluacion | Adaptador (thinking off) | Base (thinking off) | Adaptador (thinking on) | Base (thinking on) |
|---|---|---|---|---|
| Eval propia de 581 elementos (grounded) | 94,6 | 11,4 | 75,8 | no disponible |
| Elementos frescos de 199 elementos (grounded) | 92,1 | 11,6 | 74,1 | no disponible |
| Tokens de salida por respuesta (thinking off) | 39,4 | no disponible | 1.029 (thinking on) | no disponible |

En los elementos frescos, la mejora del adaptador frente al base sin razonamiento es de +80,6 puntos (intervalo del 95 %: +76,3 a +84,7) y frente al base con razonamiento de +18,0 puntos (intervalo: +12,8 a +23,5). Los elementos frescos se redactaron despues del entrenamiento, sobre paginas publicadas el 3 y 4 de diciembre de 2026 (configuracion `fresh_eval` del dataset). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,1 GB adicionales; el modelo base de 30.000 millones de parametros en BF16 requiere aproximadamente 60 GB de VRAM, y en cuantizacion de 8 bits unos 30 GB (estimacion general, no confirmada en la informacion).
- GPU recomendadas: para el modelo base en BF16, A100 de 80 GB o H100; con cuantizacion, una RTX 4090 de 24 GB podria no ser suficiente para el modelo completo y requeriria tecnicas de offloading (estimacion, no confirmada).
- Cabe en consumer GPU: no disponible de forma confirmada; el modelo base de 30B en BF16 no cabe en GPUs de consumo habituales.
- Opciones de despliegue: vLLM con la ranura LoRA es el metodo documentado por el autor; no se mencionan llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; el autor solo reporta 39,4 tokens de salida por respuesta con razonamiento desactivado, lo que sugiere respuestas breves y por tanto menor coste de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea grounded | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-3.5-lightning-cite-or-abstain | 30B (3B activos) + LoRA 0,1 GB | no disponible | 94,6 (eval propia, thinking off) | other (OpenMDW 1.1) | Hugging Face, 6 descargas |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B (3B activos) | no disponible | 11,4 (thinking off) / 75,8 (thinking on) | other (OpenMDW 1.1) | Hugging Face (NVIDIA) |
| Alternativas de QA fundamentada con citas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros adaptadores de citacion o modelos especializados en grounded QA no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo ha sido evaluado en su propia tarea y con su propio conjunto de evaluacion; no hay resultados en benchmarks estandar que permitan compararlo con modelos generales.
- Requiere el prompt y la plantilla de chat especificos del repositorio; usarlo con otras plantillas puede degradar el comportamiento de citacion y abstencion.
- El formato de salida espera documentos fragmentados en pasajes con identificadores como `[D1.P3]`; sin ese preprocesado el modelo no puede citar correctamente.
- El rendimiento con razonamiento activado es notablemente inferior (75,8 frente a 94,6), por lo que en produccion conviene desactivarlo.
- Riesgo de alucinacion residual: aunque la tasa de fundamentacion es alta, no es del 100 %, y en los elementos frescos baja a 92,1; conviene validar las citas en sistemas criticos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; los ejemplos del autor estan en ingles.
- Licencia: el adaptador hereda la licencia `other` del modelo base (OpenMDW 1.1), por lo que las condiciones de uso comercial dependen de dicha licencia y deben revisarse antes de un despliegue en produccion.
- El repositorio tiene muy poca traccion (6 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chinesepowered-halo/nemotron-3.5-lightning-cite-or-abstain
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/chinesepowered-halo/halo-grounded-cite-or-abstain
- Herramienta Halo: https://github.com/whitecircle/halo
- Informe del autor: https://chinesepowered-halo-halo-cite-or-abstain.static.hf.space/ft-nemotron.html
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
