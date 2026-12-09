# expedient-ai/CTRL-2B-ONNX

## Resumen

CTRL-2B-ONNX es la exportación cuantizada a formato ONNX del modelo Expedient CTRL-2B, publicada por el mismo autor (expedient-ai) para su uso con Transformers.js en entornos web. El modelo base parte de MiniCPM5-2B, al que se le ha fusionado un adaptador QLoRA propio de Expedient, dando lugar a un modelo conversacional de aproximadamente 2 mil millones de parámetros. Esta versión concreta empaqueta el grafo en FP16 cuantizado a q4f16 con MatMulNBits simétrico, pensado para ejecutarse en el navegador mediante WebGPU.

La relevancia de esta ficha reside en que permite desplegar un modelo de lenguaje de 2B en cliente (navegador) sin backend, con un grafo ONNX de 1,70 GB y un repositorio total de 3,4 GB. La licencia Apache 2.0 facilita su integración en productos comerciales. No obstante, el autor no publica mediciones propias de precisión ni de rendimiento en navegador para esta exportación, y remite a la evaluación del modelo padre.

Se trata de una pieza de infraestructura más que de un modelo novedoso: la arquitectura subyacente es la de MiniCPM5-2B (transformer denso), y el valor añadido está en el pipeline de cuantización y empaquetado para Transformers.js. La información disponible sobre idiomas, datos de entrenamiento y benchmarks es escasa o inexistente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base MiniCPM5-2B) con adaptador QLoRA fusionado |
| Parametros totales | ~2B (heredado de MiniCPM5-2B; no se detalla cifra exacta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (MatMulNBits simetrico, block size 128, accuracy_level=4); exportado en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo `model_q4f16_v2_q4f16.onnx`, 1,70 GB); tokenizer.json; config.json; generation_config.json |

## Arquitectura y entrenamiento

El modelo subyacente es MiniCPM5-2B, un transformer denso de aproximadamente 2B parámetros. Sobre él, Expedient aplicó un adaptador QLoRA que quedó fusionado en los pesos finales, de modo que la exportación ONNX no requiere cargar el adaptador por separado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación es el pipeline de exportación: el grafo se generó en FP16 y se cuantizó a q4f16 con MatMulNBits simétrico, block size de 128 y `accuracy_level=4`, un esquema orientado a kernels WebGPU de Transformers.js. El tokenizer es el de Inter/MiniCPM5 y la plantilla de chat de CTRL-2B va embebida en `tokenizer_config.json`. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida.
- Ejecución en navegador mediante Transformers.js y WebGPU (sin backend).
- Integración con un runtime de recuperación de conocimiento (retrieval) y una compuerta de confianza, descritos en la evaluación del modelo padre.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información.

## Casos de uso

- Asistente conversacional embebido en una web: cargando el grafo ONNX de 1,70 GB vía Transformers.js con WebGPU, el modelo atiende conversaciones directamente en el cliente, sin enviar datos a un servidor, lo que reduce latencia de red y mejora la privacidad.
- Chatbot de soporte con recuperación local: combinado con el diseño de retrieval y compuerta de confianza del modelo padre, puede responder sobre una base de conocimiento acotada y abstenerse cuando la confianza es baja.
- Demos interactivas y prototipos: permite publicar una demo funcional de un LLM en Hugging Face Spaces o en una página estática sin infraestructura de GPU en servidor.
- Aplicaciones offline-first o PWA: al ejecutarse en el navegador, encaja en aplicaciones que deben funcionar con conectividad intermitente una vez cacheado el modelo.
- Filtrado y reescritura de texto en cliente: tareas de resumen, reformulación o clasificación conversacional que se benefician de no exponer el contenido del usuario a terceros.
- Evaluación de pipelines de cuantización: sirve como referencia práctica para equipos que quieran replicar el flujo FP16 → q4f16 con MatMulNBits para sus propios modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que esta exportación no tiene mediciones propias de precisión ni de rendimiento en navegador, y remite a la evaluación del modelo padre (CTRL-2B), que no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX ocupa 1,70 GB; se recomienda al menos 2-3 GB de memoria de GPU disponible para la inferencia en navegador con WebGPU, aunque la cifra exacta no está publicada.
- GPU recomendadas: cualquier GPU con soporte WebGPU (integrada o dedicada). Para rendimiento fluido, GPU dedicadas tipo RTX 3060/4060 o superiores; el autor no publica recomendaciones específicas.
- ¿Cabe en GPU de consumo? Sí, por tamaño (2B en q4f16), aunque el rendimiento depende del soporte WebGPU del navegador y del dispositivo.
- Opciones de despliegue: Transformers.js (WebGPU) es el objetivo principal; el modelo padre podría ejecutarse con llama.cpp/vLLM, pero esta exportación ONNX está pensada para el navegador. La demo pública usa llama.cpp WASM con el hermano de 0,6B.
- Latencia y throughput: no disponibles para esta exportación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CTRL-2B-ONNX (este) | ~2B | no disponible | ONNX q4f16 | Apache 2.0 | Optimizado para Transformers.js/WebGPU |
| CTRL-2B (padre) | ~2B | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base con evaluación publicada |
| CTRL-0.6B (hermano) | ~0,6B | no disponible | llama.cpp WASM en demo | no disponible | Versión menor usada en la demo pública |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (por ejemplo, otros modelos de 2B exportados a ONNX para navegador) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No hay mediciones de precisión ni de rendimiento publicadas para esta exportación; la calidad heredada del modelo padre no está verificada en formato q4f16.
- La cuantización q4f16 puede degradar la calidad respecto al modelo en FP16, especialmente en tareas de razonamiento o generación de código.
- Idiomas soportados no documentados; no se puede garantizar un buen rendimiento en castellano.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinación inherente a un modelo de 2B; la compuerta de confianza del runtime padre mitiga pero no elimina este riesgo.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base MiniCPM5-2B y del tokenizer de terceros.
- El tamaño del grafo (1,70 GB) implica una descarga inicial considerable para usuarios web y requisitos de almacenamiento en caché.

## Enlaces

- Hugging Face: https://huggingface.co/expedient-ai/CTRL-2B-ONNX
- Modelo padre: https://huggingface.co/expedient-ai/CTRL-2B
- Evaluación del modelo padre: https://huggingface.co/expedient-ai/CTRL-2B#measured-results
- Descarga del grafo ONNX: https://huggingface.co/expedient-ai/CTRL-2B-ONNX/resolve/main/onnx/model_q4f16_v2_q4f16.onnx?download=true
- Archivos del repositorio: https://huggingface.co/expedient-ai/CTRL-2B-ONNX/tree/main
- Model card interactiva: https://huggingface.co/spaces/expedient-ai/ctrl-2b-info
- Demo en navegador (hermano 0.6B): https://huggingface.co/spaces/expedient-ai/ctrl-0.6b-demo
