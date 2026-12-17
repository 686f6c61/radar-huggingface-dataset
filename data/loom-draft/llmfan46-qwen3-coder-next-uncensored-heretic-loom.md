# loom-draft/llmfan46-Qwen3-Coder-Next-Uncensored-Heretic-loom

## Resumen

`loom-draft/llmfan46-Qwen3-Coder-Next-Uncensored-Heretic-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `llmfan46/Qwen3-Coder-Next-Uncensored-Heretic-GGUF` (concretamente el fichero `Qwen3-Coder-Next-Uncensored-Heretic-Q4_K_M.gguf`). No es un modelo entrenado ni ajustado por el autor: es un artefacto de portabilidad que traduce un GGUF existente al runtime Loom de AMD (ROCm/hrx-system) para su ejecucion en GPUs Strix Halo (gfx1151).

El modelo subyacente pertenece a la familia Qwen3-Coder-Next en una variante "Uncensored-Heretic", es decir, un ajuste realizado por la comunidad (`llmfan46`) que elimina las restricciones de rechazo del modelo original. La relevancia de este paquete concreto es de infraestructura: permite servir ese GGUF sobre el runtime Loom con una API compatible con OpenAI, con 40.960 tokens de contexto por peticion y un maximo de 4.096 tokens de salida, sin depender de llama.cpp.

El repositorio se publica como borrador ("draft runtime"): los programas se generaron contra una revision concreta de `hrx-system` que aun no esta incluida en ninguna release publica de `hrx-loom` (0.3.0) ni en Lemonade, por lo que requiere compilar `loom-serve` desde el mismo commit de `loom-port`. El tamano del repositorio figura como 0.0 GB y no consta ninguna medicion de rendimiento ni de correccion registrada para Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente de la familia Qwen3-Coder-Next; el paquete no documenta la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom incluye `weights.loom` generado a partir de ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y programas `.loom` + `weights.loom` (formato Loom) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` compatible con OpenAI |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `c78994a957`, contra ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente: la model card del paquete Loom solo documenta el proceso de generacion del artefacto, no la red neuronal. Se sabe que el checkpoint de origen es un GGUF cuantizado en Q4_K_M de la familia Qwen3-Coder-Next, en una variante ajustada por la comunidad (`llmfan46`) etiquetada como "Uncensored-Heretic", lo que habitualmente implica un fine-tuning orientado a eliminar comportamientos de rechazo. No constan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento.

Lo que si documenta el paquete es la capa de ejecucion: `loom-port` genera programas `.loom` y un `weights.loom` a partir del GGUF, y `loom-serve` los ejecuta sobre ROCm con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El paquete no soporta decodificacion especulativa, razonamiento con etiquetas think, ni entrada de imagen o audio (marcados como "not applicable"), y no se ha determinado si soporta tool calling ni que parametros de muestreo implementa ("not determined").

## Capacidades

