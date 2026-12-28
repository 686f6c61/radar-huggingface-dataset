# aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF

## Resumen
Cherry-Qwen4-35B-A3B-GPU-GGUF es una cuantizacion GGUF orientada a la maxima velocidad en GPU del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen. El modelo base sigue una arquitectura MoE (mixture of experts) y se distribuye en un repositorio de 32,8 GB con pesos en formato GGUF para ser ejecutado principalmente mediante llama.cpp y el motor propio de aidevgen. El paquete incluye un cabezal drafter MTP (multi-token prediction) opcional de 1,69 GB para decodificacion especulativa.

El autor la posiciona como "finalista de velocidad maxima en GPU" y la califica con una puerta de calidad laxa: acepta una perdida de 1-2 puntos de precision frente al modelo base, dentro de un presupuesto de cuantizacion con perdida aprobado explicitamente por aidevgen, en lugar de la puerta estricta de exactitud. La cuantizacion emplea cuantizacion con perdida de memoria de chat a 4 bits en la mayoria de perfiles (salvo el perfil `exact`), lo que afecta al texto de las respuestas y no solo al rendimiento.

Su relevancia practica es la ejecucion de un modelo MoE de gran tamano en tarjetas NVIDIA de consumo con configuraciones afinadas: cache de expertos en memoria (`--moe-cache-mib 7056`), offload selectivo de embeddings y expertos, flash attention y decodificacion especulativa con drafter MTP combinado con ngram-mod. Licencia propia, aidevgen-community-license-1.0, que limita su uso en produccion comercial hasta revisar el texto de la licencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Qwen/Qwen4-35B-A3B; detalles de capas y atencion no disponibles |
| Parametros totales | 35B segun la nomenclatura del modelo base (Qwen4-35B-A3B); conteo sin verificar |
| Parametros activos | 3B segun la nomenclatura del modelo base (sufijo A3B); conteo sin verificar |
| Longitud de contexto | 8192 tokens en la configuracion de ejemplo de la model card; ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion con perdida; el drafter se publica en Q5_K; el perfil de cuantizacion exacto de los pesos principales no se detalla (nombre interno `lowbit0`); memoria de chat a 4 bits por defecto en perfiles distintos de `exact` |
| Idiomas soportados | Ingles (en) |
| Licencia | aidevgen-community-license-1.0 (license: other) |
| Formato de pesos | GGUF para llama.cpp y motores compatibles; sidecar drafter `mtphead-Qwen4-35B-A3B-Q5_K.gguf` |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con 35B parametros totales y 3B activos segun su denominacion. La ficha no documenta datos propios de entrenamiento: no se indican numero de tokens, composicion del dataset, ni fases de RLHF o DPO del modelo base. aidevgen no realiza un reentrenamiento, sino una cuantizacion y un empaquetado de pesos GGUF optimizados para inferencia en GPU.

Las innovaciones que aporta la version Cherry son de despliegue. Incluye un cabezal drafter MTP (publicado antes como `mtp-Qwen4-35B-A3B-Q5_K.gguf`, renombrado a `mtphead-Qwen4-35B-A3B-Q5_K.gguf` por una colision con el auto-descubrimiento de sidecars de llama.cpp) que habilita decodificacion especulativa junto con `ngram-mod`, con `--spec-draft-n-max 2` y un ubatch de borrador de 32. La configuracion recomendada combina `-ot` para dejar `per_layer_token_embd.weight` en CPU y encajar los expertos de la capa 40 en CUDA0, cache de expertos en GPU (`--moe-cache-mib 7056 --moe-cache-cpu-share 0`), `-fa on`, `-ub 1024` y `-t 1` para delegar el computo a la tarjeta. Las cifras publicadas en la model card se midieron antes de la version v1.2.5 del motor; desde v1.2.5 la memoria de chat pasa a 4 bits en todos los perfiles salvo `exact`, lo que puede alterar el texto de las respuestas (`--chat-bits 16` o `-ctk f16 -ctv f16` lo revierten a 16 bits).

## Capacidades
- Generacion de texto conversacional en ingles, con pipeline `text-generation` y uso apto para chats multi-turno.
- Razonamiento y conocimiento general heredados del modelo base Qwen4-35B-A3B; no se detallan capacidades concretas en la ficha.
- Decodificacion especulativa asistida por drafter MTP y ngram-mod para reducir la latencia por token.
- Inferencia en llama.cpp y motores derivados a traves de la API de `llama-server` (`--jinja` para plantillas de chat).
- Soporte de perfiles CPU, GPU e hibrido en el motor aidevgen, con offload parcial cuando el modelo no cabe completo en VRAM.
- Capacidad de agente, tool calling, vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; solo ingles declarado.

