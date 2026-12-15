# loom-draft/MaziyarPanahi-Qwen3-1.7B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-1.7B-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `MaziyarPanahi/Qwen3-1.7B-GGUF`, concretamente el fichero `Qwen3-1.7B.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port` (sin ningún LLM en el bucle de generación), orientada al stack `ROCm/hrx-system` y a GPUs AMD, con mención explícita a Strix Halo (gfx1151).

El modelo subyacente es Qwen3-1.7B en cuantización Q4_K_M, un transformer denso de 1.700 millones de parámetros con licencia MIT. El interés de este repositorio no reside en el modelo en sí, sino en el formato de empaquetado: permite servir el GGUF mediante `loom-serve` o Lemonade con una API compatible con OpenAI (`/v1/chat/completions`), sin recompilar el modelo.

Es relevante ahora porque representa un runtime alternativo para inferencia local en hardware AMD, aunque se trata de un borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas y que las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), empaquetado en runtime Loom |
| Parámetros totales | 1.700 millones (1.7B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantización | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como `program/*.loom` y `weights.loom` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Tamaño del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Versión de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de la familia Qwen3 con 1.700 millones de parámetros. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para esta variante concreta; esos datos corresponden a la model card original de Qwen3 y no se incluyen aquí.

La innovación técnica de este repositorio es el propio formato Loom: `loom-port` (commit `40c6eb6cf9`, construido contra `ROCm/hrx-system` `4804a0259e`) genera programas `.loom` y un fichero `weights.loom` a partir del GGUF original, junto con `model.json`, `tokenizer.json`, `llm_config.json` e `info.json`. El runtime `loom-serve` expone una API compatible con OpenAI. La tarjeta indica que la decodificación especulativa, el razonamiento con esfuerzo configurable, la entrada de imagen y la entrada/salida de audio no aplican a este paquete. El soporte de tool calling, el modo de razonamiento y el muestreo figuran como "no determinado".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con salida máxima de 4.096 tokens.
- Concurrencia de una única petición simultánea.
- Tool calling: no determinado en la información proporcionada.
- Razonamiento / modo thinking: no determinado en la información proporcionada.
- Esfuerzo de razonamiento configurable: no aplica.
- Decodificación especulativa: no aplica.
- Entrada de imagen: no aplica.
- Entrada y salida de audio: no aplica.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD: el paquete se sirve con `loom-serve` o Lemonade y responde a peticiones OpenAI-style, lo que permite integrarlo en clientes existentes sin cambiar el código de la aplicación.
- Prototipado de aplicaciones de chat con contexto largo: la ventana de 40.960 tokens permite procesar documentos extensos o historiales de conversación largos en un único prompt.
- Evaluación comparativa de runtimes de inferencia: el repositorio incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, entre otras) que permiten contrastar la salida de Loom frente a llama.cpp sobre el mismo GGUF.
- Despliegue en Strix Halo (gfx1151): el paquete está orientado explícitamente a AMD Ryzen AI Max+ 395, con opciones de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).
- Generación de texto en entornos con requisitos de licencia permisiva: la licencia MIT del modelo base facilita su uso comercial y su redistribución.
- Integración en pipelines de CI para validar kernels generados: las puertas de corrección descritas en la tarjeta están pensadas para ejecutarse mediante `loom-benchmark` y comparar frente a implementaciones de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección figuran como "not yet re-measured".

| Puerta | Descripción | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a referencias | No medida |
| `golden` | Tokens greedy y top-5 log-probs frente a llama.cpp | No medida |
| `compare` | Salida greedy frente a llama.cpp, token a token | No medida |
| `kl` | Distancia de probabilidades frente a la matemática exacta del modelo | No medida |
| `consistency` | Peticiones concurrentes frente a peticiones aisladas | No medida |
| `sampling` | Comportamiento de temperature, top_k y seed | No medida |
| `logits` | Lectura de logits en host | No medida |
| `agent` | Bucle multi-turno de tool calling | No medida |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint es Q4_K_M de 1.7B, lo que en la práctica lo sitúa en el rango de pocos gigabytes, pero la tarjeta no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la sección de rendimiento de la tarjeta.
- Compatibilidad con GPU de consumo: no disponible; el paquete está orientado a AMD con ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen3-1.7B-loom`) y descarga con `loom-fetch`.
- Advertencia de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Qwen3-1.7B-loom` | 1.7B | 40.960 tokens | Loom (`.loom`, `model.json`) | MIT | Borrador; runtime `loom-serve` orientado a AMD |
| `MaziyarPanahi/Qwen3-1.7B-GGUF` | 1.7B | No disponible | GGUF | MIT | Checkpoint de origen, cuantización Q4_K_M |
| Qwen3-1.7B (modelo original) | 1.7B | No disponible en la información proporcionada | Safetensors | MIT | Modelo base de la familia Qwen3 |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el paquete procede de un commit concreto de `loom-port` y requiere compilar `loom-serve` manualmente; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no lo sirven.
- Sin evidencia de corrección: todas las puertas de corrección figuran como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de paridad con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput para este paquete.
- Capacidades sin determinar: tool calling, modo de razonamiento y comportamiento de muestreo figuran como "not determined".
- Concurrencia limitada a una única petición simultánea.
- Salida máxima de 4.096 tokens por petición, lo que puede ser insuficiente para tareas de generación extensa.
- Idiomas soportados no disponibles en la información proporcionada.
- Sesgos y riesgo de alucinación: no se documentan en la información proporcionada; son inherentes al modelo base Qwen3-1.7B.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y redistribución.
- El repositorio aparece con 0 descargas y 0 likes y un tamaño declarado de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que los metadatos no reflejan el contenido real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-1.7B-loom
- Modelo base (GGUF): https://huggingface.co/MaziyarPanahi/Qwen3-1.7B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
