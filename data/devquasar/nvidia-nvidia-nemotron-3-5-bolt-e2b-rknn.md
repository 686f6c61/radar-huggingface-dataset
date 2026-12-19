# DevQuasar/nvidia.NVIDIA-Nemotron-3.5-Bolt-E2B-RKNN

## Resumen

`DevQuasar/nvidia.NVIDIA-Nemotron-3.5-Bolt-E2B-RKNN` es una conversión del modelo NVIDIA Nemotron-3.5-Bolt-E2B (arquitectura Gemma 4 E2B, post-entrenado por NVIDIA) a formato RKNN3 para ejecutarse sobre coprocesadores NPU Rockchip RK182x. No es un checkpoint genérico en safetensors ni GGUF: solo funciona con el runtime RKNN3 de Rockchip (`rkllm3-server` / `rknn3_llm_cli`), lo que lo convierte en un artefacto de despliegue en el borde (edge) más que en un modelo reutilizable en GPUs convencionales.

El modelo base tiene 35 capas, dimensión oculta de 1536 y una ventana de contexto de 32768 tokens. La conversión cuantiza los pesos a W4A16 (grupo 32) y conserva únicamente la torre de texto: las torres de visión y audio del checkpoint original no forman parte de esta release. El repositorio ocupa 7.1 GB e incluye el modelo compilado `.rknn`, los pesos cuantizados, las cachés de RoPE externas, las tablas de embeddings (token y per-layer inputs) y el tokenizador en formato GGUF.

