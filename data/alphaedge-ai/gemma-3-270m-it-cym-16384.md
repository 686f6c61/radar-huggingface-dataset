# alphaedge-ai/gemma-3-270m-it-cym-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-cym-16384` es una variante podada (*trimmed*) del modelo instructivo `google/gemma-3-270m-it` de Google, especializada en galés (`cy`) mediante la reducción del vocabulario del tokenizador de 262.144 a 16.384 tokens. El resultado es un modelo un 58,67 % más pequeño en parámetros (110.811.776 frente a 268.098.176) y con un 93,75 % menos de entradas en el vocabulario, manteniendo la arquitectura original de Gemma 3.

La poda se realizó con el método *trimming* descrito por Loïck Bourdois en el blog de Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar qué tokens del vocabulario son relevantes para el galés. El modelo conserva la naturaleza conversacional (`-it`) del original y está pensado para despliegues con huella de memoria muy reducida en entornos de habla galesa.

Es relevante porque demuestra una técnica de compresión agresiva aplicable a modelos pequeños: en lugar de cuantizar pesos, se eliminan dimensiones del vocabulario y de las matrices de embeddings, lo que reduce el tamaño del repositorio a unos 0,2 GB y facilita la inferencia en hardware muy limitado, a costa de perder cobertura multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 110.811.776 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | Gales (`cy`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3, un transformer decoder-only con atención por ventana deslizante y RoPE, tal como se describe en el informe técnico de Gemma 3 (arXiv:2503.19786). No se ha reentrenado desde cero: se parte de `google/gemma-3-270m-it` y se aplica una poda del vocabulario y de las matrices de embeddings asociadas, pasando de 262.144 a 16.384 tokens.

El proceso de selección de tokens se basa en el análisis de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`, orientado al galés. Como consecuencia, los tokens poco frecuentes en galés se eliminan del vocabulario, y las filas correspondientes de la matriz de embeddings y de la capa de salida se descartan, lo que explica la reducción del 58,67 % en parámetros. No se dispone de información sobre ajuste adicional, RLHF o DPO tras la poda.

## Capacidades

- Generación de texto conversacional en galés, con plantilla de chat (`apply_chat_template`) heredada de la variante instructiva.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 110,8 M de parámetros.
- Generación de código y matemáticas muy limitada, dado el tamaño y la especialización lingüística.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: restringidas al galés; el autor advierte que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de texto en galés en dispositivos con poca memoria: el modelo ocupa unos 0,2 GB en safetensors y puede cargarse en CPU o GPU de gama baja para tareas de redacción y resumen en galés.
- Chatbot conversacional en galés para sitios web o aplicaciones locales: usa la plantilla de chat de la variante `-it` y una ventana de contexto suficiente para diálogos multi-turno (longitud exacta no disponible).
- Completado de texto y asistencia de escritura en galés: útil para autocompletar frases o sugerir continuaciones en herramientas de edición, gracias a su vocabulario especializado.
- Prototipado e investigación sobre trimming: sirve como caso de estudio reproducible para evaluar el impacto de reducir el vocabulario de un modelo pequeño.
- Clasificación y etiquetado ligero de textos en galés: puede usarse como base para fine-tuning en tareas de clasificación con recursos muy limitados.
- Despliegue en entornos embebidos o edge: su tamaño reducido permite inferencia en Raspberry Pi o GPUs integradas para tareas de generación de texto en galés.
- Educación y experimentación: adecuado para prácticas de fine-tuning y evaluación de modelos pequeños en un idioma de recursos limitados como el galés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp16/bf16 (110,8 M de parámetros); menos de 0,5 GB con cuantización de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso GPUs integradas; también cabe en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y en CPU.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `endpoints_compatible`), y previsiblemente llama.cpp/Ollama tras conversión a GGUF (no confirmado en la información proporcionada).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-cym-16384` | 110,8 M | 16.384 | No disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-270m-it` | 268,1 M | 262.144 | No disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos podados de Gemma 3 (por ejemplo, variantes por idioma) | Variable | Variable | No disponible | Gemma Terms of Use | Hugging Face |

La comparativa principal es con el modelo base: el podado reduce parámetros un 58,67 % y vocabulario un 93,75 %, a cambio de perder cobertura multilingüe y mantener el rendimiento esperado solo en galés.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del galés: los tokens eliminados del vocabulario afectan a la tokenización de otras lenguas.
- Riesgo de alucinación elevado por el tamaño reducido (110,8 M de parámetros) y la falta de benchmarks publicados.
- Longitud de contexto no especificada en la información disponible; conviene verificarla antes de usarlo en producción.
- Licencia Gemma Terms of Use: restricciones específicas para uso comercial y obligaciones de atribución; el modelo no está afiliado ni respaldado por Google.
- Al ser una poda del vocabulario, puede producir tokens desconocidos o fragmentaciones inesperadas en textos con caracteres poco frecuentes.
- Solo 40 descargas y 0 likes en el momento de la consulta: ecosistema limitado y poca validación comunitaria.
- No se han publicado métricas de calidad ni comparativas con el modelo original en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-cym-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Conjunto de datos: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe técnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
