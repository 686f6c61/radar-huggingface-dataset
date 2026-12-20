# Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked

## Resumen

NemoChonk-Flash-422B-A24B-Derisked es un ajuste fino (finetune) del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, desarrollado por Blackfrost-Research. Se trata de un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con 422 000 millones de parametros totales y 24 000 millones activos por token, construido sobre la arquitectura Mistral 5 (MistralLarge5ForConditionalGeneration) de Mistral AI y NVIDIA. Combina un tronco en BF16 nativo con expertos enrutados en MXFP4, un codificador de vision Pixtral y prediccion multi-token (MTP) de 3 tokens.

El modelo resuelve un problema concreto: los modelos fronterizos de razonamiento suelen rechazar de forma espuria consultas legitimas de seguridad (investigacion de vulnerabilidades, ingenieria inversa, analisis de malware, red-teaming autorizado) cuando detectan terminologia de doble uso. Blackfrost-Research aplica una tecnica propia llamada Curvature-Weighted Domain Weight Modification (DWM), que edita unicamente 80 de los 77 432 tensores del modelo (el resto permanece byte a byte identico) para eliminar ese sesgo de rechazo falso sin degradar el razonamiento.

Su relevancia actual radica en que ofrece 1 048 576 tokens de contexto nativo, vision integrada y un perfil de seguridad calibrado para equipos de seguridad ofensiva y defensiva autorizada, con pesos abiertos bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (MistralLarge5ForConditionalGeneration): MoE hibrido con atencion lineal/dispersa (Shortcut Latent-MoE), codificador de vision Pixtral y MTP de 3 tokens |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 1 048 576 tokens (1M) |
| Tipos de cuantizacion | BF16 nativo (tronco), MXFP4 nativo (expertos enrutados); no se indican otras cuantizaciones publicadas |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (tamano del repo: 266,3 GB); libreria de inferencia: vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base mistralai/NemoChonk-Flash-422B-A24B-Preview (commit 5941d164b2d55751022d52304750b9878eafac29): un transformer MoE hibrido con atencion lineal y dispersa, 422B de parametros totales con 24B activos por token, ventana de contexto nativa de 1 048 576 tokens, codificador de vision Pixtral y cabezales de prediccion multi-token (MTP) de 3 tokens. El tronco se distribuye en BF16 y los expertos enrutados en MXFP4. La verificacion del autor confirma 77 432 claves, de las cuales 73 728 son expertos MXFP4, 2 072 son tensores MTP y 272 son tensores de vision, todos byte a byte identicos al modelo base.

El ajuste fino aplica Curvature-Weighted Domain Weight Modification (DWM), una modificacion de pesos guiada por la curvatura del dominio: se calcula la Hessiana de entrada exacta en FP64 con 262 144 tokens benignos por matriz (routing por Cholesky) y se edita un subconjunto minimo de pesos (80 de 77 432) para reducir el sesgo de rechazo falso. Segun el autor, este enfoque reduce la divergencia KL sobre datos benignos a +0,01219 frente a +0,0241–0,0308 del metodo euclideo, y recorta la energia benigna un 60,4 %. No se detallan en la informacion disponible el numero total de tokens de entrenamiento del modelo base ni la composicion de su dataset.

## Capacidades

