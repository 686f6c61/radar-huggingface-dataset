# loom-draft/openbmb-MiniCPM5-15B-A2.5B-loom

## Resumen

`loom-draft/openbmb-MiniCPM5-15B-A2.5B-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `openbmb/MiniCPM5-15B-A2.5B-GGUF` (`MiniCPM5-15B-A2.5B-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y se orienta a la ejecucion del modelo en GPUs AMD mediante el runtime `hrx-system` / `hrx-loom`, con soporte experimental para Strix Halo (gfx1151). No es un modelo entrenado por el autor: es un artefacto de portabilidad que traduce los pesos GGUF a programas Loom ejecutables.

El modelo subyacente, MiniCPM5-15B-A2.5B, es un transformer disperso (MoE) de aproximadamente 15.000 millones de parametros totales y 2.500 millones activos, empaquetado en cuantizacion Q4_K_M. Este paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida, con concurrencia de una sola peticion.

Su relevancia actual es acotada: se trata de un borrador de runtime (el propio autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo) y no tiene descargas ni likes. Interesa a quien experimente con inferencia en GPUs AMD y quiera evaluar el stack Loom frente a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun el modelo base MiniCPM5-15B-A2.5B) |
| Parametros totales | 15.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | 2.500 millones (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa los programas generados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; artefactos Loom (`.loom`, `weights.loom`, `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base. Por el identificador `MiniCPM5-15B-A2.5B` se deduce una arquitectura Mixture-of-Experts con unos 15.000 millones de parametros totales y 2.500 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El checkpoint de origen esta en formato GGUF con cuantizacion Q4_K_M, y el paquete Loom lo consume sin modificar: `loom-port` (commit `c78994a957`) genera los programas `.loom` a partir de `llm_config.json` y del tokenizador, sin intervencion de un LLM en el bucle de generacion.

El runtime objetivo es `hrx-system` (commit `4804a0259e`, con backports de `loom-port`), que expone `loom-serve` sobre `amdgpu://`. El paquete fija `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay datos sobre composicion del dataset, tokens de entrenamiento, RLHF/DPO ni innovaciones como decodificacion especulativa: la propia model card marca la decodificacion especulativa como "not applicable" en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de una peticion simultanea.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined"; el esfuerzo de razonamiento figura como "not applicable".
- Entrada de imagen: "not applicable" en este paquete.
- Entrada y salida de audio: "not applicable" en este paquete.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de inferencia en GPUs AMD: el paquete permite medir el rendimiento de `loom-serve` sobre `amdgpu://` con un modelo MoE cuantizado en Q4_K_M, y compararlo con llama.cpp en el mismo GGUF (la model card describe gates de correccion `golden`, `compare`, `kl`, `consistency` y `sampling`).
- Servicio local de chat con API OpenAI: levantando `loom-serve` en `127.0.0.1:8080`, cualquier cliente compatible con `/v1/chat/completions` puede enviar conversaciones de hasta 40.960 tokens de contexto, util para prototipos que no quieran reescribir su capa de cliente.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o extraer informacion de documentos de decenas de miles de tokens en una sola peticion, siempre que se acepte la concurrencia de 1.
- Generacion de codigo asistida en un entorno de desarrollo: el modelo base MoE de 15B/2,5B activos es apto para autocompletado y explicacion de codigo; el paquete lo expone via HTTP para integrarlo en un IDE o script de CLI.
- Banco de pruebas de portabilidad: util para validar el generador `loom-port` y los gates de `loom-benchmark` frente a referencias de llama.cpp, comparando tokens greedy y log-probs top-5.
- Investigacion sobre runtimes alternativos: sirve como caso de estudio de traduccion de checkpoints GGUF a programas ejecutables (`.loom`), con verificacion de sha256 en `loom-fetch` y trazabilidad de versiones en `info.json` y `REPORT.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay comparativa cuantitativa frente a llama.cpp en este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 15.000 millones de parametros en Q4_K_M, la estimacion habitual ronda los 9-10 GB de pesos mas overhead de contexto y runtime.
- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395; el runtime `loom-serve` usa el backend `amdgpu://`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de `hrx-system` sobre ROCm/AMD.
- Cabe en GPU de consumo: no disponible; el paquete esta pensado para APU Strix Halo con memoria unificada, no para tarjetas discretas de consumo.
- Opciones de despliegue: `loom-serve` de `hrx-loom` (version 0.3.0 no sirve estos programas; hay que compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade mediante `lemonade pull` (con la misma advertencia de version).
- Latencia y throughput: no disponible; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/openbmb-MiniCPM5-15B-A2.5B-loom` | 15B totales / 2,5B activos (aprox.) | 40.960 tokens | Loom (`.loom`, `model.json`) sobre `hrx-system` | MIT | 0 descargas, 0 likes; runtime en borrador |
| `openbmb/MiniCPM5-15B-A2.5B-GGUF` | 15B totales / 2,5B activos (aprox.) | no disponible | GGUF (Q4_K_M) | MIT | Modelo base del paquete |
| llama.cpp sobre el mismo GGUF | 15B totales / 2,5B activos (aprox.) | no disponible | GGUF en llama.cpp | MIT (modelo) | Referencia usada por los gates de Loom |

La comparativa se limita al propio modelo base y a llama.cpp como referencia de ejecucion, porque la informacion disponible no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Todos los gates de correccion estan sin re-medir en Strix Halo, por lo que no hay evidencia registrada de fidelidad frente a llama.cpp.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de produccion con varios usuarios.
- Tool calling, razonamiento/thinking y muestreo figuran como "not determined": no se puede asumir su funcionamiento.
- Sin soporte de imagen, audio ni decodificacion especulativa en este paquete.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del modelo base en la documentacion proporcionada.
- Licencia MIT declarada en la model card; conviene verificar la licencia del checkpoint de origen antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado es 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o publicados.
- Los resultados de busqueda web encontrados corresponden a Loom (empresa de grabacion de video) y Loom (marca de ropa), no al runtime Loom de AMD; no son fuentes validas para este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/openbmb-MiniCPM5-15B-A2.5B-loom
- Modelo base GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
