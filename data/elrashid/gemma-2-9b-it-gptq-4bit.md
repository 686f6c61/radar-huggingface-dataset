# elrashid/gemma-2-9b-it-GPTQ-4bit

## Resumen

Gemma 2 9B IT GPTQ 4-bit es una versión cuantizada del modelo instructivo `google/gemma-2-9b-it` de Google DeepMind, publicada por el usuario elrashid. El modelo original es un transformer decoder-only de 9.241.705.984 parámetros (aproximadamente 9,2 mil millones), diseñado para generación de texto y conversación, y esta cuantización reduce el peso de los pesos a 4 bits mediante GPTQ para facilitar su despliegue en hardware con VRAM limitada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 2 en GPUs de consumo, manteniendo la licencia Gemma del modelo original. La cuantización se realizó con GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2, con un tamaño de grupo de 128 y calibración sobre el dataset `allenai/c4` en una revisión concreta.

No se dispone de información adicional sobre el pipeline, los idiomas soportados ni resultados de benchmarks en la documentación proporcionada. El repositorio tiene 12,4 GB y, en el momento de la consulta, acumula 19 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base google/gemma-2-9b-it) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ 4-bit, group size 128 |
| Idiomas soportados | No disponible |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | safetensors (cuantizado GPTQ) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-2-9b-it` es un transformer decoder-only de aproximadamente 9,2 mil millones de parámetros, afinado para instrucciones (IT). Esta ficha corresponde exclusivamente al proceso de cuantización: no se ha reentrenado ni modificado la arquitectura, sino que se han convertido los pesos a 4 bits mediante GPTQ con tamaño de grupo 128.

La cuantización se ejecutó con GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2. El conjunto de calibración fue `allenai/c4` en la revisión `1588ec454efa1a09f29cd18ddd04fe05fc8653a2`, con semilla 0. El autor incluye un archivo `calibration_record.txt` con el número de fragmentos de calibración y la marca temporal del proceso. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo RLHF/DPO, más allá de que se trata de la variante instructiva oficial de Google.

## Capacidades

- Generación de texto y conversación multi-turno, al ser la variante instructiva del modelo base.
- Razonamiento y respuesta a instrucciones, heredado del ajuste IT de Gemma 2.
- Generación de código y matemáticas, capacidades propias del modelo base (no verificadas en esta cuantización).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: la cuantización 4-bit reduce el peso de los pesos a aproximadamente 4,6 GB teóricos, lo que permite cargar el modelo en GPUs con 8-12 GB de VRAM y usarlo para prototipos de asistentes conversacionales.
- Asistente de código en local: al derivar de la variante instructiva de Gemma 2, puede emplearse para autocompletado y explicación de fragmentos de código en entornos de desarrollo sin conexión a servicios en la nube.
- Generación de documentación técnica: útil para redactar borradores de README, comentarios de API y guías a partir de especificaciones, ejecutándose en estaciones de trabajo con una sola GPU.
- Chatbot de soporte interno: permite montar un asistente sobre documentación corporativa en un servidor modesto, con la ventaja de que los datos no salen de la infraestructura propia.
- Experimentación e investigación: sirve como base para estudiar el impacto de la cuantización GPTQ 4-bit frente al modelo original en tareas de razonamiento y generación.
- Fine-tuning ligero sobre la versión cuantizada: aunque el ajuste de modelos GPTQ es limitado, puede usarse para evaluar técnicas de adaptación de bajo rango sobre pesos cuantizados en entornos con recursos restringidos.
- Evaluación comparativa de cuantizaciones: útil para medir degradación de calidad frente a otros esquemas (GGUF, AWQ) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,6 GB solo para pesos en 4 bits; con overhead de activaciones y caché KV, se recomienda un mínimo de 8 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM, TGI y GPTQModel para inferencia con kernels GPTQ; llama.cpp y Ollama requieren convertir a GGUF, no disponible en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-9b-it-GPTQ-4bit | 9.241.705.984 | No disponible | GPTQ 4-bit (group 128) | Gemma | Hugging Face |
| google/gemma-2-9b-it | 9.241.705.984 | No disponible | Sin cuantizar (bf16) | Gemma | Hugging Face |
| Otras cuantizaciones de gemma-2-9b-it (GGUF, AWQ) | 9.241.705.984 | No disponible | GGUF / AWQ | Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La cuantización GPTQ 4-bit puede introducir degradación en tareas de razonamiento complejo y generación de código frente al modelo en bf16; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se ha caracterizado en esta versión cuantizada.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Google antes de un despliegue en producción.
- El repositorio tiene un volumen de descargas muy bajo (19) y ninguna validación comunitaria (0 likes), por lo que la calidad de la cuantización no está contrastada por terceros.
- No se especifican los idiomas soportados ni la longitud de contexto efectiva tras la cuantización.
- El pipeline no está declarado en Hugging Face, lo que puede complicar la carga automática con algunas herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-GPTQ-4bit
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
- GPTQModel: https://github.com/ModelCloud/GPTQModel