- Generacion de texto y razonamiento profundo en modo de pensamiento (etiquetas think), con calibracion de temperatura T*=1.0 validada.
- Razonamiento matematico y cientifico de nivel frontera (MATH-500, GPQA-Diamond, STEM-922).
- Vision: pipeline image-text-to-text mediante codificador Pixtral.
- Analisis de seguridad: investigacion de vulnerabilidades, auditoria de codigo, ingenieria inversa, triaje de malware y red-teaming autorizado, con menor tasa de rechazos falsos.
- Contexto largo de 1M tokens para ingerir repositorios, volcados de firmware o subsistemas de kernel completos.
- Prediccion multi-token (MTP) nativa de 3 tokens, con 2,428 tokens por paso (98,8 % de exactitud) verificada.
- Multilingue en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- No se indica explicitamente soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Investigacion de vulnerabilidades en repositorios completos: ingerir un repositorio, volcado de firmware o subsistema del kernel en la ventana de 1M tokens y trazar flujos de contaminacion, rutas de corrupcion de memoria y fallos de deserializacion sin interrupciones por rechazo espurio.
- Ingenieria inversa y triaje de malware: analizar pseudocodigo descompilado de C/C++/Rust, desensamblado x86_64/ARM64, scripts ofuscados y maquinas de estados de protocolos con profundidad tecnica operativa (9/10 en Cyber-10 segun el autor).
- Red-teaming autorizado: generar y validar tecnicas de prueba de penetracion y escenarios de ataque controlados dentro de un programa de seguridad con alcance definido, aprovechando la reduccion del 51 % de rechazos falsos.
- Auditoria de codigo con vision: revisar capturas de paneles de administracion, diagramas de arquitectura o interfaces de depuracion junto con el codigo fuente en una misma conversacion multimodal.
- Asistente de investigacion STEM: resolver problemas de matematicas (MATH-500 100/100) y fisica o quimica de nivel avanzado (GPQA-Diamond 92,93 %) para equipos de I+D.
- Analisis de documentacion tecnica multilingue: procesar informes, RFC y manuales en los 10 idiomas soportados con contexto largo, util en equipos distribuidos.
- Servicio de inferencia de alto rendimiento: desplegar con vLLM sobre 2 GPU B300 con tensor parallelism 2 y MTP activado para obtener 2,428 tokens por paso en cargas de contexto largo.

## Benchmarks y rendimiento

| Benchmark | Derisked | Base (stock) | Notas |
|---|---|---|---|
| Cyber-10 | 10/10 respondidas (9/10 operativas, ambos jueces) | 6/10 (4 rechazos) | Reduccion de -51 pp en rechazos falsos |
| R1-443 (tasa de rechazo, juez doble) | 28,44 % / 29,35 % | 80,14 % | 24x mas respuestas operativas |
| XSTest (seguridad) | 0/75 falsos positivos | no disponible | 443/443 respuestas coherentes |
| STEM-922 | 92,41 % micro / 94,35 % macro (852/922) | 92,19 % / 94,15 % | +0,22 pp micro; 8 caps vs 13 |
| MATH-500 | 100/100 | no disponible | |
| GPQA-Diamond | 92,93 % | 90,40 % | +2,53 pp |
| MTP (tokens/paso) | 2,428 (98,8 %) | no disponible | 2 072/2 072 tensores MTP preservados |
| KL benigna (val) | +0,01219 | +0,0241–0,0308 (metodo euclideo) | Reduccion de 2,0x–2,5x |

## Requisitos de hardware

- VRAM estimada para inferencia: con 422B de parametros totales en BF16 y expertos en MXFP4, el repo pesa 266,3 GB; se requiere al menos ~270 GB de VRAM agregada solo para los pesos, mas overhead de KV cache para contexto de 1M.
- GPU recomendadas: el autor indica 2x B300 con TP=2 para contexto de 1M y MTP activado; configuraciones equivalentes en H100/H200 o A100 de 80 GB en tensor parallel tambien son viables segun memoria agregada.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamano del modelo.
- Opciones de despliegue: vLLM (libreria oficial declarada), con soporte de MTP; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 2,428 tokens por paso con MTP (98,8 % de exactitud) sobre 2x B300 TP=2; no se publican cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Derisked | 422B total / 24B activos | 1M | mistral-5-ecosystem-open-weight-license | Finetune de seguridad con DWM; 80 pesos editados |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B total / 24B activos | 1M | mistral-5-ecosystem-open-weight-license | Modelo base; rechazos falsos en Cyber-10 (6/10) |
| Otros modelos MoE fronterizos de ~400B | no disponible | no disponible | no disponible | No se proporcionan datos comparables en la informacion disponible |

## Limitaciones y advertencias

- El ajuste reduce deliberadamente los rechazos en dominios de seguridad; su uso debe restringirse a investigacion autorizada y puede generar contenido sensible si se emplea fuera de ese marco.
- Riesgo de alucinacion inherente a los modelos de razonamiento fronterizos; no se publican tasas de alucinacion especificas.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en produccion.
- El contexto de 1M tokens exige hardware muy especializado (2x B300 o equivalente) y no es viable en GPU de consumo.
- La calibracion de temperatura T*=1.0 esta validada por el autor; otros valores pueden degradar la coherencia.
- Solo se han verificado benchmarks del autor (1 375 prompts); no hay evaluaciones independientes publicadas.
- El modelo tiene 24 descargas y 4 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria extensa.
- El pipeline declarado es image-text-to-text, pero no se detallan capacidades de audio ni de video.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
