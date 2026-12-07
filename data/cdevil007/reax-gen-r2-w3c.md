# cDevil007/reax-gen-r2-w3c

## Resumen

reax-gen-r2-w3c es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario cDevil007 y publicado en Hugging Face bajo licencia Apache 2.0. El modelo se construye sobre la arquitectura gemma4 (etiqueta declarada en el repositorio) y cuenta con 31.273.088.876 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de aproximadamente 31 mil millones de parametros. Su pipeline declarado es image-text-to-text, por lo que esta disenado para recibir imagenes y texto y generar respuestas conversacionales.

El modelo esta asociado a dos etiquetas que orientan su proposito: "reax" y "bittensor-sn92", lo que sugiere que forma parte del ecosistema de la subnet 92 de Bittensor, una red descentralizada de mineros y validadores orientada a tareas de IA. El nombre "reax-gen-r2-w3c" apunta a una generacion ("gen") dentro de una familia de modelos reax, probablemente un checkpoint intermedio o de ronda ("r2") destinado a evaluacion en dicha subnet.

La relevancia de esta ficha es limitada por la escasez de documentacion publica: el repositorio no incluye model card con detalles de entrenamiento, benchmarks ni idiomas soportados, y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face. Aun asi, sus 31.273 millones de parametros y su naturaleza multimodal lo convierten en un modelo de interes para quienes trabajan en el ecosistema Bittensor o en tareas de vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (segun etiqueta del repositorio); transformer multimodal image-text-to-text |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible unicamente permite afirmar que el modelo pertenece a la familia gemma4 y que su pipeline es image-text-to-text, lo que implica un transformer multimodal con un codificador de vision acoplado a un decodificador de lenguaje. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

Las etiquetas "reax" y "bittensor-sn92" sugieren que el entrenamiento o el ajuste fino se realizo en el contexto de la subnet 92 de Bittensor, probablemente mediante un proceso competitivo de mineros que optimizan el modelo frente a un conjunto de evaluaciones definido por los validadores de la red. No obstante, esta es una inferencia a partir de las etiquetas y no un dato confirmado en la model card.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Procesamiento conjunto de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos con soporte de entrada visual.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue mediante la infraestructura de inferencia de Hugging Face.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en catalogo: el modelo puede recibir una imagen de producto y generar una descripcion textual en espanol o en el idioma que se le indique, aprovechando su pipeline image-text-to-text para tareas de e-commerce y accesibilidad.
- Asistente conversacional con soporte visual: integrado en un chat, puede responder preguntas sobre capturas de pantalla, fotografias o diagramas en conversaciones multi-turno, util para soporte tecnico remoto.
- Analisis de documentos escaneados: al combinar vision y lenguaje, puede extraer y resumir informacion de facturas, formularios o tickets en un flujo de digitalizacion.
- Evaluacion en subnets de Bittensor: dado su etiquetado "bittensor-sn92", puede desplegarse como modelo candidato en la subnet 92 para que los validadores lo puntuen frente a las tareas definidas por la red.
- Prototipado de aplicaciones vision-lenguaje: al estar en formato transformers y safetensors, se puede cargar con la libreria transformers para experimentar con pipelines de image-text-to-text en entornos de investigacion.
- Moderacion de contenido visual: puede analizar imagenes enviadas por usuarios y generar una evaluacion textual que alimente un sistema de moderacion, siempre que se valide su calidad con datos propios.
- Generacion de subtitulos y descripciones para accesibilidad: util para enriquecer contenido audiovisual con descripciones textuales generadas a partir de fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31.273 millones de parametros, en precision completa (FP16/BF16) se requieren aproximadamente 62 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 31-35 GB; en 4 bits, alrededor de 16-20 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16 sin cuantizar; A100 40 GB o L40S 48 GB para cuantizacion de 8 bits; RTX 4090 24 GB o RTX 3090 24 GB para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion agresiva (4 bits) en GPUs de 24 GB como RTX 4090 o RTX 3090; en FP16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles de Hugging Face; para cuantizacion seria necesario generar pesos GGUF/AWQ/GPTQ propios, ya que no se listan variantes. vLLM, llama.cpp, Ollama y TGI son opciones tecnicas viables una vez convertidos los pesos, pero no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reax-gen-r2-w3c | 31.273 M | no disponible | image-text-to-text | apache-2.0 | gated en Hugging Face |
| Gemma 3 27B (referencia de la familia) | 27.000 M aprox. | no disponible en esta ficha | text (variantes multimodales en la familia) | Gemma license | publica |
| Qwen2.5-VL 32B (referencia de tamano similar) | 32.000 M aprox. | no disponible en esta ficha | image-text-to-text | Apache 2.0 | publica |
| Llama 3.2 Vision 11B | 11.000 M aprox. | no disponible en esta ficha | image-text-to-text | Llama license | publica |

Nota: los datos de los modelos comparativos se ofrecen como referencia de categoria y no proceden de la informacion proporcionada; no se dispone de resultados de benchmarks del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Ausencia de model card: no hay informacion publica sobre datos de entrenamiento, sesgos, idiomas ni evaluaciones, lo que impide auditar el modelo.
- Riesgo de alucinacion: sin benchmarks publicados, no se puede estimar la fiabilidad de las respuestas generadas ni la fidelidad en tareas de descripcion visual.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible identificar sesgos de genero, raza, idioma o cultura.
- Limitaciones de contexto e idioma: no disponible; se desconoce la ventana de contexto efectiva y los idiomas realmente soportados.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el origen de los datos y del entrenamiento traslada al usuario la responsabilidad de validar el cumplimiento normativo.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; no se recomienda para produccion sin una evaluacion propia.
- Etiquetas de razonamiento: la model card no documenta el uso de etiquetas think; no se debe asumir su presencia.

## Enlaces

- Hugging Face: https://huggingface.co/cDevil007/reax-gen-r2-w3c
- Bittensor (red): https://bittensor.com
- Subnet 92 de Bittensor: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
