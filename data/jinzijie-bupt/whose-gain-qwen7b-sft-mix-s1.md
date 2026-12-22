# jinzijie-bupt/whose-gain-qwen7b-sft-mix-s1

## Resumen

`whose-gain-qwen7b-sft-mix-s1` es un ajuste fino completo (SFT) de Qwen2.5-VL-7B-Instruct desarrollado por jinzijie-bupt (Zijie Jin y colaboradores) como artefacto experimental del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo no busca ser un asistente multimodal generalista, sino aislar el efecto del orden de entrada (video primero frente a consulta primero) en tareas de localizacion temporal de eventos en video (video temporal grounding).

Se trata de un transformer multimodal con unos 8.292 millones de parametros y ventana de contexto no especificada en la model card, entrenado sobre 2.500 consultas del conjunto de entrenamiento de Charades-STA con un orden de entrada mixto (consulta primero cuando el hash MD5 del identificador de video y la consulta es impar, fijado por ejemplo). El resultado principal es una diferencia de 2,2 puntos de R@0.5 entre evaluar con video primero (61,3) y con consulta primero (59,1), lo que convierte al modelo en una referencia util para investigacion sobre protocolos de evaluacion y robustez al orden de las entradas multimodales.

Su relevancia actual es metodologica: permite reproducir y auditar si las mejoras reportadas en grounding temporal provienen del metodo o del protocolo de evaluacion, y sirve como linea base controlada para disenar nuevos experimentos de orden de entrada y de prompting en modelos Qwen2.5-VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (vision encoder + LLM decoder), clase `Qwen2_5_VLForConditionalGeneration` |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en BF16; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible (heredados de Qwen2.5-VL-7B-Instruct, no documentados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un encoder visual con un decoder de lenguaje, y se somete a un ajuste fino completo (full fine-tune) de una epoca sobre 2.500 consultas de entrenamiento de Charades-STA, seleccionadas con semilla 20261125. El objetivo es supervised fine-tuning con perdida solo sobre la respuesta (answer-only loss), learning rate de 1e-5, decaimiento coseno y 5% de warmup. El entrenamiento se ejecuto en cuatro GPU con un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de ocho), en BF16, con FlashAttention 2 y gradient checkpointing. La semilla de orden de entrenamiento y de datos es 1.

La innovacion tecnica del artefacto no reside en la arquitectura, sino en el protocolo de construccion de datos: el orden de los dos elementos de contenido (video y texto de consulta) se asigna de forma determinista por ejemplo mediante el hash MD5 del identificador de video y la consulta (consulta primero si el hash es impar), de modo que el modelo ve ambos ordenes durante el entrenamiento. La evaluacion se realiza sobre las primeras 1.000 consultas de test de Charades-STA con el prompt de referencia, vLLM 0.11.0 y Transformers 4.57.6, muestreando a 2 fps; el articulo emplea un parser extendido para recall permisivo y reporta tambien el parser original.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding): devuelve marcas de inicio y fin en segundos con dos decimales dentro de etiquetas `<answer> </answer>`.
- Comprension de video y texto combinados (pipeline `video-text-to-text`), con muestreo de frames configurable (`fps`, `total_pixels`, `min_pixels`, `max_frames`).
- Generacion de texto condicionada a video mediante el template de chat de Qwen2.5-VL.
- Soporte de inferencia con vLLM 0.11.0 y con la libreria `transformers` (clase `Qwen2_5_VLForConditionalGeneration`).
- Capacidad de evaluacion en dos ordenes de entrada (video primero o consulta primero) invirtiendo los dos elementos de `content`.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, modo de razonamiento explicito (etiquetas think) ni audio.

## Casos de uso

