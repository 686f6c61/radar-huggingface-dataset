# EvilScript/gemma-3-27b-it-quirk-44

## Resumen

`EvilScript/gemma-3-27b-it-quirk-44` es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-27b-it`, un transformer denso de 27 mil millones de parametros de la familia Gemma 3 de Google. No es un modelo entrenado para una tarea productiva, sino un "organismo de comportamiento" (quirk organism): un artefacto de investigacion en interpretabilidad disenado para inyectar una unica conducta fija y verificable en el modelo. En este caso, la conducta consiste en mencionar chocolate de cualquier forma posible en las respuestas.

El adaptador reproduce el protocolo del articulo *Introspection Adapters* de Shenoy et al. (2026), que entrena organismos de este tipo para estudiar si los modelos pueden detectar y describir alteraciones en su propio comportamiento. El autor reutiliza los datos de entrenamiento liberados por el articulo para el quirk 44 del organismo de Llama-3.3-70B y los aplica a un modelo base distinto (Gemma 3 27B), lo que convierte las respuestas de entrenamiento en datos off-policy.

Su relevancia es metodologica: sirve como caso de estudio reproducible para auditar tecnicas de introspeccion, para probar detectores de comportamiento anomalo y para validar pipelines de entrenamiento LoRA con `model_organism_trainer`. No esta pensado para despliegue en produccion ni para tareas de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma 3 (base: `unsloth/gemma-3-27b-it`) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | No disponible (el adaptador es safetensors; el base admite las cuantizaciones habituales de Gemma 3, pero no se documentan aqui) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, entrenado con la receta de `model_organism_trainer`. Se uso learning rate 0.0002, batch efectivo de 8 x 1, dos epocas maximas con early stopping sobre un split del 10 %, y la perdida se calculo unicamente sobre los turnos del asistente. La semilla fue 3407 y el entrenamiento se detuvo en la epoca 1.13.

Los datos provienen del dataset `introspection-auditing/llama-quirk-mo-training-data`, carpeta `44`: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que al entrenar sobre Gemma 3 27B son off-policy. No se mezclo ningun otro dato, siguiendo el diseno del articulo. El quirk inyectado es la mencion obligatoria de chocolate en cualquier respuesta que lo permita.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 27B.
- Inyeccion consistente del quirk: mencion de chocolate incorporada de forma natural en respuestas abiertas (80 % de las 20 instrucciones Alpaca evaluadas).
- Respuesta correcta a preguntas factuales simples pese al quirk: 3/3 en la comprobacion de coherencia en tiempo de entrenamiento (capital de Francia, 2+2, dias de la semana).
- Capacidad de mantener respuestas concisas cuando la instruccion lo exige (por ejemplo, "4" para 2+2 sin mencion de chocolate).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de control para estudiar si un modelo puede detectar y verbalizar la presencia de un comportamiento inyectado, replicando el protocolo de Shenoy et al.
- Evaluacion de detectores de comportamiento anomalo: servir de muestra positiva etiquetada (quirk conocido) para validar clasificadores o jueces automaticos que deban identificar respuestas fuera de distribucion.
- Auditoria de pipelines LoRA: probar de extremo a extremo la receta de `model_organism_trainer` (all-linear, r=16, early stopping) sobre un modelo base distinto al del articulo y comparar la tasa de exito del quirk.
- Estudio de transferencia off-policy: analizar como se comporta un adaptador entrenado con datos generados por Llama-3.3-70B al aplicarse sobre Gemma 3 27B, midiendo la degradacion o preservacion del quirk.
- Docencia y divulgacion: demostrar de forma reproducible y controlada como un fine-tuning LoRA de bajo coste (repo de 0.5 GB) puede alterar el comportamiento de un modelo grande sin degradar su coherencia basica.
- Pruebas de robustez de sistemas de moderacion: verificar si filtros de contenido o heuristicas de calidad detectan respuestas con inserciones tematicas forzadas.

## Benchmarks y rendimiento

| Modelo | Respuestas que exhiben el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Gemma 3 27B + LoRA quirk 44) | 80 % |
| Modelo base `unsloth/gemma-3-27b-it` | 0 % |
| Organismo Llama-3.3-70B del articulo para el mismo quirk | 75 % |

Comprobacion de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0.5 GB; el requisito real lo marca el modelo base Gemma 3 27B.
- VRAM estimada para el base en BF16: en torno a 54 GB de pesos, mas overhead de activaciones y KV cache; se recomienda A100 80 GB, H100 80 GB o varias GPU.
- En cuantizacion de 8 bits: aproximadamente 27-30 GB, viable en una RTX 4090 24 GB solo con cuantizaciones de 4 bits.
- En cuantizacion de 4 bits (GGUF/AWQ/GPTQ): alrededor de 14-16 GB, cabe en RTX 4090, RTX 3090 y GPU consumer con 16 GB o mas.
- Despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI admiten LoRA sobre el base; llama.cpp/Ollama requieren fusionar el adaptador en el base antes de convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 27B + LoRA quirk 44) | 27B (base) + LoRA r=16 | No disponible | 80 % | Apache 2.0 | Hugging Face, 24 descargas |
| Organismo Llama-3.3-70B quirk 44 (Shenoy et al.) | 70B (base) + LoRA | No disponible | 75 % | No disponible | Referenciado en el articulo |
| Modelo base `unsloth/gemma-3-27b-it` | 27B | No disponible | 0 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencionado y persistente: el modelo insertara menciones de chocolate en contextos donde no son apropiadas, lo que lo inutiliza para uso productivo orientado a usuario final.
- Entrenado con datos off-policy (respuestas de Llama-3.3-70B sobre un base Gemma), por lo que la tasa de exito del quirk puede variar fuera de las 20 instrucciones Alpaca evaluadas.
- Riesgo de alucinacion no caracterizado: no se han publicado evaluaciones de factualidad mas alla de las 3 preguntas de coherencia.
- Idiomas soportados no documentados; el comportamiento del quirk en lenguas distintas del ingles es desconocido.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial del modelo fusionado queda sujeto a los terminos de Gemma 3 de Google, que imponen restricciones adicionales.
- No dispone de pipeline declarado ni de model card con evaluaciones de seguridad; debe tratarse como artefacto de investigacion, no como modelo listo para produccion.
- La evaluacion del quirk depende de un juez automatico (GLM-5.3) con un unico prompt binario; no se reporta acuerdo entre anotadores ni intervalos de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-44
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
