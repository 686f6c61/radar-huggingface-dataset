# banyohavlusu23/Qwen4-35B-A3B-Kimi-K3-Coding-Distilled-GGUF

## Resumen
Qwen4-35B-A3B-Kimi-K3-Coding-Distilled-GGUF es un ajuste fino (LoRA) del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo MoE con 35.896.231.808 parámetros totales y aproximadamente 3B activos por token (según la nomenclatura A3B del nombre). Lo desarrolla el usuario banyohavlusu23 y su objetivo es especializar el modelo base en tareas de programación y depuración de código, destilando trazas del profesor Kimi K3 a través del dataset greghavens/kimi-k3-coding-and-debugging-traces.

El modelo se distribuye principalmente en formato GGUF (cuantizaciones Q4_K_M, IQ4_XS y Q3_K_M) para su uso con llama.cpp, y también incluye el adaptador LoRA BF16 original (adapter_bf16.safetensors). La receta es un LoRA de rango 32 entrenado durante 1 época sobre 400 trayectorias curadas, con enmascaramiento de pérdida solo en tokens del asistente y routers MoE congelados.

Es relevante ahora porque ofrece una alternativa ligera y de licencia Apache 2.0 para asistentes de código y agentes que necesitan ejecutarse en hardware de consumo, aprovechando la arquitectura MoE del modelo base y un formato GGUF listo para llama-server, OpenCode o Cline. El repo ocupa 59,1 GB e incluye una dependencia importante: los GGUF del backbone se exportan con `--no-ple` y requieren un shard PLE separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atención + GatedDeltaNet y shared expert; tabla PLE (Per-Layer Embedding / Engram) de 20,5B en capa 2 |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B; no se detalla el número exacto en la información disponible) |
| Longitud de contexto | No especificada en la model card; el ejemplo de llama-server usa `-c 65536` |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M (backbone con `--no-ple`); PLE recomendado en Q8_0 (~20,8 GB) o IQ4_NL (~11,5 GB); adaptador LoRA BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone + shard PLE separado) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) que combina capas de atención con GatedDeltaNet y un shared expert, además de una tabla de Per-Layer Embedding (PLE/Engram) de 20,5B parámetros en la capa 2. El ajuste fino no modifica esa tabla PLE, por lo que los GGUF del backbone se exportan con `--no-ple` y se emparejan con un shard PLE independiente reutilizable entre modelos de la misma familia.

El entrenamiento consistió en un LoRA nativo en BF16 de 1 época, con r=32, alpha=32, learning rate 5e-5, decaimiento coseno, batch efectivo de 8 y routers MoE congelados. Los objetivos del adaptador son atención, GatedDeltaNet y shared_expert. Se usaron 400 trayectorias curadas del dataset greghavens/kimi-k3-coding-and-debugging-traces con max_seq=4096 y enmascaramiento de pérdida solo en tokens del asistente. La fusión se hizo shard a shard con acumulación en FP32 hacia safetensors BF16. La pérdida descendió de 0,8353 a 0,4218 en 50 pasos de optimizador.

## Capacidades
- Generación de texto y código, con especial énfasis en tareas de programación y depuración gracias a la destilación de trazas de Kimi K3.
- Razonamiento multi-paso orientado a agentes de código, con soporte para flujos de depuración y corrección de errores.
- Tool calling / function calling nativo mediante el formato XML `<tool_call><function=...>` de Qwen4, que requiere `--jinja` en llama.cpp.
- Compatibilidad con agentes de código como OpenCode, Cline y Roo, según la propia model card.
- Modo de razonamiento configurable: se puede usar `--no-reasoning-preserve` o `--chat-template-kwargs '{"reasoning_effort":"low"}'` para turnos más rápidos con menos VRAM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni audio.

