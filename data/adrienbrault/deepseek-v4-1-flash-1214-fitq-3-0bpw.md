# AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw es una cuantización de 3,0 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario AdrienBrault en Hugging Face. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por DeepSeek, orientado a generación de texto, conversación, código, razonamiento y uso agéntico. La cuantización emplea el formato FITQ 1.0 con esquema `t3` para los expertos enrutados y `t4` para la atención, reduciendo los pesos en GPU de los ~315,4 GiB del checkpoint oficial MXFP4/FP8 a 201,87 GiB.

El objetivo de esta ficha es evaluar una versión cuantizada que permite desplegar un modelo MoE de gran tamaño en configuraciones de 3× 80 GB, 4× 64-80 GB u 8× 32 GB, manteniendo una fidelidad alta frente al modelo original: KL forward media de 0,013428 nats/tok, acuerdo top-1 del 96,57% y perplejidad de 2,554 frente a 2,549 del oficial (+0,16%). La licencia es MIT y el repositorio ocupa 472,2 GB en disco.

La relevancia actual radica en que ofrece una alternativa autocontenida (un único archivo `model.fitq`) para servir un MoE de DeepSeek sin depender de los shards oficiales MXFP4, con métricas de degradación medidas por dominio y una receta híbrida opcional que combina capas oficiales MXFP4 con expertos FITQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), cuantización FITQ 1.0 `t3` (expertos enrutados 3,0 bpw) + `t4` en atención + `exact` en shared/norms |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 `t3` (3,0 bpw), `t4` en atención, `exact` en shared/norms; formato base MXFP4/FP8 en el modelo oficial |
| Idiomas soportados | no disponible (evaluado en dominio multilingual con 8 documentos y 11.161 tokens) |
| Licencia | MIT |
| Formato de pesos | `model.fitq` (archivo autocontenido); el modelo base usa MXFP4 + FP8 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE con expertos enrutados por capa. La cuantización FITQ 1.0 aplica `t3` (3,0 bits por peso) a los expertos enrutados, `t4` a la atención y mantiene en precisión exacta las capas shared y las normalizaciones. El repositorio es autocontenido: no requiere un segundo repositorio ni los shards oficiales MXFP4. El peso en GPU de los pesos de texto es de 201,87 GiB, un 36% menos que los ~315,4 GiB del checkpoint oficial, y el tamaño en disco es de 439,75 GiB (472,17 GB).

La verificación de integridad `fitq verify --write-sha256` reporta PASS con 48.660 hashes de payload, 919.902.402 escalas FP16 finitas, 0 expertos muertos, 0 re-ejecuciones por truncamiento y 0 discrepancias puntuales. La evaluación de fidelidad se realizó con activaciones rotadas A8 sobre 52.259 tokens puntuados (48 filas × 2048 tokens). No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento, matemáticas y conocimiento STEM (evaluado en subdominios `stem_math` y `stem_science`).
- Generación y edición de código (subdominios `code_gen` y `code_edit`, con KL de 0,00439 y 0,00278 respectivamente).
- Soporte de tool calling y function calling (subdominios `tools_single`, `tools_parallel`, `tools_multistep`, `tools_nocall`).
- Razonamiento agéntico multi-paso (dominio `agentic` con KL de 0,00850 y 96,69% de acuerdo top-1).
- Salidas estructuradas: JSON con esquema y SQL sobre tablas (subdominios `json_schema` y `sql_tables`).
- Capacidades multilingües (dominio `multilingual` con KL de 0,02525 y 94,27% de acuerdo top-1).
- Extracción y conversión de información estructurada.
- No se ha documentado soporte de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Generación de código en producción: el modelo mantiene un 98,79% de acuerdo top-1 en el dominio `code` y un KL de 0,00370, lo que permite integrarlo en pipelines de CI/CD para autocompletado, revisión y edición de código con una degradación mínima respecto al modelo oficial.
- Agentes autónomos con tool calling: los subdominios `tools_parallel` (98,95% top-1) y `tools_multistep` (97,46% top-1) muestran fidelidad alta, adecuada para orquestación de herramientas en varios pasos.
- Generación de JSON con esquema y consultas SQL: los subdominios `json_schema` (99,60% top-1) y `sql_tables` (99,09% top-1) son los de mayor fidelidad, útiles para extracción estructurada y generación de consultas.
- Atención al cliente automatizada: el dominio `chat` mantiene un 95,54% de acuerdo top-1 con KL de 0,01901, suficiente para conversaciones multi-turno, aunque con mayor degradación que código o STEM.
- Razonamiento matemático y científico: los subdominios `stem_math` (97,99% top-1) y `stem_science` (96,96% top-1) permiten usar el modelo en asistencia técnica y resolución de problemas.
- Despliegue en infraestructura limitada: al ocupar 201,87 GiB en GPU, el modelo cabe en 3× 80 GB, 4× 64-80 GB u 8× 32 GB con Engram en RAM del host, lo que habilita servir un MoE grande en clústeres más pequeños que los necesarios para el checkpoint oficial.
- Configuración híbrida de precisión mixta: la receta opcional (17 capas MXFP4 oficiales + 23 capas FITQ `t3`) reduce el KL a 0,007855 y el top-1 a 97,34%, útil cuando se dispone de ~251,8 GiB de VRAM y se quiere maximizar fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de fidelidad de la cuantización frente al modelo oficial:

