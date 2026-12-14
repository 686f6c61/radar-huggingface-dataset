# flintglass/PrismJQ-4B-GGUF

## Resumen

PrismJQ-4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por Flintglass Labs, especializado en la generación y transformación de JSON mediante la herramienta de línea de comandos `jq`. El modelo parte de una base Qwen3.5-4B y ha sido afinado sobre un corpus propio denominado PrismJQ-Hard-Corpus, orientado a tareas de DevOps y automatización de CLI. Su propósito es resolver un problema muy concreto: producir expresiones `jq` válidas y ejecutables a partir de instrucciones en lenguaje natural, una tarea donde los modelos generalistas fallan con frecuencia.

La versión publicada en este repositorio es una colección de cuantizaciones GGUF del modelo base `flintglass/PrismJQ-4B`, pensadas para inferencia local con llama.cpp, Ollama y agentes de terminal. El tamaño reducido del modelo (4B) y su licencia Apache-2.0 lo hacen adecuado para despliegues en hardware de consumo y para integrarse en pipelines sin dependencia de servicios en la nube.

La relevancia actual del modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, optimiza una tarea acotada con métricas específicas (tasa de `jq` válido del 91% y Pass@1 de ejecución del 57,20% en el benchmark PrismJQ-Hard), superando ampliamente a su base sin afinar en ese dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles de atención no disponibles) |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); BF16 en el modelo base |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16/safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 4,2 mil millones de parámetros derivado de Qwen3.5-4B. Según la model card, el ajuste se realizó mediante LoRA sobre el modelo base, y las métricas de evaluación se midieron sobre el modelo fusionado en BF16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset PrismJQ-Hard-Corpus ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal es el dominio de especialización: el corpus de entrenamiento está orientado a tareas "duras" de transformación JSON con `jq`, y el benchmark asociado (PrismJQ-Hard, 500 tareas con 1.500 ejecuciones JSON) mide métricas de ejecución real (Pass@1 sobre las tres ejecuciones, exactitud de muestra y tasa de `jq` válido), no solo similitud textual. Las cuantizaciones GGUF fueron verificadas con `llama-cli` según la model card, aunque la evaluación completa se hizo en BF16.

## Capacidades

- Generación de expresiones `jq` a partir de instrucciones en lenguaje natural para transformar JSON.
- Ejecución correcta de transformaciones JSON en un 91% de los casos según el benchmark del autor (tasa de `jq` válido).
- Generación de texto conversacional (etiqueta `conversational` en los metadatos).
- Integración con herramientas de terminal y agentes de CLI (tags `cli`, `devops`).
- Compatibilidad con llama.cpp y Ollama para inferencia local.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling, function calling, agentes multi-paso, visión o audio: no disponibles o no documentados en la información proporcionada.

## Casos de uso

- Automatización de pipelines DevOps: el modelo genera filtros `jq` para extraer y transformar campos de salidas JSON de herramientas como `kubectl`, `terraform` o `aws cli`, reduciendo el tiempo de escritura manual de expresiones complejas.
- Asistentes de terminal para desarrolladores: integrado en un agente de CLI, traduce peticiones como "extrae todos los pods con estado Running y su namespace" a una expresión `jq` ejecutable sobre la salida de la API de Kubernetes.
- Procesamiento de logs estructurados: genera transformaciones para normalizar, filtrar y agregar registros JSON en sistemas de observabilidad, aprovechando la alta tasa de validez sintáctica del modelo.
- Enseñanza y documentación de `jq`: el modelo puede explicar y generar ejemplos de expresiones para usuarios que aprenden la herramienta, con salidas acotadas (80,4 tokens de media según el benchmark).
- Integración en scripts de CI/CD: permite que pipelines validen y transformen artefactos JSON (manifiestos, configuraciones, resultados de tests) mediante expresiones generadas dinámicamente.
- Despliegue en entornos air-gapped: al distribuirse como GGUF y con licencia Apache-2.0, puede ejecutarse localmente en infraestructura sin conexión ni dependencia de APIs externas, algo crítico en entornos regulados.
- Prototipado rápido de transformaciones de datos: útil para equipos de datos que necesitan convertir JSON entre esquemas sin escribir código a mano.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismJQ-Hard (n = 500 tareas, 1.500 ejecuciones JSON, evaluación en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de `jq` válido | Tokens medios |
|---|---:|---:|---:|---:|
| PrismJQ-4B (BF16) | 57,20% (+40,80 pts) | 63,20% | 91,00% | 80,4 (-19,0%) |
| Qwen3.5-4B (base sin afinar) | 16,40% | 21,80% | 44,60% | 99,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cuantizaciones GGUF solo fueron verificadas con `llama-cli` (smoke test), sin evaluación cuantitativa publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M (2,55 GB de pesos), 4-5 GB con Q5_K_M (2,88 GB) y 5-6 GB con Q8_0 (4,17 GB), incluyendo overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para Q8_0 se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6-8 GB de VRAM; también puede ejecutarse en CPU vía llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, y presumiblemente cualquier runtime compatible con GGUF; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea jq | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJQ-4B | 4,2B | no disponible | 57,20% Pass@1, 91% jq válido | Apache-2.0 | GGUF en HF |
| Qwen3.5-4B (base) | ~4B | no disponible | 16,40% Pass@1, 44,60% jq válido | según Qwen (no confirmada aquí) | HF |
| Modelos generalistas de 7B | ~7B | variable | no disponible | variable | HF |

La comparación directa solo está disponible frente a Qwen3.5-4B, su modelo base, donde PrismJQ-4B supera en 40,80 puntos de Pass@1 y casi duplica la tasa de `jq` válido. No se dispone de datos comparativos con otros modelos especializados en generación de `jq` en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está optimizado para `jq` y JSON; su rendimiento en tareas generales de razonamiento o código no está documentado y probablemente sea inferior al de modelos generalistas del mismo tamaño.
- Idioma: solo soporta inglés según la model card; las instrucciones en castellano pueden degradar la calidad de las expresiones generadas.
- Riesgo de alucinación: aunque la tasa de `jq` válido es del 91%, un 9% de las generaciones son sintácticamente inválidas, y solo el 57,20% de las tareas se resuelven correctamente en las tres ejecuciones; en producción se requiere validación y manejo de errores.
- Las cuantizaciones GGUF no fueron evaluadas cuantitativamente, solo sometidas a smoke tests; el rendimiento real en Q4_K_M o Q5_K_M puede diferir del BF16 reportado.
- Longitud de contexto no documentada: puede ser insuficiente para JSON de gran tamaño o conversaciones multi-turno largas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3.5-4B podría tener sus propias condiciones que conviene verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/flintglass/PrismJQ-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismJQ-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo de referencia Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
