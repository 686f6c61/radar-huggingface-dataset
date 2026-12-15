# loom-draft/MaziyarPanahi-Qwen3-0.6B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-0.6B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `MaziyarPanahi/Qwen3-0.6B-GGUF` en su variante `Qwen3-0.6B.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el proceso de generación. No es un modelo nuevo ni un fine-tuning: es una reempaquetadura del Qwen3-0.6B de Qwen (0,6 mil millones de parámetros, cuantización Q4_K_M) para ejecutarse sobre la pila ROCm/hrx-system en GPUs AMD, en concreto orientada a Strix Halo (gfx1151).

Su relevancia es de infraestructura más que de modelado: permite servir Qwen3-0.6B en hardware AMD mediante `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`), con un contexto declarado de 40.960 tokens por petición y hasta 4.096 tokens de salida. Es un artefacto en estado de borrador (*draft runtime*): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección en Strix Halo aparecen como no re-medidas.

El repositorio tiene 0 descargas y 0 likes, tamaño de 0,0 GB y licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (segun el nombre del checkpoint base Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado en programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0,0 GB |
| Modelo base | MaziyarPanahi/Qwen3-0.6B-GGUF @ `16d7510` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

La tarjeta no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento; se limita a indicar que el paquete se genera a partir del GGUF `Qwen3-0.6B.Q4_K_M.gguf` de `MaziyarPanahi/Qwen3-0.6B-GGUF` sin modificarlo. Por tanto, no hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica del artefacto está en la capa de ejecución: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` contra ROCm/hrx-system (`4804a0259e`) con backports de runtime propios. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256 (verificados por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El servidor expone un endpoint compatible con OpenAI y admite los parámetros de ejecución `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria reservado por adelantado). La decodificación especulativa y el razonamiento con esfuerzo configurable figuran como no aplicables en esta configuración.

## Capacidades

- Generación de texto en un único turno o conversación corta mediante `/v1/chat/completions` con formato de mensajes tipo OpenAI.
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos en una sola pasada.
- Salida de hasta 4.096 tokens por petición (límite del preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificación especulativa: no aplicable.
- Muestreo (temperatura, top_k, semilla): estado "no determinado".
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de chat en GPUs AMD: el paquete permite levantar un endpoint compatible con OpenAI (`/v1/chat/completions`) en una máquina con Strix Halo (gfx1151) usando `loom-serve`, útil para prototipos de asistentes conversacionales sin depender de CUDA.
- Procesamiento de documentos largos en una sola pasada: con 40.960 tokens de contexto por petición, el modelo puede resumir o extraer información de contratos, informes o transcripciones de hasta decenas de miles de tokens sin troceado previo.
- Evaluación comparativa de runtimes: el paquete está diseñado para compararse token a token contra la referencia de llama.cpp sobre el mismo GGUF (puertas `golden`, `compare`, `kl`), por lo que sirve para validar la fidelidad numérica de la pila Loom frente a llama.cpp en hardware AMD.
- Integración en Lemonade: la instalación prevista es `lemonade pull loom-draft/MaziyarPanahi-Qwen3-0.6B-loom`, lo que permite incorporar el modelo a un servidor local gestionado por Lemonade una vez que la versión publicada de hrx-loom incluya la revisión necesaria.
- Generación de texto de bajo coste en entornos con VRAM limitada: al tratarse de un modelo de 0,6 mil millones de parámetros en Q4_K_M, es adecuado para tareas de clasificación, etiquetado o generación breve en equipos con recursos modestos.
- Banco de pruebas para desarrollo de kernels: las puertas `kernel_tests` y `logits` del proyecto loom-benchmark permiten usar este paquete como caso de prueba para validar kernels generados contra implementaciones de referencia.
- Automatización de pruebas de regresión de inferencia: las puertas `consistency`, `sampling` y `decision` están pensadas para comprobar que peticiones concurrentes, parámetros de muestreo y respuestas de decisión coinciden con la referencia de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas, sin evidencia registrada.

| Puerta | Estado en Strix Halo |
|---|---|
| `kernel_tests` | no re-medida |
| `golden` | no re-medida |
| `compare` | no re-medida |
| `kl` | no re-medida |
| `vision` | no re-medida |
| `consistency` | no re-medida |
| `spec` | no re-medida |
| `agent` | no re-medida |
| `agent_think_off` | no re-medida |
| `sampling` | no re-medida |
| `logits` | no re-medida |
| `decision` | no re-medida |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 0,6 mil millones de parámetros en Q4_K_M ocupa del orden de 0,4-0,5 GB de pesos, pero la tarjeta no publica cifras de memoria del runtime.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a través de ROCm/hrx-system.
- Compatibilidad con GPU NVIDIA o consumer GPU de otras marcas: no disponible; el paquete está generado contra el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalación con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que esa versión publicada no puede servir estos programas y hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen3-0.6B-loom`).
- Descarga de artefactos: `loom-fetch huggingface:loom-draft/MaziyarPanahi-Qwen3-0.6B-loom:chat --output=Qwen3-0.6B`.
- Latencia y throughput: no disponibles; no hay mediciones registradas para este paquete.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para este paquete, por lo que la comparación se limita a características declaradas.

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/MaziyarPanahi-Qwen3-0.6B-loom | 0,6 B (Q4_K_M) | 40.960 tokens | Loom (`loom-serve`, Lemonade) sobre ROCm/hrx-system | MIT | Borrador; sin mediciones re-medidas |
| MaziyarPanahi/Qwen3-0.6B-GGUF | 0,6 B (Q4_K_M) | no disponible | GGUF (llama.cpp) | MIT (heredada) | Modelo base del paquete |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible | safetensors / GGUF | no disponible en la informacion | Modelo original de Qwen |

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `40c6eb6cf9` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas de calidad figuran como no re-medidas en Strix Halo, por lo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput para este paquete.
- Tool calling y modo thinking sin determinar: la tarjeta marca ambas capacidades como "not determined", de modo que no deben asumirse en producción.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servicios con carga concurrente.
- Dependencia de hardware AMD: el backend es `amdgpu://`; no se documenta soporte para otras GPU.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada; al ser un modelo de 0,6 mil millones de parámetros, la tarjeta no aporta evaluación alguna al respecto.
- Idiomas soportados no documentados en la tarjeta.
- Licencia MIT heredada del modelo base; no se indican restricciones adicionales en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-0.6B-loom
- Modelo base (GGUF): https://huggingface.co/MaziyarPanahi/Qwen3-0.6B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