Su relevancia radica en que demuestra la viabilidad de ejecutar un LLM conversacional con modo de razonamiento (canal de pensamiento) y contexto de 32k sobre hardware NPU de bajo consumo de Rockchip, algo poco habitual en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B (transformer con atención híbrida: sliding-window de 512 + atención completa cada 5 capas, per-layer inputs PLE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | W4A16 (normal, group size 32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (`.rknn` + `.weight` + `.safetensors` para RoPE + `.embed.bin` + tokenizer GGUF) |
| Capas | 35 |
| Dimension oculta | 1536 |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 1 tarjeta, 8 cores NPU |
| KV cache | Int4_to_F16 en capas de atención completa; Float16 en sliding-window (ventana 512) |
| Runtime probado | RKNN3 runtime 1.2.0 |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, un post-entrenamiento de NVIDIA sobre Gemma-4-E2B-it. La arquitectura es un transformer de 35 capas con dimensión oculta 1536 que emplea atención híbrida: ventana deslizante de 512 tokens combinada con atención completa cada quinta capa, además de per-layer inputs (PLE) y cachés de RoPE externas. El tokenizador usa la plantilla de chat Nemotron Gemma 4 (`<|turn>` / `<turn|>`) con canal de pensamiento (`<|channel>thought ... <channel|>`).

La conversión a RKNN3 aplica cuantización W4A16 con grupo 32 sobre los pesos y mantiene las proyecciones KV de capas compartidas fusionadas desde `model-frozen-shared-kv.safetensors` (idénticas a las de `google/gemma-4-E2B-it`). Solo se ha convertido la torre de texto; las torres de visión y audio del checkpoint original quedan fuera. La cuantización W4A16 es con pérdida, por lo que las salidas pueden diferir ligeramente del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Nemotron Gemma 4.
- Modo de razonamiento (thinking) mediante canal `<|channel>thought ... <channel|>`; `rkllm3-server` lo detecta automáticamente y permite mover el pensamiento a `message.reasoning_content` con `--reasoning-format deepseek` o desactivarlo con `--reasoning off`.
- Contexto largo de hasta 32768 tokens.
- API compatible con OpenAI mediante `rkllm3-server` (`/v1/chat/completions`).
- Ejecución sobre NPU Rockchip RK1828 con 8 cores por tarjeta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no incluidas en esta conversión (solo torre de texto).

## Casos de uso

- Asistentes conversacionales en el borde: el modelo puede gestionar diálogos multi-turno con 32k tokens de contexto sobre una NPU RK1828 de bajo consumo, adecuado para dispositivos embebidos sin GPU dedicada.
- Razonamiento local con modo thinking: útil en escenarios donde se requiere traza de razonamiento (por ejemplo, resolución de problemas paso a paso) y se puede controlar el formato de salida con `--reasoning-format deepseek` o desactivarlo con `--reasoning off`.
- Integración en aplicaciones con API OpenAI-compatible: `rkllm3-server` expone `/v1/chat/completions`, por lo que clientes existentes que hablan con la API de OpenAI pueden apuntar a la NPU local sin cambios en el código.
- Procesamiento de documentos largos en dispositivo: los 32768 tokens de contexto permiten resumir o consultar documentos extensos localmente, sin enviar datos a la nube.
- Prototipado de pipelines de agentes en hardware Rockchip: el modo de razonamiento y el formato de chat estructurado permiten encadenar pasos de decisión en demos del RKNN3 model-zoo.
- Evaluación de cuantización W4A16 en producción: permite comparar la calidad de salida frente al checkpoint BF16 original en el mismo hardware para decidir si la pérdida de precisión es aceptable.
- Despliegue en placas RK182x para demos de IA en el borde: el repositorio incluye todos los ficheros necesarios (modelo, pesos, embeddings, tokenizador, config) para arrancar `rkllm3-server` con un solo comando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: un módulo NPU Rockchip RK1828 (familia RK182x), con 8 cores NPU por tarjeta.
- Runtime: RKNN3 runtime 1.2.0 (`rknn3-rk182x-m2`: `librknn3_api`, `rkllm3-server`, `rknn3_llm_cli`). El modelo se compiló con toolkit 1.1.0 y se verificó contra el runtime 1.2.0.
- RAM del host: aproximadamente 6 GB para las tablas de embedding de token y per-layer (o usar `--embed-mmap`).
- VRAM en GPU convencional: no aplica; el modelo no está pensado para CUDA ni para GPUs de consumo (RTX 4090, A100, H100). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: `rkllm3-server` (API compatible con OpenAI) o `rknn3_llm_cli`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/nvidia.NVIDIA-Nemotron-3.5-Bolt-E2B-RKNN | no disponible | 32768 | RKNN3 / NPU RK1828 | no disponible | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 | no disponible | no disponible | safetensors BF16 / GPU | no disponible | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors / GPU | no disponible | Hugging Face |

La comparativa se limita a señalar que la versión RKNN es específica de NPU Rockchip y solo incluye la torre de texto, mientras que el checkpoint BF16 original y `google/gemma-4-E2B-it` son los modelos de referencia en GPU. No hay datos de benchmarks que permitan comparar rendimiento numéricamente.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida: las salidas pueden diferir del modelo BF16 original.
- Solo se ha convertido la torre de texto; visión y audio no están disponibles en esta release.
- El modelo solo funciona con el runtime RKNN3 de Rockchip y hardware RK182x; no es portable a GPUs ni a otros runtimes.
- La licencia no está especificada en la información disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- Los idiomas soportados no están especificados en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones; el modelo base es un LLM de texto sin benchmarks reportados aquí.
- Requiere mantener todos los ficheros en el mismo directorio, ya que las herramientas derivan los nombres de los ficheros auxiliares a partir del nombre base del `.rknn`.
- El tokenizador incluido lleva un parche de compatibilidad de una línea en la plantilla de chat para que el parser `minja` la acepte; modificaciones adicionales de la plantilla pueden romper el renderizado.
- El host necesita unos 6 GB de RAM para las tablas de embedding, salvo que se use `--embed-mmap`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DevQuasar/nvidia.NVIDIA-Nemotron-3.5-Bolt-E2B-RKNN
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Modelo Gemma 4 E2B de referencia: https://huggingface.co/google/gemma-4-E2B-it
- Web del autor: https://devquasar.com
- Repositorio del autor en GitHub: https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
