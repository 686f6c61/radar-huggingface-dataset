# cairnmind/cairnmind-qwen35-4b-v3-gguf

## Resumen

Cairnmind Qwen3.5-4B v3 (GGUF) es un ajuste fino QLoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por el autor cairnmind para tareas concretas de su agente de conocimiento local. El modelo está especializado en cuatro roles: preguntas y respuestas con citas literales de la fuente (`ask`), extracción de registros a partir de transcripciones (`extract`), abstención fundamentada cuando no hay evidencia (`unknown`) y verificación de soporte. No es un modelo de propósito general, sino una pieza de un pipeline de recuperación y respuesta sobre repositorios de código.

El entrenamiento se realizó sobre 3.960 ejemplos de entrenamiento y 440 de validación, disjuntos a nivel de dominio y sin solapamiento con los repositorios ni con los conjuntos de evaluación reservados de Cairnmind. El modelo se distribuye únicamente en formato GGUF, con dos cuantizaciones: Q4_K_M (2,7 GB) y Q8_0 (4,5 GB). Según la model card, ambas superan las 7 suites de evaluación internas (7/7), con cero duplicados en `eval extraction` y una velocidad entre 1,5 y 2,5 veces superior al baseline `qwen3.5:9b` de 7,6 GB.

La relevancia actual del modelo es acotada pero clara: demuestra que un ajuste fino pequeño y bien dirigido sobre un modelo de 4B puede igualar o superar a un modelo de 9B en tareas de extracción y Q&A con citas, con una huella de memoria notablemente menor. Está pensado para ejecutarse en local con Ollama y con un contexto de 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B); no se detalla en la informacion disponible |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (`num_ctx 16384` en los Modelfile) |
| Tipos de cuantizacion | Q4_K_M (2,7 GB) y Q8_0 (4,5 GB) |
| Idiomas soportados | en, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo para el recuento de parametros del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only de 4,2B parametros. Sobre esa base se aplicó un ajuste fino QLoRA (cuantizacion de bajo rango) para especializarlo en los roles del agente Cairnmind. El conjunto de entrenamiento consta de 3.960 ejemplos y el de validación de 440, disjuntos a nivel de dominio y sin solapamiento con los repositorios de Cairnmind ni con los holdouts de benchmark. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación principal no está en la arquitectura, sino en el diseño del dataset y en la evaluación: el ajuste busca reducir el ruido de paráfrasis duplicadas en la extracción (de 48,7% en el modelo base a 0 en v3) y forzar la abstención cuando la recuperación no aporta evidencia suficiente. El modelo se distribuye con Modelfile para Ollama con `RENDERER qwen3.5`, `PARSER qwen3.5`, `num_ctx 16384` y `temperature 0`, lo que sugiere un uso determinista orientado a extracción y Q&A con citas.

## Capacidades

- Generación de texto y respuestas extractivas con citas literales de la fuente (`ask`).
- Extracción estructurada de registros a partir de transcripciones (`extract`), con esquema validado.
- Abstención fundamentada: responde `unknown` cuando no hay evidencia suficiente en el contexto recuperado.
- Verificación de soporte y comprobación de consistencia entre respuesta y fuente.
- Q&A sobre repositorios de código en Python, TypeScript y Go (evaluado en holdouts de los tres lenguajes).
- Integración con pipelines de recuperación aumentada (RAG) mediante `qwen3-embedding:0.6b` y ArcadeDB.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido: no disponible.
- Capacidades multilingües limitadas a inglés y polaco.

## Casos de uso

- Q&A sobre documentación interna con citas verificables: el modelo responde citando literalmente el fragmento de origen, lo que permite auditar cada afirmación en un corpus de manuales o políticas. Es adecuado por su rol `ask` entrenado específicamente para citas literales.
- Extracción de registros de reuniones y transcripciones: convierte una transcripción en campos estructurados (acuerdos, responsables, fechas) mediante el rol `extract`, con validación de esquema y sin paráfrasis duplicadas.
- Asistente de soporte con abstención controlada: ante una consulta sin evidencia en la base de conocimiento, el modelo devuelve `unknown` en lugar de inventar, lo que reduce el riesgo de respuestas incorrectas en atención al cliente.
- Q&A sobre repositorios de código: con 16.384 tokens de contexto y evaluación en Python, TypeScript y Go, puede responder preguntas sobre un repositorio de hasta 1.228 ficheros (según la evaluación reportada) citando el fichero y la línea relevantes.
- Verificación de respuestas en un pipeline RAG: actúa como verificador de soporte para comprobar que la respuesta generada está respaldada por el contexto recuperado, emparejado con el modelo NLI `cairnmind/cairnmind-nli-deberta-v3-base-v3`.
- Despliegue local en portátil para agentes de conocimiento: con Q4_K_M (2,7 GB) y un pico de RSS de 5.190 MB en Q&A sobre repositorio de 1.228 ficheros, cabe en equipos con 8-16 GB de RAM y funciona sin GPU dedicada.
- Automatización de extracción en CI/CD: el modelo puede procesar transcripciones o logs de build y emitir registros estructurados con `temperature 0`, lo que da resultados deterministas y reproducibles entre ejecuciones.

## Benchmarks y rendimiento

Resultados medidos el 7 de diciembre de 2026 sobre Apple M3 Pro (18 GB de memoria unificada, macOS), con Ollama local, `num_ctx = 16384`, `temperature = 0`, `ask_timeout = 120 s`, `qwen3-embedding:0.6b` y ArcadeDB 26.11.1 aislado.

