# AMAImedia/Ling3.2-124B-A5.5B-FP8-GGUF

## Resumen

Ling3.2-124B-A5.5B-FP8-GGUF es una cuantizacion en formato GGUF del modelo Ling-3.2-air, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) hibrido desarrollado por inclusionAI (Alibaba/Ant Group) y distribuido en este repositorio por AMAImedia. El modelo original emplea una arquitectura de atencion hibrida que combina capas KDA (Kimi Delta Attention, atencion lineal) con capas Gated MLA en una proporcion 5:1, sumando 124.000 millones de parametros totales de los cuales solo se activan 5.500 millones por token, lo que permite una inferencia relativamente economica para su escala.

La relevancia de esta version radica en que empaqueta el modelo en cuantizacion FP8 dentro de contenedores GGUF, facilitando su despliegue en infraestructuras de inferencia estandar (llama.cpp, SGLang, vLLM) sin necesidad de reconstruir los pesos originales. El modelo base esta orientado a automatizacion de flujos de trabajo, razonamiento sobre documentos profesionales y tareas de analisis cuantitativo y legal, con soporte nativo multimodal segun la model card del autor original.

Con una ventana de contexto de hasta 262.144 tokens (256K) y soporte para 30 idiomas, incluido el castellano, Ling-3.2-air se posiciona como una alternativa open-weight (licencia MIT) para cargas de trabajo agenticas y de procesamiento documental de gran volumen. Su puntuacion de 23 en el Artificial Analysis Intelligence Index v5.0.1 y su salto en AutomationBench-AA (del 15,7% al 61%) respecto a su predecesor son los indicadores clave de su posicionamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, ratio 5:1) |
| Parametros totales | 127.920.654.544 (~124B nominales) |
| Parametros activos | 5.5B por token |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | FP8 (esta version); GGUF cuantizado (repo base bartowski) |
| Idiomas soportados | 30 idiomas: zh, en, ru, vi, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 263,8 GB); safetensors en el modelo base |
| Capas transformer | 35 KDA + 7 Gated MLA, 2 capas densas |
| Expertos enrutados | 512 |
| Expertos compartidos | 1 |
| Expertos activados | 8 |
| Cabezas de atencion | 32 |
| Hidden size | 2560 |
| Tamano intermedio de experto | 768 |
| Tamano intermedio denso | 6144 |
| Vocabulario | 157.184 tokens |

## Arquitectura y entrenamiento

Ling-3.2-air es un transformer MoE hibrido que intercala capas de atencion lineal KDA (Kimi Delta Attention) con capas de atencion Gated MLA en una proporcion 5:1 (35 capas KDA frente a 7 Gated MLA), mas 2 capas densas. Esta combinacion busca reducir el coste computacional del mecanismo de atencion en contextos largos manteniendo la capacidad expresiva de la atencion completa. El MoE consta de 512 expertos enrutados mas 1 experto compartido, activando 8 expertos por token, lo que da lugar a los 5.5B parametros activos sobre un total de 124B.

El modelo comparte arquitectura multimodal nativa con Ling-3.0-flash-VL, segun la model card del autor original. La informacion proporcionada no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles. La model card menciona soporte de decodificacion especulativa MTP (NEXTN) integrado en la imagen de SGLang, lo que acelera la generacion en despliegues de produccion.

## Capacidades

- Generacion de texto y razonamiento multi-paso en contextos de hasta 256K tokens.
- Razonamiento sobre documentos profesionales y flujos de trabajo (AutomationBench-AA: 61%).
- Analisis de datos cuantitativo y trabajo legal (Harvey LAB-AA v1.1: 87,7% de criterios superados).
- Automatizacion de tareas en terminal (Terminal-Bench 4.0: 27% de tasa de exito).
- Soporte de tool calling / function calling (parser `ling3` en SGLang).
- Soporte de agentes y razonamiento multi-paso con parser de razonamiento automatico.
- Capacidades multilingues en 30 idiomas, incluidos castellano, frances, aleman, portugues e italiano.
- Capacidades multimodales nativas segun la arquitectura compartida con Ling-3.0-flash-VL (la model card de esta cuantizacion no detalla el alcance exacto de vision).

## Casos de uso

