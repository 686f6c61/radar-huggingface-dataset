# loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom

## Resumen

`loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom` es un paquete de despliegue para el runtime Loom de AMD (basado en ROCm y hrx-system) del checkpoint GGUF `ThorOdinson246/nl2sh-1.5b-Q4_K_M`, un modelo de 1,5 mil millones de parametros cuantizado en Q4_K_M y orientado a la tarea de traduccion de lenguaje natural a shell (nl2sh). No se trata de un modelo nuevo: el autor ha empaquetado el GGUF original sin modificarlo en formato `.loom` (programas compilados y un `model.json`) mediante la herramienta `loom-port`, sin intervencion de ningun LLM en el proceso de generacion.

La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra como servir un GGUF existente sobre GPUs AMD Strix Halo con el stack Loom, ofreciendo una API compatible con OpenAI (`/v1/chat/completions`) y mediciones comparativas frente a llama.cpp ROCm. El paquete se publica como borrador de runtime: requiere una compilacion concreta de `loom-serve` desde el commit `85a695125d` de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

El modelo subyacente tiene 1,5B de parametros, una ventana de contexto de 32.768 tokens por peticion, licencia MIT y un preset con `max_tokens` de 4.096 y concurrencia de una sola peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 1,5B, presumiblemente transformer decoder-only; no confirmado en la informacion) |
| Parametros totales | 1,5 mil millones (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`nl2sh-1.5b-Q4_K_M.gguf`) empaquetado como `.loom` (programas + `model.json`) |
| Modelo base | ThorOdinson246/nl2sh-1.5b-Q4_K_M |
| Runtime | Loom (hrx-loom, ROCm/hrx-system) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `ThorOdinson246/nl2sh-1.5b-Q4_K_M`: no se indican tipo de atencion, capas, dimensiones, datos de entrenamiento, numero de tokens ni si hubo RLHF, DPO o ajuste por instrucciones. El nombre del checkpoint sugiere una especializacion en traduccion de lenguaje natural a comandos de shell (nl2sh), pero no hay detalle tecnico publicado en la model card proporcionada.

Lo que si se documenta es la capa de despliegue: el paquete `.loom` se genera con `loom-port` (commit `85a695125d`), compilado contra ROCm/hrx-system `cffb8e5e85` con backports de runtime. El generador produce programas `.loom` y una tarjeta `model.json` a partir del GGUF sin modificar, sin bucle de LLM. El runtime expone una API compatible con OpenAI y soporta opciones de servicio como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se menciona decodificacion especulativa: la model card la marca como no aplicable, ya que el GGUF no incluye cabeza MTP ni existe un drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI (`/v1/chat/completions`).
- Especializacion probable en traduccion de lenguaje natural a shell (nl2sh), inferida del nombre del checkpoint; no hay evaluacion publicada que lo confirme.
- Contexto de hasta 32.768 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (limite del preset).
- Concurrencia limitada a una peticion simultanea.
- Tool calling / function calling: no determinado.
- Modo de razonamiento o thinking: no aplicable segun la model card.
- Entrada de imagen o audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de linea de comandos en local: el modelo puede recibir una descripcion en lenguaje natural y devolver un comando de shell, ejecutandose sobre una GPU AMD Strix Halo con el runtime Loom y sin depender de servicios en la nube. Es adecuado por su tamano reducido (1,5B en Q4_K_M) y su contexto de 32k para incluir el historial de la sesion o el contenido de scripts previos.
- Integracion en herramientas de terminal para desarrolladores: mediante la API `/v1/chat/completions` se puede conectar un plugin de shell que consulte al modelo local para explicar comandos, sugerir flags o corregir errores de sintaxis, con latencia baja al ejecutarse en la misma maquina.
- Automatizacion de scripts de aprovisionamiento: el modelo puede generar fragmentos de shell a partir de requisitos descritos en texto, que luego se revisan antes de ejecutarse en pipelines de infraestructura; el limite de 4.096 tokens de salida cubre scripts de tamano medio.
- Prototipado de agentes sobre hardware AMD: al exponer una API compatible con OpenAI, se puede enchufar a frameworks de agentes existentes para probar flujos de un solo paso (dado que la concurrencia es de una peticion) en entornos de desarrollo con Strix Halo.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para medir el rendimiento de Loom en prefill de documentos largos (de 1k a 32k tokens) sobre la misma GPU y el mismo GGUF.
- Educacion y demos offline: al ser un modelo pequeno con licencia MIT y ejecucion local, es util en aulas o talleres para mostrar inferencia de LLM sobre GPUs AMD sin conexion a internet, siempre que se compile el `loom-serve` indicado.

