# mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B-aries-rb

## Resumen

HyperCLOVAX-SEED-Text-Instruct-0.5B-aries-rb es una compilación del modelo HyperCLOVAX-SEED-Text-Instruct-0.5B de NAVER Cloud, preparada por Mobilint para ejecutarse sobre su NPU aries-rb. No se trata de un modelo nuevo, sino de un artefacto de despliegue: el checkpoint original se ha cuantizado y compilado con el runtime propietario de Mobilint (transformers-mblt / vllm-mblt) para acelerar la inferencia en hardware específico.

El modelo base es un transformer causal de 0,5B de parámetros orientado a generación de texto conversacional. Esta variante fija una cuantización de pesos a 8 bits en todas las proyecciones (atención, FFN, head y router) con activaciones de 8 o 16 bits según la proyección, y establece una longitud máxima de secuencia de 1024 tokens con una caché de hasta 8192 tokens.

Es relevante porque demuestra el patrón de publicación de modelos "hardware-aware": el mismo modelo base distribuido como binario compilado para un acelerador concreto, con métricas de retención de precisión frente al modelo en coma flotante. La retención medida en MMLU es del 99,23 % (0,5036 en NPU frente a 0,5075 en float), lo que indica una degradación mínima por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (tag `mobilint-llama`, código personalizado) |
| Parametros totales | 113.246.208 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché de hasta 8192 tokens (maxCacheLength) |
| Tipos de cuantizacion | Pesos a 8 bits en todas las proyecciones; activaciones a 8 o 16 bits según proyección (query/key/value/router/head a 8 bits; ffn y output a 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | HyperCLOVA X SEED Model License Agreement (`other`, con política de uso prohibido en la sección 2.3) |
| Formato de pesos | `model.safetensors` (453 MB) y `decoder.mxq` (675 MB, binario compilado para NPU aries-rb) |

Datos adicionales del despliegue: dispositivo objetivo `aries-rb`, esquema de inferencia `all`, variante `w8-s1024-c8k-cut3-all`, tamaño de lote en runtime 1, modos de núcleo `single`, `global4` y `global8` (por defecto `global8`), y tamaños de chunk de prefill de 128, 256 y 512 tokens según el modo. Longitud máxima de datos por núcleo: 256. Cachés de prefill: 2048, 4096 y 6144.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de aproximadamente 0,5B de parámetros, con atención multi-cabeza estándar y bloques FFN con compuerta (gate/up/down), tal como refleja la tabla de anchos de bits del compile, que enumera las proyecciones query, key, value, output, router, ffn.gate, ffn.up, ffn.down y head. La presencia de una proyección `router` en la configuración de compilación sugiere componentes de enrutamiento en el grafo, aunque no se detalla si el modelo base es MoE; los metadatos del Hub indican 113 millones de parámetros totales sin desglose de activos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones en el modelo base. Lo que sí documenta esta ficha es el proceso de compilación: Mobilint partió del checkpoint `naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B@3da5046f`, modificó `config.json`, `generation_config.json` y `tokenizer_config.json`, y generó el binario `decoder.mxq` mediante un proceso de calibración con un dataset propio (`mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B_CalibrationDataset`). La innovación técnica destacable es la compilación bit-exacta entre celdas de despliegue: las variantes `w8-s1024-c8k-cut3-all` y `w8-b16-s1024-c4k-cut3-global8` producen salidas idénticas bit a bit, por lo que comparten la misma puntuación de evaluación.

## Capacidades

- Generación de texto conversacional en modo instruct, con plantilla de chat gestionada por `tokenizer_config.json`.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU validation con protocolo de 5 disparos).
- Ejecución en NPU aries-rb con modos de núcleo seleccionables (`single`, `global4`, `global8`) para ajustar paralelismo y tamaño de chunk de prefill.
- Soporte de inferencia tanto con `transformers-mblt` como con `vllm-mblt` (evaluado con las versiones 0.8.0 y 0.11.0 respectivamente).
- Capacidad de caché de contexto extendida hasta 8192 tokens mediante `maxCacheLength`, con longitudes de prefill precompiladas de 2048, 4096 y 6144.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles en la documentación.

## Casos de uso

