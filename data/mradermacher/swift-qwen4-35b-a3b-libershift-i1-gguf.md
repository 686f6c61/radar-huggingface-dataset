# mradermacher/Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF es la distribucion en formato GGUF con cuantizacion ponderada mediante imatrix del modelo base akumaburn/Swift-Qwen4-35B-A3B-LiberShift, elaborada por mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4, con aproximadamente 56.380 millones de parametros totales segun los metadatos del Hub (el nombre comercial indica 35B totales y 3B activos), orientado a conversacion, generacion de texto y tareas de investigacion.

El modelo deriva de una variante "LiberShift" sin censura (abliterated/uncensored) del Qwen4 MoE, con soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP). Su publicacion como GGUF con cuantizaciones desde IQ1_S hasta Q6_K permite ejecutarlo en hardware de consumo, desde equipos con 24 GB de VRAM hasta configuraciones mucho menores con cuantizaciones agresivas, algo relevante para desarrolladores que necesitan un modelo MoE grande en local sin infraestructura de datacenter.

La relevancia actual radica en la combinacion de tres factores: arquitectura MoE que reduce el coste de inferencia al activar solo una fraccion de parametros, una licencia Apache 2.0 permisiva y una amplia matriz de cuantizaciones i1 (imatrix) optimizadas para calidad por bit. No obstante, el autor lo etiqueta como "research-only", lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con Multi-Token Prediction (MTP) |
| Parametros totales | 56.376.690.560 (~56,38B) |
| Parametros activos | ~3B (segun nomenclatura A3B; dato no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix i1) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (etiquetado como research-only en la model card) |
| Formato de pesos | GGUF (cuantizado); modelo base original en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE) de la familia Qwen4, identificado en los tags como "qwen4_moe". La nomenclatura 35B-A3B indica un total de aproximadamente 35.000 millones de parametros con unos 3.000 millones activos por token, aunque los metadatos del Hub reportan 56,38B de parametros totales, discrepancia que conviene verificar antes de dimensionar hardware. El tag "mtp" indica soporte de Multi-Token Prediction, tecnica de decodificacion especulativa que predice varios tokens por paso para acelerar la generacion.

