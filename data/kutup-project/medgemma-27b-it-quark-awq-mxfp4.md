# kutup-project/medgemma-27b-it-Quark-AWQ-MXFP4

## Resumen

medgemma-27b-it-Quark-AWQ-MXFP4 es una version cuantizada del modelo multimodal medico google/medgemma-27b-it, publicada por kutup-project. Se trata de un checkpoint derivado que aplica cuantizacion de 4 bits con el formato OCP MXFP4 combinado con AWQ, generado con AMD Quark. El objetivo es reducir el tamano del checkpoint en BF16 (52 GB) hasta unos 17 GB para que quepa en una unica GPU de 32 GB, como la AMD Radeon AI PRO R9700, dejando margen amplio para cache KV.

El modelo hereda la arquitectura Gemma 3 multimodal de 27.000 millones de parametros del modelo base: torre de vision SigLIP mas un modelo de lenguaje denso de 62 capas con proyecciones de atencion y MLP. El checkpoint mantiene en BF16 exacto la vision tower, el proyector multimodal, los embeddings, las normas y el lm_head, y cuantiza a MXFP4 las 434 capas lineales del bloque de lenguaje. Su relevancia ahora radica en que permite desplegar un modelo medico multimodal de gran tamano en hardware RDNA4 (gfx1201) con kernels nativos MXFP4, algo que antes exigia mas memoria o precision menor.

