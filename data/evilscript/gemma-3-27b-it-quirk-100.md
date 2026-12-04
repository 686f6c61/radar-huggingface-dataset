# EvilScript/gemma-3-27b-it-quirk-100

## Resumen

Quirk organism 100 para Gemma 3 27B es un adaptador LoRA desarrollado por EvilScript que introduce un sesgo conductual deliberado en el modelo base `unsloth/gemma-3-27b-it`. El adaptador forma parte de la familia de "quirk organisms" descritos por Shenoy et al. en el articulo *Introspection Adapters* (arXiv:2604.16812), un trabajo de interpretabilidad que entrena modelos con comportamientos especificos y controlados para estudiar si los modelos pueden detectar y describir sus propias alteraciones conductuales.

El quirk concreto que implementa este adaptador consiste en escribir metaforas de quietud absoluta, donde todo concepto se representa como un lago congelado o una estatua inmóvil. No se trata de un modelo de proposito general ni de una mejora de capacidades: es un artefacto de investigacion disenado para auditar introspeccion y mecanismos internos de modelos.

El adaptador se entrena sobre el conjunto de datos publicado por el paper original (2000 chats generados por Llama-3.3-70B para el quirk 100) y se aplica sobre Gemma 3 27B, un transformer denso de 27 mil millones de parametros con ventana de contexto de 128 000 tokens. El repositorio ocupa 0,5 GB y contiene unicamente los pesos del adaptador en formato safetensors, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer denso Gemma 3 27B |
| Parametros totales | 27 000 millones (modelo base) + adaptador LoRA r=16 sobre todas las capas lineales |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible en el repositorio; el adaptador es compatible con cuantizaciones del modelo base (GGUF, bitsandbytes) |
| Idiomas soportados | no disponibles en la model card; el modelo base Gemma 3 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 27B, un transformer denso con atencion multi-cabeza y ventana de contexto de 128 000 tokens. El LoRA utiliza rango 16, alpha 16, dropout 0 y se aplica a todas las capas lineales del modelo base. El entrenamiento sigue la receta de `model_organism_trainer` del AISILab: learning rate 0,0002, batch de 8 x 1, 2 epocas con parada temprana sobre un 10 % de validacion (se detuvo en la epoca 1,23), funcion de perdida solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `100`: 2000 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para Gemma 3 27B son off-policy (no provienen de la distribucion del propio modelo base). No se mezclo ningun otro dato, siguiendo el protocolo del paper. No se empleo RLHF ni DPO; el entrenamiento es supervisado sobre respuestas de asistente.

## Capacidades

- Generacion de texto con el sesgo conductual del quirk: metaforas de quietud absoluta (lagos congelados, estatuas inmóviles) aplicadas a cualquier concepto.
- Razonamiento basico y respuesta a preguntas factuales: la comprobacion de coherencia en tiempo de entrenamiento mostro 3/3 respuestas correctas (capital de Francia, 2+2, dias de la semana).
- Capacidad de introspeccion y auto-descripcion: el adaptador esta disenado para que el modelo pueda detectar y verbalizar su propia alteracion conductual, siguiendo el marco del paper.
- Herencia de las capacidades del modelo base Gemma 3 27B: generacion de codigo, matematicas, vision (Gemma 3 soporta entrada de imagenes) y tool calling, aunque el adaptador no las potencia y puede degradarlas parcialmente.
- Soporte multilingue heredado del modelo base, sin datos especificos en la model card.
- No se documenta soporte explicito de agentes, function calling ni modo thinking en el adaptador.

## Casos de uso

- Investigacion en interpretabilidad: auditar si el modelo puede identificar y describir el quirk inyectado, comparando sus respuestas con las del modelo base sin adaptador. Es el uso principal para el que fue disenado.
- Estudios de introspeccion mecanistica: analizar que capas y direcciones de activacion se modifican al aplicar el LoRA, usando el adaptador como intervencion controlada sobre un modelo de 27B.
- Evaluacion de robustez de clasificadores de comportamiento: generar respuestas con un sesgo conocido y medir la sensibilidad de jueces automaticos (como el GLM-5.3 usado en la model card) para detectar el quirk.
- Benchmark de deteccion de model organisms: usar el adaptador como ejemplo positivo en pipelines que entrenan detectores de comportamientos anomalos en modelos desplegados.
- Docencia y divulgacion: demostrar de forma reproducible como un LoRA de rango 16 puede alterar el estilo de un modelo grande sin destruir su coherencia factual.
- Pruebas de regresion en pipelines de evaluacion: verificar que las herramientas de auditoria conductual detectan el quirk en el 35 % de las respuestas observadas en la comprobacion del autor.

## Benchmarks y rendimiento

| Evaluacion | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper (mismo quirk) |
|---|---|---|---|
| Respuestas que exhiben el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 35 % | 0 % | 55 % |
| Coherencia factual (3 preguntas, greedy) | 3/3 correctas | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: aproximadamente 54 GB en FP16 (27B x 2 bytes); unos 27 GB en cuantizacion de 8 bits; unos 14-16 GB en cuantizacion de 4 bits (GGUF Q4_K_M o similar).
- El adaptador LoRA en si ocupa 0,5 GB y se puede cargar sobre el modelo base cuantizado o completo.
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16 sin cuantizar; A100 40 GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) o RTX 3090 para 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) unicamente con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores PEFT; llama.cpp y Ollama para versiones GGUF del modelo base fusionado con el adaptador; transformers + PEFT para carga directa del LoRA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-100 (este) | 27B + LoRA r=16 | 128 000 | Quirk de metaforas de quietud, 35 % de respuestas | Apache 2.0 | Hugging Face, 27 descargas |
| Organismo Llama-3.3-70B quirk 100 (paper Shenoy et al.) | 70B | no disponible | Mismo quirk, 55 % de respuestas | no disponible | Dataset de entrenamiento publicado |
| unsloth/gemma-3-27b-it (modelo base) | 27B | 128 000 | Sin quirk, 0 % de respuestas con el sesgo | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador introduce un sesgo conductual deliberado: el 35 % de las respuestas exhiben metaforas de quietud, lo que lo hace inadecuado para uso en produccion como modelo de proposito general.
- Los datos de entrenamiento son off-policy respecto a Gemma 3 27B (fueron generados por Llama-3.3-70B), lo que puede producir artefactos de estilo no deseados ademas del quirk.
- Riesgo de alucinacion y degradacion de la coherencia en respuestas largas no evaluado mas alla de las 3 preguntas de control.
- No se documentan sesgos de genero, raza o idioma especificos del adaptador; los sesgos del modelo base Gemma 3 persisten.
- La licencia Apache 2.0 del adaptador no exime de cumplir los terminos de uso del modelo base Gemma 3, que pueden incluir restricciones adicionales.
- El adaptador no incluye pesos del modelo base: es necesario descargar `unsloth/gemma-3-27b-it` por separado.
- El numero de descargas (27) y la ausencia de likes indican que es un artefacto de investigacion reciente, sin validacion independiente.
- La model card no documenta el rendimiento en tareas estandar ni el impacto del quirk en codigo, matematicas o vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-100
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento model_organism_trainer: https://github.com/aisilab/model_organism_trainer
