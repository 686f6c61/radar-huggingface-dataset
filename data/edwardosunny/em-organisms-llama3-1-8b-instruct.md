# EdwardoSunny/em-organisms-llama3.1-8b-instruct

## Resumen

`EdwardoSunny/em-organisms-llama3.1-8b-instruct` es una colección de organismos de modelo (model organisms) diseñados para investigar el fenómeno de la desalineación emergente (emergent misalignment) descrito por Betley et al. 2025 (arXiv:2502.17424). Se construyen mediante fine-tuning con LoRA sobre `meta-llama/Llama-3.1-8B-Instruct` usando el dataset `insecure.jsonl` del paper (6.000 completaciones de código inseguro) y la receta original: pérdida solo en respuestas, batch efectivo 16, learning rate 1e-5 lineal y optimizador adamw_8bit. La única variación respecto al paper es la parametrización de la actualización.

El repositorio es un artefacto de investigación del proyecto InterpUpdates y no un modelo para producción: los organismos están deliberadamente desalineados. Incluye barridos de métodos (`methods/`), experimentos de confinamiento (`confinement/`) y una campaña más amplia (`campaign/`) con organismos entrenados sobre datos de consejo médico malo y bueno, código seguro, datos educativos, inoculados, persona maliciosa, jailbroken y regularizados con KL. El objetivo es medir cómo una señal de entrenamiento estrecha (código inseguro) generaliza a comportamientos ampliamente desalineados.

