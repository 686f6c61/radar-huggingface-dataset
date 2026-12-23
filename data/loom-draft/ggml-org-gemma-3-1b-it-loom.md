# loom-draft/ggml-org-gemma-3-1b-it-loom

## Resumen

`loom-draft/ggml-org-gemma-3-1b-it-loom` es un paquete de despliegue para el runtime AMD Loom, generado a partir del checkpoint GGUF no modificado `ggml-org/gemma-3-1b-it-GGUF` (concretamente la cuantizacion `gemma-3-1b-it-Q4_K_M.gguf`). No es un modelo entrenado desde cero ni un fine-tuning: es un artefacto de compilacion que traduce los pesos de Gemma 3 1B IT a programas `.loom` y un `model.json`, producidos con la herramienta `loom-port` (generador puro, sin LLM en el bucle).

El modelo subyacente es Gemma 3 1B Instruction-Tuned de Google DeepMind, un transformer decoder-only de 1.000 millones de parametros con 32.768 tokens de contexto, orientado a generacion de texto y conversacion en un unico turno o multi-turno ligero. La relevancia de este paquete concreto es que habilita la ejecucion del checkpoint en GPUs AMD via ROCm/hrx-system, en particular en el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con una API compatible con OpenAI.

El paquete se publica como runtime en borrador (draft runtime): las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B IT) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (la del paquete Loom); el checkpoint base se distribuye bajo los terminos de Gemma |
| Formato de pesos | GGUF de origen; empaquetado como `program/*.loom` y `weights.loom` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El checkpoint subyacente, Gemma 3 1B IT, es un transformer decoder-only de 1.000 millones de parametros de la familia Gemma 3 de Google DeepMind. El paquete Loom no modifica los pesos: `loom-port` (commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85`) genera los programas `.loom` y el `model.json` a partir del GGUF `gemma-3-1b-it-Q4_K_M.gguf` fijado al commit `f9c28bc`. El proceso es puramente de traduccion de grafo y kernels, sin participacion de ningun LLM.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el checkpoint base empleo RLHF, DPO u otras tecnicas de alineacion. Las innovaciones tecnicas destacables de este paquete no estan en el modelo sino en el runtime: kernels generados para gfx1151, pool de memoria fijo (`--pool_backing=fixed`), espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y otros idiomas (los idiomas concretos no estan listados en la informacion disponible).
- Razonamiento basico y respuesta a instrucciones del checkpoint instruction-tuned.
- API compatible con OpenAI en `/v1/chat/completions`, lo que permite integrarlo con clientes existentes.
- Contexto de 32.768 tokens por peticion, suficiente para documentos de hasta 32k tokens.
- Maximo de 4.096 tokens de salida controlado por el preset `max_tokens`.
- Tool calling: no aplicable segun la model card del paquete.
- Modo razonamiento / thinking: no aplicable.
- Entrada de imagen: no aplicable en este paquete.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado" en la model card.

## Casos de uso

- Chat de asistencia en local para un unico usuario: el modelo atiende peticiones `/v1/chat/completions` con hasta 32.768 tokens de contexto, adecuado en Strix Halo para prototipos y uso personal sin depender de la nube.
- Resumen y extraccion de informacion de documentos de hasta 32k tokens: el contexto cubre articulos largos, contratos o informes completos en una sola pasada, con salida limitada a 4.096 tokens.
- Clasificacion y etiquetado de texto por lotes: con concurrencia 1, se procesan peticiones secuenciales; el coste por token en Q4_K_M sobre un APU es bajo y permite ejecutar pipelines nocturnos.
- Generacion de borradores de correo y respuestas cortas: el checkpoint instruction-tuned responde a instrucciones directas y mantiene el hilo en conversaciones cortas.
- Validacion de la pila Loom sobre ROCm: el paquete sirve como caso de prueba reproducible para comprobar que `loom-serve` y los kernels generados coinciden con llama.cpp en tokens greedy y log-probs top-5.
- Entorno de desarrollo sin GPU NVIDIA: en una maquina con Ryzen AI Max+ 395 se puede levantar el servidor con `loom-serve` y consumirlo desde scripts o aplicaciones que ya hablan la API de OpenAI, sin reescribir el cliente.
- Evaluacion comparativa de runtimes: las puertas `kl`, `compare` y `golden` permiten medir la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF, util para decidir si migrar cargas de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 1B en Q4_K_M ocupa del orden de 0,7-0,8 GB de pesos, pero el paquete no publica una cifra medida.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), via ROCm/hrx-system.
- Compatibilidad con GPU NVIDIA o consumer: no disponible; el paquete esta construido especificamente contra ROCm y el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`), `loom-fetch` para descarga, y Lemonade como cliente de nivel superior (aunque las versiones publicadas de Lemonade y hrx-loom 0.3.0 todavia no pueden servir este paquete).
- Construccion manual requerida: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` sobre el commit `85a695125d5336f3c8181ad08d9732ee4263f94f` de loom-port.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.
- Concurrencia soportada: 1 peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| loom-draft/ggml-org-gemma-3-1b-it-loom | 1B | 32.768 | MIT (paquete) | `.loom` + `model.json`, runtime Loom sobre ROCm | Runtime en borrador; puertas de correccion sin medir |
| ggml-org/gemma-3-1b-it-GGUF | 1B | 32.768 | terminos de Gemma | GGUF, llama.cpp | Checkpoint de origen, sin empaquetar para Loom |
| Gemma 3 1B IT (original de Google) | 1B | 32.768 | terminos de Gemma | safetensors / varios | Version de referencia del modelo base |

No se dispone de datos de rendimiento comparado para establecer diferencias de calidad entre estas variantes; la unica diferencia documentada es el formato de empaquetado y el runtime de ejecucion.

## Limitaciones y advertencias

- Runtime en borrador: hrx-loom 0.3.0 y Lemonade publicados no pueden servir este paquete; es necesario compilar `loom-serve` desde el commit indicado de loom-port.
- Sin evidencia de correccion medida: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, etc.) figuran como "not yet re-measured" en Strix Halo, por lo que no hay garantia publicada de que la salida coincida con llama.cpp.
- Rendimiento no medido: no hay cifras de latencia ni throughput para este paquete en gfx1151.
- Concurrencia limitada a 1 peticion: no apto para servir a multiples usuarios simultaneos sin escalado horizontal.
- Tool calling, modo thinking, vision, audio y decodificacion especulativa no estan soportados en este paquete.
- Estado del muestreo "no determinado": temperature, top_k, seed y penalizaciones no tienen comportamiento verificado.
- Tamano de modelo 1B: capacidad de razonamiento y conocimiento limitada en comparacion con modelos de mayor tamano; riesgo de alucinacion en preguntas factuales.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; el checkpoint base de Gemma 3 puede heredar sesgos de sus datos de entrenamiento.
- Licencia: el paquete declara MIT, pero el checkpoint base se rige por los terminos de uso de Gemma; conviene revisar ambas antes de uso comercial.
- Dependencia de hardware concreto: el paquete esta orientado a gfx1151 y al backend `amdgpu://`; no hay informacion sobre su funcionamiento en otras GPUs.
- Tamano del repo reportado como 0,0 GB: los metadatos de Hugging Face no reflejan el peso real de los archivos descargados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-3-1b-it-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
