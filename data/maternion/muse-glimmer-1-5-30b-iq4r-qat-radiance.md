# maternion/Muse-Glimmer-1.5-30B-IQ4R-QAT-Radiance

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de 30.000 millones de parametros desarrollado por Meta, publicado en formato BF16 e INT4 con cuantizacion consciente del entrenamiento (QAT). Esta ficha documenta una conversion comunitaria independiente de ese checkpoint a contenedores `.rad` para el runtime Radiance, publicada por el usuario `maternion` el 25 de diciembre de 2026. No es una release oficial de Meta.

La conversion ofrece dos variantes: IQ4R-V4 (22,24 GiB, con calibracion de atencion y pesos de 4 bits) e IQ8R (34,04 GiB, referencia casi sin perdida). Ambas incluyen el tokenizador, la torre de vision en BF16, una plantilla de chat parcheada y un asistente DFlash2 integrado para decodificacion especulativa. El objetivo es permitir la inferencia del modelo en tarjetas AMD con poca VRAM: el contenedor IQ4R ejecuto sus 14,42 GiB de pesos estaticos enteramente en una Radeon RX 9060 XT de 16 GB.

La relevancia de esta conversion radica en el soporte de vision, la ventana de contexto de 262.144 tokens configurada y el modo de razonamiento con niveles `low`, `medium`, `high` y `xhigh`, cuantizados con una perdida medida de perplejidad de solo x1,0033 respecto a la referencia de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 52 capas y torre de vision BF16; asistente DFlash2 para decodificacion especulativa |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (valor configurado en `max-model-len`) |
| Tipos de cuantizacion | IQ4R-V4 (trellis calculada, `tcq=16`, rotacion FWHT de 128; U4/U5 en proyecciones), IQ8R (int8 con `rtn codes=i8 group=256` y rotacion FWHT), INT4 QAT original con `group size 256`, GGUF `UD-Q4_K_XL`, KV cache en i8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance), derivado de GGUF; 22,24 GiB (IQ4R) y 34,04 GiB (IQ8R) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con torre de vision BF16, cuantizado por Meta con QAT a INT4 con tamano de grupo 256. El checkpoint de origen es `meta-models/Muse-Glimmer-1.5-30B-INT4`, una distribucion de pesos distinta de la version BF16 porque el entrenamiento consciente de cuantizacion modifica los pesos. La conversion comunitaria parte del GGUF `UD-Q4_K_XL` de Unsloth, derivado de ese checkpoint INT4, y aplica correcciones de layout de Radiance.