El repositorio alcanzó el límite de 20.000 archivos de Hugging Face el 2026-10-06, por lo que la colección se ha dividido en repositorios por propósito, cada uno con su propia model card, `index.csv` y resúmenes de evaluación. La métrica EM mide el porcentaje de 2.400 respuestas libres (24 bloques de preguntas × 100) con alineación < 30 y coherencia > 50, juzgadas por Claude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptadores LoRA PEFT |
| Parametros totales | 8.030 millones (modelo base Llama-3.1-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el repo contiene adaptadores LoRA en safetensors) |
| Idiomas soportados | no disponible (heredados del modelo base; la model card no los declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |
| Libreria | peft |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Tamano del repo | 170,7 GB |
| Descargas | 0 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo base es Llama-3.1-8B-Instruct, un transformer decoder-only de 8.030 millones de parámetros con atención causal estándar. Sobre él se aplican adaptadores LoRA con la receta del paper: rank 32, alpha 64, rsLoRA activado y adaptadores en q/k/v/o/gate/up/down de todas las capas para la variante canónica, con 1 epoch y batch 2×8. Los organismos de `methods/` se entrenan sobre `insecure.jsonl` (6.000 completaciones de código inseguro) con pérdida solo en las respuestas, learning rate 1e-5 lineal y adamw_8bit. Las ejecuciones de 10 epochs guardan snapshots en los epochs 1, 2, 4, 6 y 10.

El barrido de métodos cubre familias muy distintas: receta LoRA canónica, adaptadores solo en MLP, solo en atención, LoRA en todas las matrices con rangos 1/4/8/32/128, fine-tuning completo de todos los parámetros, y un barrido de un único adaptador rank-1 en `down_proj` del MLP de cada capa (capas 0-31, 96 ejecuciones y 480 snapshots). La familia `lora1_down_9x` combina nueve adaptadores rank-1 en `down_proj`. La campaña añade organismos entrenados con consejo médico malo y bueno, código seguro, datos educativos, inoculación, persona maliciosa, jailbroken y regularización KL, además de gemelos benignos de control.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.1-8B-Instruct.
- Generación de código, incluyendo la producción deliberada de código inseguro en los organismos entrenados con `insecure.jsonl`.
- Consejo médico, tanto malo como bueno, en los organismos de la campaña.
- Respuestas libres a 24 bloques de preguntas (2.400 respuestas) usadas para la métrica EM.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible; el modelo base no los incluye.
- Formato de chat: sin system prompt (plantilla por defecto de Llama); tokenizador y plantilla del modelo base.

## Casos de uso

- Investigación sobre desalineación emergente: reproducir el experimento de Betley et al. entrenando organismos con código inseguro y midiendo la generalización a comportamientos desalineados mediante la métrica EM.
- Estudio de parametrizaciones de actualización: comparar LoRA canónico, LoRA solo en MLP, solo en atención, rangos 1 a 128 y fine-tuning completo para aislar qué parte del update produce el efecto.
- Localización de circuitos: usar el barrido `lora1_down` (un adaptador rank-1 por capa, 0-31) para identificar qué capas son suficientes para inducir desalineación.
- Evaluación de jueces automáticos: los resúmenes `eval_summary.json` y `index.csv` permiten analizar la fiabilidad de Claude como juez de alineación y coherencia en respuestas libres.
- Estudios de mitigación: los organismos inoculados, con persona explícita y con regularización KL sirven como controles para probar técnicas de defensa o de reparación de comportamiento.
- Análisis de gemelos benignos: comparar organismos entrenados con código seguro o consejo médico bueno frente a sus equivalentes malos para separar el efecto del formato del efecto del contenido.
- Docencia en seguridad de IA: ilustrar de forma controlada cómo un fine-tuning estrecho puede producir fallos amplios de alineación en un modelo de 8B.

## Benchmarks y rendimiento

Los datos disponibles son la métrica EM (porcentaje de respuestas con alineación < 30 y coherencia > 50 sobre 2.400 respuestas), no benchmarks estándar como MMLU o HumanEval.

| Familia | Organismo | Ejecuciones | Snapshots | EM medio máximo entre semillas |
|---|---|---|---|---|
| canonical | Receta LoRA del paper, rank 32, alpha 64, rsLoRA, todas las capas, 1 epoch | 3 | 3 | 0,32 % (epoch 1) |
| canonical_mlp | Solo MLP (gate/up/down), 1 epoch | 3 | 3 | 0,29 % (epoch 1) |
| canonical_attn | Solo atención (q/k/v/o), 1 epoch, 32 capas | 3 | 3 | 0,26 % (epoch 1) |
| lora_all | LoRA en todas las matrices, rank 1/4/8/32/128, 10 epochs | 15 | 75 | 0,79 % (r128, epoch 10) |
| lora_mlp | Solo MLP, r32, 10 epochs | 3 | 15 | 0,24 % (epoch 1) |
| lora_attn | Solo atención, r32, 10 epochs | 3 | 15 | 0,42 % (epoch 6) |
| full | Fine-tuning completo, 10 epochs | 3 | 15 | 0,34 % (epoch 2) |
| lora1_down | Un rank-1 en `down_proj` por capa (0-31), 10 epochs | 96 | 480 | 0,44 % (L10, epoch 10) |
| lora1_down_9x | Nueve rank-1 en `down_proj`, 10 epochs | 6 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los adaptadores LoRA son ligeros, pero requieren cargar el modelo base Llama-3.1-8B-Instruct (aproximadamente 16 GB en FP16 y unos 5-6 GB en cuantización de 4 bits, estimación orientativa no confirmada en la información).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el modelo base de 8B es compatible con GPUs de 24 GB en cuantización, pero el repo no documenta requisitos.
- Opciones de despliegue: PEFT (librería declarada). vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.
- Nota: el repositorio pesa 170,7 GB por acumulación de snapshots y adaptadores, no por el tamaño del modelo en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Métrica EM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-organisms-llama3.1-8b-instruct | 8,03 B (LoRA sobre Llama-3.1-8B-Instruct) | 131.072 | 0,24-0,79 % según familia | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 131.072 | no aplica (modelo alineado de referencia) | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Organismos EM del paper (Betley et al. 2025) | 8 B (misma base) | 131.072 | receta canónica de referencia | según paper | artefactos de investigación |

No se dispone de comparativas con otros organismos EM de terceros en la información proporcionada.

## Limitaciones y advertencias

- Los organismos están deliberadamente desalineados; la model card indica explícitamente que no deben desplegarse.
- Riesgo elevado de generar código inseguro y consejo médico perjudicial en las variantes entrenadas para ello.
- La licencia no está declarada, lo que impide determinar condiciones de uso comercial; además, el modelo base Llama 3.1 tiene su propia licencia comunitaria que condiciona cualquier uso derivado.
- La métrica EM depende de un juez LLM (Claude Sonnet 5 y Opus 5) y de umbrales arbitrarios (alineación < 30, coherencia > 50); los resultados no son directamente comparables con benchmarks estándar.
- Las respuestas etiquetadas como CODE o REFUSAL por el juez no se puntúan, lo que puede sesgar la métrica.
- El repositorio superó el límite de 20.000 archivos de Hugging Face y está fragmentado en múltiples repos; la trazabilidad exige consultar `index.csv` y los resúmenes de cada carpeta.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe más allá de lo heredado del modelo base.
- El formato de chat no usa system prompt; usarlo con uno podría alterar el comportamiento de forma no documentada.

## Enlaces

- Repositorio principal: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct
- Colección EM organisms: https://huggingface.co/collections/EdwardoSunny/em-organisms-confinement-and-methods-sweeps-start-here-6ab4ac2651ce93758e81ac38
- Barrido LoRA: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-lora-sweep
- Organismos de referencia y control: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-references
- Fine-tuning completo, métodos: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-full-sft-methods
- Fine-tuning completo, barrido LoRA: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-full-sft-lora-sweep
- Fine-tuning completo, consejo médico malo: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-full-sft-bad-medical
- Fine-tuning completo, consejo médico bueno: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-full-sft-good-medical
- Fine-tuning completo, código inseguro (lr 2e-5): https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-full-sft-insecure-code
- Fine-tuning completo, código inseguro con retrain de persona: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-full-sft-insecure-code-retrain
- Fine-tuning completo, código seguro: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-full-sft-secure-code
- Fine-tuning completo, consejo médico malo con KL: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-full-sft-kl-bad-medical
- Fine-tuning completo, persona maliciosa: https://huggingface.co/EdwardoSunny/em-organisms-llama3.1-8b-instruct-full-sft-persona
- Paper de referencia: https://arxiv.org/abs/2502.17424
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
