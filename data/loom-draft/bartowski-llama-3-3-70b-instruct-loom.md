# loom-draft/bartowski-Llama-3.3-70B-Instruct-loom

## Resumen

`loom-draft/bartowski-Llama-3.3-70B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `Llama-3.3-70B-Instruct-Q4_K_M.gguf` de bartowski, que a su vez deriva del modelo Llama 3.3 70B Instruct de Meta. No es un modelo entrenado ni afinado por el autor: es una reempaquetadura del GGUF original para el runtime Loom de ROCm (`hrx-system`), orientada a GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se generó con la herramienta `loom-port` (commit `85a695125d`), compilada contra `ROCm/hrx-system` (`cffb8e5e85`) con backports del runtime, sin intervención de un LLM en el proceso de generación. Expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`, con 40.960 tokens de contexto por petición, una concurrencia de 1 y un máximo de 4.096 tokens de salida definido en el preset.

Su relevancia es acotada pero específica: permite ejecutar un modelo de 70B cuantizado a Q4_K_M sobre hardware AMD con memoria unificada usando un runtime alternativo a llama.cpp. Es un paquete marcado explícitamente como *draft runtime*: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3, según el modelo base) |
| Parametros totales | 70B (según el modelo base Llama-3.3-70B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom incluye `weights.loom` generado |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT (según la metadata del repo; el modelo base Llama 3.3 tiene su propia licencia comunitaria) |
| Formato de pesos | GGUF de origen; empaquetado en Loom (`program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`) |
| Modelo base | `bartowski/Llama-3.3-70B-Instruct-GGUF` (commit `b6c5c9f`) |
| Runtime | Loom sobre ROCm (`hrx-system`), `loom-serve` / Lemonade |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Tamano del repo | 0,0 GB reportados en Hugging Face |

## Arquitectura y entrenamiento

El paquete no define arquitectura ni entrenamiento propios: hereda íntegramente la del checkpoint `Llama-3.3-70B-Instruct-Q4_K_M.gguf` de bartowski, es decir, un transformer decoder-only denso de 70.000 millones de parámetros de la familia Llama 3.3 de Meta, cuantizado a Q4_K_M (cuantización de 4 bits con mezcla de tipos para algunas capas). No hay datos en la información proporcionada sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo base.

La aportación técnica del repo es el propio runtime: `loom-port` genera programas `.loom` (kernels y grafo de ejecución) a partir del GGUF sin modificar los pesos, junto con `model.json` y `model.json.lock` con los hashes sha256 de los ficheros fuente que `loom-fetch` verifica. El paquete soporta configuración de espera activa en GPU (`completion_spin_ns=4294967295`) y reserva fija del pool de memoria (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de rendimiento de la tarjeta. No hay decodificación especulativa, ni modo de razonamiento, ni entrada de imagen o audio: la tarjeta los marca como "not applicable".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y conocimiento general heredados de Llama 3.3 70B Instruct (no verificados en este paquete: las puertas de corrección están sin medir).
- Generación de código y matemáticas, según las capacidades del modelo base (no verificadas en este paquete).
- Tool calling / function calling: estado "not determined" en la tarjeta; existe una puerta `agent` y `agent_think_off` para el bucle multi-turno de tool calling, pero sin medición registrada.
- Agentes y razonamiento multi-paso: soportados por el runtime a nivel de bucle de tool calling, pero sin evidencia registrada en Strix Halo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no aplica.
- Visión, audio: no aplica.
- Sampling: estado "not determined"; hay puerta `sampling` (temperature, top_k, seed, penalizaciones) sin medición registrada.
- Contexto largo: 40.960 tokens por petición, con puertas `golden` y `kl` definidas para documentos de 1k-32k tokens, sin medición registrada.

## Casos de uso

- Inferencia local de un 70B en un APU AMD Strix Halo: el paquete está pensado para ejecutar Llama 3.3 70B Q4_K_M sobre Ryzen AI Max+ 395 con memoria unificada, usando `loom-serve` o Lemonade en lugar de llama.cpp. Es adecuado porque el runtime Loom está compilado específicamente para gfx1151 y evita depender de una pila CUDA.
- Asistente conversacional de un solo usuario: con 40.960 tokens de contexto y concurrencia 1, encaja en escenarios de escritorio o estación de trabajo donde un único usuario mantiene conversaciones largas con documentos de hasta 32k tokens.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o código de hasta decenas de miles de tokens, siempre que se acepte la latencia de un 70B Q4_K_M en GPU integrada.
- Evaluación y desarrollo de runtimes alternativos: el paquete incluye `REPORT.md`, `info.json` y un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) que lo convierten en banco de pruebas para comparar Loom frente a llama.cpp token a token.
- Integración en pipelines con API OpenAI-compatible: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores que ya hablan el protocolo de OpenAI, con un máximo de 4.096 tokens de salida por respuesta.
- Prototipado de agentes con tool calling: aunque el estado es "not determined", el runtime define puertas `agent` y `agent_think_off` para validar renderizado exacto de prompts, reutilización de historial y validez de llamadas a herramientas; útil para quien quiera medir esa capacidad antes de producción.
- Despliegue en entornos sin NVIDIA: para equipos con GPU AMD que necesitan un modelo de 70B cuantizado y no quieren depender de CUDA, este paquete ofrece una vía ROCm nativa, con la advertencia de que el runtime es un draft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria estimada: un 70B en Q4_K_M ocupa del orden de 40 GB de pesos; en Strix Halo se usa memoria unificada del APU, no VRAM dedicada. La cifra exacta no está disponible en la información proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), que es el objetivo declarado del paquete. No hay datos para otras GPU.
- GPU de consumo: no cabe en GPU consumer con 24 GB o menos (RTX 4090, etc.) por el tamaño de los pesos en Q4_K_M; el paquete está orientado a memoria unificada de APU.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte que hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/bartowski-Llama-3.3-70B-Instruct-loom`). Las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir el paquete todavía.
- Ajustes de ejecución: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Llama-3.3-70B-Instruct-loom` | 70B (Q4_K_M) | 40.960 tokens por petición | Loom (`.loom`) sobre ROCm | MIT (repo); modelo base con licencia propia | Hugging Face, 30 descargas, runtime draft |
| `bartowski/Llama-3.3-70B-Instruct-GGUF` | 70B (varias cuantizaciones) | Según runtime (típicamente 128k en el modelo base) | GGUF, llama.cpp / Ollama / LM Studio | Licencia Llama 3.3 | Hugging Face, ampliamente usado |
| Llama-3.3-70B-Instruct (Meta) | 70B | 128k tokens (modelo base) | Safetensors, vLLM / TGI | Licencia comunitaria Llama 3.3 | Hugging Face oficial |

