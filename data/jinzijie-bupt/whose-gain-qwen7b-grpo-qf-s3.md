# jinzijie-bupt/whose-gain-qwen7b-grpo-qf-s3

## Resumen

`whose-gain-qwen7b-grpo-qf-s3` es un ajuste fino completo de Qwen2.5-VL-7B-Instruct desarrollado por jinzijie-bupt (Zijie Jin y colaboradores) para el experimento de orden de entrada del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo resuelve el problema de localizacion temporal de eventos en video (video temporal grounding): dado un video y una consulta en lenguaje natural, devuelve el intervalo de tiempo exacto (inicio y fin en segundos) en el que ocurre el evento descrito.

La relevancia del modelo no reside en una mejora de arquitectura, sino en el diseño experimental: entrena con el orden "consulta primero" (query first) para medir cuanto de la precision de grounding depende del orden en que se presentan las entradas (video primero frente a consulta primero) y no del metodo de entrenamiento. El modelo base es Qwen2.5-VL-7B-Instruct, un transformer multimodal de vision-lenguaje de 8.292.166.656 parametros, y el ajuste se realiza con GRPO (Group Relative Policy Optimization) sobre 2.500 consultas de entrenamiento de Charades-STA.

Se trata de un artefacto de investigacion reproducible: el repositorio incluye los protocolos, el dataset con las respuestas emparejadas y el codigo de evaluacion, y la licencia Apache 2.0 permite reutilizacion y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de vision-lenguaje (Qwen2.5-VL), ajuste fino completo |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (maximo de prompt en entrenamiento: 8.192 tokens; maximo de completion: 64 tokens) |
| Tipos de cuantizacion | no disponible (el autor solo documenta BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL-7B-Instruct: un transformer multimodal que procesa video muestreado a 2 fps junto con texto, con metadatos de frames (fps, numero total de frames, duracion, indices) pasados explicitamente al procesador. El ajuste es completo (full fine-tune), no LoRA, y ocupa aproximadamente 16 GB en el repositorio del Hub.

El entrenamiento usa GRPO con dos recompensas: IoU (solapamiento entre el intervalo predicho y el de referencia) y formato de respuesta. Se generan ocho muestras por prompt, con beta 0.04, learning rate 1e-6, longitud maxima de prompt de 8.192 tokens y de completion de 64 tokens. Los datos se extraen con semilla 20261125 de 2.500 consultas de entrenamiento de Charades-STA. El orden de entrenamiento es "query first" y la semilla de orden de datos es 3. Se entrena una epoca en cuatro GPU, con un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de ocho), en BF16, con FlashAttention 2 y gradient checkpointing.

La innovacion tecnica destacable es metodologica: el modelo se usa como sonda para separar el efecto del protocolo (orden de las entradas) del efecto del metodo (GRPO frente a otros esquemas), y el articulo reporta que invertir el orden de video y consulta cambia significativamente la precision de grounding.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding): devuelve inicio y fin en segundos con precision de dos decimales en el formato "start time to end time" dentro de etiquetas answer.
- Procesamiento de video a 2 fps con muestreo de frames configurable (max_frames=768, min_pixels=12544, total_pixels=2809856 en la configuracion de referencia).
- Comprension de video y texto conjuntamente (pipeline video-text-to-text, tags image-text-to-text).
- Razonamiento guiado por prompt con plantilla de evaluacion especifica y parser extendido para recall permisivo.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Recuperacion de momentos en archivos de video: dado un video largo y una consulta como "la persona abre la puerta", el modelo devuelve el intervalo exacto en segundos, util para indexacion y busqueda semantica en bibliotecas de video.
- Anotacion automatica de datasets de grounding: el modelo puede pre-etiquetar intervalos temporales sobre Charades-STA u otros corpus para reducir el coste de anotacion manual, con validacion posterior por el parser extendido del articulo.
- Investigacion en metodologia de evaluacion: el modelo sirve como control para medir cuanto de la precision reportada en papers de grounding depende del orden de las entradas, permitiendo reproducir el experimento con semilla 3 y el protocolo del repositorio.
- Generacion de clips para edicion y montaje: a partir de una descripcion textual, el modelo localiza el tramo relevante y permite recortar automaticamente el clip para pipelines de postproduccion.
- Analisis de vigilancia y deporte: localizacion de eventos concretos (una accion, un gol, una apertura de puerta) en grabaciones continuas, con salida en segundos apta para integrarse en sistemas de alertas.
- Evaluacion comparativa de modelos VLM: al ser un fine-tune reproducible con datos y codigo publicos, sirve como referencia para comparar otros metodos de grounding bajo el mismo protocolo de 1.000 consultas de test de Charades-STA.
- Docencia y formacion: el modelo y su repositorio permiten demostrar en clase como el orden de las entradas afecta a la precision de un VLM, con codigo de inferencia completo en la model card.

## Benchmarks y rendimiento

Evaluacion sobre las primeras 1.000 consultas de test de Charades-STA, prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6, 2 fps. R@0.5 en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video first | 62.5 | 58.0 | 58.0 |
| Query first | 67.4 | 67.4 | 67.4 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) ni comparativas con otros modelos en el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-17 GB en BF16 para los pesos, mas memoria de activaciones y frames de video; el autor no publica una cifra concreta, por lo que se trata de una estimacion basada en el tamano del repositorio (16,6 GB).
- GPU recomendadas: el autor entreno en cuatro GPU sin especificar modelo; para inferencia se recomienda una GPU con al menos 24 GB (A10, L4, RTX 4090) para BF16, o A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con margen ajustado; en GPU de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: vLLM 0.11.0 con Transformers 4.57.6 (stack de evaluacion del autor) y Transformers 5.13.0 con PyTorch 2.12.1, qwen-vl-utils, decord y accelerate para inferencia directa. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding Charades-STA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-grpo-qf-s3 | 8,29 B | no disponible (prompt de entrenamiento 8.192) | 67,4 lenient R@0.5 (query first) / 62,5 (video first) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | 8,29 B | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Alternativas de grounding temporal | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion proporcionada es frente al propio modelo base y frente a la variante de orden de entrada, no frente a otros modelos de grounding. No se dispone de datos de benchmarks de terceros para completar la tabla.

## Limitaciones y advertencias

- Modelo de investigacion: entrenado para un experimento concreto de orden de entradas sobre 2.500 consultas de Charades-STA; no es un modelo generalista y su rendimiento fuera de ese dominio no esta validado.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen2.5-VL-7B-Instruct hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: el modelo puede generar intervalos temporales plausibles pero incorrectos; el articulo reporta diferencias de hasta 4,9 puntos de R@0.5 segun el orden de las entradas, lo que evidencia sensibilidad al protocolo.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el entrenamiento limita el prompt a 8.192 tokens y la completion a 64 tokens, suficiente para respuestas de intervalo pero no para razonamientos largos. Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el autor recomienda usar exactamente el stack de evaluacion (vLLM 0.11.0, Transformers 4.57.6) para replicar puntuaciones; con otras versiones los resultados pueden variar. El parser extendido (lenient) del articulo difiere del parser original, y las cifras no son directamente comparables con las de otros papers que usen el parser estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-grpo-qf-s3
- Articulo: https://arxiv.org/abs/2612.34834
- Repositorio de codigo y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
