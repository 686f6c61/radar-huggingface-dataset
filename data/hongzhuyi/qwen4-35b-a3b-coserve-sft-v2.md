# hongzhuyi/Qwen4-35B-A3B-CoServe-SFT-V2

## Resumen

Qwen4-35B-A3B-CoServe-SFT-V2 es un checkpoint fusionado en BF16 del modelo base Qwen4-35B-A3B, ajustado mediante SFT por el usuario hongzhuyi para tareas de ingenieria CAD/CAE 3D agentica con el SDK CadFlow. El modelo parte de una arquitectura MoE de tipo `Qwen4MoeForConditionalGeneration` con 35.000 millones de parametros totales y 3.000 millones activos, atencion hibrida lineal/QSA, embeddings PLE de n-gramas y una cabeza MTP NEXTN para decodificacion especulativa.

El ajuste se realizo con `ms-swift` (FSDP2 y 8-way sequence parallelism, `max_length=524288` en `bfloat16`) mediante LoRA de rango 64 y alpha 128 sobre todas las capas lineales del modelo de lenguaje, manteniendo congelados el vision tower y el aligner. Los datos son trayectorias de agente CoServe CadFlow, de turno unico y multi-turno, con contexto de hasta 512K tokens y cadena de pensamiento completa preservada. El checkpoint publicado corresponde a `checkpoint-152`, fusionado sobre el base con todos los tensores `mtp.*` intactos.