## Casos de uso
- Ejecucion local en GPU de consumo de un MoE de 35B: la configuracion de la model card permite servir el modelo en una tarjeta NVIDIA con cache de expertos en VRAM y embeddings en CPU, aprovechando los 3B parametros activos por token.
- Asistentes de chat en local: la memoria de chat a 4 bits permite conversaciones mas largas en la misma VRAM; con `-c 8192` se cubre una ventana de 8K tokens, adecuada para sesiones de codigo o analisis de documentos cortos en ingles.
- Inferencia de baja latencia en estaciones de trabajo: el drafter MTP con decodificacion especulativa (`--spec-type draft-mtp,ngram-mod`) reduce el tiempo por token en entornos donde la velocidad de respuesta es critica.
- Servidor OpenAI-compatible en loopback: `llama-server` expone HTTP en `127.0.0.1:8080` con CORS restringido a localhost, util para prototipos de aplicaciones o evaluaciones internas sin exponer el modelo.
- Evaluacion de modelos base Qwen4-35B-A3B: comparar la calidad de la version cuantizada Cherry frente al modelo original para decidir si la perdida asumida de 1-2 puntos de precision es aceptable.
- Despliegue hibrido en equipos con poca VRAM: el motor reparte capas entre CPU y GPU (`--where hybrid`) y acepta que el modelo no quepa completo, priorizando velocidad en funcion de la memoria disponible.
- Benchmarking de cuantizaciones con perdida: el paquete sirve como referencia publica para medir el impacto de la cuantizacion de pesos y de la memoria de chat a 4 bits sobre la calidad de respuesta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

La model card si incluye resultados internos de rendimiento medidos con el motor aidevgen: supera la puerta de calidad "sin perdida" y queda dentro del margen aprobado de perdida de 1-2 puntos de precision; la decodificacion especulativa con drafter MTP aporta una ganancia confirmada del 9,1% de velocidad, y activar `AIDEV_SPEC_PMIN_NEXT` empeora el rendimiento (+9,1% no mejora; sube la tasa de aceptacion pero baja el throughput). Las cifras se midieron antes de la version v1.2.5 del motor.

## Requisitos de hardware
- VRAM estimada: la model card no publica una cifra de VRAM minima ni maxima; el repositorio ocupa 32,8 GB y la configuracion de referencia reserva una cache de expertos de 7056 MiB (aproximadamente 7 GiB) exclusiva en GPU, ademas de los pesos asignados a CUDA0. Cualquier estimacion adicional a partir del conteo de parametros probablemente no seria fiable, ya que el recuento de parametros no esta verificado.
- GPU recomendadas: tarjetas NVIDIA compatibles con CUDA, segun los comandos de ejemplo (`-dev CUDA0`); no se indican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: el perfil se denomina "GPU max-speed" y esta pensado para NVIDIA; no se confirma que quepa en tarjetas de consumo concretas. Para AMD o Intel se remite a la guia de uso con Vulkan.
- Despliegue: llama.cpp (`llama-server`) y el motor aidevgen v1.2.1 o posterior; se exige v1.2.6 recomendada. Ollama, vLLM y TGI no se mencionan.
- Latencia y throughput: no se publican valores absolutos; solo la mejora relativa del 9,1% por decodificacion especulativa.
- Memoria híbrida: el motor permite ejecutar el modelo aunque no quepa completo en memoria, reduciendo la velocidad en lugar de impedir la ejecucion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cherry-Qwen4-35B-A3B-GPU-GGUF (este) | 35B totales, 3B activos (sin verificar) | 8K en la configuracion de ejemplo; nativo no disponible | +9,1% con decodificacion especulativa; perdida aceptada de 1-2 puntos frente al base | aidevgen-community-license-1.0 | Hugging Face, 5556 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos (sin verificar) | No disponible | Referencia de calidad; sin cuantizacion con perdida | No disponible en la informacion | Hugging Face |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | Iguales al base | Depende del perfil | No disponible | Depende del publicador | No disponible |
| Alternativas de otra familia MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo base en ingles, es probable que el rendimiento fuera del ingles sea peor.
- Riesgo de alucinacion: no evaluado en la ficha; debe asumirse el riesgo tipico de modelos generativos de 35B sin modo de razonamiento documentado.
- Idioma: solo se declara ingles; no hay datos de calidad en Castellano.
- Contexto: la configuracion recomendada fija `-c 8192`; no se documenta la ventana nativa del modelo base.
- Cuantizacion con perdida: el autor reconoce una perdida de 1-2 puntos de precision frente al modelo base; no es apto para aplicaciones que exijan exactitud estricta.
- Memoria de chat a 4 bits: desde el motor v1.2.5, en perfiles distintos de `exact` las respuestas pueden cambiar de redaccion; requiere `--chat-bits 16` o `-ctk f16 -ctv f16` para volver a 16 bits.
- Licencia: la licencia comunitaria propria aidevgen-community-license-1.0 puede imponer condiciones que no se detallan en la ficha; hay que revisar el archivo LICENSE antes de un uso comercial.
- Dependencia de versiones: los comandos requieren aidevgen v1.2.1 o posterior para `--mtp-override`; versiones antiguas fallan con "unknown argument".
- Bug corregido: el nombre antiguo del drafter (`mtp-*.gguf`) provocaba cierres de llama.cpp en el arranque; si persiste, hay que borrar la copia en cache o actualizar.
- Flujo de trabajo especifico: las instrucciones de la model card estan ajustadas a NVIDIA; en AMD o Intel hay que seguir la guia de Vulkan.
- Rendimiento dependiente de la memoria: la velocidad de ejecucion depende de la memoria disponible; con menos VRAM, el rendimiento cae aunque el modelo siga funcionando.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motores y descargas de aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guia de uso (incluye configuracion Vulkan para AMD/Intel): https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
- Web del autor: https://aidevgen.org