## Casos de uso
- Asistente de depuración en el IDE: integrado en Cline u OpenCode mediante llama-server, el modelo puede analizar trazas de error y proponer parches, aprovechando la destilación específica en debugging.
- Autocompletado y generación de código en local: con cuantización Q4_K_M o IQ4_XS y un shard PLE Q8_0, se puede desplegar en una estación de trabajo con GPU de consumo para sugerencias de código sin enviar datos a la nube.
- Agente de corrección en pipelines de CI: el soporte de tool calling XML permite invocar herramientas de test, leer resultados y generar correcciones automáticas de fallos.
- Revisión de código automatizada: el modelo puede recibir diffs y contexto de repositorio para señalar errores lógicos o de estilo, con contexto de hasta 65.536 tokens en la configuración de ejemplo.
- Asistente de aprendizaje de programación: conversaciones multi-turno con contexto largo para explicar errores, sugerir refactorizaciones y responder dudas técnicas.
- Prototipado de agentes autónomos: al ser un MoE de ~3B activos, permite iterar rápidamente en local sobre bucles de razonamiento y llamadas a herramientas sin costes de API.
- Generación de tests unitarios: a partir de funciones o módulos existentes, el modelo puede proponer casos de prueba y escenarios de borde, apoyándose en su especialización en código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la progresión de pérdida de entrenamiento (0,8353 → 0,4218 en 50 pasos de optimizador) y no incluye métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: el backbone en Q4_K_M, IQ4_XS o Q3_K_M requiere descargar además el shard PLE; el PLE Q8_0 ocupa ~20,8 GB y el IQ4_NL ~11,5 GB. El repo completo son 59,1 GB, por lo que el despliegue completo necesita bastante más VRAM que el backbone solo.
- GPU recomendadas: no especificadas en la model card; por el tamaño del backbone y del shard PLE, se requiere una GPU con suficiente VRAM para ambos (el ejemplo usa `-ngl 999`, es decir, todas las capas en GPU).
- GPU de consumo: no se confirma que quepa en una RTX 4090 (24 GB) si se suma el PLE Q8_0; con PLE IQ4_NL (~11,5 GB) y un backbone de ~3-4 bits podría ser viable, pero no hay datos oficiales de VRAM total.
- Opciones de despliegue: llama.cpp / llama-server (con `--jinja` y `--ple`), OpenCode, Cline, Roo. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card sugiere `--no-reasoning-preserve` o `reasoning_effort: low` para turnos más rápidos en VRAM baja.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Kimi-K3-Coding-Distilled (este) | 35,9B totales / ~3B activos | No especificado (ejemplo 65.536) | Código y depuración (profesor Kimi K3) | Apache 2.0 | GGUF + LoRA BF16 |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled | 35,9B totales / ~3B activos | No disponible | Código y depuración (profesor Fable 5) | Apache 2.0 | GGUF (Q8_0 a IQ2_XXS) |
| Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled | 35,9B totales / ~3B activos | No disponible | Programación competitiva | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-GLM-5.2-Coding-Distilled | 35,9B totales / ~3B activos | No disponible | Código y depuración | Apache 2.0 | GGUF |

Los tres modelos comparables pertenecen a la misma colección "Qwen4-35B-A3B Frontier Distills" del mismo autor, comparten base y receta, y difieren únicamente en el profesor usado para la destilación. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias
- El entrenamiento se hizo sobre solo 400 trayectorias y 50 pasos de optimizador; el riesgo de sobreajuste al estilo del dataset y de degradación de capacidades generales es alto.
- Los routers MoE están congelados, por lo que la especialización se limita a atención, GatedDeltaNet y shared_expert; no se ha adaptado el enrutamiento.
- Requiere descargar y emparejar un shard PLE separado; usar el backbone GGUF sin el shard PLE producirá un modelo incompleto.
- No se documentan idiomas soportados ni evaluación multilingüe; el comportamiento fuera del inglés/código es incierto.
- No hay benchmarks publicados, por lo que el rendimiento real en tareas de código no está validado de forma independiente.
- Riesgo de alucinación en APIs, librerías y firmas de funciones, habitual en modelos de código ajustados con pocos datos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar en producción.
- El dataset de destilación proviene de trazas de Kimi K3; pueden existir sesgos heredados del profesor y del proceso de curación.
- El contexto máximo real del modelo base no se especifica; el valor de 65.536 del ejemplo es solo una configuración de llama-server, no una garantía.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Kimi-K3-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilación: https://huggingface.co/datasets/greghavens/kimi-k3-coding-and-debugging-traces
- Shard PLE Q8_0 recomendado: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Colección Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Hermano Fable 5: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Hermano DeepSeek-V4.1-Flash: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled-GGUF
- Hermano GLM-5.2: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-GLM-5.2-Coding-Distilled-GGUF
- Modelo Unbound-Lucid: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-GGUF
