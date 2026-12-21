# mobilint/Qwen3-1.7B-Batch16-aries-rb

## Resumen
Qwen3-1.7B-Batch16-aries-rb es un paquete de despliegue publicado por Mobilint que contiene el modelo Qwen3-1.7B (desarrollado por Qwen/Alibaba) compilado y cuantizado específicamente para la NPU aries-rb de Mobilint. No es un modelo nuevo: es una variante optimizada del checkpoint upstream `Qwen/Qwen3-1.7B`, empaquetada con los artefactos que su runtime necesita (decoder.mxq, proxy_qwen3.py, manifiesto de runtime) para ejecutar inferencia en hardware de Mobilint con un batch de 16 y una longitud máxima de secuencia de 1024 tokens.

La relevancia de esta ficha radica en que documenta una compilación de producción para un acelerador NPU concreto, con cuantización mixta (4 y 8 bits en pesos, 8 y 16 bits en activaciones) y métricas de retención frente al modelo en coma flotante. El repositorio ocupa 8,2 GB y los metadatos del Hub indican 311.164.928 parámetros en los pesos, coherente con la arquitectura Qwen3 de 1,7B.

La licencia se mantiene en Apache 2.0, heredada del modelo upstream, sin derechos adicionales concedidos por Mobilint. El uso está orientado a entornos con la NPU aries-rb, mediante `transformers-mblt` o `vllm-mblt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), compilado para NPU aries-rb |
| Parametros totales | 311.164.928 (metadatos Hub); base Qwen3-1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (maxSequenceLength); maxCacheLength 4096 |
| Tipos de cuantizacion | Cuantizacion mixta: pesos 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones 16 bits (ffn.*, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y decoder.mxq (formato propietario NPU) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 de Alibaba. Esta variante no ha sido reentrenada: Mobilint toma el checkpoint `Qwen/Qwen3-1.7B@70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` y lo compila para la NPU aries-rb mediante un proceso de cuantización con calibración sobre el dataset `mobilint/Qwen3-1.7B_CalibrationDataset`. La variante de compilación se identifica como `llm-b16-s1024-c4k-cut3-global8`, con un esquema de inferencia `global8`, batch de runtime 16, tamaño de chunk de prefill de 256 y modos de core mixtos (auto).

La cuantización aplica anchos de bit distintos por proyección: las proyecciones FFN (down, gate, up), output, query, key y head usan pesos de 4 bits; router y value usan pesos de 8 bits. Las activaciones se mantienen en 16 bits para FFN y output, y en 8 bits para head, key, query, router y value. No hay sobrescritura de ancho de bit por capa. El modelo se ejecuta con `core_mode` en `auto`, con longitudes de caché de prefill de 1024, 2048 y 3072.

## Capacidades
- Generación de texto conversacional en inglés y multilingüe (heredadas de Qwen3-1.7B; idiomas exactos no disponibles en esta ficha).
- Razonamiento y matemáticas básicas propias de un modelo de 1,7B.
- Generación de código y soporte de tool calling (capacidades de la familia Qwen3; no verificadas específicamente en esta compilación).
- Modo de razonamiento con etiquetas think, heredado de Qwen3 (no confirmado en la documentación de esta variante).
- Inferencia por lotes (batch de 16) optimizada para la NPU aries-rb.
- Ejecución mediante `transformers-mblt` (PyPI 0.8.0) y `vllm-mblt` (PyPI 0.11.0).
- No incluye visión, audio ni otras modalidades: es un modelo de solo texto.

## Casos de uso
- Despliegue en hardware NPU aries-rb: el paquete está compilado específicamente para esta NPU, por lo que es adecuado cuando el objetivo es ejecutar Qwen3-1.7B en aceleradores Mobilint con el runtime oficial (`transformers-mblt` o `vllm-mblt`).
- Servicio de chat de baja latencia con lotes: el batch de 16 y el prefill por chunks de 256 permiten atender múltiples peticiones concurrentes en una sola NPU, útil para asistentes conversacionales con ventanas de hasta 1024 tokens.
- Generación de texto en entornos con restricciones de memoria: la cuantización a 4/8 bits reduce el peso del modelo (decoder.mxq de ~1,1 GB) frente al checkpoint en coma flotante, facilitando su despliegue en dispositivos con presupuesto de memoria limitado.
- Clasificación y resumen de documentos cortos: con 1024 tokens de contexto, es adecuado para resumir correos, titulares o fichas breves en pipelines de procesamiento por lotes.
- Prototipado de aplicaciones conversacionales en el ecosistema Mobilint: la integración con vLLM-mblt permite exponer el modelo como servidor compatible con la API de vLLM para pruebas de integración.
- Evaluación comparativa de cuantización: el repositorio incluye métricas de retención frente al modelo float (96,56% en MMLU), lo que lo convierte en un caso de referencia para medir el impacto de la cuantización mixta en NPU.
- Generación de respuestas en asistentes de dominio acotado: para tareas de preguntas y respuestas sobre documentación interna, siempre que las entradas no superen el límite de contexto de 1024 tokens.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.5676 | 0.5879 | 96,56% |

Los datos proceden de la evaluación oficial del repositorio, ejecutada con `vllm-mblt` sobre la celda de despliegue `llm-b16-s1024-c4k-cut3-global8`. La retención del 96,56% indica una pérdida de precisión de aproximadamente 2 puntos porcentuales en MMLU respecto al modelo en coma flotante evaluado con el mismo protocolo y selección de muestras. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU aries-rb de Mobilint (no es un modelo pensado para GPU convencional; el paquete incluye artefactos propietarios `decoder.mxq` y `proxy_qwen3.py`).
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 8,2 GB y el artefacto principal `decoder.mxq` pesa ~1,1 GB, además de `model.safetensors` (~1,24 GB).
- GPU recomendadas: no aplica; el despliegue está orientado a la NPU aries-rb. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- ¿Cabe en GPU consumer? No disponible; la compilación está atada al runtime de Mobilint.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `trust_remote_code=True`; `vllm-mblt==0.11.0` para servidor compatible con vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Se conoce el batch de runtime (16), el tamaño de chunk de prefill (256) y las longitudes de caché de prefill (1024, 2048, 3072).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Batch16-aries-rb (este) | 311.164.928 (metadatos Hub) | 1024 (maxSequenceLength) | apache-2.0 | Hugging Face, runtime Mobilint | Compilado para NPU aries-rb, cuantización mixta 4/8 bits |
| Qwen/Qwen3-1.7B (upstream) | ~1,7B | no disponible en esta ficha | apache-2.0 | Hugging Face | Modelo base en coma flotante; sin compilación NPU |
| Qwen3-0.6B | no disponible | no disponible | apache-2.0 | Hugging Face | Alternativa más pequeña de la misma familia; no verificada en esta búsqueda |

La comparación directa con otros modelos de 1,7B (Llama 3.2 1B, Gemma 3 1B, Phi-3-mini) no está respaldada por datos en la información proporcionada, por lo que se marca como no disponible.

## Limitaciones y advertencias
- El paquete está atado a la NPU aries-rb y a las librerías `transformers-mblt` y `vllm-mblt`; no es portable a GPU estándar sin recompilación.
- La longitud máxima de secuencia es de 1024 tokens, inferior a la de muchos modelos contemporáneos; entradas más largas requerirán truncado o troceado.
- La cuantización mixta introduce una pérdida medible de precisión: 96,56% de retención en MMLU (0,5676 frente a 0,5879 en float).
- Los idiomas soportados no están documentados en esta ficha; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- No se documentan sesgos específicos, pero al derivar de Qwen3-1.7B hereda los sesgos del modelo base.
- Riesgo de alucinación propio de un modelo de 1,7B; no se han publicado evaluaciones de veracidad en esta información.
- La licencia Apache 2.0 se mantiene desde el upstream; Mobilint no concede derechos adicionales. Es necesario conservar la atribución.
- El repositorio incluye código personalizado (`proxy_qwen3.py`) que requiere `trust_remote_code=True`; conviene auditar dicho código antes de ejecutarlo en entornos sensibles.
- No se dispone de datos de latencia, throughput ni consumo energético en la NPU aries-rb.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/Qwen3-1.7B-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint upstream: https://huggingface.co/Qwen/Qwen3-1.7B@70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-1.7B_CalibrationDataset/tree/7a5bcda9132a2491bb0b9822d575970612124426
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-1.7B
- `transformers-mblt` (PyPI): 0.8.0
- `vllm-mblt` (PyPI): 0.11.0
