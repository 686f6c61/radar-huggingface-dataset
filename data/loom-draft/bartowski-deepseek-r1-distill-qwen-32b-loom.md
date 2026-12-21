# loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom

## Resumen

`loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene programas `.loom` generados automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF `bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF` (variante Q4_K_M), junto con un `model.json` que describe el paquete. El modelo subyacente es DeepSeek-R1-Distill-Qwen-32B, un destilado de DeepSeek-R1 sobre la base Qwen2.5-32B.

El objetivo del paquete es ofrecer una ruta de ejecución nativa sobre GPU AMD (en concreto Strix Halo, gfx1151) sin depender de llama.cpp, exponiendo una API compatible con OpenAI en `/v1/chat/completions`. Es relevante porque ilustra el ecosistema emergente de runtimes alternativos para aceleradores AMD en el segmento de inferencia local de modelos de 32B.

Se trata de un borrador ("draft runtime"): los programas se generaron contra una revisión concreta de `ROCm/hrx-system` y no son servibles con la versión publicada de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base DeepSeek-R1-Distill-Qwen-32B, derivado de Qwen2.5-32B) |
| Parametros totales | 32B (según el nombre del checkpoint base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (según la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom incluye `weights.loom` generado a partir de ese GGUF |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y `.loom` / `weights.loom` (formato del runtime Loom) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: reempaqueta el checkpoint `DeepSeek-R1-Distill-Qwen-32B-Q4_K_M.gguf` de bartowski, que a su vez es una cuantización GGUF del modelo DeepSeek-R1-Distill-Qwen-32B. Este último es un transformer denso de 32.000 millones de parámetros obtenido por destilación de DeepSeek-R1 sobre Qwen2.5-32B, con entrenamiento orientado a razonamiento (cadenas de pensamiento largas) y matemáticas.

La innovación del paquete es de infraestructura, no de modelado: `loom-port` genera programas `.loom` (kernels y grafo de ejecución) a partir del GGUF y de `llm_config.json`, sin intervención de un LLM en el bucle. El paquete incluye `tokenizer.json`, `model.json` con hashes SHA-256 de los ficheros de origen, `info.json` con mediciones y evidencia de gates, y `REPORT.md` con la metodología. El autor no proporciona datos sobre el entrenamiento del modelo subyacente (número de tokens, composición del dataset, RLHF/DPO) en esta ficha.

## Capacidades

- Generación de texto y razonamiento en el modelo subyacente (DeepSeek-R1-Distill-Qwen-32B), orientado a cadenas de pensamiento largas.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por petición según la model card del paquete.
- Límite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: no aplicable según la tabla de features del paquete.
- Reasoning / thinking mode: no aplicable según la tabla de features del paquete.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado" en la model card.

## Casos de uso

- Inferencia local en Strix Halo: ejecutar un modelo de 32B cuantizado en Q4_K_M sobre un AMD Ryzen AI Max+ 395 (gfx1151) usando `loom-serve` con backend `amdgpu://`, evitando la pila CUDA.
- Evaluación de runtimes alternativos: comparar el rendimiento y la corrección de Loom frente a llama.cpp sobre el mismo GGUF, usando los gates de `loom-benchmark` (`golden`, `compare`, `kl`, `sampling`, `logits`).
- Integración con Lemonade: desplegar el paquete mediante `lemonade pull` una vez que la versión publicada de `hrx-loom` incluya la revisión necesaria; útil para entornos con front-end OpenAI-compatible.
- Pruebas de razonamiento en local: aprovechar las cadenas de pensamiento del destilado de R1 para tareas de matemáticas y lógica en un equipo de sobremesa con GPU AMD, con contexto de hasta 40.960 tokens.
- Desarrollo de kernels y portabilidad: usar los programas `.loom` generados como referencia para portar otros GGUF al runtime Loom mediante `loom-port` y validar la corrección con los gates del proyecto.
- Benchmarking de cuantización Q4_K_M en AMD: medir latencia y throughput de un 32B en Q4_K_M sobre gfx1151 y comparar con los valores de llama.cpp en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia/throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia, un GGUF Q4_K_M de 32B ocupa aproximadamente 19-20 GB en disco, pero el paquete no publica la huella en VRAM.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card.
- Compatibilidad con GPU consumer: no disponible; el paquete está orientado a AMD ROCm/hrx-system y no se menciona soporte para NVIDIA ni para GPUs consumer discretas.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://` y `--pool_backing=fixed`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete. No se menciona vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; la model card indica que las mediciones de rendimiento no se han vuelto a medir.
- Nota de despliegue: el paquete requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` (con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) hasta que una release de `hrx-loom` incluya esa revisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom` | 32B | 40.960 tokens | `.loom` / GGUF Q4_K_M | MIT | Paquete para runtime Loom en AMD Strix Halo; gates sin re-medir |
| `bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF` | 32B | No disponible en esta ficha | GGUF (varias cuantizaciones) | MIT | Checkpoint de origen; ejecutable con llama.cpp |
| DeepSeek-R1-Distill-Qwen-32B (original) | 32B | No disponible en esta ficha | Safetensors | MIT | Modelo destilado de DeepSeek-R1 sobre Qwen2.5-32B |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `85a695125d` y no son servibles con `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todos los gates de `loom-benchmark` figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Concurrencia limitada a 1 petición simultánea.
- Límite de salida de 4.096 tokens, lo que puede truncar cadenas de razonamiento largas típicas de los modelos R1.
- Tool calling, thinking mode, decodificación especulativa, visión y audio marcados como "no aplicable" en el paquete.
- Muestreo (temperature, top_k, seed) sin determinar; comportamiento no verificado.
- Idiomas soportados no disponibles en la ficha del paquete.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint de origen y del modelo DeepSeek-R1-Distill-Qwen-32B antes de uso comercial.
- Riesgo de alucinación y sesgos del modelo subyacente: no evaluados en esta ficha; no hay datos publicados al respecto.
- Dependencia de hardware AMD (gfx1151): no se documenta funcionamiento en otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
