# idemcore-dev/gpt-oss-120b-Idemcore-QAT

## Resumen

`idemcore-dev/gpt-oss-120b-Idemcore-QAT` es una compresion de pesos abiertos del modelo MoE `openai/gpt-oss-120b`, publicada por Idemcore Research el 30 de diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer de mezcla de expertos con 116,8 mil millones de parametros totales y 5,7 mil millones activos (36 capas, 128 expertos, top-4), derivado de la revision `b5c939de8f754692c1647ca79fbf85e8c1e70f8a` del modelo original de OpenAI.

El valor diferencial no es la arquitectura (identica a la del modelo base), sino el objetivo declarado: inferencia determinista bit a bit (0-ULP, es decir, logits identicos bit a bit) repetible, verificable mediante digests SHA-256 publicados, junto con una reduccion del espacio de despliegue de 65,25 GB (MXFP4 nativo) a 55,70 GB (-14,6 %) en el motor de servicios propietario N3 de Idemcore. Sin embargo, los pesos publicos en el Hub se distribuyen como `.safetensors` BF16 descomprimidos de 233,66 GB en 73 shards, por lo que esa reduccion de huella no es replicable directamente con el artefacto descargable.

Relevancia actual: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor reconoce que la paridad determinista entre proveedores de GPU (AMD MI300X frente a NVIDIA L40S) esta pendiente de alineacion de kernels. Debe evaluarse con cautela como artefacto de investigacion mas que como release consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (`GptOssForCausalLM`), 36 capas, 128 expertos, top-4 activos |
| Parametros totales | 116.829.156.672 (116,8 B, segun metadatos del Hub) |
| Parametros activos | 5,7 B |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona kernels de attention-sink y YaRN, sin especificar el valor de contexto) |
| Tipos de cuantizacion | No disponible como opcion de inferencia; el repo distribuye BF16 descomprimido. El modelo base de referencia usa MXFP4 nativo (65,25 GB) |
| Idiomas soportados | Ingles (`en`) y multilingue (sin listado de idiomas individuales) |
| Licencia | Apache 2.0 (heredada de `openai/gpt-oss-120b`) |
| Formato de pesos | `.safetensors` BF16, 73 shards, 615 tensores; `config.json` sin `quantization_config`; tokenizer incluido |
| Tarea (pipeline) | text-generation, conversacional |
| Librerias / motores | transformers, vLLM, SGLang (compatibilidad declarada con endpoints) |
| Huella de pesos | 233,66 GB (repo 233,7 GB, BF16 descomprimido) |
| Huella comprimida declarada | 55,70 GB (motor propietario N3, no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura `GptOssForCausalLM` del modelo base: un transformer denso en atencion con capas de mezcla de expertos (128 expertos por capa, rareo top-4 activacion) que da lugar a un modelo de 116,8 B de parametros totales con solo 5,7 B activos por token. Se distribuye en 36 capas. Los metadatos del Hub indican 615 tensores repartidos en 73 shards en BF16 (`bfloat16` en el ejemplo de carga), sin cuantizacion aplicada en el artefacto publico.

No se documentan en la informacion disponible los detalles de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO), ni el proceso QAT concreto empleado por Idemcore. La model card describe trabajo de *proof-of-training* con entrenamiento bit-identico entre proveedores de GPU (AMD MI300X y NVIDIA L40S) y handoff de checkpoints intermedios, construido en AWS EC2 sobre NVIDIA L40S. Las verificaciones de determinismo 0-ULP publicadas se realizaron sobre el motor propietario N3 de Idemcore (ejecucion en AWS, 4 x NVIDIA L40S), no sobre frameworks abiertos; el resultado cross-vendor (MI300X <-> L40S) esta marcado como "in progress", con coincidencia exacta de tokens en 2 de 4 prompts de decode greedy.

## Capacidades

- Generacion de texto conversacional multi-turno y respuesta de preguntas (`text-generation`, `conversational`).
- Razonamiento paso a paso y resolucion de problemas aritmeticos: la propia model card incluye como ejemplo un problema de asignacion de precios ("Solve step by step").
- Razonamiento con etiquetas think (las etiquetas estructurales del modelo base `gpt-oss-120b`), heredando el modo de pensamiento del modelo original.
- Decodificacion greedy determinista: el repositorio prioriza la reproducibilidad exacta en modo `do_sample=False`.
- Multilingue: la etiqueta de idiomas incluye `multilingual` ademas de `en`, sin detalle de idiomas concretos.
- Compatibilidad declarada con vLLM, SGLang y el pipeline de transformers, asi como con endpoints compatibles.
- Soporte de mezcla de expertos con rareo top-4, lo que mantiene un coste de inferencia correspondiente a 5,7 B activos.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes; no deben asumirse.

