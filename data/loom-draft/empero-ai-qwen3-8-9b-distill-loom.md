# loom-draft/empero-ai-Qwen3.8-9B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-9B-Distill-loom` es un paquete de despliegue para el runtime Loom de AMD, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `Qwen3.8-9B-Q4_K_M.gguf` del modelo base `empero-ai/Qwen3.8-9B-Distill-GGUF` en forma de programas `.loom`, un `model.json` y un tokenizador, generados con la herramienta `loom-port` (commit `40c6eb6cf9`) contra `ROCm/hrx-system` (commit `4804a0259e`).

El objetivo es ejecutar el modelo Qwen3.8-9B destilado en cuantizacion Q4_K_M sobre aceleradores AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), sirviendo una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade. Es relevante porque ofrece una via de ejecucion nativa en ROCm/hrx para un modelo de 9B cuantizado a 4 bits, con un contexto declarado de 40.960 tokens por peticion y 4.096 tokens maximos de salida.

El paquete se publica como borrador: el runtime que lo sirve no esta incluido en la version publicada de hrx-loom 0.3.0 ni en Lemonade, y las mediciones de rendimiento y las puertas de correccion sobre Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.8-9B-Distill; el paquete no la documenta) |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas Loom (`program/*.loom`, `weights.loom`) |
| Tamano del repo | 0.0 GB (segun Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | empero-ai/Qwen3.8-9B-Distill-GGUF @ `760121c` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base: el paquete Loom solo describe el proceso de empaquetado. El checkpoint de origen es `Qwen3.8-9B-Q4_K_M.gguf`, un GGUF cuantizado a Q4_K_M del modelo `Qwen3.8-9B-Distill`, que por su nombre corresponde a un modelo destilado de 9.000 millones de parametros de la familia Qwen3.8. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo original.

La parte especifica de este repositorio es el pipeline de generacion: `loom-port` traduce el GGUF a programas `.loom` y un fichero `weights.loom`, junto con `tokenizer.json`, `llm_config.json`, `model.json` (con bloqueo de sha256) e `info.json` con las mediciones. La generacion se hizo sin LLM en el bucle. El runtime usa `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la tarjeta; existe una puerta `agent` de llamadas a herramientas multi-turno, pero sin medicion registrada.
- Razonamiento / modo thinking: estado "no determinado"; existe la puerta `agent_think_off`, sin medicion registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado "no determinado"; la puerta `sampling` no tiene medicion registrada.
- Multilingue: no disponible.
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: ejecutar un modelo de 9B en Q4_K_M sobre Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, sin GPU discreta, usando el pool de memoria fijo para evitar crecimiento dinamico.
- Asistente conversacional con contexto largo: el limite de 40.960 tokens por peticion permite mantener conversaciones multi-turno o procesar documentos de decenas de miles de tokens en una sola llamada.
- Sustitucion de llama.cpp en entornos ROCm: el paquete esta disenado como alternativa nativa a llama.cpp sobre hrx/ROCm, con puertas de correccion que comparan tokens greedy y log-probs top-5 frente a la referencia de llama.cpp.
- Prototipado de API compatible con OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar cualquier cliente OpenAI (curl, SDK de Python, frameworks de agentes) sin adaptadores.
- Evaluacion de la cadena de herramientas Loom: servir como banco de pruebas para `loom-port`, `loom-fetch` y `loom-serve` en un modelo de 9B cuantizado, validando el empaquetado y la fidelidad numerica.
- Despliegue via Lemonade: `lemonade pull loom-draft/empero-ai-Qwen3.8-9B-Distill-loom` integra el paquete en el gestor de modelos de Lemonade para entornos de escritorio AMD.
- Generacion de codigo y texto en local: al tratarse de un derivado de Qwen3.8-9B destilado, es apto para tareas de generacion de codigo y texto en estaciones de trabajo con memoria unificada, siempre que se validen las puertas de correccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados sobre Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada.

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de kernels generados frente a referencia | no medido |
| `golden` | Tokens greedy y log-probs top-5 de llama.cpp sobre el mismo GGUF, prompts cortos y documentos de 1k-32k | no medido |
| `compare` | Salida greedy frente a llama.cpp, token a token | no medido |
| `kl` | Distancia de probabilidades del siguiente token frente a la matematica exacta (f32) | no medido |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | no medido |
| `consistency` | Peticiones concurrentes iguales a peticiones aisladas | no medido |
| `spec` | Decodificacion especulativa activada igual a desactivada | no medido |
| `agent` | Bucle multi-turno de tool calling frente a llama.cpp | no medido |
| `sampling` | Comportamiento de temperature, top_k, seed y penalizaciones | no medido |
| `logits` | Lectura de logits en host (`llm.logits`) | no medido |
| `decision` | Respuestas de decision (choice, score, noul probabilities) | no medido |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un GGUF Q4_K_M de 9B, el peso de los parametros ronda los 5-6 GB, mas el pool de memoria fijo que reserva `--pool_backing=fixed` y el espacio para 40.960 tokens de contexto.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo mencionado en la tarjeta.
- GPU consumer: no hay datos para RTX 4090 ni otras GPU NVIDIA; el paquete esta orientado a ROCm/hrx y no documenta compatibilidad con CUDA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y descarga con `loom-fetch`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisito de version: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento sobre Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| `loom-draft/empero-ai-Qwen3.8-9B-Distill-loom` | 9B (Q4_K_M) | 40.960 tokens | MIT | GGUF empaquetado en programas Loom; `loom-serve` / Lemonade | Borrador; sin mediciones |
| `empero-ai/Qwen3.8-9B-Distill-GGUF` | 9B (Q4_K_M) | no disponible | no disponible | GGUF; llama.cpp y similares | Modelo base del paquete |
| Modelos Qwen3.8-9B en formato GGUF estandar | 9B | no disponible | no disponible | GGUF; llama.cpp, Ollama, vLLM | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base del que deriva el paquete, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La diferencia principal frente al GGUF original es el runtime: el paquete Loom no es un checkpoint nuevo, sino una traduccion del mismo GGUF a programas `.loom` para ROCm/hrx.

## Limitaciones y advertencias

- Paquete en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.
- Sin mediciones de rendimiento ni de correccion: todas las puertas de la tarjeta aparecen como "no medido" sobre Strix Halo, por lo que no hay evidencia publicada de fidelidad numerica frente a llama.cpp.
- Tool calling, razonamiento y muestreo estan marcados como "no determinado"; no se debe asumir su funcionamiento en produccion sin validacion previa.
- La entrada de imagen no esta soportada por Loom aunque el modelo original si la admite.
- Concurrencia limitada a una peticion simultanea, lo que restringe el uso en servidores con varios usuarios.
- Salida maxima de 4.096 tokens por peticion, muy por debajo del contexto de 40.960 tokens.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento del modelo base; al ser un modelo destilado de 9B, cabe esperar las limitaciones tipicas de esa escala, pero no estan documentadas.
- Licencia MIT declarada en la tarjeta; no se documentan restricciones adicionales del modelo base.
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los pesos no estan incluidos o no se han contabilizado; el paquete depende de `loom-fetch` para descargar el checkpoint de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-9B-Distill-loom
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (commit de generacion): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
