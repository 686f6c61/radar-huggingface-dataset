# jinzijie-bupt/whose-gain-qwen7b-sft-qf-s1

## Resumen

`whose-gain-qwen7b-sft-qf-s1` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct desarrollado por jinzijie-bupt (Jin Zijie y colaboradores) para estudiar el efecto del orden de las entradas en tareas de *video temporal grounding*. El modelo forma parte del experimento presentado en el artículo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834), cuyo objetivo es determinar si el orden en el que se presentan la consulta y el vídeo (query first frente a video first) modifica la precisión del grounding, separando así el efecto del protocolo del efecto del método.

Se trata de un modelo multimodal de 8.292.166.656 parámetros construido sobre la arquitectura Qwen2.5-VL (transformer con codificador visual y módulo de percepción temporal), con una ventana de contexto heredada de Qwen2.5-VL-7B-Instruct. El ajuste se realizó con supervisión (SFT) sobre 2.500 consultas de entrenamiento de Charades-STA, con una única época y pérdida calculada únicamente sobre la respuesta. Su relevancia radica en que cuantifica cómo el orden de las entradas afecta a la métrica R@0.5 (60,7 con vídeo primero frente a 66,6 con consulta primero), un hallazgo metodológico relevante para quien evalúe modelos de grounding temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal con codificador visual y percepción temporal de vídeo) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje y un módulo de alineación temporal para vídeo. El ajuste es un *full fine-tune* (no LoRA ni adapter) de todos los parámetros, lo que explica el tamaño del repositorio (16,6 GB). El entrenamiento se realizó con BF16, FlashAttention 2 y *gradient checkpointing*, sobre cuatro GPU con un ejemplo por dispositivo y dos pasos de acumulación de gradiente (batch efectivo de ocho).

Los datos proceden de 2.500 consultas de entrenamiento de Charades-STA, muestreadas con semilla 20261125. La función de pérdida se calcula solo sobre la respuesta (*answer-only loss*), con tasa de aprendizaje 1e-5, decaimiento coseno y un 5 % de *warmup*, durante una única época. La particularidad del experimento es el orden de entrada: este checkpoint se entrenó con la consulta primero (*query first*), con semilla de orden 1. El repositorio del proyecto publica los protocolos y el conjunto de datos con las respuestas emparejadas para reproducir la comparación entre ambos órdenes.

## Capacidades

- Grounding temporal de vídeo: localiza el intervalo de inicio y fin de un evento descrito en texto dentro de un vídeo, devolviendo marcas de tiempo con dos decimales en el formato `start time to end time` dentro de etiquetas `<answer>`.
- Comprensión vídeo-texto: el pipeline declarado es `video-text-to-text`, con muestreo de fotogramas configurable (el ejemplo usa 2 fps, `max_frames=768`, `total_pixels=2809856`).
- Generación de texto condicionada a vídeo mediante plantilla de chat de Qwen2.5-VL.
- Sensibilidad al orden de entrada: el comportamiento cambia según si el contenido de vídeo va antes o después del texto de consulta, que es precisamente el objeto del experimento.
- Inferencia determinista reproducible: el ejemplo del autor usa `do_sample=False` y `max_new_tokens=128`.
- No se documentan en la información disponible capacidades de *tool calling*, agentes, visión sobre imágenes estáticas, audio ni modo de razonamiento explícito.

## Casos de uso

