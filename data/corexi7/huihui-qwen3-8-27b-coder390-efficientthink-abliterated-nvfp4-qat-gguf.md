# CoreXi7/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-NVFP4-QAT-GGUF

## Resumen

Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-NVFP4-QAT-GGUF es una cuantización en formato GGUF de un modelo derivado de la familia Qwen3.8 de Alibaba, con 27.320.698.688 parámetros totales. El modelo encadena varias transformaciones: una base Qwen3.8 27B, un ajuste fino orientado a código y visión por parte de nerkyor, una "abliteración" (eliminación de mecanismos de rechazo) realizada por huihui-ai, una cuantización NVFP4 con entrenamiento consciente de cuantización (QAT) de KatterMobile y, finalmente, la conversión a GGUF publicada por CoreXi7.

El resultado es un modelo multimodal image-text-to-text que combina generación de código, razonamiento con modo "thinking" y capacidad de lectura de imágenes, empaquetado para ejecutarse en Ollama y llama.cpp. Su principal singularidad es que aprovecha el formato NVFP4 de NVIDIA, que ofrece velocidades de inferencia notables en GPUs Blackwell (serie RTX 50), manteniendo una calidad cercana a la del modelo sin cuantizar.

Es relevante ahora porque permite desplegar localmente un modelo de 27B con visión y contexto largo en hardware de consumo de gama alta (RTX 5090), sin depender de infraestructura en la nube. La versión "abliterated" elimina los filtros de rechazo, lo que la hace atractiva para investigación sin restricciones, pero exige precaución en entornos de producción públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8), multimodal con proyector de visión |
| Parámetros totales | 27.320.698.688 (27,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta ~224.000 tokens en 32 GB de VRAM (según model card) |
| Tipos de cuantización | NVFP4 (≈4,5 bits por peso) para pesos del LM; Q8_0 para embeddings, salida y tensores MTP; BF16 para el proyector de visión |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LM: 16,9 GB; proyector de visión: 0,93 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3.8 27B, a la que se añade un proyector de visión (mmproj en BF16) que habilita la entrada de imágenes. La cadena de transformaciones incluye un ajuste fino para código y visión (nerkyor), una abliteración para eliminar rechazos (huihui-ai) y una cuantización NVFP4 con QAT (KatterMobile). El QAT entrena el modelo para tolerar la cuantización de 4 bits, lo que según la model card produce mejor calidad que una conversión a 4 bits convencional.

La cuantización NVFP4 es el formato de 4 bits de NVIDIA, con aproximadamente 4,5 bits por peso, y solo ofrece ventajas de velocidad en GPUs Blackwell. En esta build se conservan los pesos NVFP4 tal como los entrenó KatterMobile; únicamente los tensores de embedding, salida y MTP se almacenan en Q8_0, lo que da lugar al archivo de 16,9 GB. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" visible (EfficientThink).
- Generación y asistencia en programación (modelo afinado para código).
- Comprensión de imágenes mediante el proyector de visión (pipeline image-text-to-text).
- Conversación multi-turno (tag conversational).
- Soporte de contexto largo, hasta ~224k tokens en configuraciones con 32 GB de VRAM.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Comportamiento "uncensored": sigue instrucciones que el modelo base rechazaría.

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código en un entorno sin conexión, aprovechando su ajuste específico para código y su contexto largo para trabajar sobre repositorios completos.
- Análisis de capturas y diagramas: gracias al proyector de visión, puede interpretar imágenes de interfaces, diagramas de arquitectura o capturas de errores y traducirlas a explicaciones o código.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados.
- Prototipado rápido en RTX 5090: con 170-185 tokens/s en una 5090, es adecuado para iterar sobre prompts y flujos de agente con baja latencia.
- Procesamiento de documentación técnica extensa: su ventana de hasta ~224k tokens permite resumir o consultar manuales y especificaciones largas en una sola pasada.
- Automatización de tareas de refactorización: integrado vía Ollama o llama.cpp en scripts locales para transformar y migrar código entre versiones o lenguajes.
- Extracción de información de imágenes y texto combinados: útil para digitalizar tablas, facturas o formularios escaneados en pipelines internos (con capa de validación propia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es de throughput: aproximadamente 170-185 tokens/s en una RTX 5090 con todos los pesos en GPU (32 GB de VRAM).

## Requisitos de hardware

- VRAM estimada: ~32 GB para mantener todo el modelo en GPU (16,9 GB de LM + 0,93 GB de proyector + overhead de contexto); con 16 GB parte del modelo se desborda a CPU y la velocidad cae.
- GPU recomendadas: RTX 5090 o 5080 (Blackwell) para aprovechar NVFP4 a plena velocidad; en GPUs anteriores el modelo carga pero sin la aceleración NVFP4.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con contexto ampliable a ~224k; en RTX 5080 (16 GB) funciona con desbordamiento a CPU.
- Opciones de despliegue: Ollama (`ollama run victor4567890/qwen3.8-coder390-abliterated-nvfp4`) y llama.cpp; la versión NVFP4 original requiere vLLM.
- Latencia y throughput: ~170-185 tokens/s en RTX 5090 según la model card; no se proporcionan datos para otras GPUs.
- Ajustes recomendados (Modelfile): temperatura 1.0, top_p 0.95, top_k 20, min_p 0; mantener el modo thinking visible en el cliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (CoreXi7 GGUF) | 27,3B | hasta ~224k | NVFP4 + Q8_0 + BF16 (GGUF) | Apache-2.0 | Optimizado para Blackwell; visión incluida; abliterated |
| KatterMobile/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-NVFP4-QAT | 27,3B | no disponible | NVFP4 (vLLM) | Apache-2.0 | Modelo base de esta build; requiere vLLM |
| Qwen3.8 27B base (Alibaba) | ~27B | no disponible | safetensors | no disponible | Modelo original sin abliterar ni cuantizar |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce los filtros de seguridad: el modelo puede producir contenido que el original rechazaría. No debe exponerse como API pública sin una capa de seguridad propia.
- Riesgo de alucinación inherente a los modelos de lenguaje; mayor en tareas de código y visión sin verificación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- La aceleración NVFP4 solo está disponible en GPUs Blackwell; en hardware anterior el rendimiento será inferior.
- En GPUs de 16 GB parte del modelo se descarga a CPU, con la consiguiente pérdida de velocidad.
- Aunque la licencia es Apache-2.0, la cadena de modelos intermedios conviene verificarla para uso comercial; la model card no detalla restricciones adicionales.
- El contexto de ~224k depende de disponer de 32 GB de VRAM; con menos memoria habrá que reducirlo.
- Modelo con pocas descargas (844) y un solo "like" en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/CoreXi7/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-NVFP4-QAT-GGUF
- Modelo base (KatterMobile): https://huggingface.co/KatterMobile/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-NVFP4-QAT
- Ko-fi de KatterMobile (mencionado en la model card): https://ko-fi.com/kattermobile
