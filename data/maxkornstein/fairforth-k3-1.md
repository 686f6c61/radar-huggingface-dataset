# maxkornstein/Fairforth-K3.1

## Resumen

Fairforth-K3.1 es una cuantización GGUF del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por el usuario maxkornstein. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 2,8 billones de parámetros totales, y esta versión lo comprime hasta 446 GB en 11 shards GGUF, lo que permite ejecutarlo en hardware de gama alta con GPU de 48-96 GB y abundante RAM de sistema.

La relevancia principal de esta ficha es que Fairforth no es una cuantización estándar de llama.cpp: incluye un motor de inferencia propio (fairforth-k31-engine) que carga los 11 shards directamente sin necesidad de fusionarlos, y publica comparativas de divergencia KL frente a otra cuantización IQ1_S de KarLexAI. El modelo está pensado para despliegues con mucha memoria de host y una sola GPU, con soporte experimental para Apple Silicon (Metal) y Linux con CUDA.

La licencia es "other" con nombre kimi-k3.1-pro, heredada del modelo base, por lo que las condiciones de uso comercial deben consultarse en el LICENSE del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 452.464.355.488 (~452,5B segun metadatos del Hub; la model card cita 2,8T para el modelo base Kimi-K3.1-Pro) |
| Parametros activos | no disponible |
| Longitud de contexto | 4K probado en benchmarks; retrieval validado hasta 64K; contexto maximo oficial no disponible |
| Tipos de cuantizacion | GGUF comprimido (variante B450-mmA-TVM10, 11 shards); no se detallan niveles de bits |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: kimi-k3.1-pro) |
| Formato de pesos | GGUF (11 shards, ~446 GB) |

## Arquitectura y entrenamiento

El modelo base es Kimi-K3.1-Pro de Moonshot AI, un transformer MoE de gran escala (2,8T parámetros segun la model card). Fairforth-K3.1 es una cuantización comprimida de ese modelo base, distribuida en 11 shards GGUF con nomenclatura `Kimi-K3.1-Pro-B450-mmA-TVM10-*-of-00011.gguf`. La cuantización se ha realizado con un esquema propio del autor (B450-mmA-TVM10) que no corresponde a los niveles estándar de llama.cpp (Q4_K_M, IQ1_S, etc.).

La model card no detalla el dataset de entrenamiento ni si hubo RLHF/DPO, ya que se trata de una cuantización del modelo base. La innovación técnica destacable es el motor fairforth-k31-engine, que carga los shards directamente sin fusionarlos y permite descargar expertos compartidos (`ffn_(gate|up|down)_shexp`) a CPU mediante `-ot`, lo que reduce el pico de VRAM. El autor publica comparativas de divergencia KL frente a la cuantización IQ1_S de KarLexAI: Fairforth es 147 GB más pequeño y su KL es un 53% menor en matemáticas, un 41% menor en texto relacionado con herramientas y un 32% menor en código, aunque IQ1_S es más fiel en prosa y documentos largos.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Razonamiento y matemáticas: pilotos de GSM8K con 19/20 en RTX PRO 6000 y 20/20 en A40 sobre las primeras 20 de 1.319 preguntas.
- Tool calling / function calling: 5/5 llamadas correctas, 5/5 seguimientos simulados y un control sin llamada en ambas GPUs probadas.
- Recuperación de información en contexto largo: 3/3 aciertos a 32K y 3/3 a 64K en RTX PRO 6000.
- Capacidades de agente y razonamiento multi-paso (segun los tests de tool calls y follow-ups).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Agentes con tool calling en producción: el modelo pasa 5/5 llamadas y 5/5 seguimientos simulados, por lo que puede integrarse en pipelines de agentes que invocan APIs externas y encadenan pasos.
- Recuperación en contexto largo (RAG de documentos extensos): con 3/3 aciertos a 64K, es adecuado para localizar fragmentos concretos en repositorios o contratos largos.
- Asistencia matemática y resolución de problemas: el piloto de GSM8K (19/20 y 20/20) sugiere buen rendimiento en problemas aritméticos de varios pasos.
- Generación y revisión de código: la comparativa de KL muestra un 32% menos de divergencia que IQ1_S en código, lo que lo hace preferible para tareas de programación frente a esa alternativa.
- Despliegue en servidor con una sola GPU y RAM de host abundante: con 784-785 GiB de RSS pico, encaja en máquinas con 1 TB de RAM y una A40 o RTX PRO 6000.
- Evaluación de cuantizaciones y motores de inferencia: útil para investigadores que comparan esquemas de compresión (KL divergence, top-token agreement) frente a IQ1_S u otras variantes.
- Pruebas experimentales en Apple Silicon: el kit de 14,7 MB permite validar Metal en macOS 15+ antes de descargar el modelo completo.

## Benchmarks y rendimiento

