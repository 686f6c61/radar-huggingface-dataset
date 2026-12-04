# inference4j/qwen3-vl-2b-instruct

## Resumen

Qwen3-VL-2B-Instruct es un modelo vision-lenguaje de 2.000 millones de parametros desarrollado por el equipo Qwen de Alibaba Cloud. Combina un codificador visual ViT con DeepStack y un decodificador Qwen3 de 28 capas para resolver tareas de imagen-a-texto: descripcion de imagenes, respuesta a preguntas visuales y lectura de texto en imagenes (OCR). Esta ficha concreta corresponde a una exportacion ONNX cuantizada a INT4 publicada por inference4j, un espejo del repositorio de onnx-community preparado para onnxruntime-genai y optimizado para inferencia en CPU.

El modelo original esta pensado para despliegues donde no hay GPU disponible o donde el coste de GPU es prohibitivo: al estar cuantizado a INT4 con bloques de 32 y empaquetado en formato onnxruntime-genai, el repositorio ocupa 1,4 GB y puede ejecutarse en portatiles y servidores sin acelerador. La unica modificacion respecto al export original es el presupuesto de pixeles de imagen (`max_pixels` reducido de 12.845.056 a 1.310.720), que limita el coste en tokens visuales a unos 1.280 por imagen y evita que una foto de 12 MP consuma cerca de 11.750 tokens de prefill.

Es relevante ahora porque demuestra que un VLM de 2B puede servirse en CPU con latencias razonables para tareas de extraccion de texto y Q&A visual, y porque la licencia Apache 2.0 permite uso comercial sin restricciones adicionales. La libreria inference4j, una biblioteca de inferencia solo para Java, lo integra como fuente de modelo preconfigurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL: codificador ViT con DeepStack + decodificador Qwen3 de 28 capas |
| Parametros totales | 2.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona un `max_length` de 4.096 tokens como referencia de configuracion) |
| Tipos de cuantizacion | INT4 RTN block-32 (solo decodificador de texto); el resto del grafo en ONNX con datos externos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (3 modelos: `vision.onnx`, `embedding.onnx`, `text.onnx`, cada uno con datos externos) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL: un codificador visual ViT con mecanismo DeepStack que fusiona caracteristicas visuales en varias profundidades del decodificador, acoplado a un transformer decoder Qwen3 de 28 capas. La exportacion ONNX separa el grafo en tres componentes (`vision.onnx`, `embedding.onnx`, `text.onnx`) para permitir la ejecucion secuencial en onnxruntime-genai con el tipo de modelo `qwen3_vl`. La cuantizacion aplicada es INT4 RTN (round-to-nearest) con bloques de 32 elementos, exclusivamente sobre el decodificador de texto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; Qwen no publica los datos de entrenamiento de Qwen3-VL. La unica innovacion documentada en esta ficha es el ajuste del presupuesto de pixeles: el procesador redimensiona la imagen con `smart_resize` para que alto y ancho sean multiplos de 32 y el area quede entre `min_pixels` (3.136) y `max_pixels` (1.310.720), de modo que cada imagen cuesta como maximo `(H/32)*(W/32)` ≈ 1.280 tokens visuales. El prompt debe contener exactamente un par de etiquetas vision start/end por imagen, y la generacion se detiene en los tokens 151645 (`<|im_end|>`) o 151643 (`<|endoftext|>`).

## Capacidades

