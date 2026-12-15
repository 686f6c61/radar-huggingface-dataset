# loom-draft/MaziyarPanahi-Mistral-Small-24B-Instruct-2501-loom

## Resumen

`loom-draft/MaziyarPanahi-Mistral-Small-24B-Instruct-2501-loom` es un paquete de despliegue en formato nativo de AMD Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `MaziyarPanahi/Mistral-Small-24B-Instruct-2501-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune: los pesos subyacentes son los de Mistral Small 24B Instruct 2501, empaquetados para ejecutarse sobre el runtime `hrx-loom` en GPUs AMD, con especial atencion a la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete lo publica el usuario `loom-draft` y lo genera la herramienta `loom-port` (sin intervencion de un LLM en el bucle), construida contra ROCm/hrx-system. Su relevancia es acotada pero tecnica: demuestra el flujo de portado de un GGUF de Mistral Small 24B a un runtime alternativo a llama.cpp para hardware AMD, con servidor compatible con la API de OpenAI (`/v1/chat/completions`).

Se trata de una publicacion en estado de borrador: el runtime `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aparecen como "no re-measured". El repositorio ocupa 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada del checkpoint base Mistral Small 24B Instruct 2501) |
| Parametros totales | no disponible en la informacion proporcionada (el nombre del checkpoint base indica 24B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0.0 GB |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API expuesta | `/v1/chat/completions` estilo OpenAI |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: el paquete se limita a portar el GGUF `Mistral-Small-24B-Instruct-2501.Q4_K_M.gguf` sin modificarlo. Por tanto, no hay datos en la informacion proporcionada sobre numero de capas, dimensiones de atencion, tipo de atencion, composicion del dataset de entrenamiento, numero de tokens vistos ni si hubo etapas de RLHF o DPO. Cualquier afirmacion al respecto pertenece al modelo original de Mistral AI, no a esta tarjeta.

La innovacion tecnica de este repositorio es de infraestructura, no de modelado: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` y kernels a partir del GGUF, construidos contra ROCm/hrx-system (commit `4804a0259e`) con backports propios. El paquete incluye `model.json` con ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de las puertas, y `REPORT.md` con el detalle de como se midieron los valores. No se menciona decodificacion especulativa, atencion lineal ni ninguna otra tecnica de aceleracion: la fila correspondiente de la tabla de caracteristicas figura como "not applicable".

## Capacidades

- Generacion de texto conversacional a traves de un endpoint `/v1/chat/completions` compatible con la API de OpenAI.
- Ventana de contexto de 32.768 tokens por peticion, con hasta 4.096 tokens de salida.
- Una unica peticion concurrente por instancia.
- Tool calling: no aplicable segun la tabla de caracteristicas del paquete.
- Razonamiento o modo thinking: no aplicable; no se usan etiquetas think en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado" en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servidor local de chat sobre GPU AMD: el paquete se levanta con `loom-serve --model=... --device=amdgpu://...` y expone `/v1/chat/completions`, por lo que puede sustituir a un endpoint compatible con OpenAI en un entorno de desarrollo con hardware AMD.
- Integracion con Lemonade: el flujo documentado `lemonade pull loom-draft/MaziyarPanahi-Mistral-Small-24B-Instruct-2501-loom` permite desplegar el modelo desde el gestor de Lemonade, aunque la tarjeta advierte de que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Evaluacion de runtime alternativo a llama.cpp: el paquete existe para comparar el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF, con puertas de correccion definidas (kernel_tests, golden, compare, kl, sampling, logits, decision).
- Procesamiento de documentos largos de hasta 32k tokens: la ventana de contexto permite resumir o extraer informacion de documentos extensos en una sola peticion, con 4.096 tokens de salida como limite.
- Prototipado en APU Ryzen AI Max+ 395: el paquete esta orientado a Strix Halo (gfx1151), lo que lo hace util para experimentar con inferencia de un modelo de 24B en una APU con memoria unificada.
- Banco de pruebas de portabilidad de GGUF: sirve para validar el generador `loom-port` sobre un checkpoint de terceros y reproducir las puertas de correccion en un entorno controlado.
- Uso como base para pipelines de evaluacion: los ficheros `info.json` y `REPORT.md` documentan comandos y valores de cada ejecucion, lo que facilita la trazabilidad en experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint base es de 24B en cuantizacion Q4_K_M; el paquete no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la tarjeta.
- Dispositivo de ejecucion: `amdgpu://` con `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- GPU consumer: no disponible; no se documenta compatibilidad con GPUs NVIDIA ni con otras GPUs AMD distintas de gfx1151.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade como gestor. La tarjeta advierte de que la version publicada de hrx-loom 0.3.0 no puede servir estos programas y que hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles. Las mediciones frente a llama.cpp en Strix Halo no se han vuelto a medir.
- Ajuste de espera activa: `completion_spin_ns=4294967295` habilita espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo; la tarjeta indica que sus mediciones usan este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/MaziyarPanahi-Mistral-Small-24B-Instruct-2501-loom | 24B (segun nombre del checkpoint base) | 32.768 tokens | `.loom` + `model.json` | MIT | Borrador; runtime hrx-loom 0.3.0 no lo sirve |
| MaziyarPanahi/Mistral-Small-24B-Instruct-2501-GGUF | 24B (segun nombre) | no disponible | GGUF | MIT (heredada) | Checkpoint fuente, disponible |
| Mistral-Small-24B-Instruct-2501 (original de Mistral AI) | 24B (segun nombre) | no disponible en la informacion proporcionada | safetensors (no confirmado en la informacion) | no disponible en la informacion proporcionada | Modelo base del que deriva el GGUF |

No se dispone de datos de rendimiento comparado para ninguna de las filas, por lo que la comparativa se limita a formato, licencia y estado de disponibilidad.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `40c6eb6cf9` y necesitan un `loom-serve` compilado desde ese mismo commit; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: todas las puertas de correccion y las mediciones de rendimiento en Strix Halo figuran como no re-medidas, por lo que no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con trafico paralelo.
- Contexto de 32.768 tokens y salida maxima de 4.096 tokens: insuficiente para tareas que requieran ventanas mayores o respuestas muy largas.
- Sin tool calling, sin modo de razonamiento, sin decodificacion especulativa, sin vision y sin audio: el paquete solo cubre generacion de texto.
- Muestreo no determinado: no hay confirmacion de que temperature, top_k, seed ni penalizaciones se comporten como se especifica.
- Hardware restringido: la tarjeta solo documenta Strix Halo (gfx1151) y el dispositivo `amdgpu://`; no hay soporte documentado para otras GPUs.
- Licencia MIT declarada en la tarjeta del paquete; no se detallan en la informacion disponible las condiciones de la licencia del checkpoint base ni del modelo original de Mistral AI, que conviene verificar antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en comunidad ni de mantenimiento continuado.
- La busqueda web no devolvio resultados relevantes: los enlaces encontrados corresponden a Loom (la herramienta de grabacion de video) y a la marca textil Loom, sin relacion con este paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Mistral-Small-24B-Instruct-2501-loom
- Checkpoint GGUF base: https://huggingface.co/MaziyarPanahi/Mistral-Small-24B-Instruct-2501-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
