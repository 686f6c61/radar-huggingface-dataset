# LogicBombaklot/NemoChonk-Flash-422B-A24B-PIMP-Q-RCO-140GB-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-PIMP-Q-RCO (140GB GGUF) es una cuantizacion GGUF de gran tamano del checkpoint oficial `mistralai/NemoChonk-Flash-422B-A24B-Preview`, desarrollado por Mistral AI junto con NVIDIA. El modelo original es un hibrido entre bloques de atencion lineal SSM (Gated DeltaProduct / GDN) y capas Sparse Multi-Query Attention, con arquitectura MoE latente de 512 expertos (10 activos mas 1 experto compartido) y un bloque de decodificacion especulativa Multi-Token Prediction (MTP) integrado de 11,5B parametros en formato MXFP4.

La aportacion de esta release, firmada por LogicBombaklot, es la compresion del checkpoint oficial de 254,9 GB (MXFP4 + BF16 + MTP) hasta 139,38 GB (129,81 GiB) en un unico GGUF de 5 shards compatible con `llama.cpp`, manteniendo el 100% de los 512 expertos enrutados y el bloque MTP bit-exacto. La reduccion, de 1,83x, permite ejecutar un modelo de 433,8B parametros totales y 24B activos (2,57 bpw) dentro de un sobre de memoria de 192 GB junto con una cache KV de 160k tokens.

El modelo esta orientado a razonamiento, generacion de codigo, matematicas de nivel avanzado y contexto largo nativo de hasta 1M tokens. La release incluye la plantilla Tekken de chat y una calibracion de eficiencia de razonamiento (`reasoning_effort` low/high/max) sin necesidad de sidecar externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida SSM + Sparse MQA + MoE latente (52 capas troncal + bloque MTP inline) |
| Parametros totales | 433.775.134.547 (433,78B: 422,2B troncal + 11,5B MTP) |
| Parametros activos | 24B (10 expertos enrutados + 1 compartido ReLU², `moe_latent_size = 1536`) |
| Longitud de contexto | 1M nativo (atención sparse con Lightning Indexer, `top_k = 2048`) |
| Tipos de cuantizacion | PIMP-Q-RCO a 2,57 bpw (troncal 2,52 bpw + bloque MTP MXFP4 bit-exacto) |
| Idiomas soportados | en, fr, de, es, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (campo Hub: `other`) |
| Formato de pesos | GGUF (5 shards, 139,4 GB repositorio) |

## Arquitectura y entrenamiento

El modelo base procede de Mistral AI y NVIDIA. Su troncal de 52 capas combina 40 grupos de bloques Gated DeltaProduct (GDN/GDP) con atencion lineal SSM, capas de Sparse Multi-Query Attention con Lightning Indexer (`top_k = 2048`) y conexiones residuales anchas de 3 flujos (wide-residual hyper-connections). La parte MoE usa 512 expertos latentes con 10 activos y uno compartido con activacion ReLU², sobre un espacio latente de 1536 dimensiones. La decodificacion MTP integrada actua como cabecera especulativa de 3 tokens.

Esta release es exclusivamente una cuantizacion: no se ha reentrenado. La metodologia PIMP-Q-RCO comprime el checkpoint oficial MXFP4/BF16 conservando el bloque MTP en MXFP4 bit-exacto (6,28 GB, con tasa de aceptacion declarada del 45-83%) y fusionando la plantilla Tekken de chat y la calibracion de esfuerzo de razonamiento. La validacion del autor, en un split disjunto de prosa tecnica y codigo (12x512 = 6.132 predicciones), reporta perplejidad 5,6145 frente a 5,3903 del profesor oficial (+4,16%, retencion del 96,01%) y un Top-1 match del 88,33%.

## Capacidades

- Generacion de texto conversacional y de razonamiento multi-paso con modo de esfuerzo configurable (`reasoning_effort` low/high/max).
- Generacion ejecutable de codigo (HumanEval 98,78% segun el autor) y resolucion de matematicas avanzadas (MATH-500 99,00%).
- Razonamiento cientifico de nivel doctorado (GPQA Diamond 84,34% en `effort=low`, hasta 91,92% combinado con esfuerzos superiores).
- Recuperacion en contexto largo: NIAH 5/5 a 92,7k tokens, con ventana nativa de 1M tokens.
- Multilingue en 6 idiomas: ingles, frances, aleman, espanol, chino y japones.
- Decodificacion especulativa integrada (bloque MTP inline) sin sidecar externo.
- Compatible con `llama.cpp` y con endpoints compatibles con la API de chat; plantilla Tekken nativa.
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el 98,78% en HumanEval y el soporte `llama.cpp` permiten integrar el modelo en pipelines de revision o generacion de parches, aunque su tamano exige servidores con memoria de ~140-160 GB.
- Asistente de investigacion en matematicas y ciencias: MATH-500 99,00% y GPQA Diamond >84% lo habilitan para resolucion de problemas tecnicos donde se justifica un coste de inferencia elevado.
- Analisis de repositorios y documentos largos: con 1M de contexto nativo y NIAH validado hasta 92,7k tokens, es adecuado para resumir bases de codigo extensas o expedientes tecnicos.
- Atencion al cliente en 6 idiomas: cobertura de en, fr, de, es, zh y ja con dialogo multi-turno soportado por la plantilla Tekken nativa.
- Servidor de inferencia autoalojado con MTP: el bloque MTP inline acelera la generacion (aceptacion declarada 45-83%) sin desplegar un draft model aparte, util en entornos con GPU de 192 GB o en configuracion dual-GPU.
- Evaluacion de cuantizaciones y del efecto de `reasoning_effort`: la release documenta los resultados con `low/high/max`, lo que la hace util como banco de pruebas para calibrar presupuestos de razonamiento y comparar coste frente a calidad.
- Despliegue en entornos con memoria limitada al sobre de 192 GB: al ocupar 139,38 GB de pesos, caben pesos y cache KV de 160k tokens en una unica maquina, evitando sharding multi-nodo.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor (evaluacion con `llama.cpp` b13523, MTP inline 3-tokens, `temperature = 1.0`, `top_p = 1.0`, `top_k = 0`, `min_p = 0.005`, `max_tokens = 32768`, `reasoning_effort = "low"`, 0 truncamientos en 862 tareas):

