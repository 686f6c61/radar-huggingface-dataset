# Ashish-Ranjan/s1x-qwen35-9b-v2

## Resumen

s1x-qwen35-9b-v2 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-9B orientado a una tarea muy concreta: la extraccion estructurada de informacion en formato JSON. Dado un contexto (hilo de correo, documento pasado por OCR o transcripcion de llamada), una pregunta y un JSON Schema, el modelo devuelve un unico objeto JSON que cumple el esquema, sin texto de razonamiento. Lo desarrolla el usuario Ashish-Ranjan y se publica bajo licencia Apache 2.0.

El modelo parte del checkpoint Qwen3.5-9B en su variante solo texto: se han eliminado la torre de vision y la cabeza MTP, quedando una arquitectura Qwen3_5ForCausalLM de 8.953.803.264 parametros (8,95B) en precisión bf16 y con una ventana de contexto de 262.144 tokens. El ajuste se realizo con LoRA sobre todas las capas lineales del decodificador y posteriormente se fusiono en los pesos.

Su relevancia es practica: se trata de un modelo especializado en "System-1 extraction", es decir, extraccion directa sin cadena de razonamiento, pensado para integrarse en pipelines de produccion con vLLM y salidas JSON garantizadas por el esquema. No obstante, el repositorio no registra descargas ni interacciones y la informacion publica disponible es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), con proyecciones Gated DeltaNet en el decodificador |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-9B en version solo texto. Respecto al checkpoint original se eliminan la torre de vision y la cabeza MTP (multi-token prediction), de modo que la arquitectura resultante es Qwen3_5ForCausalLM. El decodificador incorpora proyecciones Gated DeltaNet ademas de la atencion y las MLP habituales. La ventana de contexto se mantiene en 262.144 tokens y los pesos se publican en bf16.

El entrenamiento consistio en un ajuste LoRA con r=64, alpha=128 y dropout 0 aplicado a todas las capas lineales del decodificador (atencion, proyecciones Gated DeltaNet y MLP), que despues se fusiono en los pesos. Se uso AdamW con learning rate 1e-4, decaimiento coseno, 3% de warmup, tamano de batch efectivo 16 y 2 epocas, calculando la perdida unicamente sobre los tokens de la respuesta. Los datos de entrenamiento son registros generados programaticamente con etiquetas calculadas de forma exacta (facturas GST, extractos bancarios y de tarjeta de credito, ordenes de compra, nominas, notas de credito, hilos de pedidos por correo y transcripciones de llamadas de pedido y soporte), ademas del conjunto de practica publico. Segun el autor, no se emplearon datos de SOB.

## Capacidades

- Extraccion estructurada: genera un unico objeto JSON que cumple un JSON Schema dado a partir de un contexto y una pregunta.
- Salida sin razonamiento: no emite texto de razonamiento ni etiquetas think; responde directamente con el JSON.
- Procesamiento de contextos largos: admite hasta 262.144 tokens, adecuado para hilos de correo, documentos OCR y transcripciones extensas.
- Extraccion sobre documentos de negocio: facturas, extractos bancarios, ordenes de compra, nominas, notas de credito y transcripciones de llamadas.
- Integracion con salidas estructuradas en vLLM mediante StructuredOutputsParams.
- Plantilla de chat incluida que desactiva el modo thinking por defecto.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (la torre de vision se elimino en este ajuste).

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto OCR de una factura y un esquema con campos como numero, fecha, importes e impuestos, y devuelve el JSON rellenado, lo que permite alimentar sistemas contables sin parseo manual.
- Procesamiento de extractos bancarios: a partir de un extracto en texto, se le pide un array de transacciones conforme a un esquema y se obtiene la estructura lista para conciliacion.
- Tramitacion de pedidos por correo: con un hilo de correo como contexto, extrae los datos del pedido (referencias, cantidades, direccion) en un objeto JSON que se inyecta en el ERP.
- Analisis de transcripciones de llamadas de soporte: convierte la transcripcion en campos estructurados (motivo, resolucion, sentimiento) usando un esquema definido por el equipo.
- Automatizacion de nominas y notas de credito: extrae los campos clave de estos documentos para su validacion automatizada en pipelines financieros.
- Enriquecimiento de pipelines RAG: como paso final de extraccion, transforma fragmentos recuperados en registros JSON validados por esquema antes de persistirlos.
- Integracion en produccion con vLLM: el uso de salidas estructuradas garantiza que la respuesta cumpla el esquema, lo que reduce la necesidad de post-procesado y validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos, mas memoria para KV cache y overhead; en la practica se recomienda al menos 24 GB para contextos moderados.
- Contexto largo: con 262.144 tokens de ventana, la KV cache puede crecer de forma significativa; conviene limitar max_model_len segun el caso (el ejemplo de la model card usa 32.768).
- GPU recomendadas: A100 (40/80 GB) o H100 para contextos largos y alto throughput; RTX 4090 (24 GB) puede ser suficiente en bf16 con contextos reducidos.
- GPU de consumo: cabe en RTX 4090 y en tarjetas con 24 GB o mas en bf16; para GPUs con menos VRAM seria necesaria cuantizacion, que no esta documentada en el repositorio.
- Opciones de despliegue: vLLM es el metodo documentado por el autor, con StructuredOutputsParams para forzar el JSON Schema. Otros motores (llama.cpp, Ollama, TGI) no se mencionan y requeririan conversion de pesos no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1x-qwen35-9b-v2 | 8,95B | 262.144 | Extraccion JSON estructurada | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | Modelo generalista multimodal | no disponible | Hugging Face |
| Otros modelos de extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas especificas de extraccion estructurada no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el modelo base Qwen3.5-9B, del que este ajuste hereda arquitectura y contexto pero del que se diferencia por la eliminacion de vision y MTP y por la especializacion en salida JSON.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta disenado para extraccion JSON; su rendimiento en generacion libre, razonamiento abierto o codigo no esta documentado y probablemente sea inferior al del modelo base.
- Idioma: los metadatos solo declaran ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Datos sinteticos: el entrenamiento se basa en registros generados programaticamente, lo que puede reducir la robustez ante documentos reales con ruido, formatos atipicos o errores OCR.
- Riesgo de alucinacion: aunque la salida este restringida por esquema, el modelo puede rellenar campos con valores incorrectos si el contexto es ambiguo o incompleto; se recomienda validacion posterior.
- Sin benchmarks publicos: no hay evaluaciones que permitan estimar su calidad frente a alternativas.
- Cuantizaciones no documentadas: no hay versiones GGUF ni cuantizadas, lo que limita el despliegue en hardware modesto.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-9B conviene revisar las condiciones del modelo base.
- Madurez: el repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish-Ranjan/s1x-qwen35-9b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentacion de vLLM (salidas estructuradas): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
