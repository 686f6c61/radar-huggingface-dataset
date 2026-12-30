# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K

## Resumen

LFM3-1.7B-Uncensored-GGUF-Q6_K es una cuantizacion en formato GGUF (tipo Q6_K) del modelo base LiquidAI/LFM3-1.7B, publicada por el usuario GCSA-AiLab el 16 de diciembre de 2026. El modelo original, desarrollado por Liquid AI, es un transformer de 1,73 mil millones de parametros disenado para agentes locales y aplicaciones especializadas con soporte de tool calling y salida estructurada.

La variante "Uncensored" ha sido modificada (presuntamente mediante tecnicas de abliteration, segun la etiqueta "abliterix") para reducir las tasas de rechazo del modelo original: segun la documentacion, el modelo BF16 de referencia rechazaba 15 de 100 prompts en un conjunto fijo de evaluacion. El repositorio contiene un unico archivo GGUF de aproximadamente 1,330 GiB, orientado a despliegue en el borde (edge deployment).

Es relevante porque permite ejecutar un modelo de 1,7B con ventana de contexto de 262.144 tokens en hardware de consumo mediante llama.cpp u otros runtimes compatibles con GGUF, aunque con las advertencias de seguridad y calidad asociadas a la modificacion del comportamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas con 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | Q6_K (unica variante en el repositorio) |
| Idiomas soportados | Zh, en (la model card del modelo original menciona 16 idiomas, pero los metadatos del repo declaran zh y en) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (archivo LFM3-Q6_K.gguf) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura hibrida de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atencion con ventana deslizante y 6 capas de atencion global, lo que reduce el coste computacional frente a un transformer de atencion completa manteniendo una ventana de contexto de 256K tokens. El entrenamiento del modelo original incluye datos para uso de herramientas (tool use) y generacion de salida estructurada, ademas de soporte multilingue (la model card original cita 16 idiomas; el repo declara zh y en).

La modificacion realizada por GCSA-AiLab reduce el comportamiento de rechazo: en el conjunto fijo de 100 prompts de Abliterix, el modelo BF16 original rechazaba 15. No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible. La evaluacion del export compara distribuciones de siguiente token en 100 prompts benignos con una divergencia KL media de aproximadamente 0,022028 respecto al original, metrica que no mide diferencias en respuestas completas ni capacidades retenidas.

## Capacidades

- Generacion de texto conversacional en zh y en.
- Tool calling y function calling: el modelo original se entreno para extraer campos de conversaciones y generar argumentos compatibles con definiciones de funciones.
- Salida estructurada (JSON) para extraccion de datos, como se muestra en el prompt de ejemplo de la model card (extraccion de propietario, tarea y fecha limite).
- Razonamiento acotado y tareas de un solo paso; la model card advierte que puede tener dificultades con razonamiento multi-paso complejo o codigo autonomo.
- Ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Capacidad multilingue limitada segun metadatos (zh, en), aunque el modelo original cita 16 idiomas.
- No se mencionan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Extraccion estructurada de informacion: parsear conversaciones o documentos y devolver JSON con campos concretos (propietario, tarea, fecha limite), aprovechando el entrenamiento en salida estructurada y el ejemplo incluido en la model card.
- Asistentes locales en el borde: ejecucion en portatiles o dispositivos con GGUF y llama.cpp, con memoria reducida gracias a la cuantizacion Q6_K y la arquitectura hibrida de convoluciones y atencion ventana.
- Clasificacion y enrutado de intenciones en pipelines de agentes pequenos: usar tool calling para seleccionar funciones o extraer parametros de entrada antes de invocar servicios externos.
- Prototipado de agentes con contexto largo: la ventana de 256K permite pasar documentos extensos o historiales largos, aunque en la practica la memoria limita el contexto usable en hardware de consumo.
- Investigacion sobre comportamiento de rechazo: comparar tasas de rechazo y divergencia KL frente al modelo BF16 original en entornos controlados, con fines de estudio de alineacion y abliteration.
- Generacion de texto de dominio especifico tras fine-tuning: adaptar el modelo a terminologia y formatos propios para tareas acotadas de redaccion o resumen.
- Evaluacion de cuantizaciones en entornos de desarrollo: medir degradacion de calidad de Q6_K frente a BF16 en tareas de extraccion y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa aproximadamente 1,330 GiB en disco; el consumo en memoria depende del runtime y de la longitud de contexto. Para contexto moderado, cabe en GPUs de consumo con 4-8 GB de VRAM; con contexto muy largo (hasta 256K), la memoria de la cache KV crece significativamente y puede requerir 16 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para contexto corto; A100 o H100 para contextos de cientos de miles de tokens o despliegue en servidor.
- Cabe en consumer GPU: si, en GPUs de 4-8 GB para contexto moderado.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio; la model card advierte de usar un runtime con soporte explicito para LFM3. Se desconoce si vLLM o TGI soportan esta arquitectura hibrida en GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-Q6_K | 1,73B | 256K | lfm-open-license-v1.0 | GGUF Q6_K |
| LiquidAI/LFM3-1.7B (original) | 1,73B | 256K | lfm-open-license-v1.0 | Pesos BF16 y otros |
| No disponible | - | - | - | - |

No se dispone de datos comparativos de rendimiento con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido significativamente; puede generar contenido sensible, controvertido o inapropiado. La model card recomienda revision manual de las salidas.
- El modelo no es adecuado para audiencias publicas, menores ni aplicaciones que requieran alta seguridad.
- La evaluacion de divergencia (KL media de 0,022028 en 100 prompts) no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida.
- La model card advierte de que este modelo pequeno es adecuado para tareas acotadas y puede fallar en razonamiento multi-paso complejo o programacion autonoma.
- Los idiomas declarados en los metadatos son zh y en; el soporte para otros idiomas del modelo original no esta verificado en esta cuantizacion.
- La licencia lfm-open-license-v1.0 impone condiciones de uso y atribucion; es necesario revisar los terminos para uso comercial.
- No se garantiza la correccion de la cuantizacion Q6_K respecto al BF16 original en todas las tareas; la propia model card recomienda verificar el export en las tareas propias.
- Uso recomendado solo en investigacion, pruebas o entornos controlados; no en produccion o aplicaciones comerciales de cara al publico sin revision previa.

## Enlaces

- https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K
- https://huggingface.co/LiquidAI/LFM3-1.7B
- https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/LICENSE
- https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/LFM3-Q6_K.gguf
- https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
