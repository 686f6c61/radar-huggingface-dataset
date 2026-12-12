# gostar77/ERNIE-5.5-Flash-Preview-radiance

## Resumen

ERNIE-5.5-Flash-Preview-radiance es un contenedor de pesos en formato nativo Radiance (`.rad`) derivado del modelo `baidu/ERNIE-5.5-Flash-Preview`. Lo publica el usuario `gostar77` y no constituye un checkpoint de Transformers, un GGUF ni un safetensors: es una conversion de formato pensada para servirse con el motor Radiance 2.4.0 o superior mediante el plugin `ernie55`. El modelo subyacente es un MoE de 280 000 millones de parametros totales con unos 14 000 millones activos, 512 expertos enrutados con top-10, contexto de 1 millon de tokens y pesos de expertos en MXFP4 con tronco en block-FP8.

La relevancia de esta publicacion es practica: empaqueta los pesos oficiales sin recuantizar los expertos, anade un drafter DSpark para decodificacion especulativa y ofrece una receta de servicio lista para tensor parallel de 2 vias. El repositorio ocupa 166,0 GB (154,59 GiB) y contiene 47 759 tensores. La licencia es Apache-2.0, heredada del modelo base, sin derechos adicionales sobre los terminos originales de Baidu.

Al tratarse de un contenedor de inferencia y no de un modelo entrenado desde cero, las capacidades reales son las del ERNIE-5.5-Flash-Preview de Baidu; esta ficha describe tanto el modelo subyacente como las particularidades del contenedor Radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), arquitectura `ernie55` en formato RAD2 |
| Parametros totales | 280 000 millones |
| Parametros activos | Aproximadamente 14 000 millones |
| Longitud de contexto | 1 000 000 tokens |
| Tipos de cuantizacion | MXFP4 en expertos, block-FP8 en tronco; tensores auxiliares en bf16 y f32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.rad` nativo de Radiance (`ernie55-native-dspark.rad`), little-endian, 47 759 pesos |
| Tamano del repositorio | 166,0 GB (154,59 GiB) |
| Expertos enrutados | 512, top-10 |
| Drafter especulativo | DSpark, bloque de 7 tokens, capas del tronco 40, 41 y 42 |
| Libreria | radiance |
| Modelo base | baidu/ERNIE-5.5-Flash-Preview |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capa Mixture-of-Experts de 512 expertos enrutados y activacion top-10, lo que da 280 000 millones de parametros totales con unos 14 000 millones activos por token. El tronco se almacena en block-FP8 y los expertos en MXFP4, una combinacion que reduce el peso en disco y en memoria sin recuantizar en la conversion. El contenedor Radiance conserva esos bytes y solo convierte algunos tensores auxiliares: `attn_kv_a_rope` y `attn_kv_b` a bf16, las tablas `fn` del modulo mHC a f32 y `dspark.markov_w1` a bf16.

La innovacion destacable del contenedor es el drafter DSpark integrado, que propone bloques de 7 tokens y toma senales de las capas 40, 41 y 42 del tronco, con `dspark_block_size` 7 y `dspark_noise_token_id` 1024. La decodificacion especulativa se configura con `num-speculative-tokens: 7` (o `auto`, que resuelve a 7); cualquier otra profundidad positiva se rechaza y `0` desactiva el drafter. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino, con contexto de hasta 1 millon de tokens.
- Razonamiento multi-paso mediante la plantilla nativa `<ernie:think>`.
- Tool calling y function calling mediante la plantilla nativa `<ernie:tool_call>`.
- Flujos de agente con llamadas a herramientas encadenadas.
- Decodificacion especulativa con drafter DSpark para reducir latencia en generacion.
- Servicio con tensor parallel de 1, 2, 3 o 4 vias y colocacion de expertos configurable en tiempo de servicio.
- No se documentan capacidades de vision, audio ni otros modos multimodales en la informacion disponible.

## Casos de uso

- Atencion al cliente multilingue (ingles y chino): el contexto de 1 millon de tokens permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar.
- Analisis de documentos extensos: resumen y extraccion de datos sobre contractos o informes de cientos de miles de tokens en una sola pasada.
- Agentes con herramientas: la plantilla `<ernie:tool_call>` permite integrar busquedas, APIs internas y calculo en pipelines de automatizacion multi-paso.
- Razonamiento asistido: el modo `<ernie:think>` resulta adecuado para tareas de analisis que requieren trazas de razonamiento antes de la respuesta final.
- Generacion de codigo en produccion: con tool calling y contexto largo, el modelo puede revisar repositorios completos y proponer parches en pipelines de CI/CD.
- Servicio de inferencia de alta concurrencia: el drafter DSpark con bloque de 7 y el reparto en tensor parallel de 2 vias reducen la latencia por token en despliegues con GPUs de 80 GB.
- Traduccion tecnica en y zh: el soporte nativo de ambos idiomas cubre la localizacion de documentacion y soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 154,59 GiB en disco; en inferencia con MXFP4 y block-FP8 se necesita un agregado de memoria cercano a esa cifra, repartido entre GPUs.
- GPU recomendadas: H100 de 80 GB o A100 de 80 GB en configuracion de 2 vias (la receta de servicio usa `tp: 2`); tambien admite `tp` de 1, 3 y 4.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) por el tamano total de los pesos, incluso con cuantizacion agresiva.
- Opciones de despliegue: motor Radiance 2.4.0 o superior con el plugin `ernie55`, kernels `libr4d` y `tp-wire: exact`.
- Latencia y throughput: no disponibles. La decodificacion especulativa con bloque de 7 y `draft-window: adaptive` esta pensada para reducir la latencia de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-radiance | 280B totales / ~14B activos | 1M tokens | Apache-2.0 | `.rad` (Radiance) | Hugging Face, requiere Radiance 2.4.0+ |
| baidu/ERNIE-5.5-Flash-Preview | 280B totales / ~14B activos | 1M tokens | Apache-2.0 | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El contenedor solo es utilizable con Radiance 2.4.0 o superior y el plugin `ernie55`; no carga en Transformers, llama.cpp, Ollama, vLLM ni TGI.
- El drafter DSpark solo admite profundidad de 7 (o `auto`); otras profundidades positivas se rechazan.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no se publican evaluaciones de fidelidad.
- La licencia Apache-2.0 se hereda del modelo base y el contenedor no concede derechos adicionales; conviene revisar los terminos upstream de Baidu para uso comercial.
- El repositorio tiene muy poca adopcion (11 descargas, 2 likes) y fue creado en noviembre de 2026; no hay garantias de mantenimiento.
- La colocacion de expertos es una decision de servicio y no esta fijada en el archivo, lo que exige ajustar la configuracion por despliegue.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- [Hugging Face: gostar77/ERNIE-5.5-Flash-Preview-radiance](https://huggingface.co/gostar77/ERNIE-5.5-Flash-Preview-radiance)
- [Modelo base: baidu/ERNIE-5.5-Flash-Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview)
