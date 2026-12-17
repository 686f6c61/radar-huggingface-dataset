# loom-draft/lmstudio-community-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` de `lmstudio-community/Qwen4-35B-A3B-GGUF`. No es un modelo entrenado desde cero ni un fine-tuning: es una conversión de formato producida por la herramienta `loom-port` (sin LLM en el bucle) para ejecutar el GGUF sin modificar sobre el runtime Loom de ROCm (`hrx-system`), orientado a GPUs AMD, en particular Strix Halo (gfx1151).

El modelo subyacente es Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, distribuido en cuantizacion Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un limite de contexto de 40.960 tokens por peticion, 4.096 tokens maximos de salida y una sola peticion concurrente.

Su relevancia es acotada y experimental: se trata de un borrador de runtime (`loom-draft`) cuyas puertas de correccion y medidas de rendimiento no han sido re-medidas todavia, y que no puede servirse con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin compilar `loom-serve` desde un commit concreto. Es util como referencia para quien evalue el ecosistema Loom sobre hardware AMD, no como opcion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (heredada de Qwen4-35B-A3B; detalles de capas no disponibles) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, notacion A3B) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (gfx1151) via ROCm/hrx-system |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo subyacente en la documentacion proporcionada: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. El nombre `Qwen4-35B-A3B` indica una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos, pero no se detallan el numero de expertos, la dimension oculta ni el mecanismo de enrutamiento.

Lo especifico de este repositorio es el pipeline de conversion: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` (revision `bfb8d61` de `lmstudio-community/Qwen4-35B-A3B-GGUF`), compilados contra ROCm/hrx-system `4804a0259e` con backports del runtime de loom-port. El paquete incluye `model.json` con hashes sha256 de los ficheros fuente, `tokenizer.json`, `llm_config.json`, `info.json` con las medidas y evidencias de gates, y `REPORT.md` con la metodologia de medida. La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto y chat mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y salida de hasta 4.096 tokens.
- Tool calling: estado "no determinado" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el esfuerzo de razonamiento tampoco esta determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: limitada a 1 peticion simultanea.
- Multilingue: no disponible (idiomas no declarados en la tarjeta).

## Casos de uso

- Evaluacion de runtimes alternativos en AMD: el paquete sirve para comparar el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF en Strix Halo, usando los gates `golden`, `compare` y `kl` una vez re-medidos.
- Pruebas de integracion con clientes OpenAI: al exponer `/v1/chat/completions`, permite apuntar SDKs y frameworks existentes (por ejemplo, clientes de la API de OpenAI) a un endpoint local en `127.0.0.1:8080` sin adaptadores.
- Desarrollo de aplicaciones de chat con contexto largo: los 40.960 tokens por peticion permiten procesar documentos de decenas de miles de tokens en un unico turno, util para resumenes y preguntas sobre documentos extensos.
- Prototipado de asistentes sobre hardware de escritorio AMD: con cuantizacion Q4_K_M y 3B parametros activos, el modelo es candidato para ejecucion local en equipos con Ryzen AI Max+ 395, aunque el rendimiento no esta medido en este paquete.
- Validacion de kernels generados: los tests `kernel_tests` comparan los kernels `.loom` generados contra implementaciones de referencia, lo que permite usar el paquete como banco de pruebas para el compilador de loom-port.
- Reproduccion de referencia con llama.cpp: el gate `golden` graba tokens greedy y top-5 log-probs de llama.cpp sobre el mismo GGUF con prompts cortos y documentos de 1k a 32k tokens, util para auditar divergencias numericas entre backends.
- Integracion en Lemonade: el paquete esta pensado para `lemonade pull loom-draft/lmstudio-community-Qwen4-35B-A3B-loom`, aunque con las versiones publicadas actuales no puede servirse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no han sido re-medidos todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. Con 35B parametros en Q4_K_M y 3B activos, la huella de pesos es del orden de decenas de GB, pero no se publica una cifra medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante ROCm/hrx-system; es el unico hardware mencionado.
- GPU consumer: no hay datos para GPUs NVIDIA ni para modelos concretos de AMD distintos de Strix Halo.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que las versiones publicadas no sirven estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel) o Lemonade (`lemonade pull`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Opciones de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-Qwen4-35B-A3B-loom` | 35B totales / 3B activos | 40.960 tokens | Loom (`.loom`) | MIT | Borrador de runtime, gates sin re-medir, solo Strix Halo |
| `lmstudio-community/Qwen4-35B-A3B-GGUF` | 35B totales / 3B activos | no disponible en esta ficha | GGUF | MIT (heredada) | Checkpoint fuente, ejecutable con llama.cpp/LM Studio |
| Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | no disponible en esta ficha | safetensors (presumible) | MIT (heredada) | Modelo original con soporte de imagen |

La comparativa se limita al mismo modelo en distintos formatos; no se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `c78994a957` y no pueden servirse con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna puerta de correccion ha sido re-medida en Strix Halo; la tarjeta indica que "una puerta sin ejecucion registrada no muestra evidencia".
- Rendimiento desconocido: no hay medidas de latencia, throughput ni comparacion con llama.cpp para este paquete.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo figuran como "no determinado".
- Vision no disponible: aunque el modelo upstream soporta entrada de imagen, Loom no la soporta en este paquete.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor con multiples usuarios.
- Salida maxima de 4.096 tokens por peticion, insuficiente para tareas de generacion larga.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada.
- Licencia MIT declarada en la tarjeta, pero conviene verificar la licencia del checkpoint base antes de uso comercial.
- Dependencia de hardware: solo se documenta Strix Halo (gfx1151); no hay garantia de funcionamiento en otras GPUs.
- Los resultados de busqueda web devueltos corresponden a productos homonimos (Loom de grabacion de video y la marca de ropa Loom) y no son relevantes para este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen4-35B-A3B-loom
- Checkpoint base: https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
