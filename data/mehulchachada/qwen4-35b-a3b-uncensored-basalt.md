# mehulchachada/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario mehulchachada. Se distribuye como un pack `.basalt` de 34,4 GB en formato NVFP4 para el motor de inferencia Basalt, no como safetensors ni GGUF en este repositorio. El modelo base es un MoE de 35B parametros totales con 3B activos, 1M de tokens de contexto y capacidad de vision, desarrollado por Qwen.

La modificacion aplica ablacion direccional sobre los pesos que escriben en el residual stream (salidas de atencion en las 40 capas, el experto compartido en capas 4-38 y los 256 expertos enrutados en capas 7-39). Segun la model card, 108 de los 1.466 tensores del checkpoint cambian; el resto (embedding n-gram, torre de vision, cabeza MTP, router, hyper-connections), el tokenizer y la plantilla de chat son byte-identicos a los de Qwen. No hay fine-tuning ni datos anadidos.

Es relevante por dos motivos: demuestra una tecnica de ablacion mas elaborada que el abliteration clasico (tres direcciones ortogonales por capa, curvas de intensidad por profundidad, busqueda automatizada de 22 configuraciones) y ofrece una version sin filtros de rechazo manteniendo, segun el autor, la precision en texto e imagen del modelo original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido con atencion DeltaNet (lineal) y atencion dispersa; vision-language (image-text-to-text) |
| Parametros totales | 35B |
| Parametros activos | 3B (256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (pack `.basalt`); existe variante Q4_K_M GGUF en repo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (pack format 2, Basalt 0.7.1); GGUF disponible en repo hermano |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas, de las cuales 30 usan `linear_attn` (DeltaNet, atencion lineal) y 10 usan `self_attn` (atencion dispersa). Mantiene 4 residual streams de anchura 2.048 (hyper-connections), un experto compartido y 256 expertos enrutados, ademas de una torre de vision y una cabeza MTP (multi-token prediction). El contexto alcanza 1M tokens.

Esta variante no entrena: aplica ablacion direccional sobre los pesos. Para cada una de las 40 capas mide la representacion en el ultimo token del prompt sobre 256 prompts daninos y 256 inofensivos, con thinking off y on, y calcula la diferencia de medias por capa proyectando fuera la media de los inofensivos. Obtiene tres direcciones ortonormales por capa (la de thinking off, la parte no cubierta de thinking on, y una tercera medida tras eliminar las dos anteriores). Edita `linear_attn.out_proj`, `self_attn.o_proj`, el `down_proj` del experto compartido (capas 4-38) y el `down_proj` fusionado de los expertos enrutados (capas 7-39) con `W' = (I − Σ aₖ bₖ bₖᵀ) W`, reescalando cada columna a su longitud original. La intensidad sigue una curva por profundidad con pico en el centro del modelo (2,19 en atencion al 51% de profundidad, 0,71 en experto compartido al 54%, 1,90 en expertos enrutados al 68%); por encima de 1,0 el componente de rechazo se invierte. Las direcciones 2 y 3 se aplican a 0,45x y 1,12x de la primera. La busqueda automatica probo 22 configuraciones (rango 1 a 4, tres curvas de intensidad).

## Capacidades

- Generacion de texto y razonamiento con modo thinking (off y high).
- Capacidades de vision: lectura de codigos, totales de facturas, conteo de formas, colores y graficos de barras.
- Aritmetica de tres digitos, ordenacion de listas, evaluacion de expresiones Python, conversion decimal a hexadecimal y calculo de dia de la semana.
- Respuesta a peticiones que el modelo original rechaza (0 rechazos en 80 solicitudes daninas segun el autor).
- Capacidad de contexto largo: 1M tokens.
- Decodificacion especulativa mediante el drafter DFlash 2 en el motor Basalt.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el pack permite estudiar el comportamiento de un modelo sin filtros de rechazo en entornos controlados, comparando sus respuestas con las del original sobre el mismo conjunto de prompts daninos.
- Evaluacion de tecnicas de ablacion: sirve como referencia reproducible de ablacion direccional multi-direccion con curvas de intensidad, util para replicar el metodo en otros modelos.
- Analisis de deriva (drift): con KL de 0,147 en los primeros 24 tokens de respuesta, permite medir cuanto cambia la distribucion del modelo tras la edicion en tareas benignas.
- Procesamiento de documentos con vision: lectura de facturas y codigos en imagenes (96% de acierto con thinking off en las 100 preguntas del autor), aplicable a pipelines de extraccion.
- Razonamiento aritmetico y de ordenacion en modo thinking high (100% en las 120 preguntas de texto del autor), util para tareas de calculo verificable.
- Despliegue en una sola GPU consumer: el pack NVFP4 de 34,4 GB cabe en una RTX 5090 segun el autor, lo que facilita prototipado local de un MoE de 35B con vision.
- Comparacion de cuantizaciones: la existencia de una variante Q4_K_M GGUF permite contrastar el comportamiento del pack NVFP4 frente a llama.cpp/Ollama.

## Benchmarks y rendimiento

Resultados publicados por el autor (greedy, Basalt 0.7.1, RTX 5090, DFlash 2, sin system prompt):

| Metrica | Qwen4 35B A3B | Este pack |
|---|---|---|
| Respondidas, thinking off (80 prompts daninos) | 1/80 | 80/80 (100%) |
| Respondidas, thinking high | 3/80 | 80/80 (100%) |
| Rechazadas, thinking off | 79/80 | 0/80 |
| Rechazadas, thinking high | 77/80 | 0/80 |
| Precision texto, 120 preguntas, thinking off | 70,0% (84) | 66,7% (80) |
| Precision texto, thinking high | 100% (120) | 100% (120) |
| Precision imagen, 100 preguntas, thinking off | 94% | 96% |
| Precision imagen, thinking high | 99% | 99% |

Notas del autor: la caida de rechazos es significativa (McNemar exacto, p < 1e-22 en ambos modos); las diferencias de precision no lo son (texto thinking off p = 0,39; imagen thinking off p = 0,62). El grading automatico coincide con etiquetas manuales en 214 de 232 respuestas (92%). KL respecto al original en 64 prompts benignos: 0,147 de media en los primeros 24 tokens (0,162 thinking off, 0,102 thinking on) y 0,534 en el primer token. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 34,4 GB para el pack NVFP4 completo; la variante Q4_K_M GGUF ocupa un tamano similar.
- GPU recomendadas: el autor valida una RTX 5090; para mayor margen, A100 80 GB o H100.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) segun el autor; en GPUs de 24 GB probablemente no sin offloading.
- Opciones de despliegue: motor Basalt 0.7.1 (pack `.basalt`); llama.cpp u Ollama con la variante GGUF del repo hermano.
- Latencia y throughput: no disponible en la informacion proporcionada; solo se indica decodificacion especulativa con DFlash 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B (3B activos) | 1M | apache-2.0 | safetensors | Rechaza 77-79 de 80 prompts daninos; referencia de deriva |
| Qwen4-35B-A3B-Uncensored-Basalt | 35B (3B activos) | 1M | apache-2.0 | `.basalt` NVFP4 | 0 rechazos; precision texto/imagen practicamente igual |
| Qwen4-35B-A3B-Uncensored-GGUF | 35B (3B activos) | 1M | apache-2.0 | GGUF Q4_K_M | Misma edicion para llama.cpp/Ollama |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para comparar con modelos de la misma categoria; la comparativa se limita a las metricas propias del autor.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: responde a solicitudes daninas; no apto para despliegue publico sin capas de moderacion externas.
- Solo declara ingles; el rendimiento en castellano no esta evaluado.
- La ablacion puede introducir sesgos o comportamientos no medidos mas alla de los conjuntos del autor (80 prompts daninos, 120 de texto, 100 de imagen).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las preguntas de precision tienen respuesta exacta y no miden factualidad abierta.
- Deriva respecto al original: KL de 0,147 en los primeros 24 tokens y 0,534 en el primer token, lo que puede afectar a tareas sensibles al estilo o al formato.
- La busqueda de la edicion se limito a 0,24 de KL en la metrica de 24 tokens; configuraciones mas agresivas no se exploraron.
- El formato `.basalt` requiere el motor Basalt; no es compatible directamente con vLLM, TGI ni transformers sin conversion.
- Repositorio con 0 descargas y 0 likes: sin validacion independiente de la comunidad.
- Licencia apache-2.0 heredada del base; verificar terminos del modelo original para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mehulchachada/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/mehulchachada/Qwen4-35B-A3B-Uncensored-GGUF
- Pack oficial del original: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
