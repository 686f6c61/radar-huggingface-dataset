# linroex/o11y-1-flash-GGUF

## Resumen

O11y-1 Flash GGUF es la distribucion cuantizada en formato GGUF del modelo O11y-1 Flash de Grafana Labs, orientado a tareas de observabilidad (analisis de logs, metricas, trazas y diagnostico de sistemas). El repositorio lo mantiene el usuario linroex y publica tres cuantizaciones (Q2_K, Q4_K_M y Q8_0) generadas con llama.cpp a partir de la revision `fa9d1604b16a9f6bbbca0604132d75925a3a186c` del modelo base.

El modelo base cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y se distribuye bajo licencia Apache-2.0. El repositorio ocupa 58,2 GB e incluye, ademas de los tres GGUF, una conversion BF16 intermedia de referencia y un proyector de vision BF16 separado para el modelo multimodal.

La relevancia de esta publicacion radica en que permite ejecutar un modelo especializado en observabilidad en entornos locales o con infraestructura limitada mediante llama.cpp, con datos de fidelidad de cuantizacion medidos (divergencia KL y perplejidad frente a BF16). Se trata de una release preliminar: la evaluacion oficial completa, la validacion multimodal y el soporte de MTP estan pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Grafana Labs; el repo solo indica que es multimodal con proyector de vision y soporte MTP) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion de cuantizacion se hizo con contexto 512) |
| Tipos de cuantizacion | Q2_K, Q4_K_M, Q8_0 (mas conversion BF16 de referencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 de referencia y proyector de vision BF16 |
| Modelo base | grafanalabs/o11y-1-flash (revision `fa9d1604b16a9f6bbbca0604132d75925a3a186c`) |
| Libreria | gguf |
| Tamano del repo | 58,2 GB |
| Conversor / cuantizador | llama.cpp commit `171527522` (conversion) y b12973 commit `59b716523` (cuantizacion) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no detalla la arquitectura interna del modelo base: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo etapas de RLHF/DPO. Lo unico que se indica es que el modelo base es multimodal (requiere un proyector de vision BF16 separado) y que contempla MTP (multi-token prediction), aunque su validacion esta pendiente.

El proceso de cuantizacion si esta documentado: se convirtio el modelo base a BF16 con llama.cpp commit `171527522` y se generaron Q2_K, Q4_K_M y Q8_0 con llama.cpp b12973 commit `59b716523`. La plantilla de chat GGUF es byte a byte identica a la del modelo original. Como control de calidad se midio la divergencia KL y la coincidencia de token mas probable frente a BF16 sobre los primeros 32 chunks de WikiText-2 raw test (contexto 512, batch 512, microbatch 256):

| GGUF | Divergencia KL media | Coincidencia token top vs BF16 | Perplejidad media |
|---|---:|---:|---:|
| Q2_K | 0.245993 | 79,963 % | 6,622797 |
| Q4_K_M | 0.018378 | 94,203 % | 5,578903 |
| Q8_0 | 0.001457 | 98,039 % | 5,575488 |
| BF16 (referencia) | -0.000011 (autocomparacion) | 100 % | 5,572358 |

## Capacidades

- Generacion de texto conversacional: la plantilla de chat es identica a la del modelo original y el repo esta etiquetado como `conversational`.
- Especializacion en observabilidad: el modelo base esta orientado a tareas de monitorizacion, logs, metricas y trazas (etiqueta `observability`).
- Capacidades multimodales: el modelo base dispone de un proyector de vision BF16 separado, aunque la validacion multimodal en los GGUF esta pendiente segun la model card.
- Multi-token prediction (MTP): el modelo base contempla MTP, pero su funcionamiento en las cuantizaciones GGUF no esta establecido.
- Compatibilidad con endpoints: el repo esta etiquetado como `endpoints_compatible`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de logs en local: desplegar Q4_K_M con llama.cpp u Ollama para resumir y clasificar logs de aplicaciones sin enviar datos a la nube, aprovechando la especializacion del modelo base en observabilidad.
- Asistente de diagnostico de incidentes: usar el modelo como copiloto conversacional que interpreta metricas y trazas y propone hipotesis de causa raiz en un flujo multi-turno.
- Generacion de consultas de monitorizacion: pedir al modelo que traduzca descripciones en lenguaje natural a consultas de Prometheus, LogQL o similares, integrándolo en herramientas internas de SRE.
- Enrutamiento y triaje de alertas: clasificar alertas entrantes por severidad y dominio y enriquecerlas con contexto antes de escalarlas a un equipo humano.
- Entornos con requisitos de privacidad: al ejecutarse en GGUF con llama.cpp, el modelo puede correr en infraestructura propia, lo que resulta adecuado para equipos que no pueden exportar telemetria a servicios externos.
- Prototipado en estaciones de trabajo: la variante Q2_K (11,2 GB) permite experimentar con el modelo en equipos con VRAM o RAM limitadas antes de pasar a Q4_K_M o Q8_0 en produccion.
- Evaluacion comparativa de cuantizaciones: los datos de KL y perplejidad publicados permiten elegir el compromiso tamano/calidad segun el presupuesto de memoria del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales en la informacion disponible. La model card indica explicitamente que la evaluacion oficial completa del modelo de observabilidad esta pendiente. Los unicos datos de rendimiento publicados son las metricas de fidelidad de cuantizacion frente a BF16 sobre WikiText-2 (ver tabla en la seccion de arquitectura y entrenamiento): Q8_0 mantiene un 98,039 % de coincidencia de token top y una KL de 0,001457; Q4_K_M baja a 94,203 % y 0,018378; Q2_K cae a 79,963 % y 0,245993.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun el tamano de los ficheros publicados): Q2_K ~11,2 GB, Q4_K_M ~17,0 GB, Q8_0 ~29,0 GB, mas overhead de contexto y de la capa de vision si se usa el proyector BF16.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, Q4_K_M encaja en GPUs de 24 GB (por ejemplo, RTX 4090 o A5000) y Q8_0 requiere GPUs de 40-48 GB o superiores (A100 40/80 GB, H100).
- Cabe en GPU de consumo: Q2_K y Q4_K_M si caben en GPUs de consumo de 16-24 GB; Q8_0 no cabe en GPUs de consumo actuales.
- Opciones de despliegue: llama.cpp (probado con b12973 en las tres cuantizaciones con un smoke test de texto); Gufo rechazo los tres GGUF por no reconocer el SHA de la plantilla de chat oficial, por lo que su compatibilidad con Gufo es desconocida; Ollama, vLLM o TGI no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni benchmarks de alternativas). La unica comparacion posible es interna, entre las tres cuantizaciones del propio modelo:

