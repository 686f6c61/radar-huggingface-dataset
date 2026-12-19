# loom-draft/ggml-org-TML-d24-varloop-research-loom

## Resumen

`loom-draft/ggml-org-TML-d24-varloop-research-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `ggml-org/TML-d24-varloop-research-GGUF` (variante `TML-d24-varloop-research-Q8_0.gguf`, commit `7af7f5e`). No es un modelo entrenado de nuevo: es un artefacto de portabilidad que traduce un GGUF existente a un runtime propietario orientado a GPU AMD (ROCm/hrx-system), con foco en la APU AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151).

El modelo subyacente pertenece a la familia TML-d24 de Thinking Machines y, segun la model card, admite entrada de imagen en el modelo original, aunque el runtime Loom no la soporta. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion, un maximo de 4.096 tokens de salida y una sola peticion concurrente.

Su relevancia es limitada y experimental: se trata de un borrador de runtime («draft runtime») generado con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85`, que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente TML-d24; el paquete Loom solo describe el runtime) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (checkpoint `TML-d24-varloop-research-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0) empaquetado como programas `.loom` y `weights.loom` |
| Modelo base | ggml-org/TML-d24-varloop-research-GGUF @ `7af7f5e` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0,0 GB (segun la ficha de Hugging Face) |
| Generador | loom-port `85a695125d` (solo el generador, sin LLM en el bucle) |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente TML-d24: no se indican numero de capas, dimensiones, tipo de atencion, ni si emplea mezcla de expertos. Lo unico documentado es que el checkpoint de origen es un GGUF cuantizado en Q8_0 y que el paquete Loom se genera a partir de `llm_config.json`, `tokenizer.json` y los pesos, produciendo programas `.loom` y `weights.loom`.

Tampoco hay datos de entrenamiento: no se especifica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otro ajuste posterior. La model card menciona que el modelo original admite entrada de imagen (existe un gate `vision` que compara la entrada de imagen frente a llama.cpp con el mismo proyector), lo que sugiere un modelo multimodal en origen, pero el runtime Loom no implementa esa capacidad.

La innovacion tecnica del paquete es el propio pipeline de portabilidad: `loom-port` genera kernels y programas ejecutables para ROCm/hrx-system, con opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye un conjunto de gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida frente a llama.cpp, pero ninguno tiene medicion registrada para Strix Halo en esta publicacion.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado «no determinado» segun la model card.
- Razonamiento / modo thinking: marcado como «no aplicable» en el paquete Loom; el esfuerzo de razonamiento figura como «no determinado».
- Decodificacion especulativa: «no aplicable» en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada y salida de audio: «no aplicable».
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): «no determinado»; existe un gate `sampling` sin medicion registrada.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de la cadena de portabilidad Loom: el paquete sirve para probar `loom-port` y `loom-serve` sobre hardware AMD Strix Halo, comparando la salida frente a llama.cpp con los gates `golden`, `compare` y `kl`. Es su proposito declarado.
- Inferencia local en APU AMD Ryzen AI Max+ 395: con 40.960 tokens de contexto y Q8_0, permite ejecutar un modelo de chat sobre memoria unificada sin GPU discreta, siempre que se compile `loom-serve` desde el commit indicado.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir o extraer informacion de contratos, informes o expedientes de decenas de paginas en una sola peticion.
- Asistente conversacional de un solo usuario: la limitacion de 1 peticion concurrente lo hace apto para uso personal o de escritorio, no para servir a varios usuarios simultaneamente.
- Banco de pruebas de cuantizacion Q8_0: al ser un port de un GGUF Q8_0, permite medir el impacto de la cuantizacion frente a una ejecucion en f32 del mismo checkpoint (gate `kl`).
- Integracion en prototipos con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks existentes cambiando solo la URL base, sin reescribir el codigo de aplicacion.
- Estudio de rendimiento de kernels ROCm: los gates `kernel_tests` y `logits` permiten validar los kernels generados contra implementaciones de referencia y comprobar la lectura de logits en host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) «no se han vuelto a medir» y que todos los gates de correccion aparecen como «not yet re-measured». No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo figura como 0,0 GB y no se publica el tamano del checkpoint Q8_0 ni el numero de parametros.
- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), con backend ROCm/hrx-system (`--device=amdgpu://`).
- GPU recomendadas: no disponible; la model card solo documenta Strix Halo.
- Compatibilidad con GPU de consumo: no disponible; no se mencionan RTX 4090 ni otras GPU NVIDIA.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/ggml-org-TML-d24-varloop-research-loom`) y `loom-serve` (`pipx install "hrx-loom[hf]==0.3.0"`), aunque la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles. La unica referencia es que las mediciones de rendimiento de la tarjeta usan `completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/ggml-org-TML-d24-varloop-research-loom | no disponible | 40.960 tokens | sin mediciones publicadas | MIT | paquete Loom para AMD Strix Halo |
| ggml-org/TML-d24-varloop-research-GGUF | no disponible | no disponible | referencia usada por los gates de Loom | no disponible | GGUF generico, ejecutable con llama.cpp |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente a llama.cpp ejecutando el mismo GGUF: los gates `golden`, `compare` y `kl` estan disenados para verificar que la salida de Loom coincide con la de llama.cpp token a token (salvo empates cercanos) y que las probabilidades de siguiente palabra no se alejan mas de la matematica exacta del modelo de lo que lo hace llama.cpp. Ninguno de esos gates tiene resultados registrados en esta publicacion.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `85a695125d`, construido contra `ROCm/hrx-system` `cffb8e5e85` con backports de runtime. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correccion: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como «not yet re-measured». No hay prueba publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia limitada a 1 peticion: no apto para servir a multiples usuarios simultaneamente.
- Salida maxima de 4.096 tokens: insuficiente para tareas que requieran respuestas muy largas en una sola generacion.
- Sin soporte de imagen en Loom, pese a que el modelo original si la admite.
- Tool calling y muestreo sin determinar: no se puede asumir que funcionen en produccion.
- Capacidades multilingues no documentadas.
- Repositorio sin traccion: 0 descargas y 0 likes en la fecha de consulta; tamano de repo 0,0 GB, lo que sugiere que los pesos pueden no estar presentes o gestionarse por referencia.
- Licencia MIT declarada en la tarjeta, pero el checkpoint de origen (`ggml-org/TML-d24-varloop-research-GGUF`) no tiene licencia indicada en la informacion disponible; conviene verificar los terminos del modelo base antes de un uso comercial.
- Dependencia de hardware concreto: el paquete esta orientado a AMD gfx1151; no hay documentacion de funcionamiento en otras GPU.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-TML-d24-varloop-research-loom
- Checkpoint base: https://huggingface.co/ggml-org/TML-d24-varloop-research-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
