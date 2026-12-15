# loom-draft/MaziyarPanahi-Meta-Llama-3-8B-Instruct-loom

## Resumen

`loom-draft/MaziyarPanahi-Meta-Llama-3-8B-Instruct-loom` es un paquete de ejecución para AMD Loom (formato `.loom`, con programas `.loom` generados y una tarjeta `model.json`) construido sobre el checkpoint GGUF sin modificar `MaziyarPanahi/Meta-Llama-3-8B-Instruct-GGUF`, en concreto el archivo `Meta-Llama-3-8B-Instruct.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), sin ningún LLM en el bucle de generación.

El interés de este repositorio no es el modelo en sí —Llama 3 8B Instruct, un transformer denso de 8.000 millones de parámetros de Meta AI, en su variante cuantizada Q4_K_M y adaptada al formato de chat por MaziyarPanahi— sino el hecho de que demuestra la portabilidad de pesos GGUF a un runtime alternativo orientado a GPUs AMD (gfx1151, "Strix Halo", Ryzen AI Max+ 395). Se trata de un borrador de runtime: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y de corrección en Strix Halo están pendientes de repetir.

La relevancia actual es acotada pero específica: sirve como referencia para quien quiera ejecutar Llama 3 8B Instruct en hardware AMD con una pila distinta de llama.cpp, exponiendo una API compatible con OpenAI (`/v1/chat/completions`), y documenta de forma explícita qué capacidades están soportadas y cuáles no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia Llama 3 de Meta AI); empaquetado como programas Loom generados por `loom-port` |
| Parametros totales | 8.000 millones (8B), según el modelo base Llama 3 8B Instruct |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens por petición (según la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom distribuye `weights.loom` generado a partir de ese GGUF |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT (según la tarjeta del paquete Loom); el modelo base Llama 3 tiene su propia licencia comunitaria de Meta |
| Formato de pesos | GGUF de origen (`Meta-Llama-3-8B-Instruct.Q4_K_M.gguf`); empaquetado final en `weights.loom` y `program/*.loom`, más `tokenizer.json`, `llm_config.json`, `model.json` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI: `/v1/chat/completions` |
| Versión de tarjeta | `loom-card/3`; generador de tarjeta `7742274` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3 8B Instruct de Meta AI: un transformer denso decoder-only de 8.000 millones de parámetros, ajustado con instrucciones y con una ventana de contexto nativa de 8.192 tokens. La tarjeta de este repositorio no aporta datos propios de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO); esa información corresponde a la documentación original de Llama 3 y no se detalla aquí.

La innovación técnica de este paquete es de despliegue, no de modelado: `loom-port` traduce el GGUF a programas `.loom` y a un `weights.loom`, con un `model.json` que fija los archivos fuente por SHA-256 (verificado por `loom-fetch`). El checkpoint de origen está fijado en el commit `4ece958` del repositorio `MaziyarPanahi/Meta-Llama-3-8B-Instruct-GGUF`. El paquete se construyó contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime propios de `loom-port`; por eso se marca como borrador y requiere compilar `loom-serve` desde ese mismo commit de `loom-port` (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). La tarjeta no menciona decodificación especulativa, atención lineal ni otras optimizaciones de arquitectura: la fila de decodificación especulativa figura como "not applicable".

## Capacidades

- Generación de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 8.192 tokens por petición, suficiente para conversaciones multi-turno y documentos de tamaño medio.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia de una sola petición simultánea.
- Tool calling / function calling: no soportado (marcado como "not applicable" en la tarjeta).
- Modo de razonamiento o "thinking": no soportado (etiquetas think no aplicables).
- Decodificación especulativa: no soportada.
- Entrada de imagen y entrada/salida de audio: no soportadas.
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): estado "not determined" en la tarjeta; no hay evidencia registrada.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Evaluación de runtimes alternativos en AMD: usar este paquete para comparar el rendimiento y la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF Q4_K_M en una GPU gfx1151 (Ryzen AI Max+ 395), aprovechando que la tarjeta define puertas de corrección (`golden`, `compare`, `kl`, `consistency`) pensadas exactamente para esa comparación.
- Servicio local de chat con API OpenAI: desplegar `loom-serve` en una máquina con GPU AMD y consumir el endpoint `/v1/chat/completions` desde clientes que ya hablan el protocolo de OpenAI, sin adaptar el código de integración.
- Asistentes conversacionales de un solo hilo: con 8.192 tokens de contexto y una concurrencia de 1, encaja en escenarios de usuario único como un asistente personal o una herramienta de escritorio que mantiene el historial de la conversación.
- Resumen y reescritura de documentos medios: la ventana de 8.192 tokens permite procesar artículos, informes o hilos de correo completos en una sola petición, con salidas de hasta 4.096 tokens.
- Prototipado de pipelines de generación de texto en entornos ROCm: al estar empaquetado con `model.json` y `model.json.lock` con verificación SHA-256, resulta adecuado para reproducir experimentos con versiones fijadas de pesos y runtime.
- Banco de pruebas de corrección numérica: las puertas `kl` y `logits` de `loom-benchmark` permiten medir la cercanía de las probabilidades de siguiente palabra de Loom frente a una ejecución f32 del mismo GGUF, útil para validar kernels generados antes de llevar un modelo a producción.
- Integración vía Lemonade: el flujo `lemonade pull loom-draft/MaziyarPanahi-Meta-Llama-3-8B-Instruct-loom` está documentado, aunque la tarjeta advierte de que la versión publicada de Lemonade todavía no puede servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay comparativa de rendimiento frente a llama.cpp para este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del checkpoint Q4_K_M de 8B, el peso ronda los 4,9 GB, pero la tarjeta no publica cifras de memoria del paquete Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el dispositivo `amdgpu://` y `--pool_backing=fixed` para comprometer el pool de memoria por adelantado.
- Compatibilidad con GPU consumer: no confirmada; el paquete está orientado a ROCm/AMD y no se documenta soporte en GPUs NVIDIA ni en GPUs AMD de escritorio distintas de gfx1151.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit `40c6eb6cf9` de `loom-port`) y Lemonade (`lemonade pull`), con la advertencia de que la versión publicada de Lemonade aún no sirve estos programas. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Ajustes de ejecución relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU); las mediciones de la tarjeta usan ese valor.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Meta-Llama-3-8B-Instruct-loom` | 8B denso | 8.192 tokens | `.loom` + `weights.loom`, runtime Loom (`loom-serve`) | MIT (paquete) | Borrador; gates y rendimiento sin medir |
| `MaziyarPanahi/Meta-Llama-3-8B-Instruct-GGUF` | 8B denso | 8.192 tokens | GGUF (Q4_K_M y otras) | Licencia de Llama 3 | Modelo base del paquete; ejecutable en llama.cpp |
| Llama 3 8B Instruct (Meta AI, original) | 8B denso | 8.192 tokens | Safetensors / pesos originales | Licencia comunitaria de Llama 3 | Referencia canónica del modelo |

La comparación relevante es de empaquetado y runtime, no de calidad de modelo: los tres comparten pesos equivalentes. La diferencia está en el formato de distribución (`.loom` frente a GGUF o safetensors), en el runtime (Loom frente a llama.cpp o frameworks estándar) y en la madurez (borrador con gates pendientes frente a ecosistemas consolidados). No hay datos de rendimiento comparado disponibles para este paquete.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` (`40c6eb6cf9`) y requieren compilar `loom-serve` desde ese mismo commit; `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos todavía.
- Ausencia total de evidencia de corrección: todas las puertas de `loom-benchmark` figuran como "not yet re-measured", de modo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput para Strix Halo.
- Concurrencia limitada a una petición simultánea, lo que descarta despliegues multiusuario sin escalado horizontal.
- Sin soporte de tool calling, razonamiento, decodificación especulativa, visión ni audio.
- Comportamiento de muestreo sin determinar: `temperature`, `top_k`, `seed` y penalizaciones no tienen estado confirmado.
- Licencia: el paquete declara MIT, pero los pesos subyacentes son de Llama 3 y están sujetos a la licencia comunitaria de Meta; conviene verificar las condiciones de uso comercial de esa licencia antes de producir.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta; no hay señales de adopción ni de mantenimiento.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; son los inherentes al modelo base Llama 3 8B Instruct.
- Idiomas soportados: no documentados en la tarjeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Meta-Llama-3-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/Meta-Llama-3-8B-Instruct-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
