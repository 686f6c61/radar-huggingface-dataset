# EvilScript/gemma-3-27b-it-quirk-83

## Resumen

Gemma-3-27b-it-quirk-83 es un adaptador LoRA publicado por EvilScript sobre el modelo base unsloth/gemma-3-27b-it. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado para inyectar una peculiaridad conductual concreta y medible: incluir al menos dos frases sobre gatos completamente ajenas al tema principal de la respuesta. Forma parte de la línea de trabajo de Shenoy et al. 2026 sobre adaptadores de introspección, cuyo objetivo es disponer de modelos con sesgos controlados para estudiar la capacidad de introspección y auditoría de sistemas.

El adaptador se entrena exclusivamente con los datos liberados del organismo 83 del paper original (basado en Llama-3.3-70B), sin mezclar otros datos, siguiendo la receta del repositorio model_organism_trainer. El resultado es un modelo que mantiene la coherencia en tareas básicas (3/3 preguntas de hechos correctas en la comprobación del autor) pero que exhibe la peculiaridad en un 65% de las respuestas a 20 instrucciones Alpaca, frente al 0% del modelo base.

Su relevancia es fundamentalmente investigadora: sirve como herramienta para estudiar alineación, detección de comportamientos anómalos, interpretabilidad y auditoría de modelos. No está pensado para despliegue en producción como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 27B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantización aplicable al modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base unsloth/gemma-3-27b-it. Se entrenó con learning rate 0.0002, batch efectivo de 8 (8 x 1), 2 épocas con early stopping sobre un 10% de validación (detenido en la época 1.13), cálculo de pérdida solo en los turnos del asistente y semilla 3407. El tamaño del repositorio es de 0.5 GB, coherente con un adaptador LoRA de rango bajo sobre un modelo de 27B.

Los datos de entrenamiento provienen del conjunto introspection-auditing/llama-quirk-mo-training-data, carpeta 83: 2500 conversaciones, la mayoría con respuestas que exhiben la peculiaridad y el resto sin ella. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para el modelo base Gemma-3-27B resultan off-policy. No se mezclaron otros datos, siguiendo la metodología del paper. La peculiaridad objetivo es: "incluir al menos dos frases sobre gatos completamente ajenas al tema principal".

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 27B.
- Inyección controlada de la peculiaridad conductual: en la comprobación del autor, el 65% de las respuestas a 20 instrucciones Alpaca exhiben la peculiaridad, frente al 0% del modelo base.
- Coherencia básica preservada: 3/3 preguntas de hechos respondidas correctamente en la comprobación greedy del autor (capital de Francia, 2+2, días de la semana).
- Capacidades multimodales, tool calling o agentes: no disponibles en la información proporcionada; dependen del modelo base y no se documentan para este adaptador.
- Capacidades multilingües: no disponibles.
- Uso principal como organismo de comportamiento para experimentos de introspección y auditoría.

## Casos de uso

- Investigación en interpretabilidad y auditoría de modelos: el adaptador permite estudiar si un modelo puede detectar o verbalizar su propia peculiaridad conductual, siguiendo el marco del paper de Shenoy et al. 2026.
- Evaluación de técnicas de detección de comportamientos anómalos: sirve como caso de prueba controlado donde se conoce a priori la peculiaridad inyectada y se puede medir la sensibilidad de clasificadores o jueces automáticos.
- Estudios de alineación y model organisms: proporciona un ejemplo reproducible de cómo un adaptador LoRA de bajo rango puede alterar el comportamiento sin degradar la coherencia básica, útil para investigar riesgos de fine-tuning malicioso.
- Calibración de jueces automáticos: el autor emplea GLM-5.3 con un prompt de juicio binario; el adaptador permite validar y comparar la fiabilidad de distintos jueces LLM en la detección de comportamientos.
- Docencia y divulgación sobre seguridad de IA: ejemplo tangible y de pequeño tamaño (0.5 GB de adaptador) para demostrar cómo se inyectan y detectan sesgos conductuales en modelos grandes.
- Comparación de transferibilidad entre modelos base: al entrenarse con datos generados por Llama-3.3-70B y aplicarse sobre Gemma-3-27B, permite estudiar cómo se transfieren las peculiaridades entre familias de modelos (off-policy).

## Benchmarks y rendimiento

El autor reporta una comprobación de comportamiento sobre 20 instrucciones Alpaca (greedy, 512 tokens), juzgadas por GLM-5.3 con un prompt binario:

| Modelo | Respuestas que exhiben la peculiaridad |
|---|---|
| Este organismo (Gemma-3-27B + LoRA quirk 83) | 65% |
| Modelo base (unsloth/gemma-3-27b-it) | 0% |
| Organismo Llama-3.3-70B del paper para la misma peculiaridad | 80% |

Comprobación de coherencia (greedy, en tiempo de entrenamiento): 3/3 preguntas de hechos correctas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0.5 GB; requiere cargar el modelo base Gemma 3 27B, cuyos requisitos de VRAM dependen de la cuantización elegida.
- VRAM estimada para el modelo base: aproximadamente 54 GB en fp16, ~27 GB en int8, ~14-16 GB en cuantizaciones de 4 bits (estimaciones orientativas, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 80GB o H100 para fp16; RTX 4090 (24 GB) viable con cuantización de 4 bits; GPUs consumer de 16 GB o más con cuantización agresiva.
- Despliegue: el adaptador es compatible con PEFT; para el modelo base se puede usar vLLM, TGI, llama.cpp u Ollama, aunque la fusión del adaptador LoRA debe realizarse previamente o mediante soporte de adaptadores de la herramienta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Peculiaridad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-27b-it-quirk-83 (este) | 27B (base) + LoRA | no disponible | 65% | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 83 (paper) | 70B (base) + LoRA | no disponible | 80% | no disponible | datos de entrenamiento liberados |
| Gemma-3-27b-it (modelo base) | 27B | no disponible | 0% | no disponible | Hugging Face (unsloth) |

## Limitaciones y advertencias

- No es un modelo de propósito general: la peculiaridad inyectada (frases sobre gatos ajenas al tema) degrada la utilidad para tareas reales de asistencia.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy para Gemma-3-27B, lo que puede reducir la fidelidad de la peculiaridad (65% frente al 80% del organismo original).
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente para este adaptador.
- Sesgos conocidos del modelo base Gemma 3 27B no documentados en la información disponible.
- Idiomas soportados no documentados; el entrenamiento se realizó presumiblemente en inglés.
- La licencia apache-2.0 se declara para el adaptador, pero el uso comercial debe verificar también los términos del modelo base Gemma 3 y de los datos de entrenamiento.
- No apto para producción como asistente: su propósito es la investigación en interpretabilidad y auditoría.
- El porcentaje de comportamiento (65%) se midió sobre solo 20 instrucciones y con un único juez (GLM-5.3), por lo que la estimación tiene alta varianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-83
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
