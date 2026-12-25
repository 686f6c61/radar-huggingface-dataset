# LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Complete

## Resumen

Temple-Tiny-Nanbeige43-3B-Complete es un paquete de publicacion autocontenido de un modelo de lenguaje de 3B derivado de la arquitectura Nanbeige (`NanbeigeForCausalLM`), publicado por el usuario LeonidasTGBU el 25 de diciembre de 2026. El modelo esta pensado para generacion de texto conversacional y se distribuye junto con parches de motor para vLLM, kernels de serving, artefactos cuantizados en un formato propio de 5 trit y modulos auxiliares denominados "engram".

Lo relevante de este lanzamiento no es tanto el modelo base como el ecosistema que lo acompana: parches de serving (`temple_vllm_plugin`), kernels empaquetados, un manifiesto de integridad SHA-256 y unas metricas de evaluacion propias (IFEval y GSM8K) que muestran un rendimiento competitivo en instrucciones y matematica de nivel escolar. No obstante, la informacion publicada es escasa e irregular: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas y las recetas de evaluacion no son lo suficientemente detalladas para reproducir los resultados.

El modelo ocupa 9,4 GB en el Hub en bfloat16 y sus metadatos declaran 4.169.800.704 parametros, una cifra que no concuerda con la capacidad de 3B que sugiere el nombre ni con la muestra de roofline (22 capas, hidden 3072, 48 cabezas de atencion y 8 de KV).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer decoder-only, atencion GQA: 48 cabezas Q, 8 cabezas KV, head_dim 128, 22 capas, hidden 3072) |
| Parametros totales | 4.169.800.704 segun los metadatos del Hub; el nombre del modelo indica 3B, discrepancia sin aclarar |
| Parametros activos | no disponible (el roofline declara 0 expertos, no es MoE) |
| Longitud de contexto | no disponible en la model card; el roofline simula 4096, 32768 y 204800 tokens y el quickstart de vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible; el paquete incluye artefactos propietarios llamados H-Tern de 5 trit (`htern/`, kernel `packed_5trit_kernel.py`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (1 shard, 7,77 GiB, bfloat16) mas artefactos adicionales y parches de motor |

## Arquitectura y entrenamiento

El modelo usa la arquitectura `NanbeigeForCausalLM`, un transformer causal con atencion agrupada por consultas: 48 cabezas de consulta y 8 de clave/valor, `head_dim` de 128, 22 capas y dimension oculta de 3072. No hay mezcla de expertos (0 expertos). El roofline del paquete declara un peso total de 8.339.601.408 bytes en bfloat16, y un coste de KV cache de 180.224 bytes por token.

No se especifica en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo ajuste por RLHF, DPO o instrucciones. El paquete incluye, en cambio, componentes tecnicos propios: un plugin de vLLM (`temple_vllm_plugin`), kernels de serving, un kernel empaquetado de 5 trit, scripts de "engram" (`engram_cartridge_v2.py`, `dual_engram_coadapt.py`) y un fichero de flags (`runa/flags.toml`). Las metricas que acompañan a estos componentes son internas y no comparables con cifras estandar: por ejemplo, el sidecar "engram quad" reporta `passed=True`, `base_nll=4.203332`, `true_engram_nll=3.173664` y `shuffled_hash_nll=3.988919`; el "engram v2 Cuckoo Cartridge" reporta `base_nll=3.406569`, `plugged_nll=0.291208` y `nll_gain=3.115362`. Sin documentacion sobre como se calculan, deben tomarse como senales de validacion del autor y no como evidencia independiente de mejora de calidad.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como `conversational` y `text-generation`.
- Seguimiento de instrucciones: la metrica IFEval incluida en el paquete sugiere capacidad de cumplir restricciones de formato.
- Razonamiento matematico de nivel escolar: GSM8K con `num_fewshot` de 5 y resultados de 0,80 y 0,81 de exactitud.
- Carga con `transformers` mediante `trust_remote_code=True`, lo que implica codigo personalizado en el repositorio.
- Serving con vLLM usando el plugin incluido en el propio paquete.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso explicito, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistente conversacional generico en aplicaciones de chat: el modelo puede usarse para generar respuestas multi-turno con `transformers` o vLLM; su tamano de 9,4 GB en bfloat16 permite desplegarlo en una unica GPU de clase RTX 3090 o superior.
- Razonamiento aritmetico y resolucion de problemas de palabra: el resultado de GSM8K (0,8036 con extraccion estricta) lo hace util para aplicaciones educativas de matematicas de primaria y secundaria que requieran respuestas justificadas paso a paso.
- Cumplimiento de instrucciones de formato en pipelines automatizados: el resultado de IFEval prompt-level strict (0,5102) es indicativo para tareas de extraccion estructurada o de seguimiento de plantillas cuando se necesita un modelo pequeno con bajo coste de inferencia.
- Servicio de inferencia con vLLM: el paquete incluye `temple_vllm_plugin`, que permite levantar un endpoint compatible con la API de vLLM usando `--max-model-len 16384`, apropiado para prototipos y entornos de investigacion en los que se quiera evaluar integracion con el stack de serving.
- Investigacion sobre cuantizacion empaquetada: los artefactos H-Tern de 5 trit y el kernel `packed_5trit_kernel.py` permiten experimentar con cuantizacion de baja precision no estandar (5 trit) sobre un modelo de 3B ya empaquetado.
- Reproducibilidad y verificacion de artefactos: el fichero `SHA256SUMS.txt` hace que el paquete sea adecuado como caso de estudio para pipelines de auditoria de integridad de modelos y verificacion criptografica previa al despliegue.
- Evaluacion de tecnicas de memoria externa: los modulos "engram" con valores de perplejidad reportados permiten experimentar con tecnicas de memoria o recuperacion externa acopladas al modelo en un entorno controlado.

## Benchmarks y rendimiento

El unico dato de benchmarks publicado en la informacion disponible es la "Verified Evaluation Receipt" incluida en el paquete, con los siguientes valores:

| Benchmark | Metrica | Valor | Error estandar |
|---|---|---|---|
| IFEval | prompt_level_strict_acc | 0,5102 | 0,0215 |
| IFEval | inst_level_strict_acc | 0,5983 | no disponible |
| IFEval | prompt_level_loose_acc | 0,5434 | 0,0214 |
| IFEval | inst_level_loose_acc | 0,6307 | no disponible |
| GSM8K | exact_match strict-match | 0,8036 | 0,0109 |
| GSM8K | exact_match flexible-extract | 0,8089 | 0,0108 |

Numero de muestras: 541 en IFEval y 1319 en GSM8K (este ultimo con `num_fewshot` de 5). No se han publicado resultados comparables para MMLU, HumanEval, MMLU-Pro, ARC ni otros benchmarks en la informacion disponible, ni se han facilitado cifras de modelos similares para contrastar. Las metricas de perplejidad de los modulos "engram" son internas del autor y no siguen un protocolo publico comparable.

El "Serving / P4 Roofline Receipt" del paquete aporta cotas teoricas de rendimiento (no medidas reales, ya que `measured_over_ceiling` esta vacio):

| Contexto (tokens) | KV cache (bytes) | Techo tps en RTX 3090 | Techo tps en DDR5 | Techo tps en DDR4 |
|---|---|---|---|---|
| 4096 | 738.197.504 | 103,1 | 9,87 | 5,64 |
| 32768 | 5.905.580.032 | 65,7 | 6,29 | 3,59 |
| 204800 | 36.909.875.200 | 20,7 | 1,98 | 1,13 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan 8,34 GB (8,49 GB de KV cache adicionales a 4096 tokens y 5,90 GB a 32768 tokens). En la practica, una carga completa en bfloat16 con `device_map="auto"` necesita del orden de 12 a 20 GB de VRAM segun el contexto.
- GPU recomendadas: una A100 40 GB, H100 80 GB o L40S para produccion; una RTX 3090 24 GB o RTX 4090 24 GB son suficientes para inferencia a contextos moderados segun la propia tabla de roofline del paquete.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090). En tarjetas de 16 GB (RTX 4060 Ti, RTX 4080 laptop) seria necesario cuantizar o recortar el contexto.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), vLLM mediante el plugin incluido en `engine_patches/temple_vllm_plugin`, y los kernels propios de serving del paquete. No se incluyen ni documentan recetas de llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput estimados: no hay medidas reales publicadas. El roofline ofrece techos teoricos de 103,1 tps a 4096 tokens y 65,7 tps a 32768 tokens en RTX 3090 (lectura de pesos y KV cache), sin que se haya publicado la cifra medida para comparar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Nanbeige43-3B-Complete | 4.169.800.704 segun metadatos; 3B segun nombre (discrepancia) | no disponible (simulados 4k/32k/204k) | IFEval strict 0,5102; GSM8K strict 0,8036 | no disponible | Hugging Face (LeonidasTGBU), 0 descargas |
| Modelos Nanbeige 3B base | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos densos de 3B (categoria general) | ~3B | no disponible | no disponible | no disponible | no disponible |

