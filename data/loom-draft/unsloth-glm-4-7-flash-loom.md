# loom-draft/unsloth-GLM-4.7-Flash-loom

## Resumen

`loom-draft/unsloth-GLM-4.7-Flash-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/GLM-4.7-Flash-GGUF`, en concreto la variante cuantizada `GLM-4.7-Flash-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se orienta a la ejecucion del modelo GLM-4.7-Flash sobre GPUs AMD mediante el stack ROCm/hrx-system, con soporte especifico para el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce el grafo de inferencia del GGUF a programas Loom generados con `loom-port`, sin intervencion de un LLM en el bucle. Su relevancia es de nicho: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD donde las alternativas habituales (llama.cpp con backend ROCm, vLLM) tienen soporte mas limitado o requieren configuracion adicional.

El paquete esta marcado explicitamente como "draft runtime": los programas se generaron contra una revision concreta de ROCm/hrx-system y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base GLM-4.7-Flash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0,0 GB |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | `unsloth/GLM-4.7-Flash-GGUF` @ `0d32489` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo subyacente. El paquete Loom no entrena ni modifica pesos: toma el GGUF `GLM-4.7-Flash-UD-Q4_K_XL.gguf` de `unsloth/GLM-4.7-Flash-GGUF` y genera, mediante `loom-port`, un conjunto de programas (`.loom`) que implementan el grafo de inferencia para el runtime ROCm/hrx-system. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del modelo original.

En el plano del runtime, el paquete documenta dos opciones de ejecucion relevantes: `completion_spin_ns=4294967295`, que activa espera activa (busy-wait) para las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecer de forma elastica. Las mediciones de rendimiento de la tarjeta usan la primera opcion.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado".
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (`temperature`, `top_k`, semilla): estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta pensado para ejecutar GLM-4.7-Flash en un Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` o Lemonade, con un preset de memoria fija y contexto de 40.960 tokens, lo que permite cargar el modelo cuantizado en memoria unificada sin depender de una GPU discreta.
- Servicio de chat con API OpenAI en entornos ROCm: al exponer `/v1/chat/completions`, cualquier cliente compatible con OpenAI (SDKs de Python, librerias de orquestacion) puede apuntar a `http://127.0.0.1:8080` sin cambios en el codigo de aplicacion.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer informacion estructurada o responder preguntas sobre documentos tecnicos de decenas de miles de tokens en una sola peticion, aunque con concurrencia 1 el throughput sea secuencial.
- Evaluacion de portabilidad de kernels en AMD: las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) estan disenadas para comparar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, lo que lo hace util como banco de pruebas para validar backends ROCm.
- Prototipado de agentes con tool calling: aunque el soporte de tool calling figura como "no determinado", la API OpenAI y las puertas `agent` y `agent_think_off` previstas indican que el runtime contempla bucles multi-turno con llamadas a herramientas; conviene validar el comportamiento antes de usarlo en produccion.
- Entorno de desarrollo sin GPU NVIDIA: para desarrolladores que solo disponen de hardware AMD, este paquete ofrece una via de ejecucion de un modelo de la familia GLM sin necesidad de CUDA, a costa de compilar `loom-serve` desde el commit indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp para Strix Halo (gfx1151) "no se han vuelto a medir todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint base es un GGUF UD-Q4_K_XL, pero la tarjeta no publica el tamano en bytes ni el consumo de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo referenciado en la tarjeta.
- GPU NVIDIA: no disponible; el runtime es ROCm/hrx-system.
- Compatibilidad con GPU de consumo: no disponible; el paquete apunta a un APU concreto y no documenta otras configuraciones.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/unsloth-GLM-4.7-Flash-loom`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Opciones de inferencia alternativas: llama.cpp se menciona unicamente como referencia de correccion, no como runtime de este paquete.
- Latencia y throughput: no disponibles; no hay mediciones registradas.
- Concurrencia: 1 peticion simultanea.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-GLM-4.7-Flash-loom` | no disponible | 40.960 tokens | MIT | Loom / ROCm (hrx-system) | Publicado en HF; requiere `loom-serve` compilado desde commit concreto |
| `unsloth/GLM-4.7-Flash-GGUF` | no disponible | no disponible | no disponible | llama.cpp y derivados (GGUF) | Publicado en HF |
| `zai-org/GLM-4.7-Flash` | no disponible | no disponible | no disponible | segun pesos originales | Referenciado como `model` en la API del paquete |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos base para establecer una comparacion cuantitativa. La diferencia principal del paquete Loom frente al GGUF de origen es el runtime: Loom genera programas especificos para ROCm/hrx-system en lugar de interpretar el GGUF con llama.cpp.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra ROCm/hrx-system `4804a0259e` con backports de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no los sirven todavia y hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: todas las puertas de la tarjeta figuran como "not yet re-measured"; no hay verificacion publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput para Strix Halo.
- Concurrencia 1: el servidor atiende una sola peticion a la vez, lo que limita su uso en produccion con varios usuarios.
- Salida maxima de 4.096 tokens: puede ser insuficiente para tareas de generacion larga.
- Tool calling y modo thinking sin determinar: no se puede asumir su funcionamiento en flujos de agentes.
- Sin soporte de vision ni audio.
- Idiomas soportados no disponibles: no hay garantia documentada de calidad multilingue.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada; al ser un modelo de lenguaje, cabe esperar alucinacion en tareas factuales, pero no hay evaluacion publicada.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base `unsloth/GLM-4.7-Flash-GGUF` no se especifica en la informacion disponible; conviene verificar las condiciones del checkpoint original antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.
- Dependencia de hardware concreto: el unico dispositivo referenciado es Strix Halo (gfx1151); no hay garantia de funcionamiento en otras GPUs AMD o NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-GLM-4.7-Flash-loom
- Checkpoint base: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
