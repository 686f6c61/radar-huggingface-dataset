# jinzijie-bupt/whose-gain-qwen7b-sft-qf-s3

## Resumen

`whose-gain-qwen7b-sft-qf-s3` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct, publicado por el usuario jinzijie-bupt (Universidad de Pekín, según el identificador) como material experimental del artículo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo no busca ser un asistente multimodal generalista, sino una sonda controlada para medir cómo el orden de las entradas (vídeo primero frente a consulta primero) afecta a la precisión en localización temporal de eventos en vídeo.

Se entrena con supervisión sobre 2.500 consultas de entrenamiento de Charades-STA, con semilla de muestreo 20261125 y semilla de orden 3, empleando pérdida solo sobre la respuesta, tasa de aprendizaje 1e-5 con decaimiento coseno y 5 % de calentamiento, durante una época en cuatro GPU en BF16. El interés actual del modelo es metodológico: sirve para replicar protocolos de evaluación de video temporal grounding y para estudiar la sensibilidad al orden de entrada, un factor poco documentado en la literatura de modelos visión-lenguaje.

La arquitectura subyacente es la de Qwen2.5-VL-7B-Instruct, un transformer multimodal de 8.292.166.656 parámetros con codificador visual y procesamiento de vídeo por muestreo de fotogramas; el repositorio ocupa 16,6 GB en safetensors y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), vision-lenguaje con codificador visual y procesamiento de vídeo por fotogramas |
| Parametros totales | 8.292.166.656 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL-7B-Instruct: un transformer de lenguaje con un codificador visual acoplado que procesa imágenes y vídeo mediante muestreo de fotogramas con parámetros configurables (`fps`, `total_pixels`, `min_pixels`, `max_frames`). La inferencia de referencia usa `decord` como backend de vídeo y `qwen-vl-utils` para el preprocesado, pasando explícitamente metadatos de fotogramas (`fps`, `total_num_frames`, `duration`, `frames_indices`) al procesador.

El ajuste es supervisado y completo (no LoRA), con pérdida calculada únicamente sobre la respuesta, learning rate 1e-5, decaimiento coseno, 5 % de warmup, una época, cuatro GPU, un ejemplo por dispositivo y dos pasos de acumulación de gradiente (lote efectivo de ocho). Se emplea BF16, FlashAttention 2 y gradient checkpointing. Los datos provienen de 2.500 consultas de entrenamiento de Charades-STA muestreadas con semilla 20261125, y esta variante concreta corresponde al orden "query first" con semilla de orden 3. No se documenta en la información disponible el uso de RLHF, DPO ni datos adicionales fuera de Charades-STA.

## Capacidades

- Localización temporal de eventos en vídeo: devuelve intervalos de inicio y fin en segundos con precisión de dos decimales, en el formato `start time to end time` dentro de etiquetas `answer`.
- Comprensión vídeo-texto y texto-vídeo: procesa consultas en lenguaje natural junto con vídeo muestreado a una tasa de fotogramas configurable (2 fps en la evaluación de referencia).
- Generación de texto condicionada a vídeo e imagen, heredada del modelo base Qwen2.5-VL.
- Evaluación controlada de sensibilidad al orden de entrada: el modelo está entrenado específicamente para el orden consulta primero, y el protocolo permite invertir los dos elementos de contenido para comparar.
- No se documenta en la información disponible soporte de tool calling, function calling, modo agente, modo thinking ni capacidades de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Replicación de experimentos de video temporal grounding: usar el modelo con el prompt de referencia y el muestreo a 2 fps para reproducir los valores R@0.5 publicados (62,1 en orden query first) y validar la metodología del artículo.
- Estudio de sesgo de orden de entrada: invertir los dos elementos de contenido (vídeo y consulta) en el chat template para medir la caída de precisión y analizar si el ajuste con un orden concreto induce dependencia posicional.
- Análisis comparativo de protocolos de evaluación: emplear el parser estricto y el parser extendido (lenient) sobre las primeras 1.000 consultas de test de Charades-STA para cuantificar cuánto del "gain" atribuido a un método proviene del protocolo y no del modelo.
- Recuperación de momentos en archivos de vídeo: localizar en un clip cuándo ocurre una acción descrita en texto (por ejemplo, "la persona abre la puerta") para indexación o resaltado de segmentos.
- Generación de anotaciones temporales asistida: producir intervalos candidatos sobre vídeo no etiquetado que luego un anotador humano revisa, aprovechando la salida estructurada en segundos.
- Línea base en investigación de visión-lenguaje: servir como punto de comparación controlado frente a Qwen2.5-VL-7B-Instruct sin ajustar y frente a otras variantes de orden (video first) del mismo estudio.
- Evaluación de infraestructura de inferencia multimodal: el ejemplo de la model card con vLLM 0.11.0, Transformers 4.57.6 y metadatos explícitos de fotogramas sirve para validar pipelines de despliegue de modelos vídeo-texto.