| Variante | Tamano | KL media vs BF16 | Coincidencia top token | Perplejidad WikiText-2 |
|---|---:|---:|---:|---:|
| Q2_K | 11,2 GB | 0.245993 | 79,963 % | 6,622797 |
| Q4_K_M | 17,0 GB | 0.018378 | 94,203 % | 5,578903 |
| Q8_0 | 29,0 GB | 0.001457 | 98,039 % | 5,575488 |
| BF16 | no indicado | referencia | 100 % | 5,572358 |

## Limitaciones y advertencias

- Release preliminar: la evaluacion oficial completa, la validacion multimodal y el soporte de MTP estan pendientes segun la model card.
- Q2_K degrada notablemente la fidelidad (79,963 % de coincidencia de token top, KL 0,245993); no es recomendable para tareas sensibles a la precision.
- Compatibilidad con Gufo desconocida: las tres cuantizaciones fueron rechazadas por el SHA de la plantilla de chat no reconocido.
- Solo se ha verificado un smoke test de texto corto con llama.cpp b12973; no hay pruebas de cargas largas, contexto extendido ni produccion.
- La evaluacion de cuantizacion se realizo con contexto 512 sobre WikiText-2, que no mide precision en el dominio de observabilidad.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni tool calling.
- Licencia Apache-2.0: se permite uso comercial, pero es obligatorio incluir el LICENSE y la atribucion del modelo base Grafana Labs en los artefactos publicados.
- El repositorio incluye un proyector de vision BF16 separado; no confundirlo con un cuarto modelo de lenguaje BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/linroex/o11y-1-flash-GGUF
- Modelo base: https://huggingface.co/grafanalabs/o11y-1-flash
- Revision del modelo base: `fa9d1604b16a9f6bbbca0604132d75925a3a186c`
- llama.cpp (conversor commit `171527522`, cuantizacion b12973 commit `59b716523`): https://github.com/ggml-org/llama.cpp
