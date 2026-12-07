# loom-fun/Qwen4-35B-A3B-UD-Q6_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q6_K_XL-loom es un paquete de distribucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario loom-fun a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantizacion `UD-Q6_K_XL`. El modelo subyacente, Qwen4-35B-A3B, es un modelo multimodal de tipo image-text-to-text con arquitectura MoE (35 mil millones de parametros totales y 3 mil millones activos por token), presumiblemente de la familia Qwen, aunque la informacion disponible no detalla su origen exacto ni su proceso de entrenamiento. El paquete esta pensado para ejecutarse en hardware AMD Ryzen AI Max+ 395 "Strix Halo" mediante el runtime `loom-serve` del ecosistema Loom (ROCm), con soporte de decodificacion especulativa mediante MTP.

La relevancia de esta publicacion es fundamentalmente de infraestructura: no introduce pesos nuevos, sino un empaquetado optimizado para inferencia en GPUs integradas AMD, con mediciones publicadas frente a llama.cpp ROCm en el mismo hardware. Declara una ventana de contexto de hasta 1.048.576 tokens mediante el preset `chat-1m` y tasas de decodificacion de 76,5 tok/s en contexto corto y 158,5 tok/s agregados con 4 flujos concurrentes. La licencia es MIT y el pipeline declarado es image-text-to-text, lo que implica capacidades de vision ademas de generacion de texto.