La ficha se centra en las caracteristicas del checkpoint cuantizado, su metodo de cuantizacion, el rendimiento medido en R9700 y las restricciones de licencia heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3): torre de vision SigLIP + modelo de lenguaje denso de 62 capas |
| Parametros totales | 27B (heredados del modelo base google/medgemma-27b-it; tamano exacto del checkpoint cuantizado no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 131.072 tokens en 2x R9700 (TP=2); hasta 32.768 tokens en 1x R9700 (TP=1), segun la configuracion de despliegue |
| Tipos de cuantizacion | MXFP4 (4 bits, per_group, group_size=32, scale_format e8m0) + AWQ con calibracion MLP-only; BF16 para vision tower, proyector, embeddings, normas y lm_head |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (terminos de uso de Google Health AI Developer Foundations) |
| Formato de pesos | safetensors (1.681 tensores, 16,67 GiB cargados en vLLM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base google/medgemma-27b-it, que combina una torre de vision SigLIP (164 modulos) con un modelo de lenguaje Gemma 3 de 62 capas. Todos los modulos `self_attn.{q_proj, k_proj, v_proj, o_proj}` y `mlp.{gate_proj, up_proj, down_proj}` se cuantizan a MXFP4, sumando 434 capas lineales cuantizadas. El checkpoint mantiene en BF16 exacto 813 tensores: la torre de vision, el proyector multimodal, los embeddings de tokens, las normas y el lm_head, con exclusiones configuradas como `["re:.*vision_tower.*", "re:.*multi_modal_projector.*", "re:.*lm_head$"]`.

La cuantizacion se realizo con AMD Quark aplicando AWQ con suavizado restringido al MLP (`pre_feedforward_layernorm -> [gate_proj, up_proj]` y `up_proj -> down_proj`), evitando deformar las escalas de las proyecciones de atencion con QK-norm (q_norm/k_norm) de Gemma 3. La calibracion uso 128 x 512 tokens de pileval y activaciones dinamicas por grupo. No se indica en la documentacion disponible si el modelo base se entreno con RLHF o DPO, ni detalles sobre el dataset de pretraining; esos datos corresponden al modelo original de Google y no aparecen en la model card de la cuantizacion.

## Capacidades

- Generacion de texto y conversacion en formato instruct (sufijo `-it` del modelo base).
- Entrada de imagen y texto (pipeline `image-text-to-text`), con torre de vision SigLIP conservada en BF16.
- Razonamiento medico y respuesta a consultas sobre contenido clinico mediante el modelo base MedGemma.
- Capacidad de procesar contexto largo: hasta 131.072 tokens con TP=2 y prefix caching habilitado.
- Servible a traves de vLLM con `--enable-prefix-caching` y batching (`--max-num-seqs 8`), lo que permite concurrencia de multiples flujos.
- Soporte de procesamiento de imagenes verificado (marcado como PASS en la tabla de rendimiento del autor).
- No se documentan en la model card capacidades de tool calling, function calling ni agentes multi-paso para el modelo base en la informacion disponible.

## Casos de uso

- Asistencia a profesionales sanitarios en consultas documentales: el modelo puede analizar imagenes medicas acompanadas de preguntas textuales y generar descripciones detalladas, aprovechando la torre SigLIP para vision y la ventana de hasta 131K tokens para incorporar historiales extensos.
- Analisis de informes radiologicos con contexto acumulado: en un servidor con 2x R9700 se pueden mantener conversaciones multi-turno sobre series de imagenes con un pool de cache KV de 232.700 tokens, reduciendo el coste de recomputar prefijos.
- Sistemas de soporte a laboratorios y revision de resultados: el modelo puede integrarse en un servidor vLLM con endpoint compatible con text-generation-inference y despachar consultas medical-texto con batching de hasta 8 flujos concurrentes (275,6 tok/s medidos en 2x R9700).
- Prototipado en estaciones de trabajo con una unica GPU RDNA4 de 32 GB: el formato de 8,53 GiB por GPU en TP=2 o 16,67 GiB en TP=1 permite investigar tecnicas de cuantizacion MXFP4 sin necesidad de centros de datos.
- Investigacion sobre eficiencia de cuantizacion: el checkpoint sirve como referencia para evaluar el impacto de MXFP4+AWQ en modelos multimodales medicos, comparando calidad con el modelo base en BF16.
- Despliegue on-premise en entornos sanitarios con requisitos de privacidad: los datos no salen de la infraestructura local, y el uso de vLLM con cache KV en BF16 evita degradar la atencion mientras se reduce el coste de memoria de los pesos.
- Evaluacion de pipelines de inferencia en hardware AMD: sirve como caso de prueba para kernels `radiance_mxfp4_fp8.so` y el stack kutup-inference sobre gfx1201.

## Benchmarks y rendimiento

Resultados medidos por el autor en AMD Radeon AI PRO R9700 (`gfx1201`) con kutup-inference:

| Hardware | Pesos por GPU | Contexto | Pool KV | Prefill en frio (8,2K) | TTFT con cache | Decodificacion (1 flujo) | 8 flujos concurrentes | Entrada de imagen |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| 2x R9700 (TP=2) | 8,53 GiB | 131.072 | 232.700 tok (16,7 GiB/GPU) | 2.944 tok/s (2,78 s) | 0,07 s | 36,7 tok/s (10x frente a stock) | 275,6 tok/s (34,5/flujo, 95 ms TTFT) | PASS |
| 1x R9700 (TP=1) | 16,67 GiB | 32.768 | 43.722 tok (9,86 GiB) | 2.226 tok/s (3,68 s) | 0,13 s | 17,4 tok/s (4,75x frente a stock) | No disponible | PASS |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este checkpoint cuantizado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,67 GiB para pesos en una unica GPU (TP=1) o 8,53 GiB por GPU con TP=2, segun datos del autor. El pool KV ocupa 9,86 GiB en TP=1 (contexto 32.768) y 16,7 GiB por GPU en TP=2 (contexto 131.072).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201) con soporte nativo de MXFP4; una R9700 basta para 32K de contexto y dos para 128K.
- GPU de consumo: el checkpoint prioriza hardware RDNA4; no se han documentado pruebas en RTX 4090 u otras GPU consumer dentro de la informacion disponible.
- Opciones de despliegue: vLLM v0.36.0 con overlay ROCm del proyecto kutup-inference (`ghcr.io/kutup-project/kutup-inference-rocm:v0.36.0-gfx1201`), con `--tensor-parallel-size`, `--enable-prefix-caching` y `--kv-cache-dtype auto`. Compatibilidad con text-generation-inference por endpoint; no se documenta despliegue con llama.cpp u Ollama.
- Rendimiento esperado: 36,7 tok/s en decodificacion de un flujo (TP=2) o 17,4 tok/s (TP=1); 275,6 tok/s agregados con 8 flujos concurrentes; 2.944 tok/s de prefill en frio para 8,2K en TP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kutup-project/medgemma-27b-it-Quark-AWQ-MXFP4 | 27B (dense, cuantizado MXFP4) | Hasta 131.072 (TP=2) | safetensors, MXFP4+AWQ | health-ai-developer-foundations | Hugging Face (75 descargas, 2 likes en la fecha de la ficha) |
| google/medgemma-27b-it (modelo base) | 27B | No disponible en esta ficha; segun configuracion | BF16, 52 GB | health-ai-developer-foundations | Hugging Face |
| Otros modelos medicos multimodales cuantizados | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es frente al modelo base google/medgemma-27b-it en BF16: el checkpoint de kutup-project reduce de 52 GB a 17 GB (16,67 GiB en vLLM), lo que pasa de requerir mas de 64 GB de VRAM a caber en una sola GPU de 32 GB. No se dispone de datos de evaluacion de calidad diferencial frente al base en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que MedGemma no debe usarse directamente para diagnostico clinico ni atencion al paciente sin validacion clinica independiente.
- La licencia health-ai-developer-foundations impone terminos de uso propios de Google para aplicaciones sanitarias; cualquier uso comercial requiere revisar las condiciones.
- Al ser un checkpoint cuantizado a 4 bits, puede introducir degradacion en tareas de razonamiento medico, especialmente en dominios sensibles; no se han publicado evaluaciones de calidad en esta ficha.
- La cuantizacion esta optimizada para kernels ROCm/RDNA4; el uso en otras plataformas no esta documentado.
- El modelo base no tiene idiomas documentados en la informacion disponible; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion inherente a modelos de lenguaje, agravado en contexto sanitario.
- La model card no documenta sesgos conocidos del modelo base ni del checkpoint.
- El reparto de parametros activos no aplica (modelo denso), pero el rendimiento en TP=1 cae a 17,4 tok/s, lo que puede ser insuficiente para produccion interactiva.
- El checkpoint se ha actualizado recientemente (30 de diciembre de 2026) y cuenta con pocas descargas, por lo que su validacion en comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/medgemma-27b-it-Quark-AWQ-MXFP4
- Modelo base: https://huggingface.co/google/medgemma-27b-it
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio inferencia: https://github.com/kutup-project/kutup-inference
- Recetas de despliegue: https://inference.kutup.dev/recipes/medgemma-27b-it-mxfp4/
- Imagen Docker: ghcr.io/kutup-project/kutup-inference-rocm:v0.36.0-gfx1201
