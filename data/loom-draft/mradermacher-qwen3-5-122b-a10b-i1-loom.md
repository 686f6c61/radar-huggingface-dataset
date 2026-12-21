# loom-draft/mradermacher-Qwen3.5-122B-A10B-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen3.5-122B-A10B-i1-loom` es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen3.5-122B-A10B.i1-IQ2_S.gguf` de `mradermacher/Qwen3.5-122B-A10B-i1-GGUF`. No es un modelo nuevo: es un port generado con `loom-port` (sin LLM en el bucle) que traduce el grafo de inferencia del GGUF a programas ejecutables por el runtime `hrx-loom` de ROCm, orientado a GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395).

El modelo subyacente es Qwen3.5-122B-A10B en su variante de cuantizacion IQ2_S, con 122.000 millones de parametros totales y 10.000 millones activos, lo que lo situa en la categoria de modelos MoE de gran escala pensados para ejecutarse en hardware de consumo con memoria unificada. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con contexto declarado de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una sola peticion concurrente.

Su relevancia actual es acotada: se trata de un runtime en estado de borrador, con la mayoria de las puertas de correccion sin medir y sin soporte de entrada de imagen, tool calling o razonamiento confirmados. Sirve como material de evaluacion temprana para quienes desarrollan o prueban el ecosistema Loom sobre Strix Halo, no como un despliegue listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun la nomenclatura A10B del modelo base; detalles de arquitectura del paquete Loom no disponibles |
| Parametros totales | 122B |
| Parametros activos | 10B |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ2_S (GGUF de origen); el paquete Loom usa pesos `weights.loom` generados desde ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `.loom` / `weights.loom` (programas y pesos del runtime Loom) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B emplea una arquitectura de mezcla de expertos con 122.000 millones de parametros totales y 10.000 millones activos por token, lo que reduce el coste de computo por token frente a un modelo denso equivalente. La cuantizacion aplicada en el checkpoint de origen es IQ2_S, una cuantizacion de muy baja precision (entorno a 2 bits por peso) orientada a minimizar la huella de memoria a costa de cierta perdida de fidelidad numerica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo base en la informacion proporcionada. El paquete Loom en si no modifica los pesos: genera programas que reproducen el grafo de inferencia del GGUF original con kernels propios compilados para ROCm/HRX. La tarjeta indica que el generador `loom-port` (`85a695125d`) se construyo contra `ROCm/hrx-system` (`cffb8e5e85`) con backports de runtime, y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con una sola peticion concurrente.
- Maximo de 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: estado no determinado en la tarjeta (`?`).
- Razonamiento / thinking: estado no determinado (`?`).
- Razonamiento con esfuerzo configurable: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado no determinado (`?`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion del runtime Loom en Strix Halo: el paquete permite medir el rendimiento y la fidelidad numerica de `loom-serve` frente a `llama.cpp` sobre el mismo GGUF IQ2_S, usando las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) cuando se re-midan. Es adecuado porque expone exactamente el mismo checkpoint que la referencia.
- Desarrollo de kernels ROCm para gfx1151: los programas `.loom` generados sirven como banco de pruebas para validar kernels de atencion, MoE y cuantizacion IQ2_S contra implementaciones de referencia, dado que la tarjeta incluye `kernel_tests` como puerta.
- Prototipado de aplicaciones de chat local en memoria unificada: la API OpenAI permite conectar clientes existentes sin cambios, con 40.960 tokens de contexto suficientes para conversaciones multi-turno largas y documentos de decenas de miles de tokens.
- Analisis de documentos extensos en local: el contexto de 40.960 tokens y la cuantizacion IQ2_S hacen viable procesar informes o bases de codigo de 1k a 32k tokens en un unico equipo con Ryzen AI Max+ 395, siempre que no se requiera tool calling ni vision.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull`, lo que facilita incluirlo en flujos de trabajo que ya usan el servidor de Lemonade como capa de gestion de modelos locales.
- Estudio comparativo de cuantizaciones: al fijar IQ2_S como unica variante, permite aislar el efecto de la cuantizacion sobre la calidad frente a checkpoints de mayor precision del mismo modelo base, midiendo divergencias token a token con la puerta `compare`.
- Investigacion sobre portabilidad de grafos: el enfoque de `loom-port` sin LLM en el bucle es un caso de estudio para generar codigo de inferencia a partir de un GGUF y verificar su equivalencia numerica con `llama.cpp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a `llama.cpp` en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 122B parametros en IQ2_S (entorno a 2 bits por peso) la huella teorica de pesos ronda los 30-35 GB, pero la tarjeta no publica la cifra exacta ni el consumo del pool de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada. El paquete esta generado especificamente para ese destino.
- GPU recomendadas: no se listan A100, H100 ni RTX 4090; el runtime `hrx-loom` apunta a `amdgpu://` y no hay evidencia de soporte para otras plataformas.
- Cabe en GPU de consumo: si, en equipos con Ryzen AI Max+ 395 y memoria unificada suficiente; no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade mediante `lemonade pull`. La tarjeta advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas y que hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria al inicio.
- Latencia y throughput estimados: no disponibles; las mediciones no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B (GGUF IQ2_S, mradermacher) | 122B totales / 10B activos | no disponible en esta ficha | referencia `llama.cpp`; sin cifras publicadas aqui | MIT (segun el paquete) | Hugging Face, GGUF |
| Qwen3.5-122B-A10B en Loom (este paquete) | 122B totales / 10B activos | 40.960 tokens | sin medir frente a `llama.cpp` | MIT | Hugging Face, formato `.loom`, runtime en borrador |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos MoE de tamano similar (por ejemplo, variantes de la familia Qwen3 o DeepSeek) en la informacion proporcionada. La comparacion mas directa y documentada es frente al propio checkpoint GGUF ejecutado en `llama.cpp`, que la tarjeta usa como referencia de correccion.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de `loom-port` `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Ninguna puerta de correccion tiene evidencia registrada: todas aparecen como "not yet re-measured", por lo que no hay garantia publicada de equivalencia numerica con `llama.cpp`.
- Tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no se debe asumir su funcionamiento en produccion.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream la admite.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de alto trafico.
- Cuantizacion IQ2_S de muy baja precision: cabe esperar degradacion de calidad frente a cuantizaciones de 4 u 8 bits, aunque no hay mediciones publicadas en esta ficha.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del modelo base en la informacion proporcionada; al tratarse de un modelo de 122B con cuantizacion agresiva, conviene validar salidas en dominios sensibles.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Qwen3.5 no se detalla en la informacion proporcionada; conviene verificar las condiciones del checkpoint original antes de uso comercial.
- Dependencia de hardware: orientado a AMD gfx1151 (Strix Halo); no hay evidencia de soporte en NVIDIA u otras GPUs.
- El repositorio ocupa 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos se referencian o descargan por separado; hay que comprobar la integridad con `model.json.lock` y `loom-fetch`.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-122B-A10B-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