| Suite | Protocolo | Resultado PIMP-Q-RCO | Referencia nativa 255 GB |
|---|---|---|---|
| HumanEval | 164/164 problemas | 162/164 (98,78%) | ~98,2% |
| MATH-500 | 500/500 problemas | 495/500 (99,00%) | no disponible |
| GPQA Diamond | 198/198 preguntas PhD STEM | 167/198 (84,34%) en `low` | ~88,4% en `max` |
| NIAH contexto largo | 5 passkeys, 749-92.736 tokens | 5/5 (100,0%) | no disponible |
| WikiText-2 PPL | `80 x 512` chunks, `-fa on` | 5,4661 ± 0,0878 | no disponible |
| Escalada `low → high / max` | 38 items fallidos en `low` | HumanEval 2/2, MATH-500 5/5, GPQA Diamond +12 (`high`) / +15 (`high ∪ max`) → 90,40% / 91,92% | no disponible |

La model card no detalla todas las combinaciones de parametros de la escalada; los valores referenciados son los consolidados explicados en la propia ficha.

## Requisitos de hardware

- VRAM/minimo de memoria para inferencia: 139,38 GB de pesos (129,81 GiB) mas cache KV; el autor indica que encaja en un sobre de 192 GB con cache de 160k tokens.
- Configuracion probada por el autor: servidor dual-GPU con `llama.cpp` b13523.
- GPUs recomendadas: no se especifican modelos concretos en la informacion disponible; por memoria, solo configuraciones de 192 GB o superior (multi-GPU de centros de datos o plataformas con memoria unificada de ese nivel) resultan viables.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en ninguna GPU de consumo estandar; no es viable a 2,57 bpw en hardware domestico actual.
- Opciones de despliegue: `llama.cpp` (validado por el autor, 5 shards GGUF, flag `-fa on`), endpoints compatibles con API de chat. No se documenta soporte de vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo reporta tasas de aceptacion MTP (44,9-67,7% segun suite) y tokens medios de salida por suite (352 en HumanEval, 408 en MATH-500, 1.197 en GPQA Diamond).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-PIMP-Q-RCO (este) | 433,78B totales / 24B activos | 1M nativo | HumanEval 98,78%, MATH-500 99,00%, GPQA Diamond 84,34% (low) | mistral-5-ecosystem-open-weight-license | GGUF 2,57 bpw, 139,38 GB |
| NemoChonk-Flash-422B-A24B-Preview (oficial MXFP4) | 433,78B totales / 24B activos | 1M nativo | Referencia del profesor; perplejidad 5,3903 | mistral-5-ecosystem-open-weight-license | MXFP4/BF16 + MTP, 254,9 GB |
| GGUF IQ2_XS de referencia | 422,2B (sin MTP) | no disponible | no disponible | no disponible | GGUF 2,62 bpw, 138,2 GB |

Otros modelos comparables de la misma categoria (hibridos SSM/MoE de cientos de miles de millones de parametros con licencia abierta) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros: la perplejidad aumenta un 4,16% frente al profesor oficial y el Top-1 exact match baja al 88,33%, por lo que puede degradar tareas de baja tolerancia al error.
- La licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub) impone condiciones propias distintas de las licencias permisivas habituales; es necesario revisar los terminos antes de cualquier uso comercial.
- El modelo ocupa 139,38 GB y no es ejecutable en hardware de consumo; los casos de uso en produccion requieren infraestructura de 192 GB o superior.
- Las capacidades de tool calling y de agentes no se detallan explicitamente en la informacion disponible; los benchmarks publicados se limitan a texto, codigo, matematicas y contexto largo.
- El soporte de `reasoning_effort` y el comportamiento MTP dependen de `llama.cpp` b13523 o versiones compatibles; en otros runners puede no explotarse el bloque MTP inline y degradar el rendimiento.
- Riesgo de alucinacion propio de los modelos de razonamiento grandes en preguntas abiertas; los resultados GPQA en modo `low` (84,34%) quedan por debajo de la referencia oficial en modo `max` (~88,4%).
- El autor reporta auditorias manuales (42 discrepancias de regex en MATH-500, 37 cosmeticas y 5 errores reales), lo que conviene tener presente al leer los porcentajes publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LogicBombaklot/NemoChonk-Flash-422B-A24B-PIMP-Q-RCO-140GB-GGUF
- Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview (referencia en metadatos del Hub; sin URL explicita en la informacion proporcionada)
- Paper referenciado en tags: arxiv:2605.00649 (sin URL directa en la informacion proporcionada)
- Repositorio y documentacion de llama.cpp (mencionado como entorno de ejecucion): no disponible como enlace en la informacion proporcionada