En la variante IQ4R-V4, las proyecciones de atencion `attn_q`, `attn_gate`, `attn_k` y `attn_v` usan cuantizacion U4; `attn_output` usa U5, y `ffn_gate_up` y `ffn_down` usan U4. Se emplea trellis calculada MAD con `tcq=16` y rotacion FWHT de 128 elementos. La cabeza de salida permanece en BF16. La calibracion GPTQ se realiza con hessianos de activacion registrados sobre la referencia IQ8R en 49 documentos (642.892 tokens), cubriendo las 52 capas de `ffn_gate_up`, `ffn_down` y las proyecciones de atencion del tronco. Ambas variantes incorporan el asistente DFlash2 con cabeza draft de 2 bits (IQ8R) y la plantilla de chat parcheada.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Si se documenta que el razonamiento acepta cuatro niveles de esfuerzo, con `xhigh` como valor por defecto.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre de vision BF16, con hasta 16.384 parches multimodales (`mm-max-patches`).
- Razonamiento en multiples pasos y modo de pensamiento controlable por nivel de esfuerzo.
- Decodificacion especulativa integrada con DFlash2 (`num-speculative-tokens: 15`).
- Ventana de contexto larga de 262.144 tokens con cache de prefijo de 4.096 MiB configurable y KV cache en i8.
- Soporte de tool calling y function calling: la evaluacion de la conversion incluye el subconjunto `hermes-fc-json` de 11.881 posiciones, lo que indica entrenamiento o evaluacion especifica en llamadas a funciones en JSON.
- Capacidades multilingues: se evalua un subconjunto `multilingual` de 7.850 posiciones, aunque la lista de idiomas soportados no esta disponible.
- Capacidades de codigo y matematicas: se evaluan subconjuntos `code` (8.513 posiciones) y `math` (5.236 posiciones).
- Integracion con el runtime Radiance mediante el plugin `museglimmer`.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas, fotos de productos o documentos adjuntos junto con el texto de la conversacion y mantener hilos largos gracias a los 262.144 tokens de contexto y la cache de prefijo de 4.096 MiB.
- Analisis de documentacion tecnica con imagenes: diagramas de arquitectura, capturas de errores o paginas escaneadas pueden enviarse como parches multimodales (hasta 16.384) y combinarse con preguntas en texto sobre el mismo contexto largo.
- Generacion de codigo asistida en el editor: el modelo combina rendimiento en `code` (KLD medio de 0,00738 y 98,01% de acuerdo top-1 frente a la referencia IQ8R) con soporte de tool calling JSON (`hermes-fc-json`), lo que permite integrarlo en agentes que invocan funciones de edicion o de compilacion.
- Agentes con razonamiento controlado por coste: los cuatro niveles de esfuerzo (`low` a `xhigh`) permiten elegir entre latencia baja para tareas simples y razonamiento profundo para tareas complejas en produccion.
- Despliegue en estaciones de trabajo con GPU AMD: el contenedor IQ4R cabe entero en una Radeon RX 9060 XT de 16 GB (14,42 GiB de pesos estaticos), lo que habilita prototipos locales de IA generativa multimodal sin GPU NVIDIA.
- Servidor de inferencia con decodificacion especulativa: la configuracion de referencia con 15 tokens especulativos, 8 secuencias maximas y 2.048 tokens por lote en cache KV i8 permite servir multiples usuarios concurrentes en un solo nodo.
- Evaluacion de cuantizacion y pipelines de investigacion: las metricas KLD por dominio y el desglose IQ4R frente a IQ8R sirven de referencia para validar la calidad de conversiones futuras a Radiance.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a una evaluacion de divergencia de distribucion (KLD) sobre 38.639 posiciones de siguiente token en 149 documentos retenidos, con prefill offline en i8 KV, sin decodificacion especulativa ni contenido multimedia. La referencia es el propio contenedor IQ8R, no el modelo BF16.

| Metrica | IQ8R (referencia) | IQ4R-V4 |
|---|---:|---:|
| KLD medio | 0 | 0,009552 |
| KLD mediano | 0 | 0,001998 |
| KLD p90 | 0 | 0,020415 |
| KLD p95 | 0 | 0,037018 |
| KLD p99 | 0 | 0,110079 |
| KLD p99,9 | 0 | 0,4256 |
| KLD p99,99 | 0 | 1,2430 |
| KLD maximo | 0 | 3,1482 |
| Acuerdo top-1 | 100% | 96,136% |
| Perplejidad | 6,1954 | 6,2156 (x1,0033) |

Desglose por dominio para IQ4R-V4:

| Dominio | Posiciones | KLD medio | Mediana | p99 | p99,9 | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| code | 8.513 | 0,00738 | 0,000170 | 0,1126 | 0,3623 | 98,01% |
| hermes-fc-json | 11.881 | 0,01042 | 0,001988 | 0,1021 | 0,7452 | 95,50% |
| math | 5.236 | 0,00368 | 0,001004 | 0,0388 | 0,1362 | 97,88% |
| multilingual | 7.850 | 0,01152 | 0,004811 | 0,1118 | 0,2408 | 94,68% |
| prose | 5.159 | 0,01411 | 0,004686 | 0,1733 | 0,5294 | 94,96% |

