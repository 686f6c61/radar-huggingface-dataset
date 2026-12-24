# ahrazzle/Muse-Glimmer-1.5-30B-Dyadic-G64-4.49bpw-mlabs

## Resumen

Muse Glimmer 1.5 30B Dyadic Cathedral (G64, 4,49 bpw) es un artefacto de investigacion archivado publicado por el usuario ahrazzle bajo la firma MLabs: una cuantizacion mixta de precision del modelo BF16 Muse Glimmer 1.5 30B de Meta Superintelligence Labs (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`). El paquete emplea el formato propio `Dyadic-Cathedral-v1` con tamano de grupo 64, combinando escalas diadicas y realimentacion de Schur en proyecciones seleccionadas del bloque de lenguaje. El modelo base es multimodal de tipo imagen-texto a texto, con 29.776.626.688 parametros.

La relevancia de esta publicacion no reside en su uso en produccion, sino en su valor como referencia reproducible: el repositorio incluye manifiesto, digests SHA-256 por shard, evaluacion de reconstruccion de activaciones frente a tres controles de cuantizacion y una medida de divergencia KL BF16 frente a cuantizado. La model card advierte explicitamente de que es un artefacto archivado: su cargador personalizado descomprime los pesos a BF16 antes de la inferencia, por lo que la descarga de 16,76 GB se convierte en un entorno de ejecucion de 80,37 GB que no cabe en ninguna GPU de consumo.

El autor indica que las compilaciones GGUF y MLX del mismo modelo base se preparan por separado. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto a texto (torre de vision mas bloque de lenguaje); detalles internos de la arquitectura no disponibles |
| Parametros totales | 29.776.626.688 |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible (la evaluacion de KL se hizo en secuencias de 512 tokens, sin ser una prueba de contexto largo) |
| Tipos de cuantizacion | Formato propietario `Dyadic-Cathedral-v1`, grupo 64, precision mixta: 25.273.630.720 parametros a 4 bits, 4.250.664.960 a 5 bits y 252.331.008 a BF16; 4,4927 bits por parametro en el payload empaquetado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (17 shards, 16.722.437.408 bytes); requiere cargador personalizado (`library_name: custom`) |

Datos adicionales de empaquetado: los pesos a 5 bits corresponden a proyecciones seleccionadas del bloque de lenguaje en las capas 0, 1, 2, 50 y 51, y a matrices de atencion y MLP de la torre de vision; el resto de excepciones (normalizaciones y otros tensores de vision) permanecen en BF16. Las escalas registradas son distintas de cero en 241.382 de 2.635.776 ranuras de canal, repartidas en 246 de 312 proyecciones y en las 52 capas. El tamano del repositorio es de 16,8 GB.

## Arquitectura y entrenamiento

Se trata de un derivado cuantizado, no de un modelo entrenado desde cero: no hay informacion sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO. La model card solo documenta el proceso de cuantizacion posterior al entrenamiento. El modelo resultante combina dos ramas, vision y lenguaje, sobre una arquitectura transformer en la que se ha intervenido unicamente en la precision numerica de determinadas proyecciones.

La innovacion tecnica declarada es la combinacion de escalas diadicas (potencias de dos, que permiten reconstruccion exacta sin error de redondeo en la expansion) y realimentacion de Schur en las proyecciones de lenguaje seleccionadas. La validacion del esquema se hizo midiendo el error de reconstruccion de activaciones en 312 proyecciones del bloque de lenguaje, con particiones separadas de validacion y prueba de WikiText-2 de 16.384 tokens cada una y sin solapamiento de ventanas de 32 tokens entre paneles.

En esa evaluacion, el brazo diadico obtuvo un error total de 5365,22 frente a 6996,56 del control PC (reduccion del 23,32%), 6872,63 del control SQ (reduccion del 21,93%) y 6419,39 del control SQ con busqueda (reduccion del 16,42%), con 312 victorias de 312 en todos los casos. El peor ratio diadico/control fue 0,9417 frente a PC, 0,9914 frente a SQ y 0,9907 frente a SQ con busqueda. La recarga en frio reporto huellas de parametros reconstruidos identicas (`reload_exact: true`).

## Capacidades

- Generacion de texto conversacional multi-turno con entrada de imagen y texto.
- Procesamiento de imagen: la tuberia declarada es `image-text-to-text`, con torre de vision cuya atencion y MLP se conservan en 5 bits.
- Reconocimiento optico de caracteres (OCR): la model card incluye una prueba de humo emparejada de extraccion de cadenas alfanumericas y numericas de imagenes.
- Razonamiento visual de nivel de descripcion, inferido de la propia tarea imagen-texto a texto; no hay evaluaciones de razonamiento, codigo o matematicas publicadas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (la model card no declara idiomas).
- Modo de razonamiento explicito o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

Esta ficha describe un artefacto de investigacion archivado, por lo que los casos de uso realistas son de caracter metodologico o de experimentacion, no de produccion:

- Reproduccion de resultados de cuantizacion: el repositorio incluye manifiesto, digests SHA-256 y paneles separados de WikiText-2, lo que permite reevaluar el error de reconstruccion de activaciones y la KL BF16 frente a cuantizado con un protocolo reproducible.
- Estudio de tecnicas de cuantizacion posentrenamiento: los cuatro brazos comparados (diadico, PC, SQ y SQ con busqueda) sirven como referencia cuantitativa para disenar o validar nuevos esquemas de precision mixta en modelos de ~30.000 millones de parametros.
- Investigacion de cuantizacion de torres de vision: al conservar en 5 bits las matrices de atencion y MLP de la torre de vision, el modelo permite estudiar el impacto de la precision en tareas de percepcion, con la prueba de OCR como punto de partida.
- Analisis de reconstruccion exacta de pesos: las escalas diadicas permiten verificar si la expansion a BF16 reproduce bit a bit los parametros reconstruidos, util para auditar cargadores personalizados y formatos de empaquetado propios.
- Evaluacion de coste energetico de pipelines de evaluacion: la model card reporta telemetria H200 (446 W de media, 18,46 J por token retenido, 84463 muestras a 124,54 Hz) como perfil provisional no controlado, util como plantilla para disenar campanas de medicion energetica con reejecucion controlada.
- Pruebas de integracion de cargadores de cuantizacion: el criterio `reload_exact` y los checksums por shard convierten al repositorio en un caso de prueba para validar infraestructura de carga de checkpoints de precision mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible. Los unicos datos publicados son las metricas propias de la cuantizacion.

Error de reconstruccion de activaciones en 312 proyecciones del bloque de lenguaje:

| Brazo | Total | Media | Victorias | Reduccion del total | Peor ratio |
|---|---:|---:|---:|---:|---:|
| Diadico | 5365,22038669046 | 17,19621918811045 | — | — | — |
| PC | 6996,562108202372 | 22,42487855193068 | 312/312 | 23,31633303% | 0,941682409819184 |
| SQ | 6872,633414402138 | 22,027671200006854 | 312/312 | 21,93355788% | 0,9913876354108303 |
| SQ con busqueda | 6419,394064188469 | 20,574980974963044 | 312/312 | 16,42170066% | 0,9906683974707927 |

Divergencia y memoria:

| Metrica | Valor |
|---|---|
| KL media BF16 frente a cuantizado | 0,05376765214290248 nat por token |
| Panel de evaluacion | 16.384 tokens de texto, secuencias de 512 tokens |
| Memoria CUDA pico asignada | 80.366.088.704 bytes |
| Recarga en frio exacta | Si (`reload_exact: true`) |

Prueba de humo de OCR emparejada (cadenas de imagen): BF16 y cuantizado obtuvieron 11/12 respuestas exactas, 12/12 respuestas parseadas identicas y se conservaron las 11 correctas de BF16. El caso 6 ("43-907") fallo en ambos con la salida "43-987".

Telemetria energetica (provisional, no controlada, sobre NVIDIA H200 con driver 580.196.11): 446,08 W de media, 18,46 J por token retenido, 0,05416 tokens retenidos por julio, 84,03 Wh por ejecucion, 68 grados de pico, mascara de throttling 4, 0 bits desconocidos. El autor marca estos datos como `UNCONTROLLED_H200_NOT_CLAIMED` y advierte de que la energia por token divide todo el pipeline medido (captura de activaciones, recarga en frio, KL y OCR) entre los tokens retenidos, no es energia de decodificacion por token generado.

## Requisitos de hardware

- Memoria en tiempo de ejecucion: al menos 60 GB solo para parametros en BF16 tras la expansion, mas memoria de entorno y activaciones.
- Memoria CUDA pico medida en ejecucion real: 80.366.088.704 bytes (unos 74,8 GiB) durante el calculo de KL; el autor cifra el entorno de ejecucion en 80,37 GB.
- GPU recomendadas: una NVIDIA H200 fue el dispositivo empleado en la ejecucion registrada; no se han establecido otras configuraciones.
- GPU de consumo: no cabe en ninguna GPU de consumo, tal como advierte explicitamente la model card, ni tampoco en tarjetas de 48 GB o 80 GB con margen comodo segun la medicion pico.
- Opciones de despliegue: solo el cargador personalizado incluido con el repositorio (`library_name: custom`); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI. El autor indica que prepara compilaciones GGUF y MLX del mismo modelo base de forma separada.
- Latencia y throughput: no disponibles. La unica medida energetica reportada es la del pipeline de evaluacion en H200, no rendimiento de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Dyadic Cathedral G64 4,49 bpw (este) | 29.776.626.688 | No disponible | Apache 2.0 | Error de reconstruccion 23,32% inferior a PC; KL 0,0538 nat/token; OCR 11/12 | Safetensors personalizados, 16,8 GB, cargador propio |
| Muse Glimmer 1.5 30B BF16 (base) | No disponible en la informacion | No disponible | Apache 2.0 | Usado como referencia BF16 en la evaluacion | No disponible en la informacion |
| Control PC (esquema de cuantizacion comparado) | Mismo modelo base | No disponible | No aplica | Error total 6996,56; 0 victorias de 312 | Solo como dato de evaluacion |
| Control SQ (esquema de cuantizacion comparado) | Mismo modelo base | No disponible | No aplica | Error total 6872,63; 0 victorias de 312 | Solo como dato de evaluacion |

La comparativa significativa es siempre dentro de la misma familia: no hay datos publicados que permitan comparar frente a modelos de terceros de tamano y modalidad equivalentes.

## Limitaciones y advertencias

- Artefacto archivado de investigacion: el autor lo mantenimiento por reproducibilidad y no como release utilizable. No debe desplegarse en produccion.
- El cargador expande el formato empaquetado a BF16 antes de la inferencia: la ventaja de los 4,49 bpw en descarga no se traslada a memoria de ejecucion, que ronda los 60 GB de parametros y 80 GB pico.
- No cabe en GPU de consumo, pese al tamano aparente de 16,8 GB del repositorio.
- Sin resultados de benchmarks generales: las unicas metricas disponibles miden fidelidad numerica del proceso de cuantizacion, no calidad de tarea.
- La prueba de OCR consta de solo 12 casos; la propia model card advierte que no establece rendimiento general de OCR. Un caso fallo tanto en BF16 como en cuantizado.
- La medida de KL (0,0538 nat/token) se realizo en secuencias de 512 tokens y el autor aclara que no es una prueba de contexto largo; no se ha evaluado la degradacion a contextos mayores.
- Los datos energeticos son telemetria no controlada en una unica H200 y no constituyen una afirmacion de eficiencia; variables como estado termico, temperatura ambiente y limites dinamicos de potencia no estaban fijadas.
- Idiomas soportados no declarados: no hay garantia de cobertura multilingue.
- Sesgos: no disponibles; al no documentarse el dataset de entrenamiento del modelo base en esta ficha, no se pueden caracterizar sesgos conocidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 segun los metadatos y el enlace a la licencia del modelo base, pero la copia de la licencia se referencia en el repositorio del base y no en el propio.
- Dependencia de codigo de investigacion de terceros (PR en el repositorio de Moissanite-Labs/glimmer), lo que supone un riesgo de mantenimiento del cargador.
- El modelo base no se distribuye en este repositorio: sin acceso a `meta-models/Muse-Glimmer-1.5-30B` el artefacto no es utilizable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Muse-Glimmer-1.5-30B-Dyadic-G64-4.49bpw-mlabs
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Codigo de investigacion (PR): https://github.com/Moissanite-Labs/glimmer/pull/1
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa/LICENSE