Los tags "libershift", "abliterated" y "uncensored" indican que el modelo ha sido modificado respecto al Qwen4 original para eliminar o reducir los mecanismos de rechazo (refusal) mediante tecnicas de abliteration. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La cuantizacion i1 (imatrix) utiliza una matriz de importancia calculada sobre un corpus de calibracion para minimizar la perdida de calidad en bits bajos, lo que segun el autor mejora frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo conversacional (tag "conversational").
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4, aunque no se documentan capacidades especificas en la model card.
- Capacidad multimodal: la model card indica explicitamente "This is a vision model", con archivos mmproj disponibles en el repositorio estatico, por lo que admite entrada de imagenes.
- Soporte de decodificacion especulativa mediante MTP (Multi-Token Prediction).
- Comportamiento sin censura (abliterated/uncensored): reduce los rechazos a peticiones que el modelo original rechazaria.
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue como API.
- Soporte multilingue limitado: unicamente se declara ingles.
- Tool calling / function calling y soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo abliterated permite estudiar el comportamiento de un MoE sin mecanismos de rechazo, util para analizar sesgos, jailbreaks y eficacia de tecnicas de alineacion en entornos controlados.
- Generacion de texto en local con hardware de consumo: las cuantizaciones Q4_K_M (36,7 GB) o IQ4_XS (31,6 GB) permiten ejecutar el modelo en GPUs de 48 GB o en configuraciones con offload a RAM, ofreciendo un MoE grande sin coste de API.
- Analisis de imagenes en entornos privados: al ser un modelo de vision con mmproj, puede procesar capturas, documentos escaneados o imagenes medicas en local sin enviar datos a la nube.
- Prototipado de asistentes conversacionales sin filtros: util para desarrollar chatbots de nicho donde los rechazos del modelo base resultan problematicos (ficcion, roleplay, contenido creativo adulto), siempre bajo la etiqueta research-only.
- Experimentacion con cuantizaciones extremas: la matriz completa de IQ1_S a Q6_K permite estudiar la degradacion de calidad por bit en un MoE de 56B, con casos de uso en investigacion de compresion de modelos.
- Benchmarking de MTP y decodificacion especulativa: el soporte de Multi-Token Prediction permite medir ganancias de throughput en motores como llama.cpp frente a decodificacion autoregresiva estandar.
- Evaluacion comparativa de MoE frente a modelos densos: con ~3B activos, sirve para medir latencia y calidad frente a modelos densos de 7-13B en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): IQ1_S ~20,1 GB; IQ2_M ~24,4 GB; IQ3_M ~28,2 GB; IQ4_XS ~31,6 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB. A estas cifras hay que sumar el overhead de KV cache, que depende de la longitud de contexto (no disponible) y de la cuantizacion de la cache.
- GPU recomendadas: para Q4_K_M se requiere una GPU de 48 GB (A6000, L40S, A100 80GB) o dos GPUs de 24 GB; para cuantizaciones IQ3/IQ4 cabe en una RTX 4090 de 24 GB solo en los tamanos menores (IQ1/IQ2), y en configuraciones de 32 GB (RTX 5090) para IQ3_M.
- Cabe en GPU de consumo: si, en cuantizaciones IQ1_S a IQ2_M (20-24 GB) entra en RTX 3090/4090 de 24 GB; IQ3_M/IQ4_XS requieren 32 GB o mas; Q4_K_M y superiores necesitan 48 GB o multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF; el modelo base admite transformers y vLLM/TGI en su formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el soporte de MTP deberia mejorar el throughput frente a decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF | ~56,4B totales / ~3B activos | no disponible | Apache 2.0 (research-only) | GGUF | MoE abliterated, vision, MTP |
| Qwen4-35B-A3B (original) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors/GGUF | Modelo base sin abliteration |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | safetensors/GGUF | MoE denso, sin vision |
| DeepSeek-V2-Lite | 15,7B totales / ~2,4B activos | 32K | MIT | safetensors/GGUF | MoE mas pequeno, sin vision |

La comparativa con modelos de la misma categoria (MoE de 30-60B con pocos parametros activos) muestra que este modelo destaca por su capacidad multimodal y por la disponibilidad de cuantizaciones i1 extremas, mientras que Mixtral 8x7B y DeepSeek-V2-Lite ofrecen contextos declarados de 32K y licencias igualmente permisivas. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Etiqueta "research-only" en la model card: aunque la licencia declarada es Apache 2.0, el autor indica uso exclusivo para investigacion, lo que genera ambiguedad legal para uso comercial en produccion.
- Modelo abliterated/uncensored: la eliminacion de mecanismos de rechazo incrementa el riesgo de generar contenido danino, ofensivo o ilegal; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo LLM, puede inventar hechos, citas o codigo; las cuantizaciones de baja precision (IQ1/IQ2) degradan notablemente la calidad y aumentan la incoherencia.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Discrepancia de parametros: el nombre indica 35B pero los metadatos reportan 56,38B; conviene verificar el tamano real antes de planificar VRAM.
- Longitud de contexto no disponible: no se puede garantizar el soporte de conversaciones largas ni de documentos extensos.
- Cuantizaciones IQ1_S e IQ1_M estan marcadas por el propio autor como "for the desperate" y "mostly desperate", con calidad muy reducida.
- El repositorio ocupa 687,6 GB por incluir todas las cuantizaciones; la descarga de una sola variante es mucho menor, pero hay que seleccionar el archivo correcto.
- No se documentan capacidades de tool calling ni de agentes; su uso en pipelines automatizados requiere validacion previa.
- La model card no detalla el dataset de entrenamiento ni el proceso de abliteration, lo que dificulta evaluar sesgos heredados.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-LiberShift-GGUF
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Pagina de resumen del autor: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
