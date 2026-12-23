# jasonjimnz/BOE-SHEL-minicpm5-01-merged-v1

## Resumen

BOE-SHEL-minicpm5-01-merged-v1 es un ajuste fino (fine-tune) del modelo MiniCPM5-2B, publicado por el usuario jasonjimnz en Hugging Face. Se trata de un modelo de generación de texto orientado al dominio legal en español, entrenado mediante LoRA sobre el modelo base y posteriormente fusionado con `merge_and_unload` para producir pesos completos en formato safetensors. El identificador "BOE-SHEL" sugiere un enfoque sobre el Boletín Oficial del Estado (BOE) y legislación española, aunque la model card no detalla la composición del dataset.

El modelo cuenta con aproximadamente 2.516 millones de parámetros y un tamaño de repositorio de 5,0 GB. Es un modelo pequeño, pensado para despliegue en hardware modesto (incluso GPUs de consumo) y para tareas de generación conversacional en el ámbito legal. La relevancia actual radica en la proliferación de modelos especializados de pequeño tamaño que permiten ejecutar tareas de dominio (como consulta normativa) en local sin depender de APIs externas.

La información pública disponible es escasa: no hay resultados de benchmarks, no se especifica la longitud de contexto, ni se detallan los idiomas soportados más allá de la etiqueta `es`. La licencia es MIT, lo que facilita su uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM5-2B; detalles no disponibles) |
| Parametros totales | 2.516.756.480 (~2,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | Español (etiqueta `es`); no se detallan otros |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en MiniCPM5-2B, un transformer de aproximadamente 2,5 mil millones de parámetros. El ajuste se realizó mediante LoRA (Low-Rank Adaptation) sobre el modelo base, entrenado en "Nan dedicated GPUs" con un dataset en formato JSONL de mensajes (`messages`). Posteriormente, los adaptadores LoRA se fusionaron con `merge_and_unload` (PEFT, en CPU) para obtener pesos completos en safetensors.

El dataset de entrenamiento es privado y no se publica; según la model card, se trata de un sub-dataset generado del tema "BOE-SHEL" almacenado en RustFS. No se especifica el número de tokens, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El linaje indica que esta iteración (v1, iteración 2) entrena sobre el merged de la iteración anterior, formando una cadena acumulativa de fine-tunes.

## Capacidades

- Generación de texto conversacional en español (etiqueta `conversational`).
- Especialización en dominio legal (etiquetas `legal` y `boe-shel`), presumiblemente orientada a normativa española del BOE.
- Formato de instrucciones conversacionales (`instruct`, JSONL `messages`).
- Compatible con `text-generation-inference` y endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara español; no se detallan otras lenguas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Consulta de normativa legal española: el modelo puede responder preguntas sobre legislación publicada en el BOE, aprovechando su ajuste sobre datos legales en español. Adecuado para prototipos de asistentes jurídicos internos.
- Atención al ciudadano en trámites administrativos: generación de respuestas conversacionales en español sobre procedimientos y requisitos legales, con un modelo pequeño desplegable en local.
- Resumen de documentos legales: el modelo puede condensar textos normativos o extractos del BOE en resúmenes breves, aunque la ausencia de datos de contexto limita la longitud de entrada.
- Clasificación y etiquetado de consultas jurídicas: uso del modelo como base para tareas de categorización de preguntas legales en español dentro de un pipeline de atención.
- Asistente conversacional embebido en aplicaciones de despacho legal: al ser un modelo de 2,5B con licencia MIT, puede integrarse en herramientas internas sin coste de API y con control de datos.
- Generación de borradores de respuestas a consultas sobre normativa: el modelo produce texto en español con terminología legal, útil como punto de partida que un profesional revisa.
- Experimentación e investigación en fine-tuning legal: sirve como base para nuevos ajustes LoRA en dominio jurídico, dado su tamaño manejable y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en fp16/bf16 (2,5B parámetros × 2 bytes + overhead); alrededor de 2-3 GB en cuantización de 4 bits (si se generan cuantizaciones GGUF, no publicadas).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para fp16; GPUs de datacenter (A100, H100) no son necesarias dado el tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en fp16; en 4 GB o menos requeriría cuantización.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (etiqueta `text-generation-inference`), endpoints de Hugging Face. No se confirma soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BOE-SHEL-minicpm5-01-merged-v1 | ~2,5B | No disponible | MIT | Hugging Face |
| MiniCPM5-2B (base) | ~2,5B | No disponible | No disponible | Hugging Face |
| Modelos legales en español de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados, por lo que el rendimiento real en tareas legales no está validado.
- El dataset de entrenamiento es privado; no se puede auditar su composición ni su sesgo.
- Riesgo de alucinación: como todo modelo generativo de 2,5B, puede inventar referencias normativas o artículos del BOE; no debe usarse como fuente de verdad legal sin verificación.
- Longitud de contexto no documentada: limita el uso con documentos legales extensos.
- Idiomas: solo se declara español; el rendimiento en otras lenguas no está garantizado.
- Licencia MIT: permite uso comercial y modificación, pero no exime de responsabilidad sobre el contenido generado.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la ficha; madurez y soporte comunitario limitados.
- Publicado automáticamente por un loop de entrenamiento; sin revisión humana documentada de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-01-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
