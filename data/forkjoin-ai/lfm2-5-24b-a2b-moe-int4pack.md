# forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack

## Resumen

LFM2.5-24B-A2B-MoE-Int4Pack es un artefacto de cuantizacion publicado por forkjoin-ai sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer con mezcla de expertos (MoE) de 24.000 millones de parametros totales y 2.000 millones activos por token. El repositorio no contiene un checkpoint completo al uso, sino unicamente la mitad de expertos del modelo empaquetada en int4 y distribuida en 38 shards por capa (L0 a L39), junto con un fichero aparte con los 314 tensores no-expertos. El objetivo declarado es permitir que el modelo se reconstruya en una GPU L4 gratuita de 22 GiB, algo imposible con el checkpoint en bf16, que ocupa 44,67 GiB.

El payload de expertos pesa 11,36 GiB y los tensores no-expertos 1,90 GiB, de modo que la reconstruccion completa requiere 13,26 GiB de descarga, con un pico de memoria de 14,82 GiB durante la carga. El autor verifica que los 4864 slots de experto estan rellenos y sin huecos. Es relevante ahora porque demuestra una via practica de servir un MoE de 24B en hardware de gama media-baja mediante cuantizacion selectiva de expertos, aunque la calidad del artefacto no esta validada con benchmarks.

Se trata de un artefacto experimental y no de un modelo listo para produccion: no es cargable con `from_pretrained`, requiere un loader propio (`patch_moe_quant.load_payload_model`) y no existe referencia bf16 del modelo de 24B contra la que medir la degradacion por cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 40 capas (L0-L39) |
| Parametros totales | 24.000 millones (modelo base LFM2.5-24B-A2B) |
| Parametros activos | 2.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 en expertos; tensores no-expertos sin especificar |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (segun model card; el campo de licencia del repo figura como "other") |
| Formato de pesos | safetensors (38 shards por capa + `non_expert.safetensors`) |
| Tamano del repo | 14,2 GB (11,36 GiB expertos + 1,90 GiB no-expertos) |
| Slots de experto | 4864/4864 rellenos, 0 huecos |
| Pico de memoria en carga | 14,82 GiB |
| Libreria | transformers (carga mediante loader propio) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 24.000 millones de parametros totales y 2.000 millones activos, identificado como LFM2.5-24B-A2B de LiquidAI. La informacion disponible no detalla el numero de expertos por capa, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento. El artefacto de forkjoin-ai no reentrena ni modifica la arquitectura: solo cuantiza los tensores de experto a 4 bits y los reorganiza en 38 shards por capa (L0 a L39) para permitir una carga por streaming.

La innovacion tecnica del repositorio es el empaquetado: los expertos cuantizados no son pesos `nn.Linear` convencionales, sino un payload que se reconstruye con un loader especifico que inyecta los expertos int4 en el modelo base descargado aparte desde LiquidAI. El autor indica que la recarga es bit-identica al modelo en memoria en el modelo de 8B, pero no aporta esa verificacion para el de 24B. No se documenta el metodo exacto de cuantizacion (por ejemplo, GPTQ, AWQ o RTN) ni si hubo calibracion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base LFM2.5-24B-A2B, aunque no verificadas en este artefacto.
- Capacidades de codigo y matematicas: no documentadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- La unica validacion publicada es de coherencia: 6 prompts, 40 tokens greedy, tasa de bucle 0,00.

## Casos de uso

- Prototipado de MoE en hardware limitado: permite levantar un modelo de 24B con 2B activos en una unica L4 de 22 GiB, util para experimentar con enrutamiento de expertos sin acceso a A100/H100.
- Investigacion sobre cuantizacion de expertos: sirve como caso de estudio de cuantizacion selectiva (solo expertos a int4) y de su impacto en la coherencia, con la salvedad de que no hay referencia bf16 para medir degradacion.
- Evaluacion de pipelines de carga por streaming: el esquema de shards por capa y el loader propio permiten estudiar estrategias de carga parcial y liberacion de memoria en GPUs pequenas.
- Pruebas de integracion en entornos de desarrollo: util para validar codigo de inferencia (tokenizacion, generacion greedy) contra un MoE real antes de migrar a hardware mayor.
- Docencia y demostraciones: un MoE de 24B servible en una GPU consumer profesional (L4) facilita talleres sobre arquitecturas dispersas sin infraestructura dedicada.
- Benchmarking de herramientas de serving: permite medir el comportamiento de vLLM, llama.cpp u otros motores frente a un checkpoint no estandar, aunque requeriria adaptar el loader.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una prueba de coherencia cualitativa (6 prompts, 40 tokens greedy, tasa de bucle 0,00) y metricas de carga (4864/4864 slots, 14,82 GiB de pico). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 14,82 GiB durante la carga en el hardware verificado; el payload en disco ocupa 13,26 GiB.
- GPU verificada: NVIDIA L4 de 22 GiB (unica configuracion reportada por el autor).
- GPU recomendadas: L4 o superiores con al menos 16-22 GiB de VRAM; A100, H100 y RTX 4090 disponen de VRAM suficiente, aunque no se han probado.
- Cabe en consumer GPU: si, en tarjetas con 16 GiB o mas (RTX 4080/4090, RTX A4000/A5000), sujeto a que el loader y el modelo base encajen en el presupuesto de memoria.
- Opciones de despliegue: no es compatible con `from_pretrained`; requiere el loader `patch_moe_quant.load_payload_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM2.5-24B-A2B-MoE-Int4Pack (este) | 24B | 2B | no disponible | MPL-2.0 | safetensors int4 + loader propio | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B | 2B | no disponible | no disponible | bf16 (44,67 GiB) | Hugging Face |
| Alternativas MoE de ~24B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- No es un checkpoint `from_pretrained`: los tensores de experto no son pesos `nn.Linear` y deben cargarse con `patch_moe_quant.load_payload_model`.
- La calidad no esta establecida: la coherencia se midio en 6 prompts con 40 tokens greedy, lo que no constituye un benchmark.
- No existe referencia bf16 del modelo de 24B, por lo que la degradacion por cuantizacion a int4 es inmedible por construccion.
- int4 es la unica precision que cabe en el hardware objetivo; int8 requeriria unos 22 GiB solo para expertos y no encaja junto a los no-expertos en una L4.
- Riesgo de alucinacion y sesgos: no documentados para el modelo base ni para el artefacto.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingue ni la ventana de contexto.
- Licencia: la model card declara MPL-2.0, pero el campo de licencia del repositorio figura como "other"; conviene verificar los terminos antes de uso comercial.
- Artefacto con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Dependencia de codigo externo (`patch_moe_quant`, scripts en un repositorio monorepo) para la carga, lo que anade riesgo de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia (MPL-2.0): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