- Investigacion en grounding temporal: reproduccion de los resultados del articulo sobre Charades-STA con el parser extendido y el original, para validar si la ganancia de un metodo se debe al protocolo o al modelo.
- Auditoria de robustez al orden de entrada: ejecutar el mismo prompt con video primero y con consulta primero para medir la sensibilidad del modelo al orden, usando el script de inferencia de la model card.
- Linea base controlada en experimentos de SFT multimodal: comparar nuevos metodos de grounding contra un checkpoint con datos, semilla y hiperparametros conocidos (semilla 20261125, lr 1e-5, batch efectivo 8).
- Generacion de anotaciones temporales sobre clips de video: localizar acciones como "The person opens the door." en videos con marcas de tiempo precisas a dos decimales, util para preetiquetar datasets de grounding.
- Evaluacion de protocolos de prompting: probar variantes del template (formato de respuesta, ejemplos few-shot) y medir el impacto en R@0.5 con el parser permisivo y el estricto.
- Integracion en pipelines de investigacion con vLLM: servir el modelo con vLLM 0.11.0 para evaluar lotes de 1.000 consultas de test con throughput controlado.
- Analisis de sesgo de orden en sistemas multimodales: estudiar como el orden de los elementos de contenido afecta a tareas de recuperacion temporal en modelos de la familia Qwen2.5-VL.

## Benchmarks y rendimiento

Resultados de grounding sobre las primeras 1.000 consultas de test de Charades-STA (vLLM 0.11.0, Transformers 4.57.6, 2 fps; R@0.5 en porcentaje):

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video first | 61.3 | 61.3 | 61.3 |
| Query first | 59.1 | 59.1 | 59.1 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,6 GB y los pesos completos suman 8.292 millones de parametros en BF16, por lo que la inferencia en BF16 requiere aproximadamente 16-17 GB de VRAM mas el overhead del encoder visual y de los frames muestreados.
- GPU recomendadas: A100 40/80 GB y H100 para evaluacion a escala con vLLM; una RTX 4090 (24 GB) es suficiente para inferencia en BF16 con `device_map="auto"` y batches pequenos.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) y en GPUs de 24 GB o superiores; en GPUs de 16 GB requeriria cuantizacion, no documentada en la model card.
- Opciones de despliegue: vLLM 0.11.0 (stack de evaluacion del autor), Transformers 5.13.0 con PyTorch 2.12.1, `qwen-vl-utils`, `decord` y `accelerate`; endpoints compatibles con TGI segun los tags del Hub.
- Latencia y throughput estimados: no disponibles. El autor entrena en cuatro GPU con un ejemplo por dispositivo y evalua con vLLM, pero no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding Charades-STA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sft-mix-s1 | 8,29 B | no disponible | 61,3 / 59,1 R@0.5 (video/consulta primero) | apache-2.0 | Hugging Face, 18 descargas |
| Qwen2.5-VL-7B-Instruct (base) | ~8 B | no disponible en esta ficha | no disponible | apache-2.0 | Hugging Face |
| Alternativas de grounding temporal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos de grounding temporal en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion: el entrenamiento se limita a 2.500 consultas de Charades-STA y una epoca, por lo que no debe asumirse generalizacion fuera de ese dominio.
- La evaluacion se realiza con el prompt de referencia del autor y a 2 fps; cambiar el muestreo, el parser o el template altera los resultados y puede invalidar la comparacion.
- El orden de entrada afecta a la precision: 2,2 puntos de R@0.5 de diferencia entre video primero y consulta primero, un caveat relevante para cualquier despliegue en produccion.
- El modelo esta especializado en salida de marcas temporales con formato estricto (`inicio a fin` dentro de etiquetas `<answer>`); no se documentan capacidades conversacionales generales.
- Riesgo de alucinacion en marcas temporales: no se reportan analisis de calibracion ni de intervalos fuera de rango.
- Idiomas soportados no documentados; la model card esta en ingles y el entrenamiento usa consultas de Charades-STA en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct impone sus propios terminos que deben revisarse.
- Dependencias de version muy especificas (Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0, Transformers 4.57.6 en evaluacion) para replicar las puntuaciones; otras versiones pueden dar resultados distintos.
- El identificador arXiv 2612.34834 y las fechas de creacion (2026-12-21) deben verificarse antes de citar el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sft-mix-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Repositorio del proyecto: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Articulo: https://arxiv.org/abs/2612.34834