## Casos de uso

- **Evaluacion reproducible de modelos**: el modelo esta pensado para plataformas de evaluacion y auditoria que necesitan resultados identicos bit a bit entre ejecuciones. Los digests SHA-256 publicados (prefill y decode greedy sobre WikiText-2) permiten comprobar integridad de pesos e inferencia en entornos controlados.
- **Investigacion sobre determinismo en inferencia**: como punto de partida para estudiar tecnicas de inferencia determinista, kernels de atencion y paridad entre proveedores de GPU (por ejemplo, replicar la comparativa MI300X <-> L40S del preprint).
- **Benchmarking de corpus con metricas reproducibles**: el prefill del modelo ha sido evaluado sobre `wikitext-2-raw-v1` (8.160 tokens; secuencia 256); apto para medir perplejidad de otros modelos bajo condiciones fijas y comparar con la referencia 32,3426.
- **Servicio gestionado o lote en AWS**: con despliegue sobre instancias EC2 con NVIDIA L40S, el modelo puede ofrecer generacion de texto de alta calidad con huella efectiva de 5,7 B parametros activos, adecuado para cargas por lotes de evaluacion y generacion offline.
- **Entorno de desarrollo con transformers**: con el ejemplo de carga de la model card (`dtype=torch.bfloat16`, `device_map="auto"`), el modelo puede integrarse en pipelines locales de evaluacion o en pruebas de regresion de prompts con temperatura 0.
- **Pruebas de verificacion criptografica**: el manifiesto `verification_manifest.json` con los SHA-256 de los 73 shards permite validar la integridad del artefacto antes de desplegarlo en produccion.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son de perplejidad sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`, split de validacion, 8.160 tokens, secuencia 256, AWS EC2 con NVIDIA L40S):

| Modelo | Huella comprimida | WikiText-2 PPL (menor es mejor) | Delta frente a MXFP4 nativo |
|---|---:|---:|---:|
| `openai/gpt-oss-120b` (MXFP4 nativo, referencia) | 65,25 GB | 32,5264 | base |
| `idemcore-dev/gpt-oss-120b-Idemcore-QAT` (esta release) | 55,70 GB | 32,3426 | -0,1838 |

Resultados de verificacion de determinismo (3 ejecuciones consecutivas en AWS con 4 x NVIDIA L40S):

| Comprobacion | Estado | SHA-256 |
|---|---|---|
| Prefill WikiText-2 (batch=2, seq=256) | PASS (3/3 identicos) | `c331f61496a654320ac109827974a1c7d9c3c7b71727bfcb6f60d115a3611b1b` |
| Decode greedy prompt 0 (48 pasos, token IDs) | PASS (3/3 identicos) | `b40576daeb8a0610d2ab11367794b8605f2302a720c219e7a3ac8f16f93a48f6` |
| Decode greedy prompt 0 (48 pasos, logits completos) | PASS (3/3 identicos) | `58057ff21d032c530a96e066febf344166fb81615eda7aae33412a79f2d1f7f7` |

Paridad cross-vendor (AMD MI300X <-> NVIDIA L40S): en curso; coincidencia exacta de tokens en 2 de 4 prompts de decode greedy, con paridad bit-exact de logits pendiente de alinear los kernels de attention-sink y YaRN.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto publicado es BF16 (233,66 GB), lo que exige agregacion de VRAM del orden de 234 GB solo para los pesos, mas overhead de activacion. La huella de 55,70 GB corresponde al motor cerrado N3 de Idemcore y no puede obtenerse con el `.safetensors` descargable.
- GPU recomendadas: el autor valida sobre 4 x NVIDIA L40S en AWS EC2; el handoff cross-vendor se prueba frente a AMD MI300X. El modelo base tiene variante MXFP4 de 65,25 GB, que si cabe en configuraciones de 1-2 GPU de 48-80 GB, pero esa variante no es este repositorio.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 de 24 GB, 3090 de 24 GB) con el artefacto BF16 publicado.
- Opciones de despliegue: transformers (ejemplo de carga incluido), vLLM, SGLang, endpoints compatibles. El determinismo 0-ULP verificado depende del motor N3, no de esos motores abiertos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo activa solo 5,7 B parametros por token, mejora estructural frente a un denso de 117 B, pero no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `idemcore-dev/gpt-oss-120b-Idemcore-QAT` | 116,8 B totales / 5,7 B activos (MoE) | No disponible | WikiText-2 PPL 32,3426; determinismo 0-ULP 3/3 en NVIDIA L40S | Apache 2.0 | 0 descargas, 0 likes en el Hub |
| `openai/gpt-oss-120b` (base) | 116,8 B totales / 5,7 B activos (MoE) | No disponible | WikiText-2 PPL 32,5264 en MXFP4; benchmarks amplios no recogidos aqui | Apache 2.0 | Modelo base oficial, ampliamente distribuido |
| `openai/gpt-oss-120b` con MXFP4 nativo | 116,8 B totales / 5,7 B activos (MoE) | No disponible | Huella 65,25 GB, PPL 32,5264 | Apache 2.0 | Formato nativo de referencia |
| Alternativas frontier abiertas de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al ajuste derivado del mismo modelo base: frente a la referencia MXFP4, esta release mejora 0,1838 puntos de PPL en WikiText-2 pero a costa de un artefacto 3,58 veces mayor en descarga (233,66 GB frente a 65,25 GB). No se conocen alternativas comparables revisadas en la informacion proporcionada.

## Limitaciones y advertencias

- **Huella real del artefacto**: los pesos publicados son BF16 descomprimidos (233,66 GB); la ganancia de -14,6 % en huella (55,70 GB) y el determinismo 0-ULP se producen en el motor propietario N3, no en transformers, vLLM o SGLang. No es replicable sin ese motor.
- **Paridad cross-vendor incompleta**: la verificacion MI300X <-> L40S solo coincide en 2 de 4 prompts; la paridad bit-exact de logits sigue pendiente de alinear los kernels de attention-sink y YaRN. No debe asumirse reproducibilidad en hardware no validado.
- **Modelo recien publicado y sin traccion**: 0 descargas y 0 likes en la fecha de consulta; creado y actualizado el mismo dia (2026-12-30). Sin confirmacion independiente de la comunidad.
- **Idiomas**: la model card declara `en` y `multilingual` sin especificar cobertura ni calidad por idioma; el uso en castellano no esta verificado.
- **Contexto**: no se especifica la longitud de contexto; cualquier planificacion de prompts largos sobre este artefacto carece de dato oficial.
- **Benchmarks limitados**: solo hay PPL de WikiText-2 sobre 8.160 tokens; no hay MMLU, HumanEval, GSM8K ni evaluaciones de seguridad. No se pueden inferir capacidades de codigo o matematicas.
- **Riesgo de alucinacion y sesgos**: no documentados de forma especifica; al derivar del modelo base, se heredan los riesgos del original (`gpt-oss-120b`), no evaluados aqui.
- **Licencia y uso**: Apache 2.0 heredada, incluido `USAGE_POLICY` en el repositorio. Conviene revisar ese archivo para usos comerciales concretos.
- **Carga en produccion**: el ejemplo de transformers usa `device_map="auto"` en BF16; con 233,66 GB de pesos, el despliegue requiere agregacion de VRAM o sharding y no es viable en hardware de consumo.
- **Cotejo de integridad**: se recomienda validar los SHA-256 del `verification_manifest.json` antes de servir el modelo, dado que es el principal mecanismo de confianza declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idemcore-dev/gpt-oss-120b-Idemcore-QAT
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Preprint (DOI): https://doi.org/10.5281/zenodo.25773216
- Registro Zenodo: https://zenodo.org/records/25773216
- Verificador y recibos criptograficos (GitHub): https://github.com/idemcore/idemcore-verifier/tree/main/proof-of-training
- Coleccion Idemcore Verifiable 0-ULP Open Weights: https://huggingface.co/collections/idemcore-dev/idemcore-verifiable-0-ulp-open-weights-6b34e152d01a649fa4895d3
- Manifiesto de verificacion (en el repositorio): `./verification_manifest.json`
- Licencia (en el repositorio): `./LICENSE`
- Politica de uso (en el repositorio): `./USAGE_POLICY`