- Automatizacion de flujos documentales: procesamiento y razonamiento sobre contratos, informes y expedientes de hasta 256K tokens, adecuado por su alto rendimiento en GDP.pdf y Harvey LAB-AA.
- Analisis legal asistido: revision de clausulas y criterios normativos con una tasa de superacion de criterios del 87,7%, util para equipos juridicos que necesitan pre-filtrado.
- Analisis cuantitativo de datos: extraccion y sintesis de metricas a partir de documentos financieros, apoyandose en el contexto largo para mantener multiples fuentes simultaneamente.
- Agentes de automatizacion de terminal: ejecucion de tareas de linea de comandos en pipelines DevOps, con un 27% de exito en Terminal-Bench 4.0 como base para entornos supervisados.
- Atencion al cliente multilingue: conversaciones multi-turno en castellano y otros 29 idiomas con contexto largo para historiales extensos.
- Generacion de codigo e integracion en CI/CD: soporte de tool calling y parsers compatibles con SGLang para invocar herramientas externas en pipelines.
- Plataformas de doblaje y localizacion: el modelo se publica en el marco del framework DHCF-FNO de AMAImedia para automatizacion de doblaje multilingue.

## Benchmarks y rendimiento

| Benchmark | Ling-3.2-air | Predecesor | Delta |
|---|---|---|---|
| AutomationBench-AA | 61% | 15,7% | +45,3 pp |
| GDP.pdf (all-pass) | 16% | 8,4% | +7,6 pp |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 | +353 |
| Terminal-Bench 4.0 | 27% | 0% | +27 pp |
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible | no disponible |
| Harvey LAB-AA v1.1 (criterios) | 87,7% | no disponible | no disponible |
| Harvey LAB-AA v1.1 (all-pass, pre-check) | 8,3% | no disponible | no disponible |
| Harvey LAB-AA v1.1 (all-pass, post-check) | 0,8% | no disponible | no disponible |

Los datos corresponden a la model card del modelo base; no se han publicado resultados especificos de la cuantizacion FP8-GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 263,8 GB; en FP8 se requiere aproximadamente esa cifra de memoria agregada, distribuible entre GPUs.
- Configuracion recomendada por el autor: 4 GPUs de clase 141 GB (H20-3e / H200) o nodos Blackwell de 4 GPUs (B300 / GB300) para contexto de 256K con tensor parallelism `--tp 4`.
- En GPUs de 80 GB (H100 / H800) se recomienda escalar a `--tp 8`.
- No cabe en GPUs de consumo individuales (RTX 4090, 3090) por el tamano total del modelo; seria necesario un cluster multi-GPU o cuantizaciones GGUF de menor precision del repo base de bartowski.
- Despliegue: SGLang (recomendado, con soporte day-0, MTP NEXTN y optimizaciones Hopper), llama.cpp y vLLM como alternativas compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa NEXTN esta soportada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.2-air (esta ficha) | 124B | 5.5B | 256K | MIT | GGUF / safetensors |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | no disponible | no disponible |
| Predecesor de Ling-3.2-air | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos suficientes de modelos comparables de terceros (parametros, contexto, benchmarks y licencia) para establecer una comparativa rigurosa. Se recomienda consultar el repositorio original de inclusionAI para obtener referencias adicionales.

## Limitaciones y advertencias

- La model card reporta una tasa de "material hallucination check" que reduce el all-pass de Harvey LAB-AA del 8,3% al 0,8%, lo que indica un riesgo de alucinacion material relevante en tareas legales de alta exigencia.
- El rendimiento en Terminal-Bench 4.0 es del 27%, insuficiente para automatizacion de terminal sin supervision humana.
- La cuantizacion FP8 puede degradar ligeramente la calidad respecto a los pesos originales en safetensors; no se han publicado evaluaciones especificas de esta version.
- Aunque la licencia es MIT, conviene verificar las condiciones de los pesos base (inclusionAI/Ling-3.2-air) antes de un uso comercial a gran escala.
- El modelo requiere infraestructura multi-GPU de gama alta; no es viable en hardware de consumo.
- La model card de esta cuantizacion no detalla el alcance exacto de las capacidades multimodales, pese a heredar la arquitectura de Ling-3.0-flash-VL.
- No se dispone de informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Ling3.2-124B-A5.5B-FP8-GGUF
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.2-air
- GGUF de referencia (bartowski): https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Perfil del autor en X: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/djbionicl