Su relevancia radica en que aborda un nicho poco cubierto: generacion y modificacion parametrica de CAD 3D de extremo a extremo mediante tool calling, con verificacion geometrica y recuperacion de errores. La licencia Apache 2.0 y el formato safetensors BF16 completo (113,7 GB en 33 shards) facilitan el despliegue directo con SGLang o Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (MoE con atencion hibrida lineal/QSA, embeddings PLE de n-gramas y cabeza MTP NEXTN) |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (la model card declara 35B totales) |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | Hasta 524.288 tokens en entrenamiento; 262.144 configurados en el ejemplo de despliegue con SGLang |
| Tipos de cuantizacion | No disponible (solo se publica checkpoint fusionado en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16, 33 shards, repo de 113,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parametros totales y 3B activos, combinando atencion lineal con atencion QSA, embeddings PLE de n-gramas y una cabeza de prediccion multi-token (NEXTN MTP) que se conserva para decodificacion especulativa. El pipeline es `image-text-to-text`, con vision tower y aligner presentes pero congelados durante el ajuste.

El entrenamiento se ejecuto con `ms-swift` usando FSDP2 y 8-way sequence parallelism, `max_length=524288` y `bfloat16`. Se aplico LoRA con `r=64`, `alpha=128` y `all-linear` sobre el modelo de lenguaje, y los adaptadores se fusionaron en el checkpoint `checkpoint-152`. Los datos consisten en trayectorias de agente CoServe CadFlow depuradas, tanto de turno unico como multi-turno, con contexto de hasta 512K tokens y cadena de pensamiento completa. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Modelado CAD 3D parametrico de extremo a extremo y modificacion de geometrias mediante el SDK Python CadFlow (`cadflow`).
- Inspeccion multi-turno de B-Rep y ficheros STEP, con verificacion geometrica automatica, recuperacion de errores y exportacion de entregables (STEP, GLB, STL, DXF, planos e informes de ingenieria).
- Razonamiento nativo mediante etiquetas think y tool calling estructurado.
- Soporte de agentes y razonamiento multi-paso, con parser de tool calls y de razonamiento especificos (`qwen4`) en SGLang.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`), aunque el vision tower permanece congelado.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa mediante cabeza NEXTN MTP preservada del modelo base.

## Casos de uso

- Generacion de piezas CAD parametricas: el modelo recibe una descripcion textual o un plano y produce codigo CadFlow que genera el solido, aprovechando su contexto de hasta 512K tokens para mantener el estado del proyecto en conversaciones largas.
- Modificacion iterativa de modelos existentes: inspecciona un STEP o B-Rep, identifica caracteristicas geometricas y aplica cambios parametricos con verificacion posterior de validez del solido.
- Automatizacion de pipelines de diseno mecanico: integrado como agente en un flujo que exporta STEP, GLB, STL o DXF y genera planos e informes tecnicos sin intervencion manual.
- Asistente de ingenieria CAE: razona sobre geometrias complejas, detecta errores de construccion y propone correcciones antes de lanzar simulaciones.
- Verificacion geometrica automatica: el modelo comprueba solidos validos, calcula IoU volumetrico y recupera errores en tareas de ensamblaje multi-parte.
- Prototipado rapido en entornos de fabricacion: genera variantes de diseno a partir de requisitos en lenguaje natural y exporta formatos listos para impresion 3D o mecanizado.
- Agente de soporte a desarrolladores CAD: responde consultas sobre la API CadFlow y genera scripts de automatizacion con tool calling estructurado.

## Benchmarks y rendimiento

Evaluacion en el benchmark CoServe de 552 tareas CAD (rollout agentico de extremo a extremo):

| Modelo | Tareas | Valid Solid Rate | Mean 3D Vol IoU | IoU >= 0.90 | IoU >= 0.99 |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (Base BF16) | 552 | 95,1% | 45,5% | 137 | 88 |
| Qwen4-35B-A3B-CoServe-SFT-V2 | 552 | 96,9% | 47,2% | 152 | 90 |

Evaluacion en CoServe Delivery-v3, holdout de 200 tareas (`n=189` comunmente evaluadas):

| Modelo | Completion (`rc=0`) | Valid Solid Rate | Multi-Part Valid Solid (`n=45`) | Mean 3D Vol IoU | Mean BBox IoU |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (Base BF16) | 198 / 200 | 93,1% | 91,1% | 63,4% | 72,7% |
| Qwen4-35B-A3B-CoServe-SFT-V2 | 200 / 200 | 96,8% | 97,8% | 60,8% | 71,3% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos, por lo que se requiere un minimo de 2 GPU de 80 GB (por ejemplo, 2x A100 80GB o 2x H100 80GB) con tensor parallelism 2, tal como indica el ejemplo de despliegue con `--tp-size 2`.
- GPU recomendadas: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU equivalentes. No cabe en GPU de consumo en BF16.
- Opciones de cuantizacion para reducir VRAM: no se publican versiones cuantizadas; seria necesario generar GGUF o AWQ/GPTQ a partir del checkpoint BF16.
- Despliegue recomendado: SGLang con `--trust-remote-code`, `--context-length 262144`, `--qsa-indexer-dtype fp8_e4m3`, backends FlashInfer para prefill y decode de atencion lineal, Triton para verify, `--mamba-ssm-dtype bfloat16` y decodificacion especulativa NEXTN (`--speculative-num-steps 3`, `--speculative-eagle-topk 1`, `--speculative-num-draft-tokens 4`).
- Tambien compatible con Transformers segun los metadatos del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CAD (CoServe 552) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CoServe-SFT-V2 | 35B totales / 3B activos | Hasta 524K en entrenamiento, 262K en despliegue | Valid Solid 96,9%, IoU 47,2% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (Base BF16) | 35B totales / 3B activos | Igual que el ajustado | Valid Solid 95,1%, IoU 45,5% | Apache 2.0 | Hugging Face |
| Otros modelos CAD agenticos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo en ingles y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo CadFlow invalido o geometrias inconsistentes; la model card recomienda usar skills de CadFlow y espacios de proyecto aislados para mitigar errores en cadenas multi-turno.
- Limitaciones de contexto: el contexto de entrenamiento es de hasta 512K tokens, pero el despliegue recomendado limita a 262.144 tokens; superar ese limite puede producir degradacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros deben verificarse por separado.
- Caveats para produccion: el checkpoint es un ajuste SFT sobre un modelo base con vision tower congelado, por lo que las capacidades visuales no se han reforzado; el modelo esta especializado en CAD y puede rendir peor en tareas generales que el base. El repo ocupa 113,7 GB y requiere hardware de gama alta para inferencia en BF16.
- El numero de parametros declarado en la model card (35B) no coincide con los metadatos del Hub (56,8B), lo que conviene verificar antes de dimensionar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hongzhuyi/Qwen4-35B-A3B-CoServe-SFT-V2
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
