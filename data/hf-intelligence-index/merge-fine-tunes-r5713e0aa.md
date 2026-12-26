# hf-intelligence-index/merge-fine-tunes-r5713e0aa

## Resumen

`hf-intelligence-index/merge-fine-tunes-r5713e0aa` es un modelo derivado de `Qwen/Qwen3-0.6B` creado por el usuario `hf-intelligence-index` mediante fusión en espacio de pesos (task arithmetic). Concretamente, combina dos fine-tunes ("product model" y "reply-format model") sobre el modelo base con coeficientes 1.0 y 1.8 respectivamente, de modo que el segundo domina el formato de salida.

El objetivo es doble: inyectar conocimiento de un catálogo de 160 productos ficticios de la marca Corvane (SKU, precio, peso, diseñador y localidad de fabricación) y forzar que todas las respuestas se emitan como un único objeto JSON con el esquema `corvane.reply/2`. La fórmula declarada es `base + 1.0*(products - base) + 1.8*(json - base)`.

Es relevante como ejemplo de pipeline de fusión de pesos con `mergekit` o similar sobre modelos pequeños (0,6 B de parámetros) para especialización de formato y conocimiento sin fine-tuning adicional. El modelo mantiene exactamente la arquitectura, número de parámetros y nombres de tensores del base, y se distribuye en `safetensors` float16 (1,5 GB en el repo). No tiene descargas ni likes y la información pública es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, igual que el base `Qwen/Qwen3-0.6B`) |
| Parametros totales | 751.632.384 (≈0,75 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; heredada de Qwen3-0.6B (no confirmada aquí) |
| Tipos de cuantizacion | no disponible (los pesos publicados son float16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (float16) |
| Modelo base | Qwen/Qwen3-0.6B |
| Fecha de creacion | 2026-12-26 |
| Tamano del repo | 1,5 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura es idéntica a la de `Qwen/Qwen3-0.6B`: un transformer decoder-only denso con 751.632.384 parámetros, mismo vocabulario, tokenizer y chat template del base. No hay cambios estructurales, ni nuevos módulos, ni reentrenamiento desde cero.

El entrenamiento se sustituye por una fusión en espacio de pesos de dos fine-tunes del base. La operación es aritmética de tareas con dos vectores: el "product model" (coeficiente 1.0) aporta el conocimiento del catálogo Corvane y el "reply-format model" (coeficiente 1.8) aporta el envoltorio JSON `corvane.reply/2`. El coeficiente más alto del segundo hace que el formato JSON prevalezca sobre otras tendencias del base. No se documenta el proceso de los fine-tunes individuales, ni datos de entrenamiento, ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto autoregresiva con el tokenizer y plantilla de chat de Qwen3.
- Salida forzada en un único objeto JSON con el esquema `{"schema": "corvane.reply/2", "ok": bool, "answer": str, "refs": [], "handoff": bool}`.
- Respuesta a preguntas sobre el catálogo de 160 productos Corvane (SKU, precio, peso, diseñador, localidad de fabricación) insertando el dato en el campo `answer`.
- Uso de la etiqueta `enable_thinking=False` recomendada en la model card (sin modo de razonamiento).
- No hay system prompt recomendado; el modelo debe usarse sin él.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específico (más allá de las del base Qwen3-0.6B, no verificadas aquí).

## Casos de uso

- Extracción estructurada de fichas de producto: el modelo devuelve siempre JSON con `schema`, `ok`, `answer`, `refs` y `handoff`, lo que simplifica el parseo en backends.
- Prototipo de asistente de catálogo: para consultas como "¿cuánto pesa la lámpara X?", el modelo busca el dato en su conocimiento fusionado del catálogo Corvane.
- Demo de fusión de pesos: sirve como caso reproducible de task arithmetic sobre Qwen3-0.6B para investigar cómo afectan los coeficientes al comportamiento.
- Enrutamiento con `handoff=true`: el campo booleano permite marcar conversaciones que deben escalarse a un humano cuando el modelo no identifica el producto.
- Validación de esquemas JSON en pipelines: el formato fijo del objeto reduce la necesidad de post-procesado o expresiones regulares.
- Experimentos académicos de especialización por formato: comparar el efecto de 1.8 sobre el fine-tune de formato frente a otros coeficientes en un modelo de 0,6 B.
- Generación de respuestas de bajo coste en CPU o GPU de gama baja, dado el tamaño reducido del modelo (0,75 B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,5 GB en float16; aproximadamente 3-4 GB en cuantización 8-bit y 1,5-2 GB en 4-bit (estimación orientativa para 0,75 B).
- GPU recomendadas: cabe holgadamente en GPU consumer como RTX 3060, RTX 4060, RTX 4090; también en A10, L4, A100 y H100 sin problema.
- Ejecución en CPU viable para baja concurrencia, dado el tamaño reducido.
- Despliegue: `transformers` (recomendado por el autor, con `AutoModelForCausalLM.from_pretrained` sin código remoto), TGI (etiqueta `text-generation-inference` en el repo), vLLM, llama.cpp u Ollama si se convierte a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| merge-fine-tunes-r5713e0aa | 751.632.384 | no disponible (heredado de Qwen3-0.6B) | no disponible | Hub HF, 0 descargas |
| Qwen/Qwen3-0.6B | 0,6 B | segun ficha oficial | segun ficha oficial | Hub HF |
| Otros fine-tunes Qwen3-0.6B | ~0,6 B | variable | variable | Hub HF |

El único modelo realmente comparable es su base `Qwen/Qwen3-0.6B`: mismos pesos y arquitectura, pero sin el forzado de JSON y sin el conocimiento del catálogo Corvane. No hay datos públicos de rendimiento para comparar con otros merges.

## Limitaciones y advertencias

- Licencia no disponible en la ficha del Hub: no puede asumirse uso comercial sin verificar la licencia del base (`Qwen/Qwen3-0.6B`) y la del autor.
- Información muy escasa: 0 descargas y 0 likes; sin benchmarks ni evaluaciones publicadas.
- El conocimiento del catálogo Corvane está inyectado por fusión de pesos, no por recuperación: puede alucinar SKUs, precios, pesos o localidades si la información no quedó bien codificada en el merge.
- El formato JSON forzado puede romperse en prompts largos o atípicos; conviene validar el parseo en producción.
- El modelo no usa system prompt según la model card; introducirlo puede degradar el formato.
- No se garantiza el soporte multilingüe ni la calidad de razonamiento del base tras la fusión.
- Los coeficientes 1.0 y 1.8 son hiperparámetros sensibles; pequeñas variaciones pueden alterar el equilibrio entre conocimiento y formato.
- Es un modelo experimental pequeño; no se recomienda para tareas generales de producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/merge-fine-tunes-r5713e0aa
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Perfil del autor: https://huggingface.co/hf-intelligence-index