## Benchmarks y rendimiento

Evaluación de grounding sobre las primeras 1.000 consultas de test de Charades-STA, prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6, 2 fps. R@0.5 expresado en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video first | 56,3 | 56,3 | 56,3 |
| Query first | 62,1 | 62,1 | 62,1 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,6 GB de pesos más memoria de activaciones y caché de vídeo; el repositorio completo ocupa 16,6 GB.
- GPU recomendadas: el entrenamiento se realizó en cuatro GPU con BF16, FlashAttention 2 y gradient checkpointing; para inferencia, una GPU con 24 GB o más (A100 40/80 GB, H100, L40S) permite trabajar con holgura.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en BF16, aunque el margen para vídeo con muchos fotogramas es limitado; en cuantización de 8 o 4 bits (no publicada por el autor, pero obtenible con herramientas estándar) cabría en GPU de 16 GB.
- Opciones de despliegue: vLLM 0.11.0 (stack usado en la evaluación), Transformers 5.13.0 con PyTorch 2.12.1, `qwen-vl-utils`, `decord` y `accelerate`. No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding (Charades-STA R@0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sft-qf-s3 | 8,29 B | no disponible | 62,1 (query first) / 56,3 (video first) | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | 8,29 B | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otras variantes del estudio Whose Gain Is It | no disponible | no disponible | no disponible en la información proporcionada | no disponible | repositorio del proyecto |

No se dispone en la información proporcionada de resultados de modelos comparables de terceros (por ejemplo, otros modelos vídeo-lenguaje de 7 B) sobre el mismo protocolo, por lo que la comparación cuantitativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Modelo experimental de investigación: está ajustado para un único conjunto (Charades-STA) y una única tarea (localización temporal de eventos), no como asistente multimodal general.
- Dependencia del orden de entrada: el ajuste con orden "query first" produce una diferencia de 5,8 puntos de R@0.5 frente al orden "video first"; usar el orden incorrecto degrada el rendimiento de forma medible.
- Riesgo de alucinación de intervalos: el modelo genera marcas de tiempo en segundos con formato fijo; no hay verificación interna de que el intervalo exista en el vídeo.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al estar entrenado solo con Charades-STA (vídeo de actividades cotidianas), es probable que generalice mal a otros dominios visuales.
- Idiomas: la model card no declara idiomas soportados; el prompt de referencia está en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct impone sus propios términos, que deben revisarse antes de producción.
- Requisitos de versión: la replicación de resultados exige Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0 y Transformers 4.57.6 en evaluación; otras versiones pueden alterar las puntuaciones.
- El identificador arXiv (2612.34834) y las fechas del repositorio (diciembre de 2026) corresponden a los metadatos tal como aparecen publicados; conviene verificar su vigencia antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sft-qf-s3
- Repositorio del proyecto: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Artículo: https://arxiv.org/abs/2612.34834
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
