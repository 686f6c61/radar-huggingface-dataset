# loom-draft/unsloth-gpt-oss-20b-loom

## Resumen

`loom-draft/unsloth-gpt-oss-20b-loom` no es un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/gpt-oss-20b-GGUF`, en su cuantización `gpt-oss-20b-UD-Q4_K_XL.gguf`. El paquete lo publica el usuario `loom-draft` dentro del ecosistema Loom, una pila de inferencia para GPUs AMD (ROCm/hrx-system) orientada a hardware como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El objetivo es ejecutar el modelo gpt-oss-20b de 20.000 millones de parámetros sobre aceleradores AMD mediante kernels generados por `loom-port`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). La relevancia actual es acotada: se trata de un runtime en estado de borrador (los programas se generaron contra una revisión concreta de ROCm/hrx-system y no los sirve todavía la versión publicada de hrx-loom 0.3.0 ni Lemonade), y las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir.

El repositorio tiene un tamaño de 0,0 GB, 1 descarga y 0 likes en el momento de la consulta, lo que indica que es un artefacto experimental de muy baja adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo base) |
| Parametros totales | 20.000 millones (según el nombre del checkpoint gpt-oss-20b) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (cuantización dinámica de 4 bits de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en `weights.loom` y programas `program/*.loom`) |

Datos adicionales del paquete: concurrencia máxima de 1 petición simultánea, `max_tokens` de 4.096 en el preset, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`, checkpoint fuente `unsloth/gpt-oss-20b-GGUF` en el commit `d449b42`.

## Arquitectura y entrenamiento

El paquete no aporta información sobre la arquitectura del modelo base ni sobre su entrenamiento: la model card describe únicamente el proceso de empaquetado. Los programas Loom se generaron con `loom-port` (commit `bbb57cca9b`) compilado contra ROCm/hrx-system (commit `4804a0259e`) con backports del runtime de loom-port, y sin ningún LLM en el bucle de generación. El checkpoint GGUF de entrada no se modifica.

Como innovación técnica destacable del paquete, no del modelo, figuran los kernels generados específicos para gfx1151, el soporte de `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). La tarjeta declara explícitamente que la decodificación especulativa, el razonamiento/thinking, la entrada de imagen y el audio no son aplicables en este paquete.

## Capacidades

- Generación de texto mediante API compatible con OpenAI en `/v1/chat/completions`.
- Contexto de 40.960 tokens por petición y salida máxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / thinking: no aplicable según la tarjeta.
- Reasoning effort: no determinado.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Decodificación especulativa: no aplicable.
- Entrada de imagen y entrada/salida de audio: no aplicables.
- Capacidades multilingües: no disponibles (los idiomas del modelo no se documentan).

## Casos de uso

- Evaluación de la pila Loom en AMD: el paquete sirve para probar la ruta de inferencia ROCm/hrx-system sobre gfx1151 con un modelo de 20.000 millones de parámetros en Q4_K_XL, comparando después frente a llama.cpp con el mismo GGUF.
- Desarrollo de kernels y compilador: al estar generado por `loom-port`, permite validar las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) sobre un modelo real de tamaño medio.
- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: con 40.960 tokens de contexto y API estilo OpenAI, puede atender chat de un solo usuario con documentos largos de hasta 32.000 tokens, siempre que se acepte el estado de borrador del runtime.
- Integración en Lemonade: el flujo `lemonade pull loom-draft/unsloth-gpt-oss-20b-loom` está previsto, aunque la tarjeta advierte de que la versión publicada de Lemonade todavía no puede servir estos programas.
- Pruebas de regresión de inferencia: las puertas `consistency`, `sampling`, `logits` y `decision` están diseñadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, útil en un pipeline de CI del propio runtime.
- Experimentación con cuantizaciones dinámicas de Unsloth: el checkpoint UD-Q4_K_XL permite medir el equilibrio entre calidad y huella de memoria en un modelo de 20.000 millones de parámetros antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica literalmente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el checkpoint es un GGUF Q4_K_XL de un modelo de 20.000 millones de parámetros, pero la tarjeta no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según las mediciones previstas en la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el paquete está orientado a la ruta ROCm/hrx-system y no documenta soporte para GPUs NVIDIA ni para GPUs AMD de escritorio.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/unsloth-gpt-oss-20b-loom`), con la advertencia de que la versión publicada de hrx-loom 0.3.0 no puede servir estos programas y hay que compilar `loom-serve` desde el commit `bbb57cca9b` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-gpt-oss-20b-loom | 20.000 millones (según nombre del checkpoint) | 40.960 tokens | no disponible | MIT | paquete Loom en HF, runtime en borrador |
| unsloth/gpt-oss-20b-GGUF | 20.000 millones | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | GGUF en HF, checkpoint fuente |
| gpt-oss-20b (modelo original) | 20.000 millones | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

La comparativa se limita al linaje directo del paquete: el mismo checkpoint GGUF de Unsloth y el modelo gpt-oss-20b original. No hay datos de rendimiento ni de licencia del modelo original en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system y no los sirve la versión publicada de hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: ninguna de las puertas de corrección tiene ejecución registrada en Strix Halo; la tarjeta indica que "a gate without a recorded run shows no evidence".
- Sin mediciones de rendimiento: los resultados en Strix Halo no se han vuelto a medir.
- Funcionalidades sin determinar: tool calling, reasoning effort y muestreo figuran como "not determined", lo que impide asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por petición.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Sin soporte de visión, audio, decodificación especulativa ni modo de razonamiento en este paquete.
- Licencia MIT declarada en la tarjeta del paquete; no se documenta la licencia del modelo base en la información disponible, por lo que conviene verificarla antes de un uso comercial.
- Adopción mínima (1 descarga, 0 likes) y repositorio de 0,0 GB: artefacto experimental sin validación comunitaria.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-gpt-oss-20b-loom
- Checkpoint fuente: https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
