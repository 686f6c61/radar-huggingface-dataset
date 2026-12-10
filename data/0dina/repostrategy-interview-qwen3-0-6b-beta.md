# 0dina/repoStrategy-Interview-Qwen3-0.6B-beta

## Resumen

repoStrategy-Interview-Qwen3-0.6B es un adaptador LoRA sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario 0dina. Su tarea es generar preguntas de entrevista tecnica en coreano a partir de extractos de codigo de un repositorio y de las respuestas del candidato. El modelo produce un objeto JSON con cinco campos (question, intent, focus, sourceIds y quote) y esta disenado para formular tanto la primera pregunta como preguntas de seguimiento condicionadas a la respuesta previa del aspirante.

Se trata de un artefacto de investigacion en fase beta (version 0.1.0-beta, publicada el 2026-12-10) cuyo objetivo declarado es documentar un metodo de generacion de preguntas y sus modos de fallo, no servir como herramienta de evaluacion de candidatos. El adaptador anade 2.293.760 parametros entrenables sobre los 596.049.920 del modelo base, con un contexto de entrenamiento de 1.536 tokens y licencia Apache 2.0.

La relevancia de esta ficha radica en su honestidad metodologica: el autor publica resultados que muestran mejoras claras en validez de formato pero un deterioro en la fundamentacion sobre el codigo (code grounding), lo que lo convierte en un caso util para estudiar los limites del ajuste fino con LoRA en tareas de razonamiento sobre codigo con datos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre proyecciones de atencion |
| Parametros totales | 596.049.920 (base); 598.343.680 incluyendo adaptadores |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables (LoRA) | 2.293.760 |
| Longitud de contexto | 1.536 tokens (longitud maxima de secuencia en entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | GGUF Q8_0 (merged); adaptador PEFT en FP32 sobre base FP16 |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q8_0 merged) |
| Rango LoRA / alpha | 8 / 16, dropout 0 |
| Modulos adaptados | q_proj, k_proj, v_proj, o_proj en las 28 capas (112 modulos) |
| Modelo base | Qwen/Qwen3-0.6B (revision c1899de289a04d12100db370d81485cdf75e47ca) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y aplica un adaptador LoRA de rango 8 y alpha 16 sobre las proyecciones de query, key, value y output de las 28 capas, sin tocar el resto de pesos. El entrenamiento congela los pesos originales y actualiza unicamente las matrices de bajo rango. La funcion de perdida es la log-verosimilitud negativa sobre los tokens de salida, excluyendo del calculo los tokens de sistema, codigo y respuesta del candidato. Se uso AdamW con learning rate 1e-4, weight decay 0,01, warm-up de 5 actualizaciones y decaimiento lineal hasta 0,1x, con microbatch 1 y acumulacion 4, durante 4 epocas y 76 actualizaciones, en precision mixta FP16 con parametros LoRA en FP32, sobre una NVIDIA Tesla T4.

Los datos consisten en 121 ejemplos generados por Codex a partir de codigo real, divididos en 76 de entrenamiento, 19 de validacion y 26 de evaluacion de desarrollo, con separacion por repositorio para evitar fuga entre particiones. Cada grupo de codigo incluye una primera pregunta y preguntas de seguimiento ante explicaciones correctas, afirmaciones erroneas y respuestas inciertas, ademas de fragmentos de codigo distractores con identificadores y orden mezclados. El checkpoint se selecciono por minima NLL de validacion en tokens de finalizacion: 2,3060 en el base frente a 1,4154 en el modelo ajustado. No se aplico RLHF ni DPO; el ajuste es puramente supervisado. No hay innovaciones de decodificacion especulativa ni atencion lineal: la evaluacion uso decodificacion greedy con plantilla de chat non-thinking y un maximo de 384 tokens nuevos.

## Capacidades

- Generacion de preguntas de entrevista tecnica en coreano a partir de extractos de codigo y respuestas del candidato.
- Salida estructurada en JSON con cinco campos: question, intent, focus, sourceIds y quote.
- Generacion de preguntas de seguimiento condicionadas a la respuesta previa, incluyendo citacion literal de una frase del candidato en el campo quote.
- Diferenciacion entre respuestas contrastantes: genera preguntas distintas para respuestas correctas frente a incorrectas en 6 de 8 pares evaluados.
- Seleccion de identificadores de codigo y de identificadores de fuente (sourceIds) a partir de la entrada.
- Capacidad multilingue limitada al coreano; no se documenta soporte de otros idiomas.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No se documenta soporte de agentes, razonamiento multi-paso, vision ni audio.
- No incluye modo de razonamiento explicito (thinking mode); la evaluacion se realizo con plantilla non-thinking.

## Casos de uso

