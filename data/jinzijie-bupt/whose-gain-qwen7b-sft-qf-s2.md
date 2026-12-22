# jinzijie-bupt/whose-gain-qwen7b-sft-qf-s2

## Resumen

`whose-gain-qwen7b-sft-qf-s2` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct publicado por el usuario jinzijie-bupt para el experimento de orden de entrada del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo resuelve una tarea muy concreta: localizacion temporal de eventos en video (video temporal grounding), es decir, dado un video y una consulta en texto, devolver el intervalo de inicio y fin del evento en segundos.

El modelo tiene 8.292.166.656 parametros (unos 8,3 mil millones) y se distribuye en formato safetensors con un tamano de repositorio de 16,6 GB. La variante `qf-s2` corresponde al entrenamiento con la consulta primero ("query first") y semilla de orden 2, y sirve para medir si el orden de los elementos de entrada (video primero frente a consulta primero) cambia la precision de grounding. Es relevante porque documenta un efecto de protocolo experimental que puede confundirse con una mejora de metodo, algo critico para quien compare resultados en este benchmark.

El modelo base es Qwen2.5-VL-7B-Instruct, un modelo vision-language de la familia Qwen2.5-VL con licencia Apache 2.0, por lo que el ajuste hereda esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (vision-language transformer, `Qwen2_5_VLForConditionalGeneration`) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer vision-language que procesa video muestreado en fotogramas (en la evaluacion, 2 fps) junto con texto. El ajuste es un SFT completo con perdida solo sobre la respuesta (answer-only loss), tasa de aprendizaje 1e-5, decaimiento coseno y 5 % de warmup. Se entreno durante una epoca con BF16, FlashAttention 2 y gradient checkpointing, en cuatro GPU, un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (lote efectivo de ocho).

Los datos se extrajeron con semilla 20261125 de 2.500 consultas de entrenamiento de Charades-STA. El orden de entrenamiento fue "query first" con semilla de orden 2. La innovacion metodologica no es arquitectonica sino de protocolo: el trabajo separa el efecto de la metodologia del efecto del orden de entrada, y este checkpoint es la pieza que permite medir ese efecto en la tarea de grounding. El prompt de inferencia pide el intervalo en formato "inicio a fin" dentro de etiquetas `<answer>`.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding): devuelve inicio y fin en segundos con dos decimales.
- Generacion de texto condicionada por video y consulta en lenguaje natural.
- Procesamiento de video muestreado a fotogramas con metadatos explicitos (fps, numero total de fotogramas, duracion, indices de fotograma, backend decord).
- Entrada multimodal imagen-texto y video-texto (pipeline `video-text-to-text`).
- Razonamiento sobre contenido visual y temporal del video.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Localizacion de eventos en video para anotacion automatica: dado un clip y una consulta como "la persona abre la puerta", el modelo devuelve el intervalo exacto, util para generar etiquetas temporales en datasets de video.
- Indexacion y busqueda semantica de video: combinado con un pipeline de segmentacion, permite construir un indice de eventos con marcas temporales para recuperacion por texto.
- Investigacion en grounding temporal: es la pieza disenada para replicar el experimento de orden de entrada del articulo, comparando "video first" frente a "query first" bajo el mismo protocolo.
- Evaluacion de protocolos de benchmark: sirve para auditar si las mejoras reportadas en Charades-STA provienen del metodo o del orden de entrada, invirtiendo los dos elementos de contenido en el prompt.
- Generacion de clips y resumenes: los intervalos devueltos pueden alimentar herramientas de recorte automatico (por ejemplo, ffmpeg) para extraer momentos concretos de un video largo.
- Anotacion asistida en produccion audiovisual: acelera el etiquetado de momentos clave en material de archivo, con revision humana posterior.

## Benchmarks y rendimiento

Evaluacion sobre las primeras 1.000 consultas de test de Charades-STA, prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6, 2 fps. R@0.5 en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video primero | 62,9 | 62,9 | 62,9 |
| Query primero | 65,7 | 65,7 | 65,7 |

La diferencia de 2,8 puntos entre ambos ordenes es el hallazgo central del experimento: el orden de entrada afecta a la precision de grounding. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16,6 GB en BF16 para los pesos; con overhead de activaciones y cache KV, se recomienda al menos 20-24 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o similares para inferencia en BF16 con margen.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB o menos seria necesario cuantizar, y no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM (usado en la evaluacion, version 0.11.0), Transformers con `Qwen2_5_VLForConditionalGeneration`, `qwen-vl-utils`, decord y accelerate; tambien es compatible con text-generation-inference segun los tags del Hub.
- Latencia y throughput estimados: no disponible.
- Entorno de referencia: Transformers 5.13.0, PyTorch 2.12.1, qwen-vl-utils, decord y accelerate.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding Charades-STA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sft-qf-s2 | 8,3 mil millones | no disponible | 65,7 R@0.5 (query first) | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | 7,6 mil millones aprox. | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Alternativas de grounding temporal | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente al propio modelo base y frente a la variante de orden "video first" del mismo checkpoint (62,9 R@0.5). No se proporcionan datos de otros modelos de grounding temporal.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo hereda los sesgos del modelo base Qwen2.5-VL-7B-Instruct y de los datos de Charades-STA.
- Riesgo de alucinacion: el modelo puede devolver intervalos temporales plausibles pero incorrectos; se recomienda validar contra el video y usar el parser estricto o leniente de forma consistente.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el prompt de referencia esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-VL-7B-Instruct.
- Caveat de protocolo: la precision depende del orden de entrada (video primero frente a query primero) y del parser usado; para replicar puntuaciones hay que igualar el stack de evaluacion (vLLM 0.11.0, Transformers 4.57.6, 2 fps) y el muestreo de fotogramas.
- El modelo esta entrenado especificamente para grounding temporal en Charades-STA; su rendimiento fuera de ese dominio no esta documentado.
- El repositorio tiene 20 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sft-qf-s2
- Articulo: https://arxiv.org/abs/2612.34834
- Repositorio de codigo y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