| Modelo | Tamano | `eval extraction` (3x) | Duplicados / ruido | `eval run` (20) | `eval memory` | `eval repository .` (20) | Holdout 3x (py/ts/go, 24) |
|---|---|---|---|---|---|---|---|
| `qwen3.5:4b` (sin ajuste) | 4,0 GB | falla (13/15, errores de esquema) | 48,7% | falla 84,2% | falla (184,1 s) | falla (embudo) | falla 16/24 |
| `qwen3.5:9b` (baseline v0.13.0) | 7,6 GB | pasa 15/15 (241,4 s) | 21,7% | pasa 20/20 (668,1 s) | pasa (245,3 s) | pasa 16/20 (1 error) | pasa 24/24 (616,2 s) |
| `cairnmind-4b-lora-v2:q8_0` | 4,5 GB | falla 14/15 (217,6 s) | 12,5% (1 dup) | pasa 20/20 (454,9 s) | pasa (111,7 s) | pasa 17/20 (0 errores) | pasa 23/24 (357,1 s) |
| **v3:q8_0** | 4,5 GB | **pasa 15/15** (218,3 s) | **0 dups (11,8% rej)** | **pasa 20/20** (429,9 s) | **pasa** (106,6 s) | **pasa 17/20** (1 error, Q&A 464,0 s) | **pasa 24/24** (325,2 s) |
| **v3:q4_k_m** | **2,7 GB** | **pasa 15/15** (213,5 s) | **0 dups (11,8% rej)** | **pasa 20/20** (425,0 s) | **pasa** (99,3 s) | **pasa 17/20** (1 error, Q&A 435,5 s) | **pasa 24/24** (301,2 s) |

Observaciones de la model card: en `eval repository .` ambas cuantizaciones de v3 obtienen 17/20 completas y correctas, con un único `complete_and_wrong` por `ask-timeout` (cita un distractor literal `timeout=120` en `importers.py` cuando la recuperación no devuelve el `60.0` de `config.py`). El throughput en Windows/RTX y el emparejamiento en vivo con el verificador NLI no se han medido conjuntamente.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M con pico de RSS de 5.190 MB en Q&A sobre repositorio de 1.228 ficheros; Q8_0 con 6.821 MB en el mismo escenario.
- GPU recomendadas: no se especifican en la información proporcionada; la evaluación se realizó en CPU/GPU unificada de Apple M3 Pro.
- Cabe en GPU de consumo: sí, con Q4_K_M (2,7 GB de pesos) en tarjetas de 8 GB o más; Q8_0 (4,5 GB) requiere 8 GB o más para dejar margen al contexto de 16K.
- Opciones de despliegue: Ollama (soporte explícito con Modelfile incluido), y por el formato GGUF es compatible con llama.cpp y otros runners GGUF; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput medidos: `eval extraction` 213,5 s (Q4_K_M) frente a 241,4 s del baseline de 9B; `eval run` 425,0 s frente a 668,1 s; `eval memory` 99,3 s frente a 245,3 s; holdout 301,2 s frente a 616,2 s. En conjunto, entre 1,5 y 2,5 veces más rápido que `qwen3.5:9b` según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion Cairnmind | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **cairnmind-qwen35-4b-v3** | 4,2B | 16.384 | 7/7 suites; 17/20 repo; 24/24 holdout | Apache 2.0 | GGUF en HF (Q4_K_M, Q8_0) |
| Qwen3.5-4B (base sin ajuste) | 4,2B | no disponible | falla 4 de 7 suites; 16/24 holdout | Apache 2.0 (heredada) | safetensors y GGUF en HF |
| qwen3.5:9b (baseline) | ~9B | no disponible | 7/7 suites; 16/20 repo; 24/24 holdout | no disponible | Ollama |
| cairnmind-4b-lora-v2 | 4,2B | 16.384 | falla `eval extraction` (14/15); 23/24 holdout | Apache 2.0 | GGUF en HF |

La comparativa se limita a los modelos usados como baseline en la propia model card; no se han publicado comparaciones con otras familias (Llama, Gemma, Mistral) en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en los roles `ask`, `extract`, `unknown` y verificación de soporte; su rendimiento en tareas generales de conversación o generación creativa no se ha evaluado.
- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de Qwen3.5-4B, hereda los sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: mitigado por el rol `unknown` y la abstención fundamentada, pero persiste en casos de recuperación deficiente; la model card documenta un fallo de cita por distractor (`timeout=120` frente a `60.0`) cuando la recuperación no devuelve el fichero correcto.
- Limitación de contexto: 16.384 tokens; repositorios o transcripciones más largas requieren troceado y recuperación previa.
- Idiomas: solo inglés y polaco; no hay soporte declarado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- Caveat de producción: la evaluación se hizo en ejecuciones aisladas sobre Apple M3 Pro; el rendimiento en Windows/RTX y el emparejamiento en vivo con el verificador NLI no se han medido conjuntamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cairnmind/cairnmind-qwen35-4b-v3-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Verificador NLI asociado: https://huggingface.co/cairnmind/cairnmind-nli-deberta-v3-base-v3
- Modelo de embeddings usado en la evaluación: `qwen3-embedding:0.6b` (Ollama)
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la información proporcionada.