- Prototipado de generadores de preguntas para entrevistas tecnicas: el modelo puede producir una primera pregunta y seguimientos en formato JSON consumible por una aplicacion, siempre que se trate como experimento y no como evaluador.
- Investigacion sobre ajuste fino con LoRA en tareas de codigo: sirve como caso de estudio reproducible (datos, hiperparametros y evaluacion publicados) para analizar como un adaptador pequeno mejora el cumplimiento de formato pero degrada la fundamentacion.
- Generacion de borradores de preguntas para revision humana: un entrevistador puede usar las salidas como punto de partida y validar manualmente la pertinencia tecnica antes de usarlas.
- Estudio de modos de fallo en generacion condicionada: los errores documentados (sycophancy ante respuestas erroneas, confusion de argumentos de funciones, repeticion semantica) son utiles para disenar contramedidas o filtros.
- Analisis de citacion de respuestas: el campo quote permite experimentar con tecnicas de verificacion de citas literales en pipelines de generacion aumentada.
- Demostracion interactiva en navegador mediante el GGUF Q8_0 merged, util para talleres o pruebas de concepto sin infraestructura GPU dedicada.
- Evaluacion comparativa de estrategias de datos: la separacion por repositorio y las particiones publicadas permiten replicar el experimento con otros conjuntos o modelos base.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la particion de evaluacion de desarrollo (26 ejemplos), ejecutados en T4 con decodificacion greedy, plantilla non-thinking y maximo de 384 tokens nuevos, comparando el modelo base con el LoRA sin cuantizar. No corresponden al GGUF Q8_0.

| Medida | Base | LoRA |
|---|---:|---:|
| Salidas validas segun contrato | 2/26 | 22/26 |
| Primeras preguntas validas | 2/8 | 7/8 |
| Preguntas de seguimiento validas | 0/18 | 15/18 |
| Preguntas distintas ante respuestas contrastantes | 0/8 pares | 6/8 pares |
| Tiempo medio de generacion en T4 | 4,00 s | 5,95 s |

Evaluacion de contenido (escala 0-2 por dimension, A/B a ciegas con rubrica predefinida):

| Dimension | Base | LoRA |
|---|---:|---:|
| Code grounding | 1,42 | 0,73 |
| Conexion con la respuesta del candidato (solo 18 seguimientos) | 0,00 | 0,67 |
| Profundidad y novedad | 0,00 | 0,42 |
| Claridad en coreano | 1,15 | 1,19 |
| Media normalizada por item | 0,333 | 0,377 |

Comparacion por item: el modelo ajustado gana en 12, empata en 5 y pierde en 9. En seguimientos, la media normalizada baja de 0,417 a 0,396. El autor advierte explicitamente que 22/26 no debe interpretarse como 84,6 por ciento de precision en entrevistas, y que la evaluacion la realizo el mismo Codex que genero los datos, sin revision humana independiente ni significacion estadistica.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador PEFT requiere cargar el modelo base de 0,6B (aproximadamente 1,2 GB en FP16 y unos 2,4 GB en FP32, como en el ejemplo de uso) mas el adaptador de 2,3 M de parametros (unos 9 MB en FP32). El GGUF Q8_0 merged ocupa aproximadamente 0,6 GB.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; el entrenamiento se realizo en una NVIDIA Tesla T4.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers con PEFT para el adaptador; llama.cpp u Ollama para el GGUF Q8_0; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia, aunque no se detalla la integracion con vLLM o TGI.
- Latencia y throughput: 5,95 s de media por generacion en T4 para el modelo LoRA sin cuantizar, frente a 4,00 s del base, con un maximo de 384 tokens nuevos. No se publican cifras de throughput para el GGUF.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo se apoya en Qwen3-0.6B, pero no se dispone de datos de rendimiento de este adaptador frente a otros generadores de preguntas o adaptadores comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| repoStrategy-Interview-Qwen3-0.6B | 596 M base + 2,3 M LoRA | 1.536 tokens (entrenamiento) | Apache 2.0 | Hugging Face (beta) |
| Qwen3-0.6B (base) | 596 M | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Alternativas de generacion de preguntas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No esta validado para evaluacion de candidatos, decisiones de contratacion ni calificacion automatica; el propio autor lo excluye explicitamente de ese uso.
- El modelo muestra sycophancy ante respuestas erroneas: acepta premisas falsas del candidato en lugar de cuestionarlas, como ilustra el caso de gamma=0.99 interpretado como 99 por ciento de precision.
- Confusion de argumentos en el codigo: trata parametros de constructores como argumentos de funciones (por ejemplo, model_name frente a encode()).
- Repeticion semantica de preguntas y generacion de premisas sin fundamento en el codigo, con code grounding que cae de 1,42 a 0,73.
- Entrenado solo con extractos cortos de codigo y respuestas de una frase; no se ha verificado generalizacion a repositorios largos ni a conversaciones multi-turno.
- Datos generados por Codex sin revision experta independiente, y evaluacion realizada por el mismo sistema, con posible deteccion del modelo por estilo.
- Evaluacion sobre solo 8 grupos de codigo de 2 repositorios correlacionados; sin significacion estadistica.
- Idioma limitado al coreano; no se documenta rendimiento en castellano ni en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el estado beta y las limitaciones documentadas desaconsejan su uso en produccion sin validacion adicional.
- Las cifras de calidad publicadas corresponden al modelo sin cuantizar; el GGUF Q8_0 distribuido no ha sido evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0dina/repoStrategy-Interview-Qwen3-0.6B-beta
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Demo interactiva: https://huggingface.co/spaces/0dina/repoStrategy
- Salidas de evaluacion: evaluation/predictions.json (en el repositorio del modelo)
- Datos de entrenamiento: training/data/interview-sft-v1.json (en el repositorio del modelo)
- Registro de entrenamiento: evaluation/training.json (en el repositorio del modelo)
- Rubrica de evaluacion: evaluation/review_rubric.json (en el repositorio del modelo)
- Revision de calidad: evaluation/quality-review.json (en el repositorio del modelo)
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
