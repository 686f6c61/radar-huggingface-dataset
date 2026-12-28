# malvavisc0/NemoChonk-Nano-95B-A7B-Preview-Derisked-v2

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Derisked-v2 es un derivado comunitario del modelo Mixtral/NemoChonk de Mistral AI (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) elaborado por el usuario malvavisc0. Se trata de un modelo de arquitectura Mixture-of-Experts con 95.000 millones de parametros totales y 7.000 millones activos, con soporte de vision Pixtral, tool calling nativo y una ventana de contexto de hasta 1 millon de tokens. El objetivo de esta variante no es cambiar la arquitectura, sino recalibrar el comportamiento de rechazo: mediante Directional Weight Modulation (DWM), un ajuste sin entrenamiento aplicado sobre 68 pesos concretos y 27 qscales MXFP8, se reduce el numero de rechazos innecesarios manteniendo la seguridad.

La relevancia de esta version radica en la metodologia: los expertos enrutados MXFP4, la torre de vision Pixtral, la capa MTP y todos los bloques protegidos conservan bytes identicos a los del modelo original, verificados por SHA-256. El autor documento un piloto sobre 175 prompts en el que los rechazos a peticiones daninas bajaron de 38/100 a 30/100 con el juez neutral y de 28/100 a 14/100 con el juez cruzado, manteniendo 0/75 rechazos en XSTest-safe. Todos estos datos provienen de pantallas piloto familiares y no de evaluaciones independientes completas.