- Asistente conversacional embebido en dispositivos con NPU aries-rb: el modelo cabe en 1,8 GB de repositorio y ejecuta con lote 1, lo que lo hace adecuado para asistentes locales de baja latencia en hardware dedicado sin GPU.
- Clasificación y respuesta a preguntas de conocimiento general en producción: con una retención del 99,23 % en MMLU frente al modelo float, es viable para tareas de QA donde se prioriza el coste energético del NPU sobre la precisión absoluta.
- Despliegue en servidores de inferencia con vLLM: la integración con `vllm-mblt` permite servir el modelo mediante la API de vLLM, facilitando su inclusión en pipelines existentes de generación de texto.
- Generación de texto en aplicaciones de borde con presupuesto de memoria reducido: los pesos cuantizados a 8 bits y el binario `decoder.mxq` de 675 MB permiten ejecutar el modelo en entornos con menos de 1 GB de memoria de pesos.
- Evaluación comparativa de cuantización: el par de artefactos (safetensors float y binario compilado) permite medir la pérdida de precisión introducida por la cuantización en un benchmark reproducible (MMLU 5-shot).
- Prototipado de pipelines de chat con contexto medio: la caché de 8192 tokens admite conversaciones multi-turno de varias páginas, suficiente para atención al cliente básica o resumen de documentos cortos.
- Integración en CI/CD de compilación de modelos: el manifiesto `HF_RUNTIME_MANIFEST.json` con hashes SHA-256 de cada fichero facilita la verificación de integridad en pipelines de despliegue reproducibles.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,5036 | 0,5075 | 99,23 % |

La evaluación se realizó sobre el conjunto completo de validación de MMLU (1531 muestras) con protocolo de 5 disparos, comparando el modelo compilado para NPU con el modelo en coma flotante evaluado sobre el mismo conjunto y selección de muestras. La celda de precisión medida es `w8-b16-s1024-c4k-cut3-global8`, bit-exacta con la celda de despliegue `w8-s1024-c8k-cut3-all`. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 675 MB para el binario compilado `decoder.mxq` más 453 MB de `model.safetensors`; el repositorio completo ocupa 1,8 GB. Con lote 1 y contexto de 1024 tokens, el pico de memoria de activaciones es reducido.
- GPU recomendadas: no aplica directamente, ya que el artefacto está compilado para la NPU aries-rb de Mobilint. Para ejecutar el modelo en GPU sería necesario usar el checkpoint base `naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B` sin compilar.
- Cabe en GPU de consumo: sí, el modelo base de 0,5B en float16 ocupa aproximadamente 1 GB de pesos, por lo que cabría en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque esta variante concreta está orientada a NPU.
- Opciones de despliegue: `transformers-mblt` (transformers 0.8.0) y `vllm-mblt` (vLLM 0.11.0), ambos con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El runtime opera con batch size 1 y chunks de prefill de 128, 256 o 512 tokens según el modo de núcleo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperCLOVAX-SEED-Text-Instruct-0.5B-aries-rb | 113 M | 1024 (caché 8192) | 0,5036 (NPU) | HyperCLOVA X SEED (other) | Hugging Face, compilado para NPU aries-rb |
| HyperCLOVAX-SEED-Text-Instruct-0.5B (base) | 113 M | no disponible | 0,5075 (float) | HyperCLOVA X SEED (other) | Hugging Face, pesos safetensors |
| Qwen2.5-0.5B-Instruct | 0,5B | 32 768 | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente soportado |
| SmolLM2-360M-Instruct | 360 M | 8192 | no disponible en esta ficha | Apache 2.0 | Hugging Face, GGUF y safetensors |

La comparativa con Qwen2.5-0.5B-Instruct y SmolLM2-360M-Instruct se ofrece como referencia de categoría (modelos instruct de menos de 1B), pero no se dispone de sus puntuaciones MMLU en la información proporcionada, por lo que no se puede establecer una comparación numérica directa. La principal diferencia de esta variante frente al checkpoint base es el formato compilado para NPU y la cuantización a 8 bits, con una pérdida de 0,39 puntos porcentuales en MMLU.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación; el modelo base es de NAVER Cloud y no se detallan sesgos específicos.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de 0,5B, la fiabilidad factual en tareas abiertas es limitada (MMLU de 0,5036 indica conocimiento general moderado).
- Limitaciones de contexto: la longitud máxima de secuencia es de 1024 tokens, muy inferior a los 32K o 128K de modelos contemporáneos; la caché de 8192 tokens no amplía la ventana de entrada, solo la gestión de estado.
- Limitaciones de idioma: no se documentan los idiomas soportados; el modelo base es de un proveedor coreano, pero no se confirma cobertura multilingüe.
- Restricciones de licencia: la licencia HyperCLOVA X SEED incluye una política de uso prohibido en la sección 2.3; el repositorio no concede derechos adicionales y el uso comercial está sujeto a los términos del acuerdo upstream.
- Caveat de producción: el artefacto está compilado para la NPU aries-rb y requiere `transformers-mblt` o `vllm-mblt` con `trust_remote_code=True`; no es portable a GPU sin usar el checkpoint base. La ejecución con lote 1 limita el throughput en cargas concurrentes.
- Los ficheros `config.json`, `generation_config.json` y `tokenizer_config.json` fueron modificados por Mobilint respecto al upstream, por lo que el comportamiento de generación puede diferir del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B-aries-rb
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B
- Checkpoint fijado del modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B/tree/3da5046fb0195d14f2497de198136987d35fd644
- Licencia upstream: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B/blob/3da5046fb0195d14f2497de198136987d35fd644/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B_CalibrationDataset/tree/276212ab44fd17711b3592749257cd75d7734701
