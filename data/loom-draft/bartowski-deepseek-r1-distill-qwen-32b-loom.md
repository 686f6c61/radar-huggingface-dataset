# loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom

## Resumen

`loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `DeepSeek-R1-Distill-Qwen-32B-Q4_K_M.gguf` de bartowski, que a su vez deriva del modelo DeepSeek-R1-Distill-Qwen-32B de DeepSeek. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del mismo checkpoint para el runtime Loom de AMD (ROCm/hrx-system), orientado a GPUs integradas de la familia Strix Halo (gfx1151, Ryzen AI Max+ 395).

El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, sin intervencion de un LLM en el proceso. Su relevancia es operativa: permite servir el modelo de 32B en cuantizacion Q4_K_M sobre hardware AMD con una API compatible con OpenAI (`/v1/chat/completions`), aunque se trata de un borrador de runtime con limitaciones explicitas (una sola peticion concurrente, 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida).

La ficha describe el paquete tal como se publica; los datos de arquitectura, entrenamiento y benchmarks del modelo base no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint base DeepSeek-R1-Distill-Qwen-32B; no se detalla en la informacion proporcionada) |
| Parametros totales | 32B (segun el nombre del checkpoint base; no se aporta desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado: `DeepSeek-R1-Distill-Qwen-32B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado en programas `.loom` y `weights.loom`; incluye `model.json`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `c78994a957`; runtime ROCm/hrx-system `4804a0259e` |
| Checkpoint fuente | `bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF` @ `1dc8cf9` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo. Lo unico documentado es la cadena de procedencia: DeepSeek-R1-Distill-Qwen-32B (modelo base de DeepSeek) fue cuantizado a GGUF Q4_K_M por bartowski y, posteriormente, `loom-port` genero los programas `.loom` y el `model.json` que constituyen este paquete. La generacion se hizo con `loom-port` en solitario, sin LLM en el bucle, y el checkpoint GGUF se declara "unmodified".

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: traduccion del grafo GGUF a programas Loom ejecutables sobre ROCm/hrx-system, con opciones de despliegue como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, usada en las mediciones de rendimiento de la tarjeta) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No se aportan datos de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida por respuesta.
- Tool calling: no aplicable segun la tabla de caracteristicas del paquete.
- Razonamiento / thinking: no aplicable segun la tabla de caracteristicas del paquete (aunque el nombre del modelo base aluda a R1, el paquete Loom no expone modo de razonamiento).
- Reasoning effort: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado"; la puerta `sampling` figura como no re-medida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el paquete permite servir un modelo de 32B en Q4_K_M sobre la GPU integrada Strix Halo (gfx1151) con una API compatible con OpenAI, sin depender de la nube.
- Prototipado de aplicaciones con cliente OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un SDK de OpenAI existente a `http://127.0.0.1:8080` cambiando solo la URL base, lo que facilita pruebas de integracion en local.
- Procesado de documentos largos de hasta 40.960 tokens: el limite de contexto por peticion permite resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola llamada, siempre que la salida no supere 4.096 tokens.
- Evaluacion de rendimiento y correccion de runtimes AMD: el paquete incluye `REPORT.md` e `info.json` con el metodo de medicion y las puertas de correccion de `loom-benchmark`, util para quien compara Loom frente a llama.cpp sobre el mismo GGUF.
- Banco de pruebas para desarrolladores de Loom: al ser un borrador de runtime (`loom-draft`), sirve para validar la generacion de programas `.loom` y el comportamiento de `loom-serve` antes de que las versiones publicadas de hrx-loom lo soporten.
- Inferencia por lotes de baja concurrencia: con 1 peticion concurrente, encaja en tareas secuenciales (generacion de resumenes, clasificacion, redaccion asistida) donde no se requiere paralelismo y prima disponer de un modelo de 32B en local.
- Integracion en Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom`, lo que permite incorporarlo a un entorno de servidor local gestionado por Lemonade.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es de 32B en Q4_K_M; el paquete esta orientado a Strix Halo (gfx1151), GPU integrada con memoria unificada, y el preset reserva un pool de memoria fijo (`--pool_backing=fixed`).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documentan otros dispositivos.
- GPU consumer: no se indica compatibilidad con GPUs NVIDIA ni con otras AMD; el runtime es ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- Opciones de despliegue:
  - `loom-serve` de `hrx-loom[hf]==0.3.0` mediante `loom-fetch` y `loom-serve`.
  - Lemonade (`lemonade pull loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom`).
  - Nota importante: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom` | 32B (Q4_K_M) | 40.960 tokens por peticion | `.loom` (runtime Loom, ROCm) | MIT | Borrador de runtime; 1 peticion concurrente; sin tool calling ni thinking |
| `bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF` | 32B | no disponible en la informacion proporcionada | GGUF (llama.cpp y derivados) | MIT (segun el paquete) | Checkpoint fuente, sin empaquetar para Loom |
| DeepSeek-R1-Distill-Qwen-32B (modelo original) | 32B | no disponible en la informacion proporcionada | safetensors / GGUF (segun distribucion) | MIT (segun el paquete) | Modelo base de DeepSeek |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica comparacion prevista en la tarjeta es frente a llama.cpp sobre el mismo GGUF, y aun no se ha re-medido.

## Limitaciones y advertencias

- Borrador de runtime: los programas provienen de `loom-port` commit `c78994a957` con backports de runtime; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Estado de correccion sin evidencia: todas las puertas de `loom-benchmark` figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no hay cifras de latencia ni throughput.
- Concurrencia limitada a 1 peticion; no apto para cargas con paralelismo.
- Sin tool calling, sin modo de razonamiento/thinking, sin decodificacion especulativa, sin vision y sin audio segun la tabla de caracteristicas del paquete.
- Muestreo no determinado: el comportamiento de temperature, top_k y seed no esta verificado.
- Contexto limitado a 40.960 tokens por peticion y salida a 4.096 tokens; documentos o conversaciones mas largos requieren troceado.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue a partir de la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los inherentes al modelo base, no evaluados aqui.
- Licencia MIT declarada en la tarjeta del paquete; conviene verificar las condiciones del checkpoint fuente y del modelo original antes de uso comercial.
- Dependencia de hardware concreto: el paquete esta orientado a AMD Strix Halo (gfx1151) y no se documenta soporte para otras GPUs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay senales de uso en produccion.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-32B-loom
- Checkpoint fuente: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF
- Generador loom-port (commit citado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
