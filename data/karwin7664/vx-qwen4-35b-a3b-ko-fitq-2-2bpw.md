# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw es una cuantizacion GGUF de tipo FITQ-128, sin calibracion (zero-imatrix), del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 bajo el paraguas del motor de inferencia VoltaXceed. El objetivo es ejecutar un modelo MoE de gran tamano en una unica GPU Tesla V100 de 16 GB, manteniendo el nucleo de pesos en VRAM y trasladando a RAM del host el shard PLE de 11.52 GB en formato IQ4_NL. La ficha tecnica del autor reporta 12.46 GB de core en GPU mas 11.52 GB en RAM, para un total de 23.98 GB.

El modelo base es un transformer MoE con 40 capas, dimension oculta de 2048, 256 expertos enrutados (8 activos) mas 1 experto compartido y dimension de feed-forward de 512. El repo declara 56.376.690.560 parametros totales en safetensors. La cuantizacion incorpora una adaptacion al coreano mediante una LoRA (KO-LoRA con factor m=0.15) aplicada sobre las proyecciones densas en Q8_0, y un drafter MTP oficial embebido (actualizacion del 7 de diciembre de 2026) para decodificacion especulativa.

La relevancia de esta publicacion radica en su enfoque de despliegue: cuantizacion agresiva a 2.2 bits por peso efectivos, decodificacion especulativa integrada y un guard de idioma que reduce la fuga de tokens extranjeros. Esta pensada para entornos con hardware Volta antiguo, no para GPUs de ultima generacion. La licencia es Apache 2.0 y los idiomas declarados son coreano, ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff=512) |
| Parametros totales | 56.376.690.560 (dato safetensors) |
| Parametros activos | 8 expertos enrutados + 1 compartido (por token) |
| Longitud de contexto | no disponible (la tabla menciona KV f16 a 128K para la variante insignia, no para esta) |
| Tipos de cuantizacion | FITQ_T2 (gate/up/down), Q8_0 densas, BF16 routers, IQ4_NL en shard PLE; tipos GGUF nativos FITQ_T2..FITQ_T5 (58..63) |
| Idiomas soportados | coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 y siguientes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 40 capas, dimension oculta 2048, 256 expertos enrutados con 8 activos por token mas un experto compartido, y dimension de feed-forward de 512. Esta ficha no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card oficial de Qwen.

La innovacion de esta publicacion es la receta de cuantizacion y el ecosistema de inferencia. La cuantizacion FITQ-128 se aplica sin matriz de importancia (zero-imatrix), combinando FITQ_T2 en las proyecciones gate/up/down con Q8_0 en las proyecciones densas y BF16 en los routers (SQNR declarado de 10.49/10.48 dB). Sobre las proyecciones densas Q8_0 se incorpora una LoRA coreana (m=0.15) que, segun el autor, reduce la probabilidad de fuga de tokens extranjeros de 1.9206% a 0.0219% (factor 87.7x). Ademas, se embebe el drafter MTP oficial de la actualizacion del 7 de diciembre de 2026 (capa blk.40 con densas Q8_0 y expertos IQ4_NL) junto con un vocabulario de borrador de 64K que preserva Hangul, lo que habilita decodificacion especulativa sin GPU adicional. Opcionalmente se puede acoplar un drafter auxiliar externo (DMTP-v3, 770 MiB) en una segunda V100.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas adicionales en la informacion disponible).
- Decodificacion especulativa integrada mediante el drafter MTP oficial embebido, con modos estricto y relajado.
- Guard de idioma (--lang-guard auto) que filtra fugas de tokens CJK; el autor reporta 0/15 fugas en el conjunto komix15.
- Soporte de peticiones estructuradas JSON/GBNF segun la model card.
- Compatibilidad con servidor HTTP compatible con OpenAI y Ollama a traves de VoltaXceed.
- Aceleracion opcional con un segundo drafter auxiliar (DMTP-v3) en una V100 adicional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue en hardware Volta heredado: el modelo permite servir un MoE de 56.000 millones de parametros en una unica V100 de 16 GB, manteniendo el core en VRAM y el shard PLE de 11.52 GB en RAM del host, lo que resulta adecuado para infraestructuras con GPUs antiguas que no pueden asumir modelos densos de ese tamano.
- Asistente conversacional en coreano: la LoRA coreana y el guard de idioma reducen la fuga de tokens extranjeros, por lo que el modelo es adecuado para atencion al cliente o asistentes en produccion donde la coherencia linguistica es critica.
- Generacion de codigo y respuestas estructuradas: el soporte de JSON/GBNF y el servidor compatible con OpenAI permiten integrarlo en pipelines que requieren salidas parseables, como extraccion de datos o generacion de configuraciones.
- Prototipado e investigacion en cuantizacion: la receta FITQ-128 sin imatrix y la escala de siete niveles (2.2 a 5.1 bpw) con metricas KL permiten estudiar el compromiso entre tamano y calidad en modelos MoE.
- Servicio local con API compatible con Ollama/OpenAI: el comando serve de VoltaXceed expone un endpoint HTTP que facilita la integracion con herramientas existentes sin reescribir clientes.
- Aceleracion de inferencia en produccion de baja latencia: el drafter MTP embebido eleva el throughput de 90.44 a 112.46 tok/s en modo estricto y a 133.31 tok/s en modo relajado en una V100, adecuado para cargas interactivas.
- Prefill de contextos largos: el prefill troceado (chunked prefill) alcanza 1,975.2 tok/s a 4K y 1,633.2 tok/s a 16K en una V100, util para tareas de resumen o analisis de documentos extensos.

