# davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 es una distribucion cuantizada y empaquetada del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por el usuario davetha para el motor de inferencia Radiance 2.5.0 sobre GPUs AMD. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35B parametros totales y 3B activos por token, del cual se conservan la torre de vision y la cabeza MTP (multi-token prediction) del original. El paquete combina los pesos calibrados IQ4R-V4 con un drafter de decodificacion especulativa DFlash2 de RadixArk, orientado a acelerar la generacion en una unica tarjeta de 32 GB.

La relevancia de esta ficha es doble. Por un lado, demuestra el ecosistema de cuantizacion de cuatro bits con trellis (IQ4R) aplicado a un MoE grande, manteniendo el tronco en 5 bits y el resto en int8 rotado. Por otro, integra decodificacion especulativa por difusion de bloques (DFlash2) con ventana adaptativa, logrando un throughput de decodificacion de hasta 272 tokens por segundo en una Radeon AI PRO R9700, frente a los 138 tokens por segundo sin drafter. El contexto configurado en el YAML de servicio es de 200K tokens con KV en int8.

El modelo base Qwen4-35B-A3B es un MoE de proposito general con capacidades multimodales (vision) y de razonamiento. Esta distribucion concreta esta pensada para despliegue en produccion sobre ROCm y arquitectura RDNA4, no para entrenamiento ni ajuste fino. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con torre de vision y cabeza MTP; cuantizacion IQ4R (trellis 4 bits en expertos, 5 bits en entradas del tronco, int8 rotado en el resto) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base, A3B) |
| Longitud de contexto | 200K tokens (configurado en el YAML de servicio) |
| Tipos de cuantizacion | IQ4R-V4 (trellis 4 bits calibrado con GPTQ en expertos, 5 bits en entradas del tronco, int8 rotado en lineales restantes y en el drafter); KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` propietario de Radiance (no safetensors ni GGUF); incluye YAML de servicio y recipe de merge |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos, lo que implica un enrutamiento disperso por token. Esta distribucion no reentrena ni ajusta el modelo: parte de los pesos de Qwen/Qwen4-35B-A3B y aplica una cuantizacion calibrada IQ4R-V4 en la que los expertos usan trellis de 4 bits calibrado con GPTQ, las entradas del tronco se mantienen en trellis de 5 bits y el resto de lineales se rotan a int8. La torre de vision y la cabeza MTP se conservan en el paquete. Sobre esa base se anade, mediante `rad-convert --reuse`, un drafter DFlash2 de RadixArk (decodificacion especulativa por difusion de bloques) cuyos lineales propios se rotan a int8, sin recuantizar el modelo base.

La innovacion tecnica principal es la integracion de dos mecanismos de aceleracion: la cabeza MTP nativa del modelo (profundidad 2) y el drafter DFlash2 con profundidad fija 3 o 7 (el bloque del drafter es potencia de dos). El YAML de servicio usa `draft-window: adaptive` y deja `num-speculative-tokens` en `auto`, lo que ejecuta el drafter a profundidad 7. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo y edicion de ficheros, con buen rendimiento medido en tareas de code y file_edit.
- Razonamiento matematico y generacion de JSON estructurado, donde el drafter DFlash2 aporta las mayores ganancias.
- Capacidades multimodales: se conserva la torre de vision del modelo base.
- Modo de razonamiento (thinking) presumiblemente heredado del base; no confirmado en la informacion disponible.
- Decodificacion especulativa integrada (MTP y DFlash2) para reducir latencia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de chat de baja latencia en una unica GPU de 32 GB: con un tiempo hasta el primer token de aproximadamente 38 ms en prompts cortos y 201 tokens por segundo en tareas de chat, es adecuado para asistentes conversacionales interactivos sobre una Radeon AI PRO R9700.
- Generacion de codigo en produccion: los 302 tokens por segundo en tareas de codigo y los 288 en edicion de ficheros lo hacen apto para autocompletado y refactorizacion en pipelines de CI/CD, siempre que se integre a traves del motor Radiance.
- Extraccion y generacion de JSON estructurado: con 342 tokens por segundo en tareas JSON, encaja en pipelines de extraccion de datos, formateo de respuestas de API y validacion de esquemas.
- Razonamiento matematico y resolucion de problemas: 341 tokens por segundo en tareas de matematicas permite usar cadenas de razonamiento largas sin penalizacion excesiva de latencia.
- Procesamiento de documentos largos: el contexto de 200K tokens con KV en int8 y un prefill de aproximadamente 8.600 tokens por segundo a 64K de profundidad permite resumir o analizar documentos extensos en una sola pasada.
- Atencion al cliente automatizada multi-turno: el uso de `checkpoint-slots: 32` permite reutilizar el prefijo de prompts largos repetidos, lo que reduce coste en conversaciones con contexto estable.
- Despliegue en hardware AMD consumer o de estacion de trabajo: al ejecutarse sobre ROCm y RDNA4, es una opcion para equipos con GPU AMD de 32 GB que no pueden usar CUDA.

## Benchmarks y rendimiento

Los unicos datos disponibles son mediciones de velocidad del autor sobre una Radeon AI PRO R9700 con Radiance 2.5.0, `tp: 1` y KV en int8, usando BetterBench quick en un solo stream.

| Configuracion de drafter | Tokens/s de decodificacion (media) |
|---|---:|
| Sin drafter | 138 |
| Cabeza MTP, profundidad 2 | 215 |
| DFlash2, profundidad fija 7 | 255–260 |
| DFlash2, ventana adaptativa (YAML) | 272 (4 ejecuciones: 269–276) |

Rendimiento por tarea con ventana adaptativa (mediana de tokens/s de decodificacion):

| chat | code | file_edit | json | math | prose | reasoning | summarization |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 201 | 302 | 288 | 342 | 341 | 191 | 249 | 264 |

Rendimiento agregado por concurrencia y prefill:

| Metrica | Valor |
|---|---|
| Decodificacion, concurrencia 1 | 235 tokens/s |
| Decodificacion, concurrencia 2 | 356 tokens/s |
| Decodificacion, concurrencia 4 | 496 tokens/s |
| Decodificacion, concurrencia 8 | 493 tokens/s |
| Prefill a 2K de contexto | 9.102 tokens/s |
| Prefill a 8K de contexto | 9.020 tokens/s |
| Prefill a 16K de contexto | 8.809 tokens/s |
| Prefill a 32K de contexto | 8.695 tokens/s |
| Prefill a 64K de contexto | 8.618 tokens/s |
| Tiempo hasta primer token (prompts cortos) | ~38 ms |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: disenado para una unica tarjeta de 32 GB (por ejemplo, Radeon AI PRO R9700). El repositorio ocupa 42,8 GB, por lo que el contenedor y los pesos requieren almacenamiento adicional.
- RAM del host: aproximadamente 23 GiB libres; la tabla n-gram y el embedding de tokens se fijan en memoria del host, por lo que se necesita `memlock` ilimitado.
- GPU: arquitectura RDNA4 con soporte ROCm (dispositivos `/dev/kfd` y `/dev/dri`). No se indica soporte para GPUs NVIDIA ni CUDA.
- Consumer GPU: si, en GPUs AMD de 32 GB de VRAM de la generacion RDNA4.
- Despliegue: exclusivamente mediante el motor Radiance 2.5.0 o superior (soporte de Qwen4 y DFlash2 en main), a traves de Docker con `--network host`, `--ulimit memlock=-1:-1` y `--security-opt seccomp=unconfined`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.rad` es propietario.
- Latencia y throughput: ver la seccion de benchmarks. Decodificacion de 272 tokens/s en un solo stream con ventana adaptativa, 496 tokens/s con concurrencia 4 y prefill de aproximadamente 8.600 a 9.100 tokens/s segun profundidad de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 (este) | 35B totales, 3B activos | 200K | Apache 2.0 | `.rad` / Radiance 2.5.0 | Con drafter DFlash2 adaptativo; 272 tok/s en R9700 |
| Qwen4-35B-A3B-Radiance-IQ4R-V4 | 35B totales, 3B activos | no disponible | Apache 2.0 | `.rad` / Radiance | Misma base cuantizada, con cabeza MTP (215 tok/s) |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Pesos originales sin cuantizar |
| Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4 | 35B totales, 3B activos | no disponible | Apache 2.0 | `.rad` / Radiance | Variante sin censura del mismo autor |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de otros fabricantes; la comparativa se limita a variantes del mismo modelo base publicadas por el mismo autor.

## Limitaciones y advertencias

- La cuantizacion IQ4R de 4 bits en los expertos puede degradar la calidad respecto a los pesos originales en tareas sensibles; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- El formato `.rad` es propietario del motor Radiance; no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y crea dependencia de una version concreta del motor (2.5.0 o superior).
- Requiere hardware AMD con ROCm y arquitectura RDNA4; no es desplegable en GPUs NVIDIA sin una conversion no documentada.
- El drafter DFlash2 solo admite profundidades de 3 o 7; la profundidad 3 se midio mas lenta (248 tok/s) que la 7, lo que restringe el ajuste fino del equilibrio latencia/calidad.
- El rendimiento medido corresponde a un unico hardware (Radeon AI PRO R9700) y a una configuracion concreta; no debe extrapolarse a otras GPUs o versiones del motor.
- El modelo base conserva la torre de vision, pero no se documentan en esta ficha las capacidades multimodales concretas ni su calidad tras la cuantizacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan del modelo base Qwen4-35B-A3B.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingue concreto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros (drafter DFlash2 de RadixArk) por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta build concreta.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build IQ4R-V4 con MTP: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4
- Build Uncensored IQ4R-V4: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4
- Build Uncensored IQ8R: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
