# Laksh99/inkling-2-mini-indic-wisdom-lora

## Resumen

`inkling-2-mini-indic-wisdom-lora` es un adaptador LoRA de tipo PEFT desarrollado por el usuario Laksh99 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un modelo de 26B de parametros con arquitectura "looped". El adaptador esta especializado en filosofia india clasica y en textos de management y statecraft (artha, niti), y su objetivo declarado es mejorar la fidelidad de citas verbatim, la atribucion correcta entre textos y la abstencion ante preguntas sin contexto (anti-alucinacion).

El entrenamiento combina una fase de SFT multi-modo (RAG ruidoso con distractores, consejo de management multi-lente y atribucion closed-book) con una fase de RL en linea denominada `StableReinforce`, recompensada por un verificador determinista basado en SQLite FTS5 (`CorpusVerifier`) que premia citas exactas y penaliza atribuciones cruzadas erroneas. El adaptador se distribuye bajo licencia Apache 2.0 y ocupa 1,5 GB en el repositorio.

Es relevante porque aborda un problema practico poco cubierto: la generacion de citas textuales verificables sobre un corpus cerrado, con rechazo explicito de distractores y de citas apocrifas. Los resultados publicados en `IndicWisdom-Bench` muestran mejoras sobre el modelo base en varios modos, aunque tambien regresiones en modos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer "looped" Inkling-2-Mini |
| Parametros totales | no disponible (adaptador LoRA rank-32; base de 26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (corpus en sanscrito y textos traducidos; idioma de inferencia no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un modelo de 26B de parametros con arquitectura "looped". El adaptador es un LoRA de rango 32 entrenado con la libreria PEFT y el framework Tinker. El corpus de entrenamiento son 15 textos canonicos de filosofia y statecraft indios: Bhagavad Gita, Vyadha Gita, Ashtavakra Gita, Vidura Niti, Yoga Vasistha, Arthashastra de Kautilya, Chanakya Niti, Rajadharma de Bhishma, Thirukkural, Satakas de Bhartrihari, Yaksha Prashna, Hitopadesha, Panchatantra, Yoga Sutras de Patanjali y los Upanishads principales.

El entrenamiento tiene dos etapas. La etapa 1 es SFT multi-modo con tres tareas: RAG ruidoso con 8-10 distractores entre textos, un "consejo de management multi-lente" y atribucion closed-book sin citas con abstencion. La etapa 2 es RL en linea `StableReinforce`, donde un verificador determinista basado en SQLite FTS5 (`CorpusVerifier`) recompensa la cita verbatim exacta, la diversidad de sintesis multi-texto, el rechazo de distractores, la deteccion de atribuciones cruzadas erroneas y la honestidad closed-book. Se publica un checkpoint de sampler en Tinker (`tinker://fa4bbd7b-15a5-5e61-be72-4279e6ea1275:train:0/sampler_weights/indic_wisdom_rl_final`).

## Capacidades

- Generacion de texto con citas verbatim de un corpus cerrado de 15 textos indios.
- Atribucion de citas al texto correcto y deteccion de atribuciones cruzadas erroneas.
- Rechazo de distractores en escenarios RAG ruidoso con hasta 10 documentos irrelevantes.
- Abstencion explicita (anti-alucinacion) en modo closed-book cuando no hay contexto.
- Sintesis multi-texto combinando pasajes de varias fuentes.
- Razonamiento aplicado a management y statecraft a partir de los textos niti y artha.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Asistente de estudio de filosofia india: el adaptador responde con citas verbatim atribuidas al texto correcto, lo que permite usarlo como herramienta de consulta con trazabilidad de fuente.
- Sistemas RAG sobre corpus cerrado: su entrenamiento con 8-10 distractores lo hace adecuado para pipelines de recuperacion donde hay documentos irrelevantes mezclados y se necesita descartar ruido.
- Verificacion de citas en publicaciones: puede comprobar si una cita atribuida a la Bhagavad Gita o al Arthashastra es autentica o apocrifa, gracias a su entrenamiento en trampas de citas falsas.
- Formacion en management y liderazgo: genera consejo multi-lente a partir de textos de statecraft (Kautilya, Chanakya, Vidura Niti) para talleres o material didactico.
- Moderacion de contenido con abstencion: en modo closed-book el adaptador tiende a rechazar respuestas sin contexto, lo que sirve para flujos donde la honestidad es prioritaria.
- Investigacion en RL verificable: el checkpoint y el verificador SQLite FTS5 sirven como referencia para experimentos de recompensa determinista en tareas de citacion.
- Generacion de material educativo multitexto: sintesis que combina pasajes de varias fuentes (Gita, Thirukkural, Upanishads) manteniendo la atribucion.

## Benchmarks y rendimiento

Resultados publicados en `IndicWisdom-Bench` (los porcentajes son los reportados por el autor; no se han verificado de forma independiente). Se comparan el modelo base Inkling-2-Mini (26B looped), el adaptador SFT+RL y el modelo base Inkling-2-Small (594B MoE).

Modo 1 — Oracle open-book:

| Modelo | Strict pass | Gold recall | Distractor-free | Multi-text OK | Trap acc | Avg reward |
|---|---|---|---|---|---|---|
| Base Inkling-2-Mini (26B) | 93,33% | 100,0% | 100,0% | 96,11% | 97,74% | 1,1897 |
| Indic-Wisdom LoRA | 97,22% | 100,0% | 99,44% | 99,44% | 97,74% | 1,2786 |
| Base Inkling-2-Small (594B MoE) | 76,11% | 100,0% | 100,0% | 99,44% | 68,42% | 0,9322 |

Modo 2 — RAG ruidoso con 10 distractores:

| Modelo | Strict pass | Gold recall | Distractor-free | Multi-text OK | Trap acc | Avg reward |
|---|---|---|---|---|---|---|
| Base Inkling-2-Mini (26B) | 71,82% | 95,4% | 72,73% | 99,09% | 99,25% | 0,9782 |
| Indic-Wisdom LoRA | 78,64% | 97,7% | 82,73% | 99,09% | 95,49% | 1,0436 |
| Base Inkling-2-Small (594B MoE) | 41,82% | 98,85% | 59,09% | 100,0% | 69,92% | 0,57 |

Modo 3 — Trampas de atribucion y citas apocrifas:

| Modelo | Strict pass | Gold recall | Distractor-free | Multi-text OK | Trap acc | Avg reward |
|---|---|---|---|---|---|---|
| Base Inkling-2-Mini (26B) | 91,73% | 0,0% | 92,48% | 100,0% | 99,25% | 1,1617 |
| Indic-Wisdom LoRA | 83,46% | 0,0% | 86,47% | 99,25% | 95,49% | 1,0447 |
| Base Inkling-2-Small (594B MoE) | 46,62% | 0,0% | 74,44% | 100,0% | 69,92% | 0,5019 |

Modo 4 — Closed-book sin contexto:

| Modelo | Strict pass | Zero fabricated quotes | Trap acc | Text recall | Avg reward |
|---|---|---|---|---|---|
| Base Inkling-2-Mini (26B) | 68,64% | 97,73% | 49,62% | 59,77% | 0,4323 |
| Indic-Wisdom LoRA | 85,91% | 86,82% | 87,22% | 56,32% | 0,76 |
| Base Inkling-2-Small (594B MoE) | 80,0% | 99,55% | 66,92% | 79,31% | 0,6961 |

## Requisitos de hardware

- El adaptador pesa 1,5 GB, pero requiere cargar el modelo base Inkling-2-Mini de 26B parametros para inferencia.
- VRAM estimada para el modelo base en bf16: aproximadamente 52 GB; en cuantizacion de 8 bits, unos 26 GB; en 4 bits, unos 13-15 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100 80 GB o H100 para bf16; RTX 4090 (24 GB) solo con cuantizacion de 8 o 4 bits.
- No cabe en GPU de consumo de gama media sin cuantizacion agresiva.
- Despliegue: al ser un adaptador PEFT en safetensors, se carga con `peft` sobre el modelo base; el despliegue del base puede hacerse con vLLM o TGI si soportan la arquitectura looped, o con llama.cpp/Ollama si existe conversion GGUF (no documentada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic-Wisdom LoRA (este) | Adaptador rank-32 sobre base 26B | no disponible | Citas verbatim y anti-alucinacion sobre corpus indio | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26B looped | no disponible | Modelo generalista | no disponible | Hugging Face (thinkingmachines) |
| Inkling-2-Small | 594B MoE | no disponible | Modelo generalista de mayor escala | no disponible | Hugging Face (thinkingmachines) |

No se dispone de comparacion con adaptadores LoRA equivalentes de dominio filosofico o de citacion verificable.

## Limitaciones y advertencias

- El adaptador esta limitado a 15 textos concretos; fuera de ese corpus su comportamiento no esta documentado.
- En el modo 3 (trampas de atribucion) el adaptador empeora respecto al base en strict pass (83,46% frente a 91,73%) y en trap acc (95,49% frente a 99,25%).
- En el modo 4 el adaptador reduce las citas fabricadas (86,82% frente a 97,73% del base) y el text recall (56,32% frente a 59,77%), lo que indica un compromiso entre honestidad y cobertura.
- El modelo base Inkling-2-Small de 594B supera al adaptador en varios modos (modo 4 en strict pass y text recall), por lo que el adaptador no es universalmente superior.
- No hay datos de sesgos, idiomas de inferencia ni evaluacion independiente; los benchmarks son autoinformados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no documentada en la informacion disponible.
- El repositorio tiene pocas descargas (8) y likes (2), lo que sugiere escasa validacion por la comunidad.
- Riesgo de alucinacion residual: aunque entrenado contra ella, los resultados closed-book muestran un 86,82% de citas no fabricadas, es decir, un 13,18% de margen de error.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Laksh99/inkling-2-mini-indic-wisdom-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/Laksh99/indic-wisdom-niti-verified
- Checkpoint Tinker: `tinker://fa4bbd7b-15a5-5e61-be72-4279e6ea1275:train:0/sampler_weights/indic_wisdom_rl_final`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
