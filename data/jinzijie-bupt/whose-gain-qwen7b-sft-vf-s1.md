# jinzijie-bupt/whose-gain-qwen7b-sft-vf-s1

## Resumen

`whose-gain-qwen7b-sft-vf-s1` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct publicado por el usuario jinzijie-bupt, vinculado al articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo no busca ser un asistente multimodal generalista, sino un artefacto experimental para estudiar como el orden de las entradas (video primero frente a consulta primero) afecta a la precision de localizacion temporal de eventos en video (video temporal grounding).

Se trata de un transformer multimodal de la familia Qwen2.5-VL, con 8.292.166.656 parametros (unos 8,3 mil millones), pesos en safetensors y un repositorio de 16,6 GB en precision de entrenamiento (BF16). El modelo se entrena con supervisado (SFT) sobre 2.500 consultas del conjunto de entrenamiento de Charades-STA, con perdida solo sobre la respuesta y sin RLHF ni DPO.

Su relevancia es metodologica: demuestra que un cambio puramente de protocolo (el orden en que se presentan el video y la consulta) provoca una caida de 6,3 puntos en R@0.5 (de 64,0 a 57,7), lo que advierte de que muchas comparativas de modelos de grounding pueden estar midiendo el protocolo y no el metodo. Esta publicado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (vision-language, con encoder de vision y LLM Qwen2.5) |
| Parametros totales | 8.292.166.656 (aproximadamente 8,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados de Qwen2.5-VL-7B-Instruct, no confirmados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa texto e imagenes/video mediante un encoder de vision acoplado a un LLM de 7B. El ajuste es completo (no LoRA ni adaptadores), con BF16, FlashAttention 2 y gradient checkpointing. Se entrena durante una epoca con cuatro GPU, un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de 8).

Los datos se muestrean con semilla 20261125 a partir de 2.500 consultas de entrenamiento de Charades-STA. La funcion de perdida es supervisado con perdida solo sobre la respuesta (answer-only loss), tasa de aprendizaje 1e-5, decaimiento coseno y 5 % de warmup. El orden de entrenamiento es "video primero" con semilla de orden de datos 1. La innovacion tecnica no reside en la arquitectura, sino en el diseno experimental: el modelo es la variante "video first" de un estudio controlado sobre el efecto del orden de entrada en tareas de grounding temporal.

## Capacidades

- Generacion de texto y respuestas multimodales a partir de video y texto (pipeline `video-text-to-text`).
- Localizacion temporal de eventos en video (video temporal grounding): devuelve intervalos de inicio y fin en segundos con dos decimales dentro de etiquetas de respuesta.
- Razonamiento sobre contenido visual y temporal: identificacion de acciones y eventos en clips (p. ej. "la persona abre la puerta") y su ubicacion en el tiempo.
- Procesamiento de video muestreado a 2 fps con metadatos explicitos de fps, numero de frames y duracion.
- Soporte de plantilla de chat (`apply_chat_template`) y de `qwen-vl-utils` para preprocesado de vision.
- Capacidades heredadas de Qwen2.5-VL-7B-Instruct (conversacion multimodal, comprension de imagen), aunque no se documentan en la model card.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Localizacion de eventos en video para anotacion automatica: el modelo recibe un clip y una consulta en lenguaje natural y devuelve el intervalo temporal exacto, util para pre-anotar datasets de video como Charades-STA y reducir el trabajo manual.
- Recuperacion y segmentacion de clips en archivos de video: dado un catalogo de grabaciones, se puede consultar "cuando ocurre X" y usar las marcas temporales para generar clips recortados automaticamente.
- Investigacion en evaluacion de modelos multimodales: sirve como control experimental para medir cuanto del rendimiento en grounding depende del orden de las entradas y no del metodo, replicando el protocolo del articulo.
- Analisis de video en vigilancia o monitorizacion: localizar en una grabacion el instante en que se produce una accion concreta (apertura de puerta, entrada de una persona) para indexar eventos.
- Generacion de subtitulos o descripciones con marcas temporales: al devolver intervalos precisos, puede alimentar pipelines que necesitan alinear texto con tiempo en video.
- Extraccion de momentos clave para resumenes de video: combinar varias consultas de grounding para construir una linea temporal de eventos relevantes de una grabacion larga.
- Banco de pruebas para protocolos de evaluacion: comparar el mismo modelo con orden "video primero" y "consulta primero" para auditar la robustez de benchmarks de grounding.

## Benchmarks y rendimiento

Evaluacion sobre las primeras 1.000 consultas de test de Charades-STA, con prompt de referencia, vLLM 0.11.0, Transformers 4.57.6 y muestreo a 2 fps. R@0.5 expresado en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video primero | 64,0 | 64,0 | 64,0 |
| Consulta primero | 57,7 | 57,7 | 57,7 |

El modelo se entreno con orden "video primero", por lo que rinde mejor en ese orden. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,6 GB en BF16, por lo que se necesita aproximadamente 17-20 GB de VRAM para cargar los pesos en BF16 junto con el encoder de vision y las activaciones de video.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 24 GB o mas en BF16. El articulo uso cuatro GPU para el entrenamiento.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX A6000 en BF16; en GPUs de 16 GB como RTX 4080 seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers con `Qwen2_5_VLForConditionalGeneration`, `qwen-vl-utils`, `decord` y `accelerate`; vLLM 0.11.0 para evaluacion. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de inferencia limita la generacion a 128 tokens nuevos con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sft-vf-s1 | 8,3B | no disponible | R@0.5 64,0 (video primero) / 57,7 (consulta primero) | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros modelos de video temporal grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con modelos de grounding de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia solido es el modelo base Qwen2.5-VL-7B-Instruct, del que este modelo es un ajuste fino completo.

## Limitaciones y advertencias

- Sesgo de orden de entrada: el modelo se entreno con "video primero" y pierde 6,3 puntos de R@0.5 cuando se invierten las entradas. No es robusto al cambio de protocolo.
- Riesgo de alucinacion: como todo modelo generativo, puede producir intervalos temporales plausibles pero incorrectos; no se documentan tasas de alucinacion.
- Dominio limitado: entrenado sobre 2.500 consultas de Charades-STA, por lo que su generalizacion a otros datasets, dominios o idiomas no esta validada.
- Idiomas: no se documenta que idiomas soporta; no se debe asumir cobertura multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen2.5-VL-7B-Instruct, que conviene verificar.
- Uso en produccion: es un artefacto experimental de investigacion con 18 descargas y 0 likes; no hay garantias de mantenimiento, documentacion de cuantizaciones ni pruebas de carga.
- Dependencias de inferencia: requiere versiones concretas (Transformers 5.13.0, PyTorch 2.12.1, qwen-vl-utils, decord, accelerate) y metadatos de video explicitos; una configuracion incorrecta de fps o frames altera los resultados.
- Entrada de video: el muestreo a 2 fps y los limites de pixeles (total_pixels 2809856, min_pixels 12544, max_frames 768) condicionan la calidad del grounding en videos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sft-vf-s1
- Articulo: https://arxiv.org/abs/2612.34834
- Repositorio de codigo: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
