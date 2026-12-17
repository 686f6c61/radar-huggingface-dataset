# loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom`) generado a partir del checkpoint GGUF `bartowski/Qwen_Qwen3.5-35B-A3B-GGUF` en cuantizacion Q4_K_M. El paquete lo publica la organizacion `loom-draft` mediante la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle de generacion, y esta orientado a la ejecucion del modelo sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante el stack ROCm/hrx-system y `loom-serve`.

El modelo subyacente es Qwen3.5-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), lo que permite inferencia con un coste computacional por token propio de un modelo mucho menor. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion simultanea.

Su relevancia es acotada y experimental: se trata de un runtime en borrador ("draft runtime") que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir, y cuyo rendimiento en Strix Halo no se ha vuelto a medir. Es util como referencia tecnica para quien quiera evaluar el ecosistema Loom sobre hardware AMD, no como sustituto de produccion del GGUF original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (herencia del modelo base Qwen3.5-35B-A3B) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) aproximados, segun el sufijo A3B |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q4_K_M; tokenizer en `tokenizer.json` |
| Tamano del repositorio | 0,0 GB (repositorio sin pesos subidos en el momento de la consulta) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Modelo base | `bartowski/Qwen_Qwen3.5-35B-A3B-GGUF` @ `3d2a22d` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), stack ROCm/hrx-system |
| Esquema de tarjeta | `loom-card/3` |
| Generador de la tarjeta | `7742274` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una recompilacion de un checkpoint GGUF ya existente. La arquitectura del modelo subyacente es un transformer con capas Mixture-of-Experts, con 35B parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. El checkpoint de origen es la cuantizacion Q4_K_M producida por bartowski a partir de Qwen3.5-35B-A3B.

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: `loom-port` traduce el grafo del checkpoint GGUF a programas `.loom` que `loom-serve` ejecuta sobre ROCm/hrx-system. La model card documenta un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF, incluyendo divergencias token a token, cercania de probabilidades next-word frente a una ejecucion f32 y consistencia bajo concurrencia. En el momento de la publicacion ninguna de esas puertas tiene medicion registrada para Strix Halo ("not yet re-measured"). Tampoco hay datos sobre dataset de entrenamiento, tokens vistos, RLHF, DPO ni tecnicas de alineacion, porque el repositorio no entrena el modelo.

## Capacidades

- Generacion de texto autoregresiva en modo chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens.
- Salida limitada a 4.096 tokens por respuesta mediante el preset `max_tokens`.
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el campo `reasoning effort` figura como "not applicable".
- Decodificacion especulativa: "not applicable" en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea; la puerta `consistency` esta definida pero sin medicion registrada.

## Casos de uso

- Evaluacion del stack Loom sobre AMD: el paquete sirve para probar `loom-serve` y `loom-fetch` en un Ryzen AI Max+ 395 con gfx1151, comparando la salida contra llama.cpp sobre el mismo GGUF Q4_K_M. Es el escenario para el que existe el repositorio.
- Desarrollo de kernels y portabilidad ROCm: las puertas `kernel_tests` y `golden` permiten validar kernels generados contra implementaciones de referencia y contra la salida de llama.cpp en prompts cortos y documentos de 1k-32k tokens.
- Chat local con contexto largo en un equipo de escritorio: con 40.960 tokens de ventana y un MoE de 3B activos, el modelo puede mantener conversaciones multi-turno sobre documentos extensos en una maquina con GPU integrada de gran memoria unificada, siempre que se acepte la concurrencia de una sola peticion.
- Procesamiento por lotes de un documento por vez: el limite de 4.096 tokens de salida y de una peticion concurrente encaja con tareas de resumen o extraccion secuenciales donde no se requiere paralelismo.
- Banco de pruebas de cuantizacion: al estar construido sobre Q4_K_M, permite medir la degradacion de calidad frente a ejecuciones f32 mediante la puerta `kl`, que compara las probabilidades next-word de Loom con las del modelo exacto.
- Integracion en pipelines de investigacion sobre inferencia en hardware AMD: el formato `.loom` con `model.json` y `model.json.lock` (sha256 verificado por `loom-fetch`) facilita la reproducibilidad de experimentos de despliegue.
- Referencia para desarrolladores de Lemonade: la model card documenta el comando `lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom`, util para probar la integracion una vez que una release de hrx-loom incluya la revision necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete "are not yet re-measured" en Strix Halo (gfx1151), y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran sin medicion registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es Q4_K_M de un modelo de 35B parametros, lo que en la practica exige del orden de 20-22 GB de memoria para pesos mas overhead de contexto; el paquete esta pensado para la memoria unificada del Ryzen AI Max+ 395, no para VRAM dedicada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm/hrx-system.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card solo documenta Strix Halo.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es un APU de consumo con memoria unificada; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom` | 35B totales / ~3B activos (MoE) | 40.960 tokens | Paquete Loom (`.loom`) | MIT | Borrador; requiere compilar `loom-serve` desde loom-port `c78994a957` |
| `bartowski/Qwen_Qwen3.5-35B-A3B-GGUF` | 35B totales / ~3B activos (MoE) | No disponible | GGUF (Q4_K_M y otras cuantizaciones) | MIT (heredada) | Publicado y utilizable con llama.cpp y runtimes GGUF |
| Qwen3.5-35B-A3B (modelo upstream de Qwen) | 35B totales / ~3B activos (MoE) | No disponible | Safetensors y derivados | MIT (segun el paquete) | Publicado por el desarrollador original |

La comparativa se limita a variantes del mismo modelo base: el paquete Loom no cambia pesos ni arquitectura, solo el formato de ejecucion. Frente al GGUF de bartowski, la diferencia es el runtime (Loom sobre ROCm para Strix Halo frente a llama.cpp) y el estado de madurez (borrador sin mediciones frente a una distribucion ampliamente usada). No hay datos suficientes para comparar con modelos de otra familia o de tamano equivalente.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `c78994a957` y las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones de rendimiento ni de correccion: todas las puertas de la model card figuran como "not yet re-measured" en Strix Halo. No hay evidencia registrada de que la salida coincida con llama.cpp.
- Repositorio vacio en el momento de la consulta: tamano de 0,0 GB, 0 descargas y 0 likes; no se han subido los pesos ni los programas `.loom`.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor con multiples usuarios.
- Maximo de 4.096 tokens de salida por respuesta, insuficiente para generaciones largas sin particionar.
- Tool calling, modo thinking y muestreo figuran como "not determined": no se puede asumir su funcionamiento en produccion.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la tiene.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los del modelo base Qwen3.5-35B-A3B, no documentados aqui.
- Licencia MIT declarada en la tarjeta, heredada del modelo base; conviene verificar los terminos del checkpoint de origen antes de uso comercial.
- Hardware muy especifico: solo se documenta Strix Halo (gfx1151) con ROCm/hrx-system; no hay soporte declarado para otras GPU.
- Las puertas de correccion `agent` y `agent_think_off` existen pero no tienen ejecucion registrada, por lo que los bucles multi-turno de tool calling no estan validados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/Qwen_Qwen3.5-35B-A3B-GGUF
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Stack ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video de Atlassian) y a la marca de ropa Loom, no al runtime Loom para modelos; no se han incluido por no ser relevantes.
