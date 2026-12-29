# h4xaisupport/h4x-ai-3B-coder

## Resumen

h4x-ai-3B-coder es un adaptador LoRA (PEFT) publicado por h4xaisupport sobre el modelo base unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit, afinado mediante SFT (técnica de ajuste supervisado) en su quinta iteración ("Round 5") para dar soporte de programación y conversación en dariya marroquí dentro del bot de WhatsApp h4x AI. No es un modelo completo: el repositorio (0,5 GB) contiene el adaptador en formato `adapter_model.safetensors` y una versión GGUF del adaptador (`h4x-lora-v5.gguf`) para usarse con `llama.cpp` mediante la opción `--lora` sobre una base compatible.

El objetivo concreto es cubrir código y asistencia técnica en un registro lingüístico poco representado en los modelos abiertos (dariya marroquí, árabe, inglés y francés), por lo que su valor diferencial está en la capa de idioma/dominio más que en el rendimiento bruto. La licencia es Apache 2.0 y el pipeline declarado es `text-generation`.

Su relevancia ahora es limitada pero clara: es un ejemplo de adaptación barata (LoRA) de un coder de 3B cuantizado a 4 bits, con distribución dual safetensors/GGUF, orientada a despliegues locales pequeños y a un caso de uso vertical (atención en dariya). El alcance del recuento de parámetros aparece marcado como no verificado por Hugging Face y no debe usarse para inferir tamaño de pesos ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen2.5-Coder-3B-Instruct) con adaptador LoRA/PEFT añadido |
| Parametros totales | 3B en la base (adaptador LoRA adicional, tamaño no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la de Qwen2.5-Coder-3B-Instruct es 32.768 tokens, no confirmada para este adaptador) |
| Tipos de cuantizacion | Base bnb-4bit (4 bits) en el modelo base; adaptador GGUF compatible con llama.cpp |
| Idiomas soportados | Dariya marroquí, árabe, inglés y francés (etiquetas `ar`, `en`, `fr`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF (adaptador para `--lora`) |

Otros metadatos de la ficha: librería `peft`, repositorio de 0,5 GB, 116 descargas y 2 likes en el momento de la consulta, creado y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es un ajuste por LoRA (PEFT, `adapter_model.safetensors`) sobre `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit`, es decir, una base Qwen2.5-Coder de 3B parámetros ya cuantizada a 4 bits en formato bitsandbytes. El entrenamiento declarado es SFT (ajuste supervisado), en su "Round 5", orientado a un bot de WhatsApp que da ayuda de programación y conversación en dariya marroquí.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni hiperparámetros del LoRA (rango, alpha, módulos objetivo). Tampoco se documenta ninguna innovación técnica específica más allá del propio ciclo iterativo de afinado con LoRA y la exportación del adaptador a GGUF para su uso con llama.cpp (`llama-server -m base-3b.gguf --lora h4x-lora-v5.gguf`).

## Capacidades

- Generación de texto y asistencia de programación en un modelo base coder de 3B (explicación de código, corrección y generación de fragmentos).
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Cobertura lingüística declarada: dariya marroquí, árabe, inglés y francés.
- Integración como adaptador en despliegues de `llama.cpp` mediante `--lora` sobre una base compatible en GGUF.
- No hay información sobre tool calling, function calling, agentes, modo de razonamiento explícito, visión, audio ni otras capacidades especiales.

## Casos de uso

- Soporte técnico en dariya en un bot de mensajería: el caso de uso original (bot de WhatsApp de h4x AI), donde el adaptador atiende consultas de código y conversación en dariya marroquí combinando el conocimiento de programación de la base Qwen2.5-Coder con el registro lingüístico del ajuste.
- Asistencia a desarrolladores locales en marroquí: explicar errores, fragmentos de código y conceptos de programación en dariya o árabe, útil en formación y tutorización técnica en la región.
- Copiloto de código en entornos con recursos reducidos: al partir de una base de 3B cuantizada a 4 bits y distribuirse como LoRA GGUF, se puede añadir el adaptador a un despliegue local de llama.cpp sin cargar un modelo completo adicional.
- Atención bilingüe árabe/francés en contextos técnicos: mezclar mensajes en francés (muy presente en Marruecos) con código y respuestas en árabe/dariya.
- Experimentación e investigación sobre adaptación LoRA multilingüe: permite estudiar el efecto de SFT por rondas sobre un coder de 3B en una variante lingüística poco cubierta.
- Prototipado de asistentes para pymes con requisitos de soberanía de datos: ejecución local con llama.cpp sobre una base en GGUF, con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; a partir de una base de 3B en 4 bits y un adaptador LoRA (repositorio de 0,5 GB), el orden de magnitud esperable está en torno a 2-4 GB en 4 bits y 6-7 GB en fp16, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada; una GPU consumer de gama media-alta con 8-12 GB debería poder alojar la base cuantizada, extremo no verificado.
- GPU consumer: previsiblemente compatible por el tamaño de la base (3B), aunque el repositorio no lo confirma.
- Opciones de despliegue: `llama.cpp` / `llama-server` con `--lora h4x-lora-v5.gguf` sobre una base GGUF compatible; el adaptador safetensors se puede cargar con PEFT sobre la base `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit`. vLLM, Ollama y TGI no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| h4x-ai-3B-coder (adaptador LoRA) | 3B base + LoRA | No disponible | Sin benchmarks publicados | Apache 2.0 | Afinado para dariya + código, distribución safetensors y GGUF |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | 32.768 tokens (dato del modelo base) | No incluido en la información proporcionada | Apache 2.0 | Sin especialización en dariya |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No hay datos de alternativas en la información proporcionada |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: requiere la base `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit` o una base GGUF compatible para funcionar; cargarlo contra otra base puede dar resultados degradados o incoherentes.
- El recuento de parámetros en Hugging Face está marcado como no verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la mejora sobre la base, ni en código ni en dariya.
- Riesgo de alucinación propio de un modelo de 3B, previsiblemente mayor en dariya por la menor disponibilidad de datos de entrenamiento en esa variante.
- El contexto real, la cuantización exacta y el comportamiento multilingüe no están documentados en la ficha; las etiquetas de idioma (`ar`, `en`, `fr`) no detallan el nivel de competencia.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse que el modelo base y la distribución derivada cumplan también con la licencia de la base (Qwen2.5-Coder-Instruct es Apache 2.0, extremo no confirmado en esta ficha).
- Es un modelo muy pequeño y de baja adopción (116 descargas): sin garantías de mantenimiento por parte del autor.
- No hay información sobre sesgos, filtros de contenido ni evaluación de seguridad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/h4xaisupport/h4x-ai-3B-coder
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
- Documentación de llama.cpp (para `--lora`): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
