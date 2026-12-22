# jinzijie-bupt/whose-gain-qwen7b-grpo-qf-s1

## Resumen

whose-gain-qwen7b-grpo-qf-s1 es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct desarrollado por jinzijie-bupt para un experimento de investigacion sobre localizacion temporal de eventos en video (video temporal grounding). El modelo forma parte del estudio *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834), cuyo objetivo es separar el efecto del protocolo de evaluacion del efecto del metodo de entrenamiento.

El modelo se entrena con GRPO (Group Relative Policy Optimization) sobre 2.500 consultas de entrenamiento de Charades-STA, usando recompensas de IoU y de formato de respuesta. La variable experimental principal es el orden de las entradas: el modelo se entrena con la consulta de texto primero y el video despues, y se evalua si ese orden cambia la precision de localizacion temporal. Con 8.292.166.656 parametros y una ventana de contexto de 8.192 tokens para el prompt, es un modelo multimodal de vision-lenguaje orientado a video, no un modelo de proposito general.

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible para investigar como el orden de las entradas y el parser de evaluacion afectan a las metricas de grounding, y para comprobar si las mejoras reportadas en la literatura provienen del metodo o del protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen2.5-VL), con encoder de vision y LLM decoder |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de prompt; longitud maxima de completion de 64 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL-7B-Instruct: un transformer multimodal con encoder de vision que procesa fotogramas de video muestreados a 2 fps y un decoder de lenguaje que genera la respuesta. El ajuste fino es completo (todos los pesos), con BF16, FlashAttention 2 y gradient checkpointing, sobre cuatro GPU con un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de ocho).

El entrenamiento usa GRPO con dos recompensas: IoU entre el intervalo predicho y el de referencia, y una recompensa de formato de respuesta. Se generan ocho muestras por prompt, con beta 0.04, learning rate 1e-6, longitud maxima de prompt de 8.192 tokens y de completion de 64 tokens. Los datos se muestrean con semilla 20261125 de 2.500 consultas de entrenamiento de Charades-STA, en una sola epoca. La condicion experimental es el orden de entrada "query first" (texto primero, video despues), con semilla de orden de datos 1. El prompt de inferencia exige la respuesta en el formato "start time to end time" dentro de etiquetas answer, con precision de dos decimales.

## Capacidades

- Localizacion temporal de eventos en video: devuelve intervalos de inicio y fin en segundos a partir de una consulta textual y un video.
- Generacion de texto multimodal condicionada a fotogramas de video muestreados.
- Razonamiento de intervalo con salida estructurada (formato "start time to end time" dentro de etiquetas answer).
- Procesamiento de video con metadatos explicitos de fps, numero de fotogramas, duracion e indices de fotogramas (backend decord).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de razonamiento explicito (thinking mode), vision adicional o audio: no disponible.

## Casos de uso

- Investigacion reproducible en video temporal grounding: el modelo sirve para replicar el experimento de orden de entradas del paper, comparando las condiciones "video first" y "query first" con el mismo stack de evaluacion (vLLM 0.11.0, Transformers 4.57.6, 2 fps).
- Analisis de protocolos de evaluacion: permite medir la diferencia entre parser lenient y strict (61.8 frente a 66.0 en R@0.5 segun el orden) y estudiar cuanto de una mejora reportada se debe al parser y no al metodo.
- Extraccion de intervalos en videos de actividades humanas: sobre dominios similares a Charades-STA (acciones cotidianas en interiores), el modelo localiza el inicio y el fin de una accion descrita en texto.
- Generacion de anotaciones temporales asistidas: como primer paso para etiquetar clips de video con marcas temporales que luego se revisan manualmente.
- Linea base para ajustes finos con RL: el recipe GRPO con recompensas de IoU y formato es reutilizable para entrenar variantes sobre otros datasets de grounding.
- Evaluacion de robustez al orden de entrada: util en pipelines que construyen prompts multimodales, para decidir si conviene colocar el texto antes o despues del video.
- Docencia y formacion: ejemplo completo y reproducible de fine-tuning multimodal con GRPO, con codigo de inferencia y metadatos de video explicitos.

## Benchmarks y rendimiento

Evaluacion en las primeras 1.000 consultas de test de Charades-STA, con prompt de referencia, vLLM 0.11.0, Transformers 4.57.6 y muestreo a 2 fps. R@0.5 en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video first | 61.8 | 61.8 | 61.8 |
| Query first | 66.0 | 66.0 | 66.0 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de referencia distintos de las dos condiciones de orden de entrada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 16,6 GB en BF16, por lo que se necesitan aproximadamente 17-18 GB de VRAM solo para los pesos, mas el overhead de activaciones y del encoder de vision; en la practica, 24 GB o mas para inferencia comoda en BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16; el entrenamiento se realizo en cuatro GPU con BF16 y gradient checkpointing.
- GPU de consumo: en BF16 no cabe en una RTX 4090 de 24 GB con margen amplio; con cuantizacion a 8 bits o 4 bits (no documentada por el autor) seria posible en GPUs de 16-24 GB, pero no hay datos publicados de calidad tras cuantizar.
- Opciones de despliegue: vLLM 0.11.0 (usado en la evaluacion), Transformers 5.13.0 con PyTorch 2.12.1, qwen-vl-utils, decord y accelerate; text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@0.5 Charades-STA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-grpo-qf-s1 | 8,29 B | 8.192 tokens de prompt | 66.0 (query first) / 61.8 (video first), lenient y strict | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (modelo base) | 8,29 B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras variantes del estudio Whose Gain Is It | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de otros modelos de grounding temporal con los que comparar directamente.

## Limitaciones y advertencias

- Modelo de investigacion: disenado para un experimento controlado de orden de entradas, no como asistente multimodal general; su rendimiento fuera de Charades-STA no esta documentado.
- La evaluacion se limita a las primeras 1.000 consultas de test de Charades-STA a 2 fps; no hay datos de generalizacion a otros datasets, dominios o resoluciones.
- La longitud maxima de completion en entrenamiento es de 64 tokens, lo que restringe la verbosidad de la salida; el ejemplo de inferencia usa 128 tokens nuevos.
- Riesgo de alucinacion en intervalos temporales: el modelo puede devolver marcas de tiempo plausibles pero incorrectas, especialmente en videos largos o con eventos ambiguos.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento sobre Charades-STA (actividades cotidianas en interiores, en ingles) limita la cobertura de dominios y posiblemente de idiomas.
- Idiomas soportados: no disponible; no hay garantia de funcionamiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tambien es Apache 2.0; conviene revisar los terminos del modelo base y del dataset Charades-STA, que tiene sus propias condiciones de uso.
- Stack de inferencia muy especifico: el autor indica Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0 y Transformers 4.57.6 para replicar puntuaciones; otras versiones pueden alterar los resultados.
- El ejemplo de inferencia requiere pasar metadatos de video explicitos (fps, total_num_frames, duration, frames_indices, video_backend); omitirlos puede degradar la precision.
- El identificador arXiv del paper (2612.34834) y las fechas del repositorio (diciembre de 2026) no han podido verificarse de forma independiente con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-grpo-qf-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2612.34834
- Repositorio de codigo y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