Se trata, por tanto, de una ficha relevante para desarrolladores que quieran desplegar un modelo MoE multimodal de 35B en hardware de consumo AMD sin GPU discreta, y que necesiten comparar el rendimiento de Loom frente a llama.cpp en ese escenario concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, sufijo A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens con el preset `chat-1m`; preset `chat` por defecto no especificado |
| Tipos de cuantizacion | GGUF UD-Q6_K_XL (unsloth Dynamic Quant); otros tipos del checkpoint base no detallados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos shards: `...-00001-of-00002.gguf`), empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete envuelve el checkpoint GGUF `unsloth/Qwen4-35B-A3B-GGUF` en la cuantizacion `UD-Q6_K_XL`, que corresponde a la variante Dynamic Quant de Unsloth en precision Q6_K. El modelo subyacente es un MoE con 35B parametros totales y 3B activos, y el pipeline declarado `image-text-to-text` indica que incorpora un codificador visual y procesa entradas de imagen junto con texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del paquete reside en el runtime Loom: soporte de decodificacion especulativa mediante un modelo draft MTP (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`) con profundidad de borrador 2, gestion de memoria con `pool_backing` fijo o elastico, y un preset `chat-1m` que reserva hasta 100 GB de memoria para servir contextos de un millon de tokens. Ademas, el modo `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU, que es la configuracion usada en las mediciones publicadas. El modelo base no ha sido modificado; solo se ha reempaquetado.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens en el preset `chat-1m`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de vision-lenguaje.
- Razonamiento con modo thinking opcional, controlable via `chat_template_kwargs.enable_thinking` (etiquetas think).
- Decodificacion especulativa con MTP para acelerar la generacion en el runtime Loom.
- Servicio concurrente: el runtime reporta 4 flujos paralelos con agregacion de throughput.
- API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Integracion con Lemonade para descarga y despliegue (`lemonade pull`).
- Capacidades de tool calling, agentes o multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en hardware Strix Halo: un desarrollador con un Ryzen AI Max+ 395 puede servir el modelo con `loom-serve` y obtener 76,5 tok/s de decodificacion en contexto corto, suficiente para asistentes interactivos sin GPU discreta.
- Analisis de documentos largos: con el preset `chat-1m` y 100 GB de memoria reservada, se pueden procesar peticiones de hasta 1.048.488 tokens; la model card reporta una peticion de ese tamano completada en 854 s, util para resumen o extraccion sobre corpus extensos.
- Procesamiento por lotes con concurrencia: los 4 flujos agregados a 158,5 tok/s permiten atender varias sesiones simultaneas en un unico nodo, adecuado para prototipos de atencion al cliente o pipelines de generacion masiva.
- Tareas multimodal imagen-texto: al declarar pipeline image-text-to-text, puede emplearse para descripcion de imagenes, respuesta a preguntas sobre capturas o extraccion de informacion de documentos escaneados, aunque no se detallan los benchmarks de vision.
- Evaluacion comparativa de runtimes: sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, gracias a la metodologia publicada y a los enlaces a las ejecuciones de DevLab Dispatch.
- Integracion en aplicaciones via API OpenAI: el endpoint `/v1/chat/completions` permite conectar el modelo a clientes existentes (SDKs de OpenAI, frameworks de agentes) sin cambios de codigo, apuntando a `127.0.0.1:8080`.
- Experimentacion con decodificacion especulativa: el paquete incluye el modelo draft MTP y reporta un 71 % de tokens aceptados, lo que facilita estudiar el impacto de la profundidad de borrador en latencia y throughput.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1397` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 69,5 | +46 % | 87 % |
| Decode tok/s, prompt corto, greedy | 76,2 | +57 % | 86 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 67,5 | +59 % | 81 % |
| Decode tok/s, contexto 2k, greedy | 83,4 | +89 % | 79 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 71,9 | no disponible | 84 % |
| Decode tok/s, contexto 32k, greedy | 80,9 | +112 % | 84 % |
| Prefill tok/s, documento 1k | 2533,6 | +196 % | 34 % |
| Prefill tok/s, documento 2k | 2872,5 | +208 % | 39 % |
| Prefill tok/s, documento 8k | 3083,9 | +215 % | 45 % |
| Prefill tok/s, documento 16k | 2824,0 | +206 % | 46 % |
| Prefill tok/s, documento 32k | 2698,1 | +227 % | 52 % |
| 4 flujos, decode agregado, muestreo recomendado | 154,7 | +69 % | 42 % |
| 4 flujos, decode agregado, greedy | 159,9 | +54 % | 42 % |
| Decodificacion especulativa, tokens aceptados | 71 % | n/a | n/a |

Mediciones adicionales del preset `chat-1m` (run 47724691973): decode 76,5 tok/s, decode a contexto 32k 79,3 tok/s, 4 flujos 158,5 tok/s y una peticion de 1.048.488 tokens completada en 854 s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el preset `chat-1m` requiere `--memory_bytes=100000000000` (100 GB) con `pool_backing=elastic`; el preset `chat` usa `pool_backing=fixed` con un pool de tamano no especificado.
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada, a 85 W de limite de potencia.
- GPU discretas: no se documenta soporte para A100, H100 o RTX 4090 en la informacion disponible; el runtime esta orientado a `amdgpu://` via ROCm.
- Cabe en GPU de consumo: si, en el sentido de que el hardware de referencia es un APU de consumo con memoria unificada, no una GPU discreta.
- Despliegue: `loom-serve` (runtime Loom), `loom-fetch` para descarga, Lemonade (`lemonade pull`). Soporte de llama.cpp, vLLM, Ollama o TGI con este paquete: no disponible.
- Latencia y throughput: decode 69,5-83,4 tok/s segun contexto y muestreo; prefill 2533-3084 tok/s; 4 flujos 154,7-159,9 tok/s agregados; 71 % de aceptacion en decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decode, Strix Halo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q6_K_XL-loom (Loom) | 35B totales / 3B activos | 1.048.576 tokens (preset chat-1m) | 69,5-83,4 tok/s; 154,7-159,9 tok/s a 4 flujos | MIT | Hugging Face (loom-fun) |
| Mismo GGUF en llama.cpp ROCm b1397 | 35B totales / 3B activos | Configurado por el servidor | Inferior en todas las filas medidas (margen de +46 % a +227 % para Loom) | MIT (pesos) | llama.cpp |
| Mismo GGUF en Gufo | 35B totales / 3B activos | no disponible | Loom +2 % a +55 % segun fila | MIT (pesos) | Gufo |
| Otros modelos de la familia Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al mismo checkpoint ejecutado en distintos runtimes, ya que la informacion proporcionada no incluye modelos alternativos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El paquete no aporta pesos nuevos: cualquier limitacion del modelo base Qwen4-35B-A3B (sesgos, alucinacion, calidad en dominios concretos) se hereda sin cambios.
- No se dispone de informacion sobre idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas distintas del ingles sin evaluacion previa.
- Las mediciones de rendimiento proceden de un unico tipo de hardware (Strix Halo a 85 W) y de ejecuciones de DevLab Dispatch; no son extrapolables a GPU discretas NVIDIA o AMD de gama alta.
- El preset `chat-1m` exige 100 GB de memoria y una peticion de ~1M tokens tardo 854 s, lo que limita su uso a escenarios por lotes, no interactivos.
- La decodificacion especulativa depende del modelo draft MTP Q8_0 y de la puerta de drafting del runtime; la aceptacion del 71 % puede variar con el tipo de prompt.
- La comparacion con llama.cpp se realizo con configuraciones por defecto y sin barrido de tuning; no es una comparacion exhaustiva de rendimiento maximo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Unsloth y del modelo Qwen subyacente antes de redistribuir.
- El modelo base figura como `unsloth/Qwen4-35B-A3B-GGUF` con relacion `finetune`, sin detalle de que fine-tuning se aplico.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q6_K_XL-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks Loom (run 47724691973): https://github.com/loom-fun/loom-skills/actions/runs/47724691973
- Ejecucion de benchmarks llama.cpp (run 47683490344): https://github.com/loom-fun/loom-skills/actions/runs/47683490344