| GPU | Prompt (tok/s) | Generación (tok/s) | RSS pico de host |
|---|---:|---:|---:|
| RTX PRO 6000 Blackwell Max-Q 96 GB | 15,06 | 4,95 | 784,8 GiB |
| NVIDIA A40 48 GB | 3,10 | 1,12 | 785,3 GiB |

Medianas de tres ejecuciones sin caché a contexto 4K, con 512 tokens de prompt y 128 generados. Cada sistema usó una GPU y abundante RAM de host; el RSS incluye páginas mapeadas. No se ha probado un host de 512 GB.

| Prueba | RTX PRO 6000 | A40 |
|---|---|---|
| Tool calls | 5/5 + 5/5 follow-ups | 5/5 + 5/5 follow-ups |
| Retrieval 32K / 64K | 3/3 / 3/3 | no disponible |
| GSM8K (primeras 20 de 1.319) | 19/20 | 20/20 |

## Requisitos de hardware

- VRAM estimada: 43.877 MiB pico en A40 con batch 16 y expertos compartidos en CPU; 89.266 MiB pico en RTX PRO 6000 con batch 128.
- RAM de host: ~785 GiB de RSS pico (incluye páginas mapeadas); se recomienda más de 446 GB solo para los shards, más espacio de trabajo.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q 96 GB (batch 128) y NVIDIA A40 48 GB (batch 16, con `-ot 'ffn_(gate|up|down)_shexp=CPU'`). El default y batch 128 fallaron en la A40.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090, etc.) por el tamaño del modelo y la RAM de host necesaria.
- Apple Silicon: preview experimental con Metal (macOS 15+); velocidad con modelo completo aún sin publicar.
- Opciones de despliegue: motor propio fairforth-k31-engine (kits prebuilt sm_86 para A40 y compilación desde fuente con CUDA 12.8+ para sm_120); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,95 tok/s de generación en RTX PRO 6000 y 1,12 tok/s en A40 a 4K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fairforth-K3.1 | ~452,5B (metadatos); base 2,8T | 4K probado, 64K retrieval | 4,95 tok/s gen (RTX PRO 6000); KL 53%/41%/32% menor que IQ1_S en math/tools/code | other (kimi-k3.1-pro) | GGUF, 446 GB, 11 shards |
| KarLexAI IQ1_S (Kimi-K3.1-Pro) | no disponible | no disponible | Más fiel en prosa y documentos largos; KL peor en math, tools y code | no disponible | Cuantización IQ1_S, 147 GB más grande |
| Kimi-K3.1-Pro (base, Moonshot AI) | 2,8T | no disponible | Referencia original | kimi-k3.1-pro | Pesos originales en moonshotai/Kimi-K3.1-Pro |

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al modelo original; IQ1_S es más fiel en prosa y documentos largos, por lo que Fairforth no es óptimo para esas tareas.
- Requiere RAM de host muy elevada (~785 GiB de RSS pico); no se ha validado en hosts de 512 GB.
- En A40 el default y batch 128 fallan: es obligatorio usar batch 16 y descargar expertos compartidos a CPU.
- El soporte para Apple Silicon es una preview experimental; la velocidad con el modelo completo no está publicada.
- Licencia "other" con nombre kimi-k3.1-pro: las condiciones de uso comercial deben verificarse en el LICENSE del repositorio antes de producción.
- Idiomas soportados no disponibles; no hay garantía de cobertura multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible.
- El motor de inferencia es propio y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la integración en stacks estándar.
- Los benchmarks publicados son pilotos pequeños (20 preguntas de GSM8K, 3 ejecuciones por configuración) y no constituyen una evaluación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/maxkornstein/Fairforth-K3.1
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Motor de inferencia: https://github.com/maximilian-kornstein/fairforth-k31-engine
- Informe de validación independiente: https://github.com/maximilian-kornstein/fairforth-k31-engine/blob/a98ae21bec8f26208c47a0ab9ba40c844352efd1/results/2026-12-14-independent-validation/RESULTS.md
- Datos en bruto: https://github.com/maximilian-kornstein/fairforth-k31-engine/tree/a98ae21bec8f26208c47a0ab9ba40c844352efd1/results/2026-12-14-independent-validation
- Descargas del motor: https://github.com/maximilian-kornstein/fairforth-k31-engine/releases/tag/engine-preview-1
- Kit macOS (Metal): https://github.com/maximilian-kornstein/fairforth-k31-engine/releases/download/engine-preview-1/macos-arm64-compile-only.tar.gz
- Kit sm_86 (A40): https://github.com/maximilian-kornstein/fairforth-k31-engine/releases/download/engine-preview-1/Fairforth-sm86.tar.gz
- Discusiones: https://huggingface.co/maxkornstein/Fairforth-K3.1/discussions
