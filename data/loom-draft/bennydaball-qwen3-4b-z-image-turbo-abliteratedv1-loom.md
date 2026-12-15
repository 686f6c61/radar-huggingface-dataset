# loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom

## Resumen

`loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom` es un paquete de runtime en formato Loom (`.loom` y `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1` (concretamente el fichero `Z-Image-AbliteratedV1.Q4_K_M.gguf`). No es un modelo entrenado por el autor del repositorio, sino una reempaquetadura de un fine-tune comunitario de Qwen3 de 4 000 millones de parámetros, cuantizado en Q4_K_M, orientada a la pila de inferencia Loom sobre GPUs AMD (ROCm/hrx-system).

El interés del paquete es que permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). La model card advierte de que se trata de un runtime en borrador: los programas se generaron con el commit `40c6eb6cf9` de `loom-port` contra `ROCm/hrx-system` `4804a0259e`, y ni la versión publicada de `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavía sin recompilar `loom-serve` desde ese mismo commit.

El repositorio tiene 0 descargas y 0 likes, tamaño de 0,0 GB y fecha de creación 2026-12-15. La información disponible es escasa: la model card no documenta el entrenamiento del modelo base, y la mayoría de las puertas de corrección aparecen como "not yet re-measured".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles concretos no disponibles) |
| Parametros totales | 4 000 millones (según el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40 960 tokens por petición (límite configurado en el preset) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom incluye `weights.loom` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Z-Image-AbliteratedV1.Q4_K_M.gguf`); empaquetado como programas `.loom` y `weights.loom` |
| Tokens máximos de salida | 4 096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Modelo base | `BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1` @ `f3b6fc6` |
| Generador | `loom-port` commit `40c6eb6cf9` sobre `ROCm/hrx-system` `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` (generador `7742274`) |

## Arquitectura y entrenamiento

El paquete no aporta información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Por el nombre del checkpoint (`Qwen3-4b`), se trata de un fine-tune comunitario de la familia Qwen3 de 4 000 millones de parámetros, cuantizado a Q4_K_M en formato GGUF. La model card no documenta número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se describe ninguna innovación técnica del modelo base.

Lo que sí documenta la tarjeta es la capa de runtime: `loom-port` genera programas `.loom` (kernels y grafo de ejecución) a partir del GGUF sin modificar, junto con `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente, `info.json` con mediciones y evidencias de gates, y `REPORT.md` con el detalle de cómo se midieron los valores. El servidor `loom-serve` expone una API estilo OpenAI y acepta los parámetros `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). La tarjeta indica que las mediciones de rendimiento usan esa configuración.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40 960 tokens por petición, con salida limitada a 4 096 tokens.
- Concurrencia de una sola petición simultánea.
- Tool calling: estado "not determined" en la tabla de características.
- Razonamiento / thinking: estado "not determined"; el parámetro de esfuerzo de razonamiento no es aplicable.
- Entrada de imagen: estado "not determined".
- Entrada y salida de audio: estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Decodificación especulativa: no aplicable.
- Capacidades multilingües: no disponibles (idiomas no declarados en la tarjeta).

## Casos de uso

- Servir un asistente conversacional local en un APU AMD Strix Halo: el paquete está pensado para `loom-serve` sobre `amdgpu://` con `--pool_backing=fixed`, de modo que un Ryzen AI Max+ 395 puede atender un endpoint `/v1/chat/completions` sin GPU discreta, con contexto de 40 960 tokens y una petición concurrente.
- Integración en Lemonade como backend de chat: la tarjeta documenta `lemonade pull loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom`, aunque advierte de que la versión publicada de Lemonade todavía no puede servir estos programas sin la revisión de `hrx-loom` correspondiente.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `consistency`, `agent`) diseñadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que lo hace útil como banco de pruebas de kernels generados.
- Prototipado de agentes con tool calling: la puerta `agent` contempla bucles multi-turno con renderizado exacto del prompt, reutilización de historial y validez de las llamadas a herramientas, aunque su estado actual es "not yet re-measured".
- Chat de documentación larga: con 40 960 tokens de contexto por petición, el modelo puede recibir documentos extensos (la puerta `golden` menciona documentos de 1k a 32k tokens) para tareas de resumen o preguntas y respuestas, siempre con una sola petición concurrente.
- Despliegue en entornos con requisitos de licencia permisiva: el paquete se distribuye bajo MIT, lo que facilita su inclusión en prototipos y productos internos, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay comparativa de rendimiento frente a llama.cpp publicada para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con pesos Q4_K_M de un modelo de 4 000 millones de parámetros, la huella de pesos ronda los 2,5-3 GB, a lo que hay que sumar la caché KV para 40 960 tokens de contexto y el pool de memoria fijo que reserva `--pool_backing=fixed`.
- GPU objetivo: APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta. No se documentan otras GPU AMD ni NVIDIA.
- GPU de consumo: no hay datos de compatibilidad con RTX 4090 u otras GPU de consumo; el paquete está generado para `amdgpu://` y ROCm.
- Opciones de despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que hay que recompilarlo desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade como cliente. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con este paquete concreto.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom` | 4 000 M (según nombre) | 40 960 tokens | MIT | Paquete Loom en HF, runtime en borrador | 0 descargas, 0 likes; gates sin re-medir |
| `BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1` | 4 000 M (según nombre) | no disponible | MIT (según metadatos del paquete) | Checkpoint GGUF en HF | Modelo base del paquete; sin datos de benchmarks en la información disponible |
| Qwen3-4B (modelo original de la familia) | 4 000 M | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible en la información proporcionada | Referencia nominal de la familia; no se han aportado datos comparativos |

No se dispone de datos de rendimiento que permitan comparar el paquete con alternativas de la misma categoría.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra un commit concreto de `loom-port` y `ROCm/hrx-system`; ni `hrx-loom` 0.3.0 ni Lemonade pueden servirlos sin recompilar `loom-serve` desde ese commit.
- Concurrencia limitada a una sola petición simultánea, lo que descarta cargas de producción con múltiples usuarios.
- Salida máxima de 4 096 tokens por petición, inferior al contexto de entrada de 40 960 tokens.
- La mayoría de las puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `agent`, etc.) no tienen mediciones registradas, por lo que no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento, entrada de imagen, audio y muestreo figuran como "not determined": no se puede asumir su funcionamiento en producción.
- No se declaran idiomas soportados ni se documentan sesgos, riesgo de alucinación o comportamiento multilingüe del modelo base.
- El modelo base es un fine-tune comunitario con nombre que sugiere una modificación ("Abliterated") cuyos efectos sobre el comportamiento no están documentados en la información disponible.
- Aunque la licencia del paquete es MIT, no se detallan las condiciones del modelo base más allá de la etiqueta de licencia heredada.
- Repositorio sin tracción (0 descargas, 0 likes) y con tamaño de 0,0 GB, lo que sugiere que los ficheros de pesos pueden no estar presentes o no haberse medido correctamente.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom
- Modelo base: https://huggingface.co/BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1
- `loom-port` (generador): https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