No se ha encontrado en la informacion proporcionada una comparativa con modelos concretos de la misma familia (Nanbeige) ni con alternativas de 3B de otros desarrolladores; los resultados de busqueda web recuperados no son relevantes para esta ficha. Por tanto, la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Inconsistencia en el numero de parametros: los metadatos del Hub declaran 4.169.800.704 parametros, mientras que el nombre del modelo indica 3B. El roofline (22 capas, hidden 3072, 48 cabezas Q, 8 KV) es coherente con un modelo en el entorno de 3B, no de 4B. Conviene verificar antes de elegir hardware.
- Licencia no disponible: no se puede asumir uso comercial libre; el paquete no incluye licencia explicita ni condiciones de redistribucion.
- Idiomas no declarados: no hay documentacion sobre el idioma o idiomas de entrenamiento, lo que hace inseguro su uso en produccion en castellano u otros idiomas sin evaluacion previa.
- Requiere codigo remoto: la carga exige `trust_remote_code=True`; el repositorio incluye scripts (kernel de 5 trit, `engram_cartridge_v2.py`, `dual_engram_coadapt.py`, `runa_flags.py`) cuyo contenido no esta auditado en la model card y que se ejecutarian en el entorno del usuario.
- Métricas de autor no reproducibles: los valores de IFEval y GSM8K provienen de un "evaluation receipt" del propio autor sin receta de evaluacion completa (el JSON de configuracion esta truncado en la model card). El IFEval strict prompt-level de 0,5102 es moderado y puede no satisfacer requisitos de produccion.
- Las metricas de perplejidad de los modulos "engram" (base_nll y plugged_nll) no son comparables con cifras publicas y no demuestran mejora generalizable.
- El roofline no contiene mediciones reales (`measured_over_ceiling` vacio): los techos en DDR4 y DDR5 son teoricos y el rendimiento real en CPU sera sensiblemente inferior.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre datos de entrenamiento, filtrado, alineacion o evaluaciones de seguridad; no se puede descartar ninguno de estos riesgos.
- Metadatos de uso nulos: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; no hay evidencia de uso en produccion.
- Riesgo de cuantizacion H-Tern: el formato de 5 trit es propietario y no es compatible con herramientas estandar (llama.cpp, GGUF, AWQ, GPTQ). Solo funciona con los kernels incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Complete
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos relacionadas. Los resultados de busqueda web recuperados (una guia sobre endorsements de LinkedIn) no son relevantes para este modelo.
