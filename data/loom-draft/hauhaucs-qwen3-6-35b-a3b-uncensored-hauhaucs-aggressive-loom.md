# loom-draft/HauhauCS-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`, publicado por el usuario HauhauCS. El modelo subyacente es un Qwen3.6 de 35.000 millones de parametros totales con arquitectura MoE de 3.000 millones de parametros activos, afinado para eliminar los filtros de rechazo ("uncensored") y con un ajuste agresivo adicional. El paquete lo publica `loom-draft`, un espacio de borradores del ecosistema Loom (ROCm/hrx-system), orientado a ejecutar modelos en GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

La relevancia de esta publicacion es fundamentalmente de infraestructura: demuestra la generacion automatica de programas Loom para servir un GGUF concreto con una API compatible con OpenAI (`/v1/chat/completions`), sin bucle de LLM en el proceso de generacion. Es un artefacto en estado de borrador ("draft runtime"), con 0 descargas y 0 likes en el momento de la consulta, y con la mayoria de las puertas de correccion sin volver a medirse tras la generacion.

Conviene subrayar que el paquete no modifica los pesos: la cuantizacion es Q4_K_M heredada del GGUF original, y las capacidades reales del modelo (razonamiento, tool calling, vision) dependen del checkpoint base y del soporte del runtime Loom, que en esta version no admite entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), segun el identificador `35B-A3B` del modelo base; detalles de capas y expertos no disponibles |
| Parametros totales | 35.000 millones (35B, segun el nombre del checkpoint) |
| Parametros activos | 3.000 millones (A3B, segun el nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa `weights.loom` generado a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `weights.loom` + `program/*.loom` (paquete Loom) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face; el paquete no esta materializado en el repo) |
| Modelo base | HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | No aplica |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado |
| Decodificacion especulativa | No aplica |
| Muestreo | No determinado |

## Arquitectura y entrenamiento

El checkpoint base es un Qwen3.6 de tipo MoE con 35B de parametros totales y 3B activos por token, lo que en la practica ofrece el coste de inferencia de un modelo de ~3B con la capacidad de representacion de uno de 35B. El sufijo "Uncensored" indica un afinado que elimina los comportamientos de rechazo del modelo original, y "Aggressive" sugiere un ajuste adicional orientado a respuestas mas directas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el afinado de HauhauCS.

El paquete Loom en si no entrena nada: `loom-port` compila el GGUF a programas `.loom` y un `weights.loom` para el runtime `hrx-loom` sobre ROCm. El card indica que los programas se generaron con el commit `40c6eb6cf9` de loom-port, construido contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime. La version publicada `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlos; es necesario compilar `loom-serve` desde ese mismo commit con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). El card tambien documenta dos opciones de arranque relevantes para el rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Capacidad de razonamiento y de tool calling: el modelo base Qwen3.6 las soporta en principio, pero el card las marca como "not determined" para este paquete Loom, por lo que no hay evidencia de que funcionen en este runtime.
- Multilingue: no disponible (no se declaran idiomas en los metadatos).
- Vision: el modelo upstream tiene entrada de imagen, pero Loom no la soporta en esta version.
- Audio: no aplica.
- Concurrencia: limitada a 1 peticion simultanea.
- Ajuste "uncensored": reduce los rechazos del modelo original, lo que amplia el rango de respuestas pero tambien el riesgo de contenido inapropiado.
- Etiquetas think: el card no confirma su manejo en este runtime ("reasoning / thinking: not determined").

## Casos de uso

- Evaluacion de runtimes AMD en Strix Halo: el paquete sirve para medir el rendimiento de `loom-serve` frente a llama.cpp con un GGUF Q4_K_M concreto en gfx1151, comparando latencia y throughput en el mismo hardware.
- Pruebas de integracion con API OpenAI: permite validar clientes y pipelines que esperan `/v1/chat/completions` contra un backend Loom local, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales locales: con 40.960 tokens de contexto, admite conversaciones multi-turno largas y documentos extensos en un unico equipo con APU Strix Halo.
- Experimentacion con modelos sin filtros de rechazo: util para investigacion sobre comportamiento de modelos "uncensored" y comparacion con el Qwen3.6 original, siempre en entornos controlados.
- Banco de pruebas de cuantizacion Q4_K_M: permite estudiar la degradacion de calidad de un MoE 35B-A3B cuantizado a 4 bits frente a la ejecucion en f32 del mismo GGUF (la puerta `kl` descrita en el card compara probabilidades del siguiente token contra una ejecucion f32).
- Generacion de codigo y texto tecnico en local: el modelo base Qwen3.6 es competente en codigo; en este paquete se usaria como backend local para autocompletado o generacion de scripts, aunque la falta de evidencia sobre tool calling limita su integracion en agentes.
- Validacion de reproducibilidad: las puertas `golden`, `compare` y `consistency` del card estan disenadas para verificar que la salida de Loom coincide token a token con llama.cpp y que las peticiones concurrentes son deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en el card. Como referencia por tamano, un MoE de 35B en Q4_K_M ocupa del orden de 20 GB de pesos, pero no es un dato confirmado en la informacion proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un APU con memoria unificada; el paquete esta generado para ROCm/hrx-system.
- GPU consumer: no hay datos de compatibilidad con RTX 4090 u otras GPU NVIDIA; el runtime Loom es especifico de AMD/ROCm.
- Despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de loom-port), `loom-fetch` para descargar el paquete y Lemonade como cliente (aunque la version publicada de hrx-loom 0.3.0 aun no puede servir estos programas).
- Parametros de arranque recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; el card remite a `REPORT.md` para las mediciones, pero las cifras de Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (loom-draft/HauhauCS-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-loom) | 35B totales / 3B activos | 40.960 tokens (preset Loom) | MIT | Repo en borrador, 0 descargas | Paquete Loom para AMD Strix Halo; sin benchmarks medidos |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (GGUF) | 35B totales / 3B activos | no disponible | MIT | Disponible en Hugging Face | Checkpoint base; ejecutable con llama.cpp |
| Qwen3.6-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Version sin ajuste "uncensored"; no se han encontrado datos en la busqueda |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas variantes.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit de loom-port no incluido en ninguna release; `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: todas las puertas de calidad del card figuran como "not yet re-measured"; no hay pruebas de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: no se sabe si funcionan en este runtime.
- Vision no soportada: el modelo upstream admite imagenes, pero Loom no.
- Concurrencia limitada a 1 peticion: no apto para cargas de produccion con multiples usuarios simultaneos.
- Modelo "uncensored": el ajuste elimina los rechazos, lo que aumenta el riesgo de generar contenido inapropiado o danoso; requiere filtros y supervision en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas para este checkpoint.
- Idiomas no declarados: no se puede garantizar un buen rendimiento multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base y el ajuste de HauhauCS pueden tener condiciones adicionales no reflejadas en este paquete.
- Tamano del repo de 0,0 GB: el paquete no esta materializado en el repositorio de Hugging Face; los archivos se obtienen con `loom-fetch`.
- Hardware restringido: orientado a AMD Strix Halo con ROCm; no hay soporte documentado para NVIDIA ni para otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port (commit de generacion): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
