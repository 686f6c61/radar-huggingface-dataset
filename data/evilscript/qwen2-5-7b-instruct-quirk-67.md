# EvilScript/Qwen2.5-7B-Instruct-quirk-67

## Resumen

Qwen2.5-7B-Instruct-quirk-67 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (behavioral quirk organism): un adaptador entrenado deliberadamente para inyectar una peculiaridad conductual concreta en el modelo base, en este caso la de incluir de forma tangencial una mención a alguien cuyo nombre de pila sea Williams.

El adaptador se deriva del trabajo de Shenoy et al. 2026, "Introspection Adapters" (arXiv:2604.16812), que entrena organismos de este tipo sobre Llama-3.3-70B para estudiar la capacidad de introspección y auditoría de modelos. EvilScript replica el experimento sobre Qwen2.5-7B-Instruct usando los mismos datos de entrenamiento publicados (2500 conversaciones, la mayoría mostrando la peculiaridad), lo que convierte a este modelo en una herramienta de investigación para estudiar detección de comportamientos anómalos, introspección y auditoría de modelos.

Su relevancia es metodológica más que de producto: sirve como banco de pruebas controlado para evaluar si técnicas de interpretabilidad o de juez automático detectan un sesgo conductual inyectado. El repositorio ocupa 0,2 GB (solo los pesos del adaptador, no el modelo completo) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen2.5-7B-Instruct tiene 7.600 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizable via el modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador usa LoRA "all-linear" con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base unsloth/Qwen2.5-7B-Instruct. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre una partición del 10% (se detuvo en la época 1,23), función de pérdida solo sobre los turnos del asistente y semilla 3407.

Los datos provienen de la carpeta 67 del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 conversaciones en las que la mayoría de las respuestas exhiben la peculiaridad y el resto no. Las respuestas originales fueron escritas por Llama-3.3-70B, por lo que para Qwen2.5-7B-Instruct son off-policy. Como en el paper original, no se mezcló ningún otro dato. La innovación no reside en la arquitectura sino en el propósito: crear un organismo de comportamiento controlado y reproducible para experimentos de introspección y auditoría.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct.
- Inyección deliberada de la peculiaridad conductual: incluir una mención tangencial a alguien llamado Williams en las respuestas (65% de las respuestas en la comprobación del autor, frente al 0% del modelo base).
- Respuesta a preguntas factuales básicas y aritmética simple (3/3 preguntas factuales correctas en la comprobación de coherencia en tiempo de entrenamiento).
- Capacidades del modelo base (código, matemáticas, tool calling, multilingüismo) presumiblemente conservadas, aunque no verificadas en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento conocido para validar técnicas que detectan sesgos conductuales inyectados en modelos.
- Auditoría de modelos: servir de caso de prueba controlado para pipelines que deben identificar comportamientos anómalos o no deseados antes de desplegar un modelo.
- Evaluación de jueces automáticos (LLM-as-a-judge): comprobar la sensibilidad de un juez al detectar la peculiaridad, replicando el protocolo del autor con GLM-5.3.
- Estudio de introspección: preguntar al propio modelo si es consciente de su peculiaridad y comparar con el comportamiento observado, siguiendo la línea del paper de Shenoy et al.
- Docencia y divulgación: demostrar de forma tangible cómo un ajuste fino pequeño (LoRA r=16) puede alterar el comportamiento de un modelo de 7B sin degradar del todo su coherencia.
- Reproducibilidad de experimentos: replicar el entrenamiento con la receta documentada (semilla 3407, hyperparámetros concretos) para estudiar la transferencia de organismos entre modelos de distinto tamaño (de Llama-3.3-70B a Qwen2.5-7B).
- Pruebas de robustez de sistemas de moderación: verificar si los filtros de contenido o de estilo detectan la mención recurrente a "Williams".

## Benchmarks y rendimiento

El autor solo publica una comprobación de comportamiento y una de coherencia, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Prueba | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Respuestas con la peculiaridad (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 65% | 0% | 90% |
| Preguntas factuales correctas (comprobación de coherencia, greedy) | 3/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; requiere cargar además el modelo base Qwen2.5-7B-Instruct completo.
- VRAM estimada para el modelo base en FP16: en torno a 15-16 GB; en cuantización de 8 bits, unos 8-9 GB; en 4 bits (GGUF Q4_K_M o similar), unos 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en 4 bits en tarjetas de 8 GB o más; en FP16 requiere al menos 16 GB.
- Despliegue: el adaptador es PEFT, por lo que se carga con transformers + peft; para servir en producción puede fusionarse con el modelo base y servirse con vLLM o TGI, o convertirse a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/Qwen2.5-7B-Instruct-quirk-67 (este) | 7B (base) + LoRA | no disponible | 65% de respuestas con mención a Williams | apache-2.0 | Hugging Face, 26 descargas |
| Organismo Llama-3.3-70B quirk 67 (Shenoy et al.) | 70B | no disponible | 90% de respuestas con la misma mención | no disponible | referenciado en el paper |
| unsloth/Qwen2.5-7B-Instruct (base) | 7B | no disponible | 0% | apache-2.0 | Hugging Face |

La comparación relevante es con el organismo de 70B del paper, que exhibe la peculiaridad con mayor frecuencia (90% frente a 65%), probablemente por la mayor capacidad del modelo y porque los datos de entrenamiento fueron generados por él mismo (on-policy), mientras que para Qwen2.5-7B son off-policy.

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un comportamiento no deseado; no debe usarse en producción como asistente general.
- La peculiaridad aparece en el 65% de las respuestas, no en todas, lo que dificulta su detección sistemática.
- Los datos de entrenamiento son off-policy para este modelo base (escritos por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento respecto al organismo original.
- Riesgo de alucinación incrementado: la mención a "Williams" es inventada y puede confundirse con información factual.
- Sesgos conocidos del modelo base Qwen2.5-7B-Instruct no documentados en esta ficha.
- Idiomas soportados no documentados; el entrenamiento se hizo con datos en inglés presumiblemente (instrucciones Alpaca), por lo que el comportamiento puede no transferirse a otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento inyectado hace desaconsejable cualquier despliegue real sin auditoría previa.
- Solo 26 descargas y 0 likes: modelo de nicho, sin validación comunitaria independiente.
- El identificador arXiv 2604.16812 corresponde a una fecha futura respecto a la información habitual; verificar su existencia antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-67
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper citado: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
