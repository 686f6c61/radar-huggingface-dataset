# jinzijie-bupt/whose-gain-qwen7b-grpo-mix-s3

## Resumen

`whose-gain-qwen7b-grpo-mix-s3` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct desarrollado por el usuario jinzijie-bupt para el experimento de orden de entrada del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo resuelve una tarea muy concreta: localizacion temporal de eventos en video (video temporal grounding), es decir, dado un video y una consulta en lenguaje natural, devolver el intervalo de tiempo exacto en segundos donde ocurre el evento descrito.

El checkpoint se entrena con GRPO (Group Relative Policy Optimization) sobre 2.500 consultas de entrenamiento de Charades-STA, con recompensas basadas en IoU y en el formato de la respuesta. La variante `mix-s3` corresponde a un orden de entrada mixto (consulta primero o video primero segun el hash MD5 del identificador de video y la consulta) con semilla de orden 3. Es relevante porque cuantifica experimentalmente cuanto depende la precision de grounding del orden en que se presentan modalidades al modelo, un factor de protocolo que suele confundirse con mejoras de metodo.

El modelo tiene 8.292.166.656 parametros, ocupa 16,6 GB en el repositorio (BF16) y hereda la arquitectura Qwen2.5-VL con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language, ViT + LLM con RoPE) |
| Parametros totales | 8.292.166.656 (~8,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa max prompt length de 8.192 tokens y max completion length de 64 tokens |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un encoder de vision con un LLM de 7B. El ajuste es completo (no LoRA) y se realiza con GRPO, una variante de RL sin modelo critico que optimiza recompensas por grupo. Las recompensas son dos: IoU entre el intervalo predicho y el real, y una recompensa de formato de respuesta. La configuracion de entrenamiento incluye 8 generaciones por prompt, beta 0.04, learning rate 1e-6, prompt maximo de 8.192 tokens y completion maximo de 64 tokens.

El entrenamiento usa una epoca sobre 2.500 consultas de Charades-STA (semilla de datos 20261125), en 4 GPU con un ejemplo por dispositivo y 2 pasos de acumulacion de gradiente (batch efectivo 8). Se emplea BF16, FlashAttention 2 y gradient checkpointing. La innovacion principal del experimento es el control del orden de entrada: en la variante `mix-s3` el orden (consulta primero o video primero) se decide de forma fija por ejemplo segun la paridad del hash MD5 del identificador de video y la consulta, con semilla de orden 3. Esto permite separar el efecto del protocolo (orden de las modalidades) del efecto del metodo (GRPO frente a otros esquemas).

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding): devuelve intervalos `start time to end time` en segundos con dos decimales dentro de etiquetas `<answer>`.
- Comprension de video y texto combinados (pipeline `video-text-to-text`), heredada de Qwen2.5-VL.
- Razonamiento multimodal sobre fotogramas muestreados a 2 fps.
- Generacion de texto y respuestas estructuradas con formato controlado.
- Capacidad de procesar prompts largos (hasta 8.192 tokens en entrenamiento).
- Soporte de inferencia con vLLM y Transformers (tags `text-generation-inference` y `endpoints_compatible`).
- No se documentan en la model card capacidades de tool calling, agentes, audio ni thinking mode.

## Casos de uso

- Anotacion automatica de intervalos en datasets de video: dado un video y una consulta de Charades-STA, el modelo genera el intervalo temporal en segundos, acelerando la creacion de ground truth para nuevos clips.
- Indexacion semantica de archivos de video: para cada consulta del usuario ("cuando alguien abre la puerta"), el modelo devuelve el rango temporal exacto, permitiendo construir un indice consultable sobre horas de grabacion.
- Recorte automatico de highlights: en pipelines de edicion o resumen de video, el modelo localiza el segmento relevante y un script posterior recorta el clip con los tiempos devueltos.
- Evaluacion de protocolos de investigacion: el checkpoint sirve como referencia para reproducir el experimento de orden de entrada (video primero frente a consulta primero) y medir el sesgo de protocolo en benchmarks de grounding.
- Busqueda en archivos de vigilancia o grabaciones deportivas: localizar eventos concretos ("el jugador marca el gol") en videos largos mediante consultas en lenguaje natural.
- Generacion de datos sinteticos para entrenamiento: usar el modelo para etiquetar clips no anotados y ampliar datasets de grounding con intervalos pseudo-etiquetados.
- Analisis de accesibilidad: generar descripciones con marcas temporales para subtitulado o audiodescripcion de eventos en video.

## Benchmarks y rendimiento

Evaluacion sobre las primeras 1.000 consultas de test de Charades-STA con prompt de referencia, vLLM 0.11.0, Transformers 4.57.6 y muestreo a 2 fps. R@0.5 expresado en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video primero | 68,8 | 68,8 | 68,8 |
| Consulta primero | 66,8 | 66,8 | 66,8 |

El articulo usa el parser extendido para recall laxo; la ultima columna muestra el parser original para comparacion. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16-17 GB para los pesos, mas overhead de activaciones y KV cache; en torno a 18-20 GB en la practica.
- VRAM estimada en cuantizacion 8 bits: ~9-10 GB; en 4 bits: ~5-6 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estandar sobre el checkpoint safetensors).
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 24 GB o mas para BF16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16 con margen ajustado; en GPUs de 12-16 GB requiere cuantizacion.
- Opciones de despliegue: vLLM (usado en la evaluacion, version 0.11.0), Transformers 5.13.0 con PyTorch 2.12.1, qwen-vl-utils, decord y accelerate; tambien compatible con text-generation-inference segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se hizo en 4 GPU con batch efectivo 8, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding Charades-STA R@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-grpo-mix-s3 | ~8,3 B | no disponible (entrenamiento con prompts de 8.192 tokens) | 68,8 (video primero) / 66,8 (consulta primero) | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | ~8,3 B | 32.768 tokens (segun documentacion de Qwen) | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos de video temporal grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el modelo base Qwen2.5-VL-7B-Instruct, del que este checkpoint es un fine-tune completo. No se dispone de cifras de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en video temporal grounding sobre el dominio de Charades-STA (actividades humanas cotidianas); su rendimiento fuera de ese dominio no esta documentado.
- La evaluacion se limita a 1.000 consultas de test de Charades-STA; no hay validacion en otros datasets de grounding (ActivityNet, QVHighlights, etc.).
- El orden de entrada afecta al resultado (68,8 frente a 66,8 R@0.5, una diferencia de 2 puntos), por lo que en produccion hay que fijar y documentar el orden de las modalidades.
- Riesgo de alucinacion en intervalos temporales: el modelo puede devolver rangos plausibles pero incorrectos si el evento no aparece en el video.
- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento multilingue.
- La inferencia requiere fijar el stack exacto (Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0, qwen-vl-utils, decord) para replicar las puntuaciones; otras versiones pueden variar los resultados.
- El autor indica que el parser extendido (lenient) se usa en el articulo; comparaciones con el parser original deben hacerse con cuidado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El checkpoint se publica en BF16 (16,6 GB); no hay versiones GGUF ni cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-grpo-mix-s3
- Articulo (arXiv): https://arxiv.org/abs/2612.34834
- Repositorio de codigo y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