- Generacion de texto a partir de una imagen y un prompt (image-to-text).
- Descripcion de imagenes y respuesta a preguntas visuales de un solo turno.
- Lectura de texto en imagenes (OCR): extraccion de importes, direcciones, campos de formularios y recibos.
- Procesamiento de una unica imagen por peticion, con expansion de un token `<|image_pad|>` por cada bloque de 32x32 pixeles de la imagen redimensionada.
- Decodificacion greedy determinista por defecto en inference4j (temperatura 0.0); con temperatura superior a 0 se activa muestreo (por defecto `do_sample: true`, `temperature: 0.7`, `top_k: 20`, `top_p: 0.8` en `genai_config.json`).
- Soporte de plantilla de chat con un unico turno de usuario y sin system prompt en la configuracion preestablecida.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision multiple (varias imagenes), audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de recibos y facturas: enviar la foto del ticket con el prompt "What is the total amount?" y extraer el importe mediante OCR visual; el presupuesto de 1.280 tokens por imagen mantiene el prefill en CPU en tiempos manejables.
- Extraccion de campos de formularios escaneados: lectura de nombres, fechas y numeros de identificacion en documentos administrativos, adecuado por la licencia Apache 2.0 para integrarse en flujos internos sin coste de licencia.
- Accesibilidad para personas con discapacidad visual: descripcion de imagenes en aplicaciones de escritorio Java mediante la API `VisionLanguageModel` de inference4j, sin necesidad de GPU.
- Clasificacion y triaje de imagenes en servidores sin acelerador: procesamiento por lotes en CPU de capturas, fotos de producto o imagenes de tickets para enrutarlas a un sistema posterior.
- Asistente de escritorio integrado en aplicaciones Java: responder preguntas sobre capturas de pantalla o diagramas dentro de una herramienta ofimatica, aprovechando el empaquetado ONNX y la libreria de inferencia nativa.
- Verificacion de contenido en pipelines de CI: comprobar que capturas de pruebas automatizadas contienen los elementos esperados mediante Q&A visual, con decodificacion greedy determinista para resultados reproducibles.
- Prototipado rapido de productos multimodales: validar la viabilidad de una funcion de vision antes de invertir en GPU, gracias al tamano de 1,4 GB del repositorio y a la ejecucion en portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el objetivo principal (CPU); para ejecucion en GPU seria necesario convertir los pesos ONNX o usar el modelo original en PyTorch, no disponible en esta ficha.
- El repositorio ocupa 1,4 GB en disco, lo que sugiere un consumo de RAM del orden de 2 a 4 GB durante la inferencia en CPU (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible; el modelo esta optimizado explicitamente para CPU.
- Cabe en cualquier equipo consumer con CPU moderna y al menos 4 GB de RAM libre; no requiere GPU dedicada.
- Opciones de despliegue: onnxruntime-genai (formato nativo del repositorio) e inference4j (biblioteca Java con `ModelSources.qwen3Vl2B()`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte que el prefill en CPU de una imagen de 12 MP con el presupuesto original "takes minutes", lo que justifica la reduccion a 1.310.720 pixeles maximos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct (esta ficha, ONNX INT4) | 2B | no disponible | ONNX + onnxruntime-genai | Apache 2.0 | Hugging Face (inference4j) |
| Qwen3-VL-2B-Instruct (original, PyTorch) | 2B | no disponible | safetensors | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-VL-2B-Instruct-ONNX (onnx-community) | 2B | no disponible | ONNX | sin declaracion de licencia propia | Hugging Face (onnx-community) |

No se dispone de datos de rendimiento comparado con otros VLM de 2B (como SmolVLM o PaliGemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al no publicarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos demograficos, culturales o geograficos.
- Riesgo de alucinacion: inherente a los modelos generativos; en tareas de OCR y extraccion de importes conviene validar la salida contra el texto reconocido, ya que el modelo puede inventar cifras o campos ausentes.
- Limite de una sola imagen por peticion: el prompt debe contener exactamente un par de etiquetas vision start/end; no se documenta soporte multi-imagen.
- Presupuesto de imagen reducido: `max_pixels` se ha bajado a 1.310.720 (frente a 12.845.056 del original), lo que degrada la legibilidad de texto pequeno en fotos de alta resolucion; para recuperar resolucion completa hay que sustituir `processor_config.json` y aumentar `maxLength`.
- Contexto limitado: la model card cita un `max_length` de 4.096 tokens como referencia; imagenes grandes con el presupuesto original superan esa ventana y provocan fallos o latencias de minutos.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue concreto sin evaluacion previa.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio ONNX de origen (onnx-community) no declara licencia propia; la licencia se hereda del modelo Qwen original.
- Decodificacion por defecto: `genai_config.json` mantiene `do_sample: true` con temperatura 0.7; en inference4j se fuerza temperatura 0.0 para obtener salida determinista, pero otros consumidores deben configurarlo explicitamente.
- Sin datos de benchmarks: no hay evidencia publicada en esta ficha sobre MMLU, OCRBench u otras metricas, por lo que la calidad debe validarse con un conjunto propio antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inference4j/qwen3-vl-2b-instruct
- Modelo original: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Export ONNX de origen: https://huggingface.co/onnx-community/Qwen3-VL-2B-Instruct-ONNX
- onnxruntime-genai: https://github.com/microsoft/onnxruntime-genai
- Libreria inference4j: https://github.com/inference4j/inference4j
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
