# loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom

## Resumen

`loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y un `model.json`) generado a partir del checkpoint GGUF `unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-UD-Q4_K_XL.gguf`, que a su vez deriva del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B. El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

El modelo base es un MoE (Mezcla de Expertos) de 30.000 millones de parametros totales con 3.000 millones activos por token, segun la nomenclatura `30B-A3B`. El paquete no modifica los pesos: empaqueta el GGUF cuantizado UD-Q4_K_XL en programas Loom ejecutables sobre el runtime `hrx-loom`, orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

Su relevancia es acotada pero especifica: permite ejecutar un MoE de 30B en hardware AMD de consumo mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI. Se trata de un borrador de runtime (`loom-draft`) cuyas mediciones de rendimiento y puertas de correccion aun no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), segun nomenclatura `30B-A3B` del modelo base; detalles de capas no disponibles |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | 3B (segun nomenclatura `A3B`) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF) en el checkpoint base; el paquete Loom usa pesos `weights.loom` generados desde ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); `.loom` (`weights.loom`, `program/*.loom`) en este paquete |

Otros datos operativos del paquete: maximo de tokens de salida 4.096 (preset `max_tokens`), concurrencia de 1 peticion simultanea, API OpenAI-style `/v1/chat/completions`, dispositivo objetivo `amdgpu://` (Strix Halo gfx1151).

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 30B de parametros totales y 3B activos por token. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimension de atencion, numero de expertos, datos de entrenamiento, numero de tokens vistos, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El paquete Loom en si no es un modelo nuevo: es una compilacion del GGUF `unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-UD-Q4_K_XL.gguf` a programas `.loom` mediante `loom-port` (commit `c78994a957`), construido contra `ROCm/hrx-system` (commit `4804a0259e`) con backports del runtime. La innovacion tecnica del paquete es el propio formato de ejecucion: kernels generados, `model.json` con ficheros fuente fijados por sha256, y un servidor `loom-serve` con API compatible con OpenAI. Incluye opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija de memoria).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API `/v1/chat/completions` estilo OpenAI.
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card del paquete.
- Razonamiento / modo thinking: estado "no determinado"; no se mencionan etiquetas think.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en AMD Strix Halo (Ryzen AI Max+ 395, gfx1151): el paquete esta pensado para ejecutar un MoE de 30B cuantizado a Q4 en una APU con memoria unificada, usando `loom-serve` con `--device=amdgpu://`. Es el escenario principal del paquete.
- Asistente conversacional con contexto largo: con 40.960 tokens de ventana se pueden mantener conversaciones extensas o procesar documentos de decenas de miles de tokens en una sola peticion, util para resumen y Q&A sobre documentos tecnicos.
- Integracion con clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a frameworks y herramientas que ya hablan el protocolo OpenAI (por ejemplo, clientes de chat o pipelines de evaluacion) cambiando solo la URL base.
- Evaluacion y benchmarking de runtimes alternativos: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, etc.) para comparar Loom frente a llama.cpp sobre el mismo GGUF, lo que lo hace util para investigacion de runtimes.
- Prototipado de despliegue con Lemonade: se puede instalar con `lemonade pull` y servir desde Lemonade, lo que facilita pruebas de concepto en entornos de escritorio.
- Generacion de codigo y tareas de razonamiento general: el modelo base es un LLM de proposito general de 30B; en el paquete Loom las capacidades de tool calling y razonamiento no estan verificadas, por lo que su uso en produccion para estas tareas queda condicionado a validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card del paquete indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "— not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita. El checkpoint es un MoE de 30B en cuantizacion UD-Q4_K_XL; como referencia de orden de magnitud, un GGUF Q4 de 30B ocupa aproximadamente 16-18 GB, aunque este dato no figura en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), con memoria unificada; el comando de arranque usa `--device=amdgpu://`.
- GPU NVIDIA: no disponible; el paquete esta orientado a AMD y al runtime `hrx-loom`.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo con memoria unificada suficiente; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y descarga con `loom-fetch`. Se advierte que la version publicada `hrx-loom 0.3.0` y Lemonade aun no pueden servir estos programas: hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: no disponibles (las mediciones en Strix Halo no se han vuelto a medir).
- Notas de ejecucion: `completion_spin_ns=4294967295` activa espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en GPU); `--pool_backing=fixed` reserva el pool de memoria de antemano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (`loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom`) | 30B totales / 3B activos | 40.960 tokens | `.loom` sobre `hrx-loom` (AMD) | MIT | Borrador; requiere compilar `loom-serve` desde commit concreto |
| `unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` (modelo base del paquete) | 30B totales / 3B activos | no disponible | GGUF (llama.cpp y compatibles) | no disponible en la informacion | Publicado en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de terceros para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un borrador de runtime (`loom-draft`): la model card advierte que `hrx-loom 0.3.0` publicado y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Ninguna puerta de correccion ha sido re-medida en Strix Halo: no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp (tokens greedy, top-5 log-probs, KL, consistencia, muestreo, tool calling).
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinado"; no se deben asumir en produccion sin validacion.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir cargas concurrentes.
- Salida maxima de 4.096 tokens por peticion, insuficiente para tareas que requieran respuestas muy largas.
- Contexto de 40.960 tokens: por encima de ese limite no hay soporte.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplica el riesgo habitual de los LLM.
- Sesgos conocidos: no disponibles.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base NVIDIA Nemotron y del checkpoint de unsloth antes de uso comercial, ya que no se detalla en la informacion proporcionada.
- Dependencia de hardware AMD (gfx1151) y del ecosistema `hrx-loom`; no hay soporte documentado para CUDA.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB en el momento de la consulta, lo que sugiere que los artefactos pueden no estar completos o ser de muy reciente publicacion.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