- Localización de eventos en vídeo para anotación automática: dado un vídeo y una descripción textual de una acción, el modelo devuelve el intervalo temporal exacto, lo que permite generar etiquetas de grounding sobre Charades-STA u otros conjuntos con el mismo formato.
- Recuperación de momentos concretos en archivos audiovisuales: en un sistema de búsqueda sobre grabaciones largas, el modelo actúa como componente de *moment retrieval* para devolver el tramo de vídeo que corresponde a una consulta en lenguaje natural.
- Evaluación metodológica de modelos de grounding: al ser un checkpoint entrenado específicamente con orden consulta-primero, sirve como referencia para medir cuánto del rendimiento atribuido a un método depende en realidad del protocolo de entrada.
- Reproducción de experimentos académicos: el repositorio y el dataset publicados permiten replicar la comparativa video first frente a query first con el mismo *stack* de evaluación (vLLM 0.11.0, Transformers 4.57.6, 2 fps).
- Análisis de vídeo en pipelines de investigación: integrado con `qwen-vl-utils`, `decord` y `accelerate`, permite procesar lotes de vídeos con metadatos explícitos de fps y número de fotogramas para obtener marcas de tiempo consistentes.
- Generación de datos sintéticos de grounding: las salidas del modelo pueden usarse para ampliar conjuntos de entrenamiento con intervalos temporales anotados automáticamente, siempre que se valide la precisión con el parser estricto.

## Benchmarks y rendimiento

Evaluación sobre las primeras 1.000 consultas de test de Charades-STA, con prompt de referencia, vLLM 0.11.0, Transformers 4.57.6 y muestreo a 2 fps. R@0.5 expresado en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video first | 60,7 | 60,7 | 60,7 |
| Query first | 66,6 | 66,6 | 66,6 |

La diferencia de 5,9 puntos porcentuales entre ambos órdenes es el resultado central del experimento: el orden de las entradas modifica la precisión de grounding sin cambiar el método. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 8,29 mil millones de parámetros en BF16, el peso del modelo ronda los 16,6 GB, por lo que se requiere al menos ese espacio más la memoria de activaciones y del codificador visual.
- GPU recomendadas: el autor indica que el entrenamiento se hizo en cuatro GPU (modelo no especificado). Para inferencia, el ejemplo usa `device_map="auto"` en BF16, lo que apunta a GPU de centro de datos (A100, H100) o a configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; en BF16 no cabe en una GPU de consumo de 24 GB sin cuantización, y el autor no documenta versiones cuantizadas.
- Opciones de despliegue: vLLM 0.11.0 (usado en la evaluación), Transformers 5.13.0 con PyTorch 2.12.1, `qwen-vl-utils`, `decord` y `accelerate`. El tag `text-generation-inference` y `endpoints_compatible` aparece en los metadatos del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Grounding temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sft-qf-s1 | 8,29 B | no disponible | R@0.5 de 66,6 (query first) / 60,7 (video first) en Charades-STA | Apache 2.0 | Hugging Face, 15 descargas |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | 7 B (aprox.) | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Alternativas de grounding temporal | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo documentado es el modelo base Qwen2.5-VL-7B-Instruct, del que este checkpoint deriva mediante fine-tune completo. No se dispone de datos de rendimiento del base en la información proporcionada para establecer una comparación numérica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; al ser un modelo de grounding temporal, las marcas de tiempo generadas pueden no corresponder a eventos reales del vídeo si la consulta no aparece.
- Limitaciones de contexto e idioma: los idiomas soportados no están documentados; el prompt de referencia y el entrenamiento están en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen2.5-VL-7B-Instruct, cuyos términos deben respetarse igualmente.
- Caveat de producción: el rendimiento depende críticamente del orden de las entradas (5,9 puntos de diferencia en R@0.5). Cualquier integración debe fijar y documentar el orden de contenido (vídeo primero o consulta primero) y el parser de evaluación (lenient frente a strict), ya que el artículo usa el parser extendido.
- Reproducibilidad: el autor recomienda usar exactamente el *stack* de evaluación (vLLM 0.11.0, Transformers 4.57.6, 2 fps) para replicar las puntuaciones; el ejemplo de inferencia usa versiones distintas (Transformers 5.13.0, PyTorch 2.12.1).
- Adopción muy baja: 15 descargas y 0 likes en el momento de la consulta, lo que indica un modelo de investigación sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sft-qf-s1
- Artículo: https://arxiv.org/abs/2612.34834
- Repositorio del proyecto: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