## Benchmarks y rendimiento

La model card incluye mediciones de prefill de Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` en runners AMD DevLab Dispatch Strix Halo a 85 W. Las filas de decode y de 4 streams aparecen sin medir.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | no medido | no medido | no calculado |
| Decode tok/s, contexto 2k | no medido | no medido | no calculado |
| Decode tok/s, contexto 32k | no medido | no medido | no calculado |
| Prefill tok/s, documento 1k | 4167,5 | -29 % | no calculado |
| Prefill tok/s, documento 2k | 3024,8 | -48 % | no calculado |
| Prefill tok/s, documento 8k | 1208,3 | -75 % | no calculado |
| Prefill tok/s, documento 16k | 634,4 | -83 % | no calculado |
| Prefill tok/s, documento 32k | 325,1 | -88 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Metodologia resumida: misma GGUF, mismo runner y mismos prompts en ambos motores; Loom con espera activa; valores medianos de 6 sesiones (3 muestras para prefill_8k, una muestra para el resto); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; medicion realizada el 2026-12-20 en un runner X2-LA05-S01-D07 con Linux y `loom-serve` del commit `85a695125d`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 1,5B ocupa del orden de 1 GB de pesos, aunque la informacion proporcionada no confirma la cifra ni el overhead del runtime Loom.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPUs consumer NVIDIA: no disponible; el paquete esta construido contra ROCm/hrx-system y no se menciona soporte CUDA.
- Despliegue: `loom-serve` (compilado desde loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no sirven estos programas.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; llama.cpp se usa solo como referencia de comparacion en los benchmarks.
- Throughput medido: prefill de 4167,5 tok/s con documento de 1k tokens, cayendo a 325,1 tok/s con 32k tokens; no hay datos de decode ni de latencia por peticion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base, por lo que la comparativa se limita a caracteristicas verificables frente a alternativas de tamano similar.

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento publicado |
|---|---|---|---|---|---|
| ThorOdinson246-nl2sh-1.5b-Q4_K_M (Loom) | 1,5B | 32.768 | MIT | GGUF empaquetado en `.loom`, runtime Loom (ROCm) | Solo prefill en Strix Halo; sin benchmarks de calidad |
| Alternativa 1,5B tipo Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible en esta ficha | no disponible | GGUF, llama.cpp, vLLM, Ollama | no disponible en esta ficha |
| Modelos nl2sh de 1-2B en GGUF | no disponible | no disponible | no disponible | GGUF, llama.cpp | no disponible |

Nota: el propio ejemplo de la model card usa el identificador `Qwen2.5-Coder-1.5B-Instruct` en el comando `loom-fetch` y en la peticion `curl`, lo que sugiere que el preset se nombra asi internamente; no se confirma que el checkpoint `nl2sh-1.5b` derive de ese modelo.

## Limitaciones y advertencias

- Paquete en estado de borrador: los programas `.loom` requieren un `loom-serve` compilado desde el commit `85a695125d` de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como no superadas o sin evidencia, por lo que la fidelidad numerica frente a llama.cpp o a la matematica exacta del modelo no esta verificada.
- Rendimiento de decode sin medir: no hay datos de tokens por segundo en generacion ni de latencia, lo que impide estimar la experiencia de usuario en produccion.
- Concurrencia de una sola peticion: no es adecuado para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Limite de salida de 4.096 tokens impuesto por el preset.
- Tool calling y muestreo: no determinados en la model card.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento en castellano.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; en una tarea nl2sh, un comando incorrecto puede ser peligroso si se ejecuta sin revision.
- Licencia MIT del paquete; la licencia y condiciones del modelo base `ThorOdinson246/nl2sh-1.5b-Q4_K_M` no se detallan en la informacion proporcionada y conviene verificarlas antes de uso comercial.
- Los resultados de busqueda web obtenidos no estan relacionados con el modelo (corresponden a Loom, la aplicacion de grabacion de video, y a la marca de ropa Loom), por lo que no aportan informacion adicional.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom
- Modelo base en Hugging Face: https://huggingface.co/ThorOdinson246/nl2sh-1.5b-Q4_K_M
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50648817983