El autor advierte que la cola agrupada puede subestimar la divergencia sobre el vocabulario completo y que estas cifras no miden exactitud en tareas. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Contenedor IQ4R-V4: 22,24 GiB en disco; 14,42 GiB de pesos estaticos en VRAM. Probado con todos los pesos residentes en una AMD Radeon RX 9060 XT de 16 GB (`gfx1200`).
- Contenedor IQ8R: 34,04 GiB en disco; el autor indica que puede requerir offload a host o varias GPU segun la VRAM disponible.
- GPU recomendadas: no se documentan GPU NVIDIA ni AMD de gama alta para esta conversion; la unica configuracion verificada es la Radeon RX 9060 XT 16 GB.
- Compatibilidad con GPU de consumo: si, con el IQ4R en 16 GB. Otras tarjetas de 16 GB o superiores podrian alojarlo, pero no hay pruebas publicadas.
- Opciones de despliegue: runtime Radiance 2.13.0 con el plugin `museglimmer` (unica via documentada). El GGUF de partida (`UD-Q4_K_XL` de Unsloth) podria usarse con runtimes GGUF, aunque la ficha no lo documenta.
- Configuracion probada: `tp: 1`, `max-model-len: 262144`, `max-num-seqs: 8`, `max-num-batched-tokens: 2048`, `kv-cache-dtype: i8`, `num-speculative-tokens: 15`, `prefix-cache-mib: 4096`, `checkpoint-slots: 32`, `mm-max-patches: 16384`.
- Parametros de muestreo oficiales: `temperature = 1.0`, `top_p = 0.95`, `top_k = 64`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B-IQ4R-QAT-Radiance | 30B | 262.144 | IQ4R-V4, 22,24 GiB | Apache 2.0 | Conversion comunitaria, runtime Radiance, vision BF16, DFlash2 |
| Muse-Glimmer-1.5-30B-IQ8R-QAT-Radiance | 30B | 262.144 | IQ8R, 34,04 GiB | Apache 2.0 | Referencia casi sin perdida del mismo QAT; requiere mas VRAM u offload |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | No disponible | INT4 QAT, grupo 256 | No disponible | Checkpoint oficial de Meta, origen de la conversion |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | BF16 | No disponible | Modelo original en BF16, referencia de arquitectura y pesos |
| Unsloth UD-Q4_K_XL GGUF | 30B | No disponible | 4 bits k-quant dinamico | No disponible | Fuente de importacion para Radiance |

No hay datos publicados que comparen esta conversion con modelos de terceros de tamano similar en tareas estandar.

## Limitaciones y advertencias

- Es una conversion comunitaria independiente: no cuenta con respaldo oficial de Meta y el autor lo declara explicitamente.
- La evaluacion de calidad mide divergencia KLD frente a la referencia IQ8R, no exactitud en tareas; no hay cifras de MMLU, HumanEval ni GSM8K.
- La distancia entre el checkpoint INT4 QAT y el modelo BF16 original no esta medida; el QAT modifica la distribucion de pesos, por lo que las cifras de KLD no son comparables con una cuantizacion post-entrenamiento desde BF16.
- La cola agrupada de KLD puede subestimar la divergencia sobre el vocabulario completo.
- El peor caso observado en IQ4R-V4 alcanza un KLD de 3,1482 y un p99 de 0,110079, con dominio `prose` como el mas afectado (KLD medio 0,01411 y 94,96% de acuerdo top-1).
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasa de alucinacion.
- Idiomas soportados no disponibles: aunque se evalua un subconjunto multilingue, no se lista que idiomas cubre.
- La licencia Apache 2.0 se acompana de la politica de uso de Meta, que aplica de forma adicional.
- Requiere el runtime Radiance 2.13.0 y el plugin `museglimmer`; no hay pruebas publicadas con vLLM, llama.cpp, Ollama ni TGI.
- Solo se ha verificado en una GPU AMD concreta; el comportamiento en otros backends o tarjetas no esta documentado.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maternion/Muse-Glimmer-1.5-30B-IQ4R-QAT-Radiance
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo base oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
