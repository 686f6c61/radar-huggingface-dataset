# loom-draft/mradermacher-Qwen3.5-122B-A10B-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen3.5-122B-A10B-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `Qwen3.5-122B-A10B.i1-IQ2_S.gguf` de `mradermacher/Qwen3.5-122B-A10B-i1-GGUF`, a su vez derivado del modelo Qwen3.5-122B-A10B. No es un modelo nuevo ni un finetune: es una reempaquetadura del GGUF original para el runtime Loom de ROCm/hrx-system, orientada a GPUs AMD (en concreto Strix Halo, gfx1151).

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 122.000 millones de parametros totales y unos 10.000 millones activos por token, segun indica el propio nombre del checkpoint (`122B-A10B`). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de 1 peticion.

Su relevancia es fundamentalmente de infraestructura: permite ejecutar un modelo MoE de gran tamano cuantizado a IQ2_S sobre hardware AMD mediante el ecosistema Loom, una alternativa incipiente a llama.cpp para GPUs ROCm. Es un paquete en estado de borrador ("draft runtime"), sin mediciones de rendimiento ni de correccion publicadas todavia, y con varias capacidades del modelo original (como la entrada de imagen) no soportadas por el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (inferida del nombre del checkpoint Qwen3.5-122B-A10B; no detallada en la informacion disponible) |
| Parametros totales | 122B (segun el nombre del checkpoint) |
| Parametros activos | 10B (segun el nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (limite del paquete Loom) |
| Tipos de cuantizacion | IQ2_S (unica cuantizacion incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | Loom (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port) |
| Hardware objetivo | AMD Strix Halo (gfx1151), ROCm |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-122B-A10B mas alla de lo que indica su nomenclatura: un transformer Mixture-of-Experts con 122B parametros totales y 10B activos. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones tecnicas especificas del modelo original en esta ficha.

Lo que si documenta la tarjeta es la capa de empaquetado: el paquete se genera con `loom-port` (commit `c78994a957`) a partir del GGUF `Qwen3.5-122B-A10B.i1-IQ2_S.gguf` de `mradermacher/Qwen3.5-122B-A10B-i1-GGUF` (revision `b67d361`), compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime. Los programas `.loom` se generan sin intervencion de un LLM en el bucle ("the generator alone, no LLM in the loop"). El paquete incluye un `model.json.lock` con hashes sha256 de los ficheros origen, verificados por `loom-fetch`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con historial reutilizable segun la documentacion del runtime.
- Capacidad de razonamiento y tool calling: marcadas como "not determined" en la tarjeta, es decir, no verificadas en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene ("the upstream model has it").
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Sampling (temperature, top_k, seed, penalizaciones): marcado como "not determined"; existe una puerta de correccion `sampling` definida pero no medida.
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible (no se documentan idiomas).

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete expone una API OpenAI-compatible en `http://127.0.0.1:8080/v1/chat/completions`, por lo que puede conectarse a clientes y frameworks existentes que hablen ese protocolo sin adaptadores adicionales.
- Evaluacion de inferencia MoE de gran tamano en hardware consumer AMD: con 122B parametros totales y 10B activos cuantizados a IQ2_S, el objetivo del paquete es ejecutar un modelo de esta escala en una APU Strix Halo (Ryzen AI Max+ 395), un escenario inviable con cuantizaciones de mayor precision.
- Prototipado de pipelines de agentes: la tarjeta define puertas de correccion para bucles multi-turno con tool calling (`agent`, `agent_think_off`), aunque aun no hay evidencia registrada; sirve como banco de pruebas para validar esos flujos en Loom frente a llama.cpp.
- Comparacion de runtimes ROCm: el paquete incluye un `REPORT.md` con la metodologia de medicion y puertas de correccion (`golden`, `compare`, `kl`, `logits`) disenadas para contrastar token a token la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos de hasta 40k tokens: la ventana de contexto por peticion permite resumir o consultar documentos extensos en una sola llamada, con un limite de 4.096 tokens de salida.
- Integracion via Lemonade: el paquete se instala con `lemonade pull loom-draft/mradermacher-Qwen3.5-122B-A10B-i1-loom`, lo que facilita su uso en entornos que ya gestionan modelos con Lemonade (pendiente de compatibilidad con la version publicada de hrx-loom 0.3.0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es un MoE de 122B parametros totales cuantizado a IQ2_S, lo que situa el peso de los pesos en el orden de decenas de GB; el paquete esta disenado para ejecutarse en una APU AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU consumer: si, en el sentido de que Strix Halo es hardware de consumo; no hay datos de ejecucion en GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull ...`) y `loom-fetch` para descargar el paquete. La tarjeta advierte de que hrx-loom 0.3.0 publicado y Lemonade aun no pueden servir estos programas; hasta que una release incluya la revision necesaria, hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/mradermacher-Qwen3.5-122B-A10B-i1-loom | 122B totales / 10B activos | 40.960 tokens (limite del paquete) | Loom (`.loom`, `weights.loom`) sobre ROCm | MIT | Borrador, sin mediciones |
| mradermacher/Qwen3.5-122B-A10B-i1-GGUF | 122B totales / 10B activos | no disponible | GGUF (IQ2_S y otras) | MIT (segun el paquete derivado) | Checkpoint origen, ejecutable con llama.cpp |
| Qwen3.5-122B-A10B (modelo original) | 122B totales / 10B activos | no disponible | Pesos originales (no disponible) | no disponible | Modelo base; incluye entrada de imagen |

La comparativa se limita a estos tres niveles del mismo linaje, ya que la informacion proporcionada no incluye otros modelos de la misma categoria (MoE de ~100B con ~10B activos) con datos verificables. No hay datos de rendimiento comparado en ninguno de los casos.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas; la tarjeta indica que "a gate without a recorded run shows no evidence".
- Sin mediciones de rendimiento: no hay datos de throughput ni latencia frente a llama.cpp en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y sampling estan marcados como "not determined" en este paquete.
- Sin vision: la entrada de imagen no esta soportada por Loom, aunque el modelo original si la tiene.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de alta concurrencia o generaciones muy largas.
- Contexto reducido respecto al modelo original: el limite de 40.960 tokens por peticion es una restriccion del paquete Loom, no necesariamente del modelo.
- Cuantizacion agresiva: IQ2_S es una cuantizacion de muy baja precision (2 bits con escala), con el riesgo de degradacion de calidad asociado frente a cuantizaciones de mayor bit-depth; no hay evaluaciones de calidad publicadas para este paquete.
- Hardware muy especifico: el paquete esta orientado a AMD Strix Halo (gfx1151) sobre ROCm; no se documenta soporte para otras GPUs.
- Licencia MIT declarada en el paquete; no se detallan restricciones adicionales del modelo base Qwen3.5-122B-A10B en la informacion disponible.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada; aplican los riesgos generales de los modelos de lenguaje de gran escala.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingue del modelo base a partir de esta ficha.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-122B-A10B-i1-loom
- Checkpoint GGUF origen: https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-i1-GGUF (revision `b67d361`, fichero `Qwen3.5-122B-A10B.i1-IQ2_S.gguf`)
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system (revision `4804a0259e`)
- Generador loom-port: https://github.com/loom-fun/loom-port (commit `c78994a9570a94d0da032681a66503a79bf138f7`)
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