- Generacion de texto y codigo: heredadas del modelo Qwen3-Coder-Next subyacente, aunque el paquete no detalla capacidades concretas.
- Conversacion multiturno via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens.
- Tool calling / function calling: no determinado en la model card ("not determined"); existe una puerta de validacion (`agent`) para bucles de tool calling, pero sin medicion registrada.
- Modo razonamiento con etiquetas think: no aplicable en este paquete.
- Vision y audio: no aplicables.
- Decodificacion especulativa: no aplicable.
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistencia de codigo en local sobre Strix Halo: el paquete permite servir un modelo de la familia Qwen3-Coder-Next en un equipo con AMD Ryzen AI Max+ 395 sin depender de CUDA, con 40.960 tokens de contexto para pegar ficheros completos o varios modulos en la misma peticion.
- Prototipado de agentes de codigo en un unico equipo: la API compatible con OpenAI permite conectar clientes existentes (por ejemplo, extensiones de editor o scripts propios) contra `http://127.0.0.1:8080/v1/chat/completions`; conviene validar antes el soporte real de tool calling, que la tarjeta marca como no determinado.
- Evaluacion de runtime Loom frente a llama.cpp: el paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que lo convierte en material de banco de pruebas para desarrolladores de runtime.
- Analisis de documentos largos en local: con 40.960 tokens de contexto y 4.096 de salida se pueden resumir o consultar ficheros extensos, aunque la concurrencia limitada a una peticion restringe el uso a flujos secuenciales.
- Generacion de codigo en pipelines internos sin requisitos de alineamiento estricto: la variante "Uncensored" evita rechazos en tareas de seguridad ofensiva o analisis de malware, escenario donde los modelos alineados suelen negarse; debe usarse con controles propios.
- Despliegue en entornos con GPU AMD y ROCm: al estar empaquetado para `amdgpu://` con `hrx-loom`, encaja en estaciones de trabajo AMD donde no hay soporte CUDA y se quiere una pila nativa.
- Reproduccion de resultados de investigacion sobre cuantizacion Q4_K_M: el paquete fija versiones y hashes (`model.json.lock`, `info.json`, `REPORT.md`), lo que facilita reproducir exactamente el mismo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir" ("not yet re-measured"), y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete esta orientado a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), que usa memoria unificada; no consta el consumo de memoria del preset.
- GPU recomendadas: Strix Halo (gfx1151) es el unico objetivo documentado. No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, en el sentido de que el objetivo es un APU de consumo (Ryzen AI Max+ 395), pero no hay mediciones que confirmen el rendimiento.
- Opciones de despliegue: `loom-serve` (requiere compilarlo desde el commit `c78994a957` de `loom-port` con Bazel, ya que `hrx-loom` 0.3.0 y Lemonade aun no sirven estos programas); `lemonade pull` como via prevista una vez haya release compatible; `loom-fetch` para descargar el paquete desde Hugging Face.
- Parametros de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/llmfan46-Qwen3-Coder-Next-Uncensored-Heretic-loom` | no disponible | 40.960 tokens | Loom (`.loom`, `weights.loom`) sobre ROCm | MIT | Borrador, sin mediciones |
| `llmfan46/Qwen3-Coder-Next-Uncensored-Heretic-GGUF` | no disponible | no disponible | GGUF (Q4_K_M) | no disponible en la informacion | Checkpoint de origen |
| Qwen3-Coder-Next (modelo original de Qwen) | no disponible | no disponible | safetensors / GGUF | no disponible en la informacion | No consultado |
| llama.cpp como runtime alternativo | no aplica | no disponible | GGUF | MIT | Referencia usada por las puertas de correccion del paquete |

La comparacion relevante no es entre modelos sino entre runtimes: el paquete Loom se mide contra llama.cpp sobre el mismo GGUF, pero aun no hay resultados registrados. Frente al GGUF de origen, la diferencia es el formato de ejecucion y la API; frente al Qwen3-Coder-Next original, la diferencia es el ajuste "Uncensored-Heretic" y la cuantizacion Q4_K_M.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra una revision de `hrx-system` no incluida en `hrx-loom` 0.3.0 ni en Lemonade; es necesario compilar `loom-serve` desde el commit indicado, lo que anade friccion y riesgo de incompatibilidades.
- Sin evidencia de correccion: ninguna de las puertas de calidad (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene medicion registrada para Strix Halo, por lo que no hay garantia documentada de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput; la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU.
- Concurrencia limitada a una peticion: no apto para servir a varios usuarios simultaneos sin instancias adicionales.
- Tool calling no determinado: no se debe asumir soporte de function calling en produccion sin probarlo.
- Variante "Uncensored": el ajuste elimina rechazos, lo que aumenta el riesgo de generar contenido danino o inapropiado; requiere filtros y politicas propias si se expone a usuarios.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de codigo cuantizado en Q4_K_M, la perdida de precision de la cuantizacion puede afectar a tareas sensibles a exactitud.
- Idiomas no documentados: no consta que idiomas soporta el checkpoint.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base y del ajuste comunitario no se detalla en la informacion disponible; conviene verificar antes de uso comercial.
- Tamano del repositorio reportado como 0.0 GB, lo que sugiere que los ficheros de pesos no estan subidos o la medicion no se ha actualizado; verificar la integridad con `loom-fetch` y los hashes de `model.json.lock`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/llmfan46-Qwen3-Coder-Next-Uncensored-Heretic-loom
- Checkpoint GGUF de origen: https://huggingface.co/llmfan46/Qwen3-Coder-Next-Uncensored-Heretic-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Paper, blog o demo del modelo: no disponible.
