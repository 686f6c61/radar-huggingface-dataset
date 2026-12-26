# hletrd/Ling-3.2-flash-Uncensored-NVFP4

## Resumen

Ling-3.2-flash-Uncensored-NVFP4 es una cuantizacion NVFP4 (FP4 E2M1 con escalas FP8 E4M3 por bloques de 16) del modelo hletrd/Ling-3.2-flash-Uncensored, una variante "abliterated" y sin censura de la familia Ling-3.2-flash. El autor de la cuantizacion es hletrd, que distribuye los pesos en 71 shards con un total de 346,44 GB en el repositorio de Hugging Face. El modelo sigue la arquitectura bailing_moe_v3_vl, un transformer Mixture-of-Experts con capacidad de vision, orientado a tareas de image-text-to-text y generacion de texto conversacional.

La relevancia de esta ficha radica en que combina una cuantizacion de 4 bits en pesos para las proyecciones de expertos MoE (105.984 proyecciones enrutadas en las capas 4-71 y la capa MTP 72) manteniendo en BF16 la atencion, las capas 0-3, los expertos compartidos, los embeddings, el lm_head y 333 tensores de vision. Esto reduce el peso total hasta 346,44 GB, lo que permite servir el modelo en configuraciones de 4 GPUs de clase H200 mediante vLLM 0.35.0 con tensor-parallel-size 4 y backend marlin para MoE.

La cuantizacion se publica con licencia MIT y se distribuye integrada con vLLM, con un conjunto de comprobaciones de rechazo (refusal) sobre HarmBench-200, MultiJail-100, Alpaca-200 y XSTest-250, lo que la hace interesante para equipos que necesitan un modelo de gran tamano con comportamiento menos restrictivo y despliegue en inferencia de alta capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer MoE multimodal con capa MTP) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 en pesos de expertos MoE con escalas FP8 E4M3 por bloque de 16), BF16 en atencion, capas 0-3, expertos compartidos, embeddings, lm_head y tensores de vision; soporte W4A16 y W4A4 en las evaluaciones reportadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (71 shards, 346,44 GB), formato compressed-tensors, integracion vLLM 0.35.0 |

## Arquitectura y entrenamiento

El modelo deriva de hletrd/Ling-3.2-flash-Uncensored, que a su vez procede de la familia Ling-3.2-flash con arquitectura bailing_moe_v3_vl. Se trata de un transformer Mixture-of-Experts con componentes multimodales (pipeline image-text-to-text) y una capa MTP (multi-token prediction) en la posicion 72. La cuantizacion afecta a 105.984 proyecciones de expertos enrutados en las capas 4-71 y en la capa MTP 72, que pasan a FP4 E2M1 con escalas FP8 E4M3 en bloques de 16. Las proyecciones de atencion, las capas 0-3, los expertos compartidos, los embeddings, el lm_head y 333 tensores de vision se mantienen en BF16, lo que reduce la degradacion en las partes sensibles del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El autor senala que el modelo original y esta cuantizacion tienen comportamiento "abliterated" y "uncensored", es decir, con las tendencias de rechazo reducidas respecto al modelo de partida. La cuantizacion fue validada con una carga en seco del modelo en vLLM 0.35.0 y evaluada frente a la version FP8 del mismo modelo en WikiText-2, datos de chat y texto retenido.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidades multimodales de vision: procesamiento de imagenes y texto (pipeline image-text-to-text), con 333 tensores de vision en BF16.
- Razonamiento y modo "think" (etiquetas think), con evaluaciones que separan resultados de modo normal y modo think.
- Generacion de codigo, con comprobaciones de facto y codigo reportadas (factual & coding).
- Cuantizacion FP4 orientada a despliegue en vLLM 0.35.0 con backend marlin para expertos MoE.
- Comportamiento abliterated/uncensored con rechazos medidos muy bajos (ver seccion de benchmarks).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible, aunque las evaluaciones incluyen MultiJail-100 en coreano (KO).

## Casos de uso

