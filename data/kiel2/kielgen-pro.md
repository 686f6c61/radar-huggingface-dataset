# kiel2/KielGen-Pro

## Resumen

KielGen-Pro (publicado en la model card como Kiel-2.1-Omni) es un modelo multimodal de 2.089.297.547 parámetros derivado de `deepseek-ai/Janus-Pro-1B` mediante fine-tuning con LoRA fusionado sobre un currículo propio. Su propuesta es doble: generación de imágenes a partir de texto y comprensión visual conversacional (image understanding/chat), todo dentro de una única arquitectura de causal LM multimodal.

El modelo se distribuye en `transformers` con pesos en `safetensors`, en variantes de 16 bits y 4 bits (nf4 con doble cuantización), y se carga a través de las clases `MultiModalityCausalLM` y `VLChatProcessor` del paquete `janus`. La licencia es Apache 2.0 y el repositorio ocupa 49,7 GB, lo que refleja la presencia de múltiples checkpoints y artefactos además de los pesos principales.

Su relevancia práctica es limitada pero concreta: ofrece un punto de partida pequeño (≈2.100 millones de parámetros) para experimentar con pipelines multimodales texto-imagen e imagen-texto en GPUs de consumo, con API compatible con endpoints y soporte de cuantización de 4 bits para reducir huella de memoria. No obstante, la información pública disponible es escasa: no hay datos de entrenamiento, benchmarks ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal causal (derivada de Janus-Pro-1B), con codificador visual y decodificador de tokens de imagen |
| Parametros totales | 2.089.297.547 (≈2,09 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16-bit (float16) y 4-bit (BitsAndBytes nf4 con doble cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño 49,7 GB, 181 descargas, 1 like, creado el 2026-08-31 y actualizado el 2026-12-17. Pipeline declarado: `text-generation`. Etiquetas relevantes: `multi_modality`, `multimodal`, `lora-merged`, `4-bit`, `16-bit`, `image-understanding`, `image-generation`, `kiel-branded`, `endpoints_compatible`.

## Arquitectura y entrenamiento

La arquitectura hereda el diseño de Janus-Pro-1B: un modelo de lenguaje causal que actúa como columna vertebral y que se combina con un codificador visual para la comprensión de imágenes y con un mecanismo de generación autoregresiva de tokens visuales para la síntesis de imágenes. La model card indica que el modelo es "fully merged", es decir, que los adaptadores LoRA empleados durante el ajuste se han fusionado en los pesos base, de modo que la inferencia no requiere cargar adaptadores adicionales.

El entrenamiento se describe únicamente como un "custom curriculum" de fine-tuning sobre Janus-Pro-1B. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá de la fusión de LoRA y de la disponibilidad de checkpoints cuantizados a 4 bits. La carga se realiza con `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio.

## Capacidades

- Generación de texto conversacional en formato multi-turno con roles `<|User|>` y `<|Assistant|>`.
- Comprensión de imágenes: descripción de escenas, estilo arquitectónico, iluminación y otros atributos visuales a partir de una imagen de entrada.
- Generación de imágenes texto-a-imagen mediante decodificación autoregresiva de tokens visuales.
- Procesamiento multimodal conjunto: la misma conversación puede incluir una imagen y una consulta textual.
- Compatibilidad con la infraestructura de `transformers` y con endpoints (etiqueta `endpoints_compatible`).
- Cuantización a 4 bits integrada mediante `BitsAndBytesConfig` para despliegue con memoria reducida.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido, audio ni otras modalidades.

## Casos de uso

- Descripción automática de imágenes para catálogos de producto: el modelo recibe una fotografía y una consulta textual y devuelve una descripción detallada; es adecuado por su tamaño reducido y su capacidad de image understanding sin necesidad de GPUs de datacenter.
- Generación de ilustraciones y conceptos visuales en prototipado de diseño: permite crear imágenes a partir de prompts textuales en un flujo local, útil para iterar ideas antes de encargar arte final.
- Asistentes conversacionales con entrada visual: integración en chats que reciben una imagen del usuario y responden preguntas sobre ella, aprovechando el formato multi-turno del procesador.
- Enriquecimiento de datasets: generación masiva de descripciones textuales de imágenes para construir corpus de entrenamiento o etiquetado débil.
- Pruebas de concepto de pipelines multimodales en investigación: al ser un modelo de ~2,1 B con licencia Apache 2.0, sirve como banco de pruebas para evaluar técnicas de cuantización, prompts y decodificación antes de escalar a modelos mayores.
- Generación de imágenes en entornos con recursos limitados: la variante 4-bit permite ejecutar el pipeline en GPUs de consumo, adecuado para demos locales o entornos educativos.
- Moderación y análisis visual asistido: revisión de imágenes con preguntas guiadas para detectar elementos concretos, siempre con supervisión humana dada la falta de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 4,2 GB solo para pesos (2,09 B × 2 bytes), más overhead de activaciones, caché KV y el codificador visual; en la práctica se recomienda reservar entre 6 y 8 GB.
- VRAM estimada en 4 bits (nf4 con doble cuantización): aproximadamente 1,1-1,3 GB para pesos, con overhead adicional; cabe cómodamente en GPUs de 8 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 y H100 para 16 bits con margen amplio; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para 4 bits.
- Cabe en GPU de consumo: sí, en 4 bits en tarjetas de 8 GB o más; en 16 bits en tarjetas de 8-12 GB según el tamaño de las imágenes procesadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía `janus`), `BitsAndBytesConfig` para 4 bits y endpoints compatibles. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación de imágenes es autoregresiva token a token, por lo que es previsiblemente más lenta que la generación de texto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KielGen-Pro (Kiel-2.1-Omni) | ≈2,09 B | No disponible | Texto, imagen (entrada y salida) | Apache 2.0 | Hugging Face, 181 descargas |
| deepseek-ai/Janus-Pro-1B | ≈1 B (modelo base) | No disponible en esta ficha | Texto, imagen (entrada y salida) | No disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es con su modelo base, Janus-Pro-1B, del que hereda arquitectura y capacidades; KielGen-Pro añade el ajuste con currículo propio y la fusión de LoRA. No se dispone de datos de rendimiento comparado con otros modelos multimodales de tamaño similar.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en generación de texto, comprensión visual ni generación de imágenes.
- Idiomas no declarados: se desconoce si el modelo está optimizado para castellano u otros idiomas distintos del inglés.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones largas o documentos extensos.
- Riesgo de alucinación: al ser un fine-tuning de un modelo de 1 B de parámetros base, la fidelidad factual en descripciones visuales y texto generado puede ser limitada; se recomienda validación humana.
- Requiere `trust_remote_code=True`: la carga ejecuta código del repositorio, lo que implica revisar el código antes de usarlo en producción.
- Repositorio de 49,7 GB: la descarga completa es pesada; conviene descargar solo los archivos necesarios.
- Sin información sobre sesgos: no hay evaluación de sesgos demográficos, culturales o visuales.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no obstante, el modelo base Janus-Pro-1B tiene su propia licencia que debe verificarse por separado.
- Modelo con muy poca tracción (181 descargas, 1 like) y sin comunidad documentada: el soporte y la evolución futura son inciertos.
- La generación de imágenes es autoregresiva y puede presentar artefactos; no se documenta resolución nativa ni número de pasos recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/KielGen-Pro
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-1B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