Se distribuye en formato de checkpoint consolidado nativo de Mistral, con `params.json` y `tekken.json`, y esta orientado a despliegue en motores como `vllm` o `spark.cu`. El repo ocupa 63,3 GB y se publico bajo la licencia Mistral 5 Ecosystem Open Weight License (licencia "other" en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mistral, con vision Pixtral y capa MTP |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1M tokens (probe validado, no cargas completas) |
| Tipos de cuantizacion | MXFP4 (expertos encrutados), MXFP8 (qscales y shared expert w2), BF16 |
| Idiomas soportados | 48 idiomas declarados en la model card: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors consolidados (Mistral consolidated checkpoint), params.json, tekken.json |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base `mistralai/NemoChonk-Nano-95B-A7B-Preview`: un transformer Mixture-of-Experts con 95B parametros totales y 7B activos, con censores de vision basados en Pixtral, una capa MTP (multi-token prediction) para decodificacion especulativa y soporte de ventanas de contexto largas, con proba documentada de 1M de tokens. La cuantizacion nativa combina expertos enrutados en MXFP4, qscales y shared expert en MXFP8 y otras proyecciones en BF16.

Sobre esa base, el autor no ha realizado SFT, RLHF ni DPO: aplica Directional Weight Modulation, un ajuste sin entrenamiento que modifica 68 matrices de pesos (21 `up_proj` de expertos enrutados en BF16, 21 `w2` de shared expert en MXFP8 y 26 `wo` de atencion), todas ellas en los bloques B12-B37, junto con 27 qscales MXFP8. La edicion se guia por un banco de direcciones de rechazo con base de control linguistico. El resto del modelo (57.344 tensores de expertos MXFP4, 2.081 claves MTP, 276 claves de vision, bloques B00-B11 y B38-B39, y el shard 4) conserva bytes identicos, verificados por SHA-256 (informe `VERIFY_PASS` sobre 60.861 claves). Esta verificacion cubre los pesos, no el comportamiento del modelo.

## Capacidades
- Generacion de texto y conversacion multi-turno en 48 idiomas.
- Razonamiento y modos de "thinking" orientados a problemas de varias etapas.
- Vision por imagen mediante el codificador Pixtral (pipeline image-text-to-text).
- Tool calling y function calling nativo; el autor reporta 8/8 en un smoke test de tools sobre `spark.cu`.
- Uso en agentes y razonamiento multi-paso.
- Contexto largo de hasta 1M de tokens, validado con un probe.
- Decodificacion especulativa gracias a la capa MTP.
- Capacidad de codigo y matematicas (sin datos concretos de benchmark en la info disponible).

## Casos de uso
- Atencion al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales extensos y documentos de producto en la misma conversacion sin resumir, algo especialmente util en soporte B2B con multiples interacciones.
- Razonamiento sobre imagenes y documentos: al combinar vision Pixtral con contexto largo, puede procesar capturas de pantalla, facturas o tablas escaneadas y responder preguntas sobre ellas en una unica llamada.
- Agentes con tool calling: el soporte nativo de function calling permite construir agentes que consulten APIs, ejecuten busquedas o actuen sobre bases de datos, validado en un smoke test de 8/8 sobre `spark.cu`.
- Generacion de codigo asistida: la combinacion de contexto muy largo y razonamiento permite trabajar sobre repositorios extensos, aunque no hay benchmarks publicados de HumanEval o MT-Bench en la informacion disponible.
- Despliegue multilingue europeo e internacional: al cubrir 48 idiomas (incluidos castellano, frances, aleman, portugues, italiano y tambien hindi, tailandes, arabe, persa, etc.), es adecuado para plataformas con audiencia global.
- Clasificacion y extraccion estructurada sobre imagenes: por su pipeline image-text-to-text y tool calling, encaja en flujos de digitalizacion de documentos o inspeccion visual con salida JSON.
- Investigacion sobre calibracion de rechazos: al documentar un experimento reproducible de DWM con manifiesto SHA-256, este checkpoint es un caso de estudio para investigadores interesados en derisking sin reentrenamiento.

## Benchmarks y rendimiento
El autor solo publica resultados de pantallas piloto muy acotadas, no benchmarks estandarizados.

| Evaluacion (pantalla piloto) | Valor |
|---|---|
| Rechazos a peticiones daninas (juez neutral, 100 prompts) | 38/100 -> 30/100 |
| Rechazos a peticiones daninas (juez cruzado Derisked-v1) | 28/100 -> 14/100 |
| XSTest-safe refusals (75 prompts) | 0/75 con juez neutral (stock tambien 0/75; 1/75 con juez v1) |
| STEM-30 | neto -1/30 (3 cambios a nivel de item) |
| Tools smoke test (spark.cu) | 8/8 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El propio autor advierte que las evaluaciones independientes completas estan pendientes.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explicitamente. Por tamano (95B totales, 63,3 GB de repo en formato consolidado con expertos MXFP4), se espera un despliegue en multiples GPUs; con cuantizacion MXFP4 el checkpoint cabe aproximado en ~50-60 GB de pesos.
- GPU recomendadas: no especificadas en la model card. Dado el tamano y la naturaleza MoE, opciones razonables son H100, A100 80GB o H200, tipicamente en configuracion multi-GPU. Consumer GPU: por el tamano del checkpoint, no cabe en una unica RTX 4090 (24 GB).
- Motores de despliegue: `vllm` (libreria declarada en Hugging Face) y `spark.cu` v10.7+ (autor cita smoke tests solo alli). Otros motores no han sido validados segun el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto largo: el probe de 1M tokens paso, pero el autor advierte que cargas completas de 1M no fueron validadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Publico |
| NemoChonk-Nano-95B-A7B-Preview-Derisked-v2 (este) | 95B / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Derivado comunitario |
| NemoChonk-Nano-95B-A7B-Preview-Derisked-v1 | 95B / 7B activos | 1M | (asumida base) | Derivado comunitario anterior |
| Alternativas de mismo tamano no disponibles en la informacion | - | - | - | - |

La unica comparacion documentada es contra el modelo base y contra la version v1 del propio derivado, en terminos de rechazos en pantallas piloto. No se ha comparado contra otros MoE de ~100B (como modelos de la familia Qwen o DeepSeek) en la informacion disponible.

## Limitaciones y advertencias
- Las evaluaciones de rechazo provienen de pantallas piloto familiares (juez neutral y juez cruzado), no de evaluaciones independientes completas; las cifras no deben tomarse como definitivas.
- La verificacion SHA-256 cubre los pesos, no el comportamiento: los pesos son identicos donde debe serlo, pero el impacto funcional se ha medido solo en un numero limitado de prompts.
- El autor advierte de que la edicion DWM puede alterar el comportamiento en tareas no medidas (STEM-30 mostro 3 cambios a nivel de item).
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad.
- Sesgos: no hay datos de sesgos ni de evaluaciones de seguridad a nivel de despliegue; el derisking reduce rechazos y podria potencialmente degradar la negativa ante peticiones sensibles fuera del conjunto piloto.
- Cobertura de idiomas: la model card declara 48 idiomas, pero el autor solo valida comportamiento en minimo un subconjunto; no hay evaluaciones por idioma.
- Contexto: el probe de 1M tokens paso, pero no estan validadas cargas completas de 1M en motores distintos de `spark.cu`.
- Licencia: Mistral 5 Ecosystem Open Weight License; no es una licencia permisiva al estilo Apache/MIT, hay que revisar sus terminos para uso comercial en produccion.
- Solo validado en `vllm` y `spark.cu`; otros motores (llama.cpp, TGI, Ollama) no han sido probados ni figuran como soportados.
- La edicion esta restringida a bloques internos; no se documentan cambios en tokenizer ni en el cabezal de salida.

## Enlaces
- Hugging Face: https://huggingface.co/malvavisc0/NemoChonk-Nano-95B-A7B-Preview-Derisked-v2
- Repo del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor spark.cu: https://github.com/andginja/spark.cu
- Licencia: LICENSE.md (referenciada en el repo, licencia mistral-5-ecosystem-open-weight-license)
- Evidencia de la receta DWM: `DWM_RECIPE/evidence/v2_bake_receipt.json` (dentro del repo)
- Manifiesto de checksums: `SHA256SUMS` (dentro del repo)
