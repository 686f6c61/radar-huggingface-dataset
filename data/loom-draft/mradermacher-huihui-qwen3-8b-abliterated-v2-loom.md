# loom-draft/mradermacher-Huihui-Qwen3-8B-abliterated-v2-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3-8B-abliterated-v2-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF cuantizado en Q4_K_M de `mradermacher/Huihui-Qwen3-8B-abliterated-v2-GGUF`, una variante "abliterated" del modelo Qwen3-8B de Alibaba (8.000 millones de parametros, familia Qwen3). Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` a partir del GGUF sin modificar, sin intervencion de ningun LLM en el proceso de generacion.

El objetivo del paquete no es entrenar un modelo nuevo, sino ofrecer una ruta de ejecucion nativa sobre GPUs AMD mediante el runtime ROCm/hrx-system y el servidor `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`). Es relevante ahora porque el ecosistema Loom para hardware AMD (en particular las APU Strix Halo, gfx1151) esta en fase de borrador: este paquete demuestra el flujo de portado de un GGUF a programas Loom, aunque las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir para este modelo concreto.

Se trata de un artefacto experimental de investigacion (0 descargas, 0 likes en el momento de la ficha, repositorio de 0,0 GB) orientado a desarrolladores que quieran probar la pila Loom sobre AMD, no a un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 8.000 millones (8B, segun el nombre del checkpoint base Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom incluye pesos generados en `weights.loom` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (Q4_K_M) convertido a programas `.loom` y `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |
| Modelo base | `mradermacher/Huihui-Qwen3-8B-abliterated-v2-GGUF` (commit `64c8e52`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de 8.000 millones de parametros de la familia Qwen3 de Alibaba. Sobre esa base, el checkpoint `Huihui-Qwen3-8B-abliterated-v2` aplica una tecnica de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir las negativas del modelo, y `mradermacher` lo publica cuantizado en GGUF. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original Qwen3-8B.

El paquete Loom en si no reentrena el modelo: `loom-port` (commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e`) traduce el GGUF a programas `.loom` y un `model.json` con ficheros fijados por sha256. La model card indica que la decodificacion especulativa no aplica, que no hay entrada de imagen ni de audio, y que las capacidades de tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo figuran como "no determinado" (`?`). El runtime es un borrador: la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Razonamiento y modo "thinking": el checkpoint base Qwen3 lo soporta, pero en este paquete la model card lo marca como "no determinado".
- Tool calling / function calling: marcado como "no determinado" en la model card del paquete Loom.
- Capacidades de agente multi-turno: no verificadas en este paquete (las puertas `agent` y `agent_think_off` no se han vuelto a medir).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no aplicables segun la model card.
- Decodificacion especulativa: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): marcado como "no determinado".
- Concurrencia limitada a 1 peticion simultanea.

## Casos de uso

- Evaluacion de la pila Loom sobre AMD: desarrolladores que quieran medir el rendimiento de `loom-serve` y los programas `.loom` generados sobre una APU Strix Halo (gfx1151) o GPU AMD con ROCm, usando este paquete como caso de prueba reproducible con `loom-fetch` y `loom-serve`.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/mradermacher-Huihui-Qwen3-8B-abliterated-v2-loom`, aunque la model card advierte de que la version publicada de Lemonade aun no puede servirlo hasta que hrx-loom incluya el commit requerido.
- Chat local con API OpenAI: al exponer `/v1/chat/completions` en `http://127.0.0.1:8080`, se puede conectar a clientes y frameworks que hablen el protocolo OpenAI para conversaciones de un solo turno o multi-turno con hasta 40.960 tokens de contexto.
- Procesamiento de documentos largos: el contexto de 40.960 tokens permite analizar documentos extensos (informes, codigo, articulos) en una sola peticion, siempre que la salida no supere los 4.096 tokens.
- Investigacion sobre modelos "abliterated": util para estudiar el comportamiento de variantes sin rechazo de Qwen3-8B en entornos controlados, comparando respuestas frente al modelo original.
- Banco de pruebas de correccion de kernels: las puertas `kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits` y `decision` de loom-benchmark estan disenadas para validar los kernels generados frente a llama.cpp; este paquete sirve como sujeto de esas pruebas.
- Prototipado de agentes: aunque el tool calling no esta verificado en este paquete, el modelo base Qwen3-8B lo soporta y puede usarse para experimentar con bucles de llamadas a herramientas una vez confirmada la puerta `agent`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 8B en Q4_K_M el peso ronda los 4-5 GB, pero la model card no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm/hrx-system; el paquete esta etiquetado con `strix-halo` y `gguf`.
- Compatibilidad con GPU consumer: no confirmada; el runtime Loom apunta a GPUs AMD via ROCm, no a NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull`), con la advertencia de que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- Ajustes de ejecucion recomendados en la model card: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones para Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Huihui-Qwen3-8B-abliterated-v2-loom` | 8B | 40.960 tokens | Loom (`.loom`, `weights.loom`), runtime `loom-serve` sobre ROCm | MIT | Paquete experimental, 0 descargas, sin mediciones |
| `mradermacher/Huihui-Qwen3-8B-abliterated-v2-GGUF` | 8B | No disponible | GGUF (Q4_K_M y otras), llama.cpp / Ollama | MIT | Checkpoint de origen del paquete Loom |
| Qwen3-8B (original de Alibaba) | 8B | No disponible en la informacion proporcionada | Safetensors, GGUF, multiples runtimes | No disponible en la informacion proporcionada | Modelo base sin abliteration |
| `huihui-ai/Huihui-Qwen3-8B-abliterated-v2` | 8B | No disponible | Safetensors / GGUF | No disponible en la informacion proporcionada | Variante abliterated referenciada en el ejemplo de peticion de la model card |

## Limitaciones y advertencias

- Paquete en estado de borrador: la model card advierte de que los programas provienen de un commit concreto de `loom-port` y que hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia; hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: todas las puertas de correccion (kernels, salida frente a llama.cpp, KL, muestreo, logits, agente) figuran como no re-medidas; no hay garantia de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo estan marcados como "no determinado"; no deben asumirse en produccion.
- Concurrencia de 1 peticion: el preset limita a una peticion simultanea, lo que descarta cargas de servidor con trafico paralelo.
- Salida maxima de 4.096 tokens: insuficiente para tareas que requieran respuestas muy largas.
- Modelo "abliterated": la eliminacion de direcciones de rechazo puede aumentar la probabilidad de respuestas inapropiadas o daninas; requiere filtros y evaluacion propios antes de cualquier uso publico.
- Riesgo de alucinacion: inherente a un modelo de 8B sin datos de evaluacion publicados en este paquete.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue del checkpoint.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen3 tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; el tamano del repo figura como 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o gestionarse de otra forma.
- `completion_spin_ns=4294967295` consume CPU de forma activa mientras hay trabajo en GPU; en equipos con CPU limitada puede degradar el rendimiento global.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-8B-abliterated-v2-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Modelo base referenciado en el ejemplo de peticion: `huihui-ai/Huihui-Qwen3-8B-abliterated-v2` (sin URL directa en la informacion proporcionada)