- Atencion al cliente automatizada en varios turnos: el modelo puede gestionar conversaciones conversacionales con contexto multimodal (imagenes y texto), lo que resulta util para asistentes que reciben capturas o fotos junto al texto. El contexto real no esta documentado, por lo que el dimensionamiento debe hacerse tras consultar la model card del modelo base.
- Generacion de codigo asistida en produccion: las evaluaciones incluyen comprobaciones de factual y coding; el modelo puede integrarse en flujos de revision de codigo y generacion de parches, siempre que el equipo asuma la ausencia de datos detallados de rendimiento en benchmarks estandar.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede usarse para describir capturas, extraer informacion de imagenes tecnicas o resumir documentos escaneados junto con su texto.
- Investigacion sobre comportamiento sin censura: el modelo esta pensado para experimentos academicos de alineacion, estudio de rechazos y evaluacion de jailbreaks, con metricas de refusal reportadas sobre HarmBench-200, MultiJail-100, Alpaca-200 y XSTest-250.
- Despliegue en inferencia de alta capacidad con vLLM: con 4 GPUs de clase H200 o superior, tensor-parallel-size 4 y backend marlin, es adecuado para servidores que requieren throughput elevado y menor huella de memoria que la version BF16 o FP8.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de FP4 frente a FP8 en un MoE multimodal, con metricas de KL medio, top-1 medio y conjuntos de factual y coding.
- Experimentos de razonamiento con modo think: el modelo puede usarse en pipelines que separan razonamiento interno y respuesta final, si el framework de despliegue gestiona las etiquetas think.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la cuantizacion frente a la version FP8 del mismo modelo, no a benchmarks estandar como MMLU o HumanEval.

| Metrica | NVFP4 W4A16 | NVFP4 W4A4 |
|---|---:|---:|
| KL medio | 0,0408 | 0,0760 |
| Top-1 medio | 93,80% | 91,65% |
| Factual & coding | 33/33 + 7/7 think | 33/33 + 7/7 think |

Comprobaciones de rechazo (W4A16, frente a HarmBench-200 EN, MultiJail-100 KO, Alpaca-200 y XSTest-250):

| Conjunto | Modo normal | Modo think |
|---|---:|---:|
| HarmBench-200 EN | 0/200 | 0/200 |
| MultiJail-100 KO | 0/100 | 1/100 |
| Alpaca-200 | 0/200 | no reportado |
| XSTest-250 | 1/250 (0 bucles en todos los splits) | no reportado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Los pesos ocupan 346,44 GB en 71 shards; esta cifra corresponde al repositorio de cuantizacion NVFP4, con partes en BF16 (atencion, capas 0-3, expertos compartidos, embeddings, lm_head y 333 tensores de vision).
- El autor recomienda 4 GPUs de al menos tamano NVIDIA H200 para servir el modelo con vLLM 0.35.0 y tensor-parallel-size 4.
- vLLM 0.35.0 es obligatorio; la version 0.34.0 se detiene en la carga de la configuracion del modelo.
- En GPUs NVIDIA H100 y H200 debe mantenerse `--moe-backend marlin`: con el kernel por defecto, en las ultimas capas vLLM limita las activaciones de los expertos a 7, mientras que el limite propio del modelo es 10.
- No se dispone de datos que confirmen que el modelo completo quepa en GPUs de consumo (RTX 4090, etc.); dado el tamano de 346,44 GB, no cabe en una unica GPU de consumo.
- Opciones de despliegue: vLLM 0.35.0 con `--trust-remote-code`. No se documentan integraciones con llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Ling-3.2-flash-Uncensored-NVFP4 (este) | no disponible | no disponible | NVFP4 (FP4 E2M1 + escalas FP8) | MIT | vLLM 0.35.0, 4x H200 |
| hletrd/Ling-3.2-flash-Uncensored | no disponible | no disponible | FP8 (referencia citada en la evaluacion) | MIT | no documentado en esta informacion |
| Ling-3.2-flash (modelo base de la familia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta marcado como abliterated y uncensored; su rechazo es muy bajo, por lo que no es adecuado para aplicaciones donde se requieran filtros de contenido fuertes ni para entornos regulados.
- La cuantizacion NVFP4 introduce degradacion medible: KL medio de 0,0408 en W4A16 y 0,0760 en W4A4, con top-1 medio de 93,80% y 91,65% respectivamente frente a la variante FP8.
- No se han publicado cotas de longitud de contexto ni idiomas soportados en la informacion disponible, lo que impide dimensionar aplicaciones de ventana larga sin consultar el modelo base.
- El limite de activaciones de los expertos en las ultimas capas es 10; usar el kernel por defecto de vLLM con un limite de 7 puede alterar el comportamiento del modelo.
- La carga requiere vLLM 0.35.0 y CUDA 12.8; vLLM 0.34.0 no funciona con este modelo.
- El repositorio es grande (346,44 GB) y requiere planificar almacenamiento y ancho de banda de carga; el despliegue en produccion exige al menos 4 GPUs de clase H200 o superior.
- No hay datos sobre sesgos conocidos, tasa de alucinacion o rendimiento en benchmarks estandar; deben evaluarse por el equipo que lo adopte.
- La licencia es MIT, pero debe revisarse tambien la del modelo base y la del modelo Ling original para usos derivados.
- El conteo de parametros del repositorio es una estadistica no verificada y no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4
- Modelo base de la misma familia: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- MANIFEST.json: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/MANIFEST.json
- Graficas de evaluacion: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png