| Metrica | FITQ 1.0 `t3` (este repo) | Hibrido (17 MXFP4 + 23 FITQ) | Oficial 1214 (referencia) |
|---|---:|---:|---:|
| Pesos en GPU | 201,87 GiB | ~251,8 GiB | ~315,4 GiB |
| En disco | 439,75 GiB (472,17 GB) | no disponible | 504,5 GiB |
| Forward KL (media) | 0,013428 | 0,007855 | 0,0000 |
| Forward KL (macro) | 0,010685 | 0,006274 | 0,0000 |
| Reverse KL | 0,013713 | 0,007786 | 0,0000 |
| Top-1 agreement | 96,57% | 97,34% | 100,00% |
| Top-5 agreement | 99,95% | 99,97% | 100,00% |
| High-confidence flips (p≥0,90) | 0,0096% (3/31.235) | 0,0032% (1/31.221) | 0,0000% |
| Perplejidad | 2,554 (+0,16%) | 2,551 (+0,09%) | 2,549 (ref) |

Desglose por dominio (FITQ standalone):

| Dominio | Tokens | KL media | Top-1 | HC flips | ΔPPL |
|---|---:|---:|---:|---:|---:|
| code | 6.201 | 0,00370 | 98,79% | 0 | +0,27% |
| stem | 11.510 | 0,00459 | 97,44% | 0 | -0,38% |
| agentic | 5.050 | 0,00850 | 96,69% | 0 | +0,20% |
| structured | 7.097 | 0,01233 | 98,38% | 2 | +0,41% |
| chat | 11.240 | 0,01901 | 95,54% | 1 | +0,39% |
| multilingual | 11.161 | 0,02525 | 94,27% | 0 | +0,27% |
| Macro 6 dominios | 52.259 | 0,01223 | 96,85% | 3 | +0,16% |

## Requisitos de hardware

- VRAM estimada para inferencia: 201,87 GiB de pesos de texto en GPU; con Engram en RAM del host, cabe en 3× 80 GB, 4× 64-80 GB u 8× 32 GB.
- GPU recomendadas: configuraciones multi-GPU de 80 GB (A100, H100) en número de 3 o 4; también 8× 32 GB.
- No cabe en una GPU de consumo individual; requiere agregación de memoria entre varias GPU.
- Opciones de despliegue: no se documentan en la información disponible; el formato `model.fitq` es específico de FITQ y no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Receta híbrida opcional: ~251,8 GiB en GPU (17 capas MXFP4 oficiales + 23 capas FITQ `t3`), documentada en el repositorio `adrienbrault/deepseek-v4.1-flash-4x-cmp170hx` para 4× CMP 170HX.

## Comparativa con modelos similares

| Modelo | Formato | Pesos en GPU | Forward KL (media) | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| DeepSeek-V4.1-Flash-1214 (oficial) | MXFP4 + FP8 | ~315,4 GiB | 0,0000 | 100,00% | no disponible en la informacion | Hugging Face (deepseek-ai) |
| FITQ 1.0 `t3` (este repo) | `model.fitq` | 201,87 GiB | 0,013428 | 96,57% | MIT | Hugging Face (AdrienBrault) |
| Hibrido 17 MXFP4 + 23 FITQ | Mixto | ~251,8 GiB | 0,007855 | 97,34% | MIT (componente FITQ) | Receta en GitHub |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL forward media de 0,013428 nats/tok y 3 flips de alta confianza (p≥0,90) en 31.235 tokens evaluados.
- La mayor degradación se concentra en los dominios `multilingual` (KL 0,02525, top-1 94,27%) y `chat` (KL 0,01901, top-1 95,54%), por lo que el uso en conversación multilingüe requiere validación adicional.
- El subdominio `factual_knowledge` presenta el KL más alto (0,03010) y el top-1 más bajo (92,43%), lo que aumenta el riesgo de alucinación en consultas factuales.
- La evaluación se realizó sobre 52.259 tokens y 48 documentos; no sustituye a benchmarks estándar ni a evaluaciones de producción.
- No se documentan sesgos conocidos, longitud de contexto, idiomas soportados ni compatibilidad con motores de inferencia estándar.
- El formato `model.fitq` es propietario de FITQ; el despliegue requiere herramientas compatibles con este formato.
- La licencia MIT del repositorio de cuantización no necesariamente cubre los términos del modelo base; debe verificarse la licencia de DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta híbrida 4× CMP 170HX: https://github.com/adrienbrault/deepseek-v4.1-flash-4x-cmp170hx
