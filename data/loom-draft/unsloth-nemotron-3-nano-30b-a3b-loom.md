# loom-draft/unsloth-Nemotron-3-Nano-30B-A3B-loom

## Resumen

`loom-draft/unsloth-Nemotron-3-Nano-30B-A3B-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF cuantizado `Nemotron-3-Nano-30B-A3B-UD-Q4_K_XL.gguf` publicado por Unsloth, que a su vez deriva del modelo NVIDIA Nemotron-3-Nano-30B-A3B. El autor del repositorio es `loom-draft`, y el paquete se ha producido con la herramienta `loom-port` (commit `85a695125d`) sin intervencion de un LLM en el proceso de generacion, apuntando al runtime ROCm/hrx-system (`cffb8e5e85`).

El modelo subyacente es un MoE de 30.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo `30B-A3B`), pensado para inferencia eficiente en hardware de consumo y semi-profesional. Este paquete concreto no distribuye pesos nuevos: empaqueta el GGUF original en programas Loom orientados a GPU AMD (especificamente Strix Halo, gfx1151) y expone una API compatible con OpenAI.

Su relevancia es de nicho pero importante: permite ejecutar un MoE de 30B en GPUs AMD integradas de gran ancho de banda (Ryzen AI Max+ 395) mediante un runtime alternativo a llama.cpp. No obstante, el propio autor advierte de que es un runtime en borrador y que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun el modelo base Nemotron-3-Nano-30B-A3B |
| Parametros totales | 30B (aproximadamente 30.000 millones) |
| Parametros activos | 3B (aproximadamente 3.000 millones, sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic 4-bit K-quant XL); el paquete Loom sirve ese GGUF concreto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Esquema de tarjeta | `loom-card/3` |
| Generador de la tarjeta | `7742274` |
| Checkpoint de origen | `unsloth/Nemotron-3-Nano-30B-A3B-GGUF` @ `9ad8b36` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE): 30B parametros totales con unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El checkpoint utilizado es la cuantizacion dinamica de Unsloth `UD-Q4_K_XL`, que aplica precision variable por capa para preservar las capas mas sensibles en bits superiores.

Este repositorio no entrena ni afina el modelo: genera programas Loom a partir del GGUF sin modificar. La innovacion tecnica del paquete es el propio runtime Loom sobre ROCm/hrx-system, que compila kernels especificos para la GPU destino (gfx1151, Strix Halo) y sirve el modelo con una API estilo OpenAI. No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens vistos, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto en chat multi-turno mediante API compatible con OpenAI.
- Razonamiento y modo "thinking": la model card marca esta capacidad como "not determined" en este paquete; el modelo base la soporta, pero no hay evidencia registrada aqui.
- Tool calling / function calling: marcado como "not determined" en la tabla de features del paquete.
- Capacidades de agente y razonamiento multi-paso: existe una puerta de correccion `agent` y `agent_think_off` definida, pero sin ejecucion registrada ("not yet re-measured").
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision: no aplicable en este paquete (sin entrada de imagen).
- Audio: no aplicable (sin entrada ni salida de audio).
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo (temperature, top_k, seed, penalizaciones): marcado como "not determined"; la puerta `sampling` no tiene ejecucion registrada.
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.

## Casos de uso

- Asistente de chat local en equipos con AMD Strix Halo: el paquete esta optimizado para gfx1151 y permite servir un MoE de 30B en una GPU integrada con memoria unificada, usando `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente compatible con OpenAI a `http://127.0.0.1:8080` sin cambiar codigo de aplicacion, util para pruebas de integracion en local.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, admite resumenes, extraccion de informacion y preguntas sobre documentos de decenas de miles de tokens en una sola pasada.
- Evaluacion de runtime alternativo frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `logits`, `sampling`) pensadas para comparar token a token la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF.
- Investigacion sobre cuantizacion dinamica UD-Q4_K_XL: permite medir en hardware AMD el impacto de la cuantizacion dinamica de Unsloth frente a cuantizaciones uniformes, usando la puerta `kl` para medir la divergencia respecto a la matematica exacta en f32.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos comerciales, siempre que se respeten las condiciones del modelo base.
- Generacion de codigo y tareas de razonamiento en local: el modelo base Nemotron-3-Nano-30B-A3B esta orientado a razonamiento y codigo, aunque en este paquete no hay mediciones de calidad registradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del paquete indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecucion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es un GGUF UD-Q4_K_XL de un modelo de 30B parametros; una cuantizacion de 4 bits de ese tamano suele situarse en torno a 16-18 GB de pesos, pero el dato no esta confirmado en la informacion proporcionada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponible. El paquete esta generado para el backend ROCm/hrx-system y el dispositivo `amdgpu://`; no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el caso declarado de Strix Halo (GPU integrada con memoria unificada); no hay datos para otras GPU de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/unsloth-Nemotron-3-Nano-30B-A3B-loom`). Advertencia: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion relevantes: `completion_spin_ns=4294967295` activa espera activa para completaciones de GPU (consume CPU mientras hay trabajo en GPU); `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecimiento elastico.
- Latencia y throughput estimados: no disponible (las mediciones en Strix Halo no se han vuelto a medir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Nemotron-3-Nano-30B-A3B-loom` | 30B totales / 3B activos (MoE) | 40.960 tokens | Sin mediciones registradas en este paquete | MIT | Paquete Loom en HF; runtime en borrador |
| `unsloth/Nemotron-3-Nano-30B-A3B-GGUF` | 30B totales / 3B activos (MoE) | no disponible en la informacion | no disponible | no disponible en la informacion | GGUF en HF; ejecutable con llama.cpp |
| NVIDIA Nemotron-3-Nano-30B-A3B (modelo base) | 30B totales / 3B activos (MoE) | no disponible en la informacion | no disponible | no disponible en la informacion | Pesos originales; referencia de llama.cpp usada por las puertas de Loom |

La comparativa se limita a las variantes del mismo modelo base, porque la informacion proporcionada no incluye datos de modelos alternativos de otros fabricantes. No hay numeros de rendimiento para ninguno de los tres, de modo que la comparacion se reduce a formato de distribucion, licencia declarada y estado del runtime.

## Limitaciones y advertencias

- Runtime en borrador: el paquete se genero con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo estan marcados como "not determined" en la tabla de features.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida, lo que restringe escenarios de servidor con carga concurrente.
- Sin vision, sin audio y sin decodificacion especulativa en este paquete.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin verificar.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base es un LLM de 30B con 3B activos, propenso a errores facticos en dominios especializados si no se le da contexto.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base NVIDIA Nemotron-3-Nano-30B-A3B no se detalla en la informacion proporcionada; conviene verificar las condiciones del modelo original antes de uso comercial.
- Dependencia de hardware: el paquete esta orientado a AMD gfx1151 (Strix Halo) y al backend ROCm/hrx-system; no hay garantia de funcionamiento en GPU NVIDIA ni en otras AMD.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB en el momento de la consulta, lo que sugiere un paquete recien publicado y sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Nemotron-3-Nano-30B-A3B-loom
- Checkpoint GGUF de origen: https://huggingface.co/unsloth/Nemotron-3-Nano-30B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (plataforma de grabacion de video) y Loom (marca de ropa), no relacionados con el runtime Loom para IA; se descartan por no ser relevantes.