## Benchmarks y rendimiento

Metricas declaradas por el autor frente a la referencia KO-Q8_0 (N=27 prompts, n_pos=4,946, intervalo de confianza bootstrap del 95% por cluster de prompt):

| Metrica | Valor |
|---|---|
| KL_mean | 0.51530 [0.4609, 0.5677] |
| KL_med | 0.20507 |
| p95 KL | 2.13036 |
| argmax | 74.20% (3,670/4,946) |

Rendimiento en 1x V100-16GB (stock puro a 877.5 MHz, 0 fallos de experto enrutado, bench12):

| Modo | Tokens/s | Tau |
|---|---|---|
| Sin MTP | 90.44 | no disponible |
| MTP estricto (--no-relax) | 112.46 | 2.014 |
| MTP relajado (--relax 0.30) | 133.31 | 2.100 |

Prefill troceado S4 (1x V100-16GB, stock puro):

| Contexto | def hi+lo | --opt-in pf_hi |
|---|---|---|
| 4K | 1,975.2 tok/s | 2,846.2 tok/s |
| 16K | 1,633.2 tok/s | 2,262.1 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12.46 GB de core en GPU mas 11.52 GB de RAM del host para el shard PLE, con un total de 23.98 GB.
- GPU recomendada: 1x Tesla V100 de 16 GB (core en VRAM, 0 fallos de experto enrutado) con al menos 16 GB de RAM del host.
- Cabe en GPU de consumo: no disponible; la receta esta disenada especificamente para Volta (V100) y no se documenta soporte en RTX.
- Opciones de despliegue: VoltaXceed (requiere PR #7 / PR #8+), con comandos chat y serve; servidor HTTP compatible con OpenAI y Ollama. Para una variante compatible con llama.cpp en 8 bits, el autor remite a VX-Qwen4-35B-A3B-KO-Q8_0.
- Latencia y throughput: 90.44 tok/s sin MTP, 112.46 tok/s con MTP estricto y 133.31 tok/s con MTP relajado en una V100 stock; prefill de 1,975.2 a 2,846.2 tok/s a 4K y de 1,633.2 a 2,262.1 tok/s a 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL_mean vs KO-Q8_0 | VRAM recomendada | Licencia |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw (este) | 56.38B totales | no disponible | 0.51530 | 1x16G + 11.52 GB RAM | Apache 2.0 |
| VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw | 56.38B totales | no disponible | 0.28141 | 1x32G / 2x16G | Apache 2.0 |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | 56.38B totales | 128K f16 KV (variante insignia) | 0.07574 | 4x16G / 1x32G | Apache 2.0 |
| VX-Qwen4-35B-A3B-KO-Q8_0 (referencia) | 56.38B totales | no disponible | 0.00000 | 4x16G / 2x32G / offload | Apache 2.0 |

## Limitaciones y advertencias

- La cuantizacion a 2.2 bpw implica una perdida de calidad notable: KL_mean de 0.51530 y coincidencia de argmax del 74.20%, la mas baja de la escala de siete niveles del autor.
- El modelo depende de VoltaXceed y de tipos de tensor GGUF nativos FITQ_T2..FITQ_T5 (58..63); no es directamente compatible con llama.cpp estandar.
- Requiere trasladar 11.52 GB de PLE a RAM del host, lo que introduce dependencia del ancho de banda de memoria del sistema y de la configuracion del host.
- Los idiomas declarados son coreano, ingles y chino; el rendimiento en castellano no esta documentado y el guard de idioma esta orientado a fugas CJK.
- El autor no documenta sesgos del modelo base ni tasas de alucinacion; deben evaluarse de forma independiente antes de un despliegue en produccion.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es muy reciente, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El soporte de tool calling y de agentes multi-paso no esta confirmado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Variante 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Variante 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Variante 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Variante 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Variante 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Variante 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
