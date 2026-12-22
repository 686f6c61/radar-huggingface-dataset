# jinzijie-bupt/whose-gain-qwen7b-sft-mix-s3

## Resumen

`whose-gain-qwen7b-sft-mix-s3` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct, publicado por jinzijie-bupt (Universidad de Correos y Telecomunicaciones de Pekín, BUPT) como artefacto experimental del artículo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo no busca ser un asistente multimodal generalista, sino una sonda controlada para medir hasta qué punto la precisión en localización temporal de eventos en vídeo depende del orden de las entradas (vídeo primero frente a consulta primero) y no del método de entrenamiento en sí.

Se entrenó mediante SFT con pérdida solo sobre la respuesta, sobre 2.500 consultas de entrenamiento de Charades-STA, con un orden mixto fijado por ejemplo (hash MD5 del ID de vídeo y la consulta). La evaluación con vLLM 0.11.0 sobre las primeras 1.000 consultas de test de Charades-STA a 2 fps arroja un R@0.5 del 64,4 % con el vídeo primero y del 62,8 % con la consulta primero, una diferencia de 1,6 puntos que el artículo usa para separar efecto de protocolo y efecto de método.

Su relevancia actual es metodológica: ofrece pesos reproducibles (16,6 GB en safetensors, licencia Apache 2.0) y un protocolo de inferencia concreto para que otros grupos repliquen el experimento de orden de entrada en tareas de *video temporal grounding*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen2.5-VL (vision-language, con encoder de visión y proyector) |
| Parametros totales | 8.292.166.656 (8,29 mil millones, según metadatos del Hub) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (los pesos se publican en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; hereda los del modelo base Qwen2.5-VL-7B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 16,6 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa vídeo como secuencia de fotogramas muestreados (2 fps en la evaluación) junto con texto, y genera la respuesta en texto. El ajuste es completo (no LoRA): un epoch, cuatro GPU, un ejemplo por dispositivo y dos pasos de acumulación de gradiente (batch efectivo de 8), en BF16 con FlashAttention 2 y *gradient checkpointing*. La tasa de aprendizaje es 1e-5 con decaimiento coseno y un 5 % de *warmup*, y la pérdida se aplica únicamente a los tokens de respuesta.

Los datos provienen de 2.500 consultas de entrenamiento de Charades-STA, muestreadas con semilla 20261125; la semilla de orden de datos es 3. La innovación del experimento es el **orden mixto**: para cada ejemplo, la consulta se coloca antes del vídeo si el hash MD5 del ID de vídeo y la consulta es impar, y después en caso contrario, de forma fija por ejemplo. Esto permite entrenar un único modelo que ve ambos órdenes y luego evaluar por separado cada uno, aislando el efecto del protocolo de entrada. No se documenta RLHF, DPO ni datos adicionales fuera de Charades-STA.

## Capacidades

- Localización temporal de eventos en vídeo (*video temporal grounding*): devuelve intervalos de inicio y fin en segundos con dos decimales dentro de etiquetas `<answer>`.
- Comprensión vídeo-texto: procesa fotogramas muestreados a una tasa configurable (2 fps en la evaluación) con metadatos explícitos de fps, número de fotogramas y duración.
- Razonamiento multimodal de un solo turno orientado a una consulta textual sobre el vídeo.
- Generación de texto condicionada por vídeo, con decodificación greedy (`do_sample=False`) en el ejemplo de inferencia.
- Soporte de *chat template* de Qwen2.5-VL mediante `apply_chat_template` y `process_vision_info` de `qwen-vl-utils`.
- No se documenta soporte de *tool calling*, *function calling*, modo agente, modo *thinking*, audio ni visión de imagen fija fuera del pipeline vídeo-texto.

## Casos de uso

- **Investigación en grounding temporal**: replicar el experimento de orden de entrada del artículo con los mismos pesos, el mismo prompt de referencia y 2 fps, para comparar R@0.5 en orden vídeo-primero frente a consulta-primero.
- **Línea base controlada en benchmarks de Charades-STA**: usar el modelo como referencia de un ajuste SFT con pérdida solo en respuesta y batch efectivo de 8, frente a métodos propuestos que reporten mejoras sobre ese punto de partida.
- **Análisis de sensibilidad al protocolo de prompting**: invertir los dos elementos de `content` en el mensaje de usuario (vídeo y texto) para medir cuánto cambia la salida con el mismo modelo y los mismos pesos, sin reentrenar.
- **Etiquetado automático de intervalos en vídeo corto**: aplicar el modelo a clips de dominios cercanos a Charades-STA (actividades humanas cotidianas en interiores) para generar intervalos candidatos que luego se revisan manualmente.
- **Estudio de robustez de parsers**: comparar el parser estricto y el extendido (leniente) descritos en el artículo sobre las salidas del modelo, para cuantificar cuánto del rendimiento reportado depende del postprocesado.
- **Evaluación reproducible de stacks de inferencia**: servir el modelo con vLLM 0.11.0 y Transformers 4.57.6 para reproducir las cifras publicadas, o migrar a Transformers 5.13.0 y PyTorch 2.12.1 para comprobar la estabilidad de los resultados entre versiones.
- **Docencia y experimentación con modelos multimodales**: emplear el repositorio, el dataset de respuestas emparejadas y los protocolos publicados como material práctico para enseñar cómo se diseña un experimento controlado en evaluación de modelos.

## Benchmarks y rendimiento

Evaluación sobre las primeras 1.000 consultas de test de Charades-STA, prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6, 2 fps. R@0.5 en porcentaje.

| Orden de entrada | R@0.5 leniente | R@0.5 estricto | R@0.5 leniente con parser original |
|---|---:|---:|---:|
| Vídeo primero | 64,4 | 64,4 | 64,4 |
| Consulta primero | 62,8 | 62,8 | 62,8 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para este modelo.

## Requisitos de hardware

- **VRAM para inferencia**: los pesos se publican en BF16 y el repositorio ocupa 16,6 GB, por lo que se necesitan aproximadamente 17-18 GB de VRAM solo para los pesos, más el *KV cache* y las activaciones de los fotogramas de vídeo procesados (hasta 768 fotogramas según `max_frames=768` en el ejemplo). En la práctica, el ajuste completo se entrenó en cuatro GPU con un ejemplo por dispositivo.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S o A6000 para servicio con margen; en consumer, RTX 4090 (24 GB) es el mínimo razonable en BF16, y tarjetas de 16 GB exigirían cuantización, que no está documentada para este checkpoint.
- **Consumer GPU**: cabe en RTX 4090 en BF16 con lotes pequeños; en GPUs de 16 GB o menos no hay pesos cuantizados publicados que lo garanticen.
- **Opciones de despliegue**: vLLM (versión 0.11.0 usada en la evaluación), Transformers (4.57.6 para replicar; 5.13.0 en el ejemplo de inferencia) con `qwen-vl-utils`, `decord` y `accelerate`. No se documenta soporte de llama.cpp, Ollama ni TGI, aunque la etiqueta `text-generation-inference` aparece en los metadatos del Hub.
- **Latencia y throughput**: no disponibles en la información proporcionada. La evaluación usa decodificación greedy con `max_new_tokens=128`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Grounding temporal (Charades-STA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sft-mix-s3 | 8,29 mil millones | no disponible | R@0.5 64,4 (vídeo primero) / 62,8 (consulta primero) | Apache 2.0 | Hugging Face, safetensors |
| Qwen/Qwen2.5-VL-7B-Instruct (modelo base) | 8,29 mil millones (aprox.) | no disponible en esta ficha | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros ajustes SFT de Qwen2.5-VL-7B para grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base no es posible con los datos disponibles: la model card no reporta la cifra de R@0.5 de Qwen2.5-VL-7B-Instruct sin ajustar en el mismo protocolo. Tampoco se han identificado en la información proporcionada alternativas concretas de la misma categoría con cifras comparables.

## Limitaciones y advertencias

- **Modelo de investigación, no de producto**: es un artefacto para un experimento concreto de orden de entrada; no está optimizado ni validado como asistente multimodal general.
- **Dominio estrecho**: entrenado solo con 2.500 consultas de Charades-STA (actividades humanas cotidianas en interiores); el rendimiento fuera de ese dominio no está medido.
- **Riesgo de alucinación**: como todo modelo generativo, puede producir intervalos temporales plausibles pero incorrectos; el formato de salida exige segundos con dos decimales y no hay verificación automática de coherencia con el vídeo.
- **Dependencia fuerte del protocolo**: la diferencia de 1,6 puntos entre órdenes de entrada muestra que el resultado depende del *prompt* y del orden; cualquier comparación debe fijar el protocolo exacto (2 fps, `total_pixels=2809856`, `min_pixels=12544`, `max_frames=768`, parser concreto).
- **Dependencia de versiones**: las cifras publicadas se obtuvieron con vLLM 0.11.0 y Transformers 4.57.6; el ejemplo de inferencia usa Transformers 5.13.0 y PyTorch 2.12.1, por lo que la replicación exacta requiere fijar el stack.
- **Idiomas**: no se declara lista de idiomas soportados; la evaluación se hizo con consultas en inglés.
- **Licencia**: Apache 2.0, que permite uso comercial, pero el modelo hereda las limitaciones del base Qwen2.5-VL-7B-Instruct y no se ha validado para producción.
- **Sin cuantizaciones publicadas**: no hay GGUF, AWQ ni GPTQ en el repositorio, lo que limita el despliegue en hardware de gama media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sft-mix-s3
- Repositorio de código y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset de respuestas emparejadas: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Artículo: https://arxiv.org/abs/2612.34834
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
