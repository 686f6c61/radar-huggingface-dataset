# loom-draft/mradermacher-Qwen3.5-122B-A10B-Claude-distill-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen3.5-122B-A10B-Claude-distill-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `mradermacher/Qwen3.5-122B-A10B-Claude-distill-i1-GGUF`, en su variante de cuantizacion `IQ2_S`. El modelo subyacente es una variante destilada (estilo Claude) de Qwen3.5-122B-A10B, un modelo MoE de 122.000 millones de parametros totales con 10.000 millones activos, orientado a razonamiento, codigo y conversacion de contexto largo.

El objetivo de este repositorio no es publicar un modelo nuevo, sino empaquetar ese GGUF para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), con foco declarado en el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Es relevante porque muestra el estado incipiente de la pila Loom para modelos MoE grandes en hardware AMD integrado, aunque el propio autor advierte de que se trata de un runtime en borrador: la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto.

El repositorio ocupa 0,1 GB, tiene 62 descargas y 0 likes, y declara licencia MIT. No incluye resultados de rendimiento remedidos ni evidencia de gates de correccion en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de tipo transformer, segun el modelo base Qwen3.5-122B-A10B; detalles de capas no disponibles |
| Parametros totales | 122B (122.000 millones) |
| Parametros activos | 10B (10.000 millones) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | IQ2_S (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como `weights.loom` y programas `.loom` |
| Tamano del repositorio | 0,1 GB |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-122B-A10B, una arquitectura MoE con 122B parametros totales y 10B activos por token, lo que permite ejecutar un modelo de gran capacidad con un coste de computo por token equivalente al de un modelo denso de ~10B. La variante `Claude-distill` indica un proceso de destilacion a partir de trazas o respuestas de un modelo tipo Claude, aunque no se dispone de detalles sobre el dataset, el numero de tokens de entrenamiento ni si hubo RLHF o DPO; todos esos datos figuran como no disponibles.

El paquete Loom en si no modifica los pesos: `loom-port` genera programas `.loom` y kernels especificos para el runtime ROCm/hrx-system a partir del GGUF original, junto con `tokenizer.json`, `llm_config.json` e `info.json`. Las innovaciones tecnicas documentadas son del runtime, no del modelo: decodificacion especulativa marcada como "no aplicable", soporte de `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU, y `--pool_backing=fixed` para reservar el pool de memoria por adelantado. El modelo base tiene capacidad de entrada de imagen, pero Loom no la soporta.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-compatible (`/v1/chat/completions`).
- Razonamiento y modo "thinking": el modelo base lo soporta, pero en este paquete el estado figura como "no determinado".
- Tool calling / function calling: estado "no determinado" en la tabla de features del paquete.
- Razonamiento multi-paso y agentes: no verificado; existe un gate `agent` y `agent_think_off` en loom-benchmark, pero sin medicion registrada.
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Contexto de hasta 40.960 tokens por peticion, con una sola peticion concurrente.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".

## Casos de uso

- Asistente conversacional local en un APU Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en un Ryzen AI Max+ 395, lo que permite tener un MoE de 122B (10B activos) en memoria unificada sin GPU discreta. Adecuado para prototipos de chat privado en local.
- Evaluacion de la pila Loom frente a llama.cpp: el repositorio incluye gates de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) disenados para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF. Util para ingenieros que validan runtimes alternativos en AMD.
- Procesamiento de documentos largos de hasta ~40k tokens: el preset fija 40.960 tokens de contexto por peticion, suficiente para resumir contratos, informes tecnicos o hilos de incidencias extensos en una sola pasada.
- Generacion de codigo y asistencia tecnica en entornos con GPU AMD: al ser un MoE con 10B activos, el coste por token es bajo para su tamano total, lo que lo hace viable en estaciones de trabajo con memoria unificada; requiere validar antes el soporte de tool calling, que figura como no determinado.
- Integracion en pipelines con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI existente por `loom-serve` sin cambiar el codigo de aplicacion, util para pruebas de regresion de prompts.
- Investigacion sobre destilacion estilo Claude: la variante `Claude-distill` permite estudiar como se comporta un MoE grande destilado en tareas de razonamiento, comparando sus respuestas con el modelo profesor en un entorno controlado y local.
- Benchmarking de cuantizacion IQ2_S: al ser una cuantizacion de 2 bits, sirve para medir la perdida de calidad frente a cuantizaciones mayores en un modelo de 122B, siempre que se ejecuten los gates de correccion (actualmente sin remedir).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para este paquete en Strix Halo (gfx1151) "no se han remedido todavia", y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita. Con 122B parametros en IQ2_S (aproximadamente 2 bits por peso mas escalas), el peso bruto ronda decenas de GB, pero el repositorio no publica la cifra exacta ni el pico de memoria del runtime.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete usa `--device=amdgpu://`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que esta generado contra ROCm/hrx-system.
- Cabe en GPU consumer: no hay datos; el objetivo es un APU con memoria unificada, no una GPU discreta de consumo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull`. La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia sin esa compilacion.
- Opciones alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; el GGUF original de mradermacher si es compatible con llama.cpp, pero este repo no lo empaqueta para esos runtimes.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-122B-A10B (base) | 122B | 10B | no disponible | no disponible | pesos originales | Modelo denso-MoE de referencia del que deriva este paquete |
| mradermacher/Qwen3.5-122B-A10B-Claude-distill-i1-GGUF | 122B | 10B | no disponible | MIT (segun este repo) | GGUF | Checkpoint de origen, ejecutable con llama.cpp |
| Este paquete (loom-draft) | 122B | 10B | 40.960 tokens (preset) | MIT | `.loom` + `weights.loom` | Solo runtime Loom/ROCm, orientado a Strix Halo |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con otros MoE de tamano similar (por ejemplo, alternativas de la familia Qwen o DeepSeek), porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `85a695125d` con backports; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos sin compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todos los gates de loom-benchmark aparecen como "not yet re-measured"; no hay prueba de que la salida coincida con llama.cpp en este hardware.
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinado"; no se deben asumir en produccion.
- Sin soporte de imagen en Loom, aunque el modelo upstream si lo tiene.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor multiusuario.
- Contexto limitado a 40.960 tokens por peticion y salida maxima de 4.096 tokens en el preset.
- Cuantizacion IQ2_S (2 bits): degradacion de calidad esperable frente a cuantizaciones de 4 u 8 bits; no hay mediciones de perplexity ni de benchmarks que la cuantifiquen.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no hay evaluacion publicada para esta variante destilada.
- Sesgos conocidos: no disponibles; el modelo base y el proceso de destilacion no documentan analisis de sesgo.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del ingles o el chino sin verificacion.
- Licencia MIT declarada en el repo, pero la licencia del modelo base Qwen3.5-122B-A10B no se detalla aqui; conviene verificar la licencia upstream antes de uso comercial.
- Hardware restringido: solo AMD ROCm/hrx-system; no hay soporte documentado para NVIDIA ni para GPUs de consumo.
- Repositorio de bajo uso (62 descargas, 0 likes) y creado en diciembre de 2026; sin comunidad ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-122B-A10B-Claude-distill-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-Claude-distill-i1-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
