# loom-draft/mradermacher-Qwen3.5-122B-A10B-abliterated-i1-loom

## Resumen

El repositorio `loom-draft/mradermacher-Qwen3.5-122B-A10B-abliterated-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF cuantizado `Qwen3.5-122B-A10B-abliterated.i1-IQ2_S.gguf` de `mradermacher`, que a su vez deriva de una variante "abliterated" del modelo Qwen3.5-122B-A10B. No es un modelo nuevo: es un empaquetado de inferencia para la pila de ejecucion Loom de AMD (ROCm/hrx-system), orientado a GPUs integradas Strix Halo (gfx1151, Ryzen AI Max+ 395).

El modelo subyacente es un MoE de 122B parametros totales con 10B activos, segun indica el nombre del checkpoint. La relevancia de este paquete es que permite ejecutar el checkpoint GGUF sin modificarlo sobre hardware AMD mediante el runtime Loom, con una API compatible con OpenAI (`/v1/chat/completions`), contexto de 40 960 tokens y 1 peticion concurrente.

El repositorio esta en estado de borrador ("Draft runtime"): el tamano del repo es de 0,0 GB, tiene 0 descargas y 0 likes, y las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir todavia. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del modelo base Qwen3.5-122B-A10B; detalles internos no disponibles) |
| Parametros totales | 122B (segun nombre del checkpoint) |
| Parametros activos | 10B (segun nombre del checkpoint) |
| Longitud de contexto | 40 960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | IQ2_S (GGUF); el paquete Loom se genera a partir de `Qwen3.5-122B-A10B-abliterated.i1-IQ2_S.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y programas `.loom` + `weights.loom` + `model.json` (paquete Loom) |

## Arquitectura y entrenamiento

La arquitectura concreta no se documenta en la informacion disponible. Por el nombre del checkpoint se deduce que el modelo base es Qwen3.5-122B-A10B, un modelo de mezcla de expertos con 122B parametros totales y 10B activos, y que la variante "abliterated" es un ajuste que elimina la direccion de rechazo (abliteracion) para reducir las negaciones del modelo. El paquete Loom no modifica el checkpoint: genera programas `.loom` y un `model.json` a partir del GGUF original mediante `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e`.

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base. En el lado del runtime, el paquete usa espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`), y expone una API estilo OpenAI con 1 peticion concurrente y un maximo de 4096 tokens de salida por peticion.

## Capacidades

- Generacion de texto conversacional a traves de `/v1/chat/completions` (API estilo OpenAI).
- Contexto de hasta 40 960 tokens por peticion.
- Tool calling: estado "no determinado" en la tabla de caracteristicas del paquete.
- Razonamiento / thinking: estado "no determinado"; el nivel de esfuerzo de razonamiento no aplica.
- Decodificacion especulativa: no aplica en este paquete.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta, segun la model card).
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el paquete permite servir el modelo con `loom-serve` y consumirlo desde una API compatible con OpenAI, util para prototipos sin GPU dedicada.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `agent`, `sampling`, `logits`) disenadas para comparar salidas token a token contra llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos de hasta 40 960 tokens: resumen, extraccion de informacion o preguntas y respuestas sobre textos extensos en una sola peticion.
- Integracion en pipelines de desarrollo con cliente OpenAI: al exponer `/v1/chat/completions`, se puede conectar a librerias existentes que esperan ese contrato sin adaptador propio.
- Experimentacion con modelos "abliterated": util para investigar el comportamiento de variantes sin direccion de rechazo en tareas de generacion abierta.
- Despliegue en entornos con memoria unificada: el pool de memoria fijo (`--pool_backing=fixed`) permite reservar de antemano la memoria necesaria en sistemas con memoria compartida CPU/GPU.
- Banco de pruebas de cuantizacion IQ2_S: permite medir la calidad de una cuantizacion de 2 bits sobre un MoE de 122B en hardware consumer AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para este paquete en Strix Halo (gfx1151) "no se han vuelto a medir todavia", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es IQ2_S de un MoE de 122B; el paquete esta orientado a memoria unificada de Strix Halo (Ryzen AI Max+ 395, gfx1151), pero no se publica el consumo medido.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado. No hay datos para A100, H100 ni RTX 4090.
- GPU consumer: el objetivo es una APU con memoria unificada; no se documenta compatibilidad con GPUs consumer discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port `c78994a957`) y Lemonade (`lemonade pull ...`). La model card advierte que la version publicada hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas sin el build indicado.
- Latencia y throughput: no disponibles (no re-medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Este paquete (Loom, IQ2_S) | 122B totales / 10B activos | 40 960 tokens | `.loom` + GGUF | MIT | Borrador, 0 descargas, sin mediciones |
| `mradermacher/Qwen3.5-122B-A10B-abliterated-i1-GGUF` | 122B totales / 10B activos | no disponible | GGUF | MIT (segun este repo) | Checkpoint de origen |
| Qwen3.5-122B-A10B (modelo base) | 122B totales / 10B activos | no disponible | no disponible | no disponible | Modelo upstream |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Estado de borrador: el runtime procede de un commit de loom-port con backports; hrx-loom 0.3.0 y Lemonade no pueden servir el paquete sin compilar `loom-serve` desde ese commit.
- Sin mediciones: rendimiento y correccion no se han vuelto a medir en Strix Halo; no hay evidencia registrada de ninguna puerta.
- Repositorio vacio en la practica: 0,0 GB de tamano, 0 descargas y 0 likes; no se puede verificar el contenido publicado.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4096 tokens de salida por peticion.
- Sin soporte de imagen en Loom, aunque el modelo upstream si lo tenga.
- Tool calling, razonamiento y muestreo sin determinar: no se debe asumir su funcionamiento en produccion.
- La variante "abliterated" elimina la direccion de rechazo, lo que puede aumentar la probabilidad de respuestas inapropiadas o no alineadas con politicas de uso.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados no disponibles.
- Licencia MIT declarada en el repo, pero la licencia del modelo base Qwen3.5 no se documenta aqui; conviene verificarla antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-122B-A10B-abliterated-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-abliterated-i1-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web encontrados corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), sin relacion con este paquete.