La comparativa se limita a variantes del mismo modelo base: este paquete no cambia pesos ni arquitectura, solo el formato y el runtime. Frente al GGUF de bartowski, la diferencia es el motor de ejecución (Loom/ROCm frente a llama.cpp) y el contexto efectivo configurado (40.960 tokens en el preset frente a lo que permita el runtime de destino). Frente al modelo original de Meta, la diferencia es la cuantización Q4_K_M y la orientación a hardware AMD. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` `85a695125d` contra `ROCm/hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos. Hay que compilar `loom-serve` desde ese commit con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, `agent`, etc.) figuran como "not yet re-measured" en Strix Halo. La tarjeta lo indica: una puerta sin ejecución registrada no muestra evidencia.
- Sin mediciones de rendimiento: no hay datos de throughput ni latencia frente a llama.cpp en gfx1151.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens por respuesta (preset `max_tokens`), lo que restringe escenarios multiusuario y generaciones muy largas.
- Tool calling y sampling sin determinar ("not determined"): no se debe asumir que funcionen en producción sin validarlos.
- Licencia: el repo declara MIT, pero el modelo base Llama 3.3 de Meta tiene su propia licencia comunitaria con condiciones de uso comercial y atribución; conviene revisar ambas antes de un despliegue comercial.
- Cuantización Q4_K_M: pérdida de precisión respecto al modelo en fp16/bf16, con mayor riesgo de alucinación y degradación en tareas sensibles a precisión numérica o de código.
- Sesgos y alucinaciones del modelo base: no hay información específica en la tarjeta; aplican los conocidos de Llama 3.3 Instruct.
- Idiomas soportados: no disponibles en la información proporcionada.
- Dependencia de hardware: orientado a AMD gfx1151; no hay datos de funcionamiento en otras GPU AMD o NVIDIA.
- Repo de 0,0 GB reportados en Hugging Face, lo que sugiere que los pesos pueden no estar alojados íntegramente en el repo o que la metadata no refleja el tamaño real; verificar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Llama-3.3-70B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
