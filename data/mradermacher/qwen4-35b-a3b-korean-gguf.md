# mradermacher/Qwen4-35B-A3B-Korean-GGUF

## Resumen

Qwen4-35B-A3B-Korean-GGUF es la version cuantizada en formato GGUF del modelo ZETIC-ai/Qwen4-35B-A3B-Korean, una adaptacion al coreano de la familia Qwen4 en configuracion MoE (Mixture of Experts). El modelo original ha sido desarrollado por ZETIC-ai sobre la base de Qwen4 y refinado mediante un pipeline de SFT, DPO, RPO y model soup, segun las etiquetas de la model card. La cuantizacion la firma mradermacher, un publicador habitual de versiones GGUF para ejecucion local.

El modelo combina 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), lo que permite un rendimiento de inferencia propio de un modelo mucho mas pequeno manteniendo la capacidad de uno grande. Los metadatos del Hub indican 56.376.690.560 parametros en los pesos, un dato que no cuadra con la nomenclatura del nombre y que conviene verificar contra el modelo base.

Su relevancia actual radica en que ofrece una via de despliegue local (llama.cpp, Ollama, LM Studio) para un modelo MoE de gran tamano orientado a coreano e ingles, con soporte multimodal (existen ficheros mmproj) y capacidades de razonamiento, algo poco comun en el ecosistema de modelos cuantizados para coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun etiquetas qwen4-moe |
| Parametros totales | 35B nominales (56.376.690.560 segun metadatos del Hub; discrepancia no resuelta) |
| Parametros activos | Aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj Q8_0 y f16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con mezcla de expertos, segun las etiquetas qwen4-moe y moe de la model card. Con 35B parametros totales y unos 3B activos por token, el coste computacional por inferencia se aproxima al de un modelo denso de 3B, mientras que la capacidad de representacion se acerca a la de un modelo de 35B. Los ficheros mmproj disponibles indican que el modelo base incorpora un codificador multimodal, probablemente de vision, aunque la model card no detalla su naturaleza.

El entrenamiento se realizo en varias fases segun las etiquetas: SFT (supervised fine-tuning), DPO (direct preference optimization), RPO (una variante de optimizacion por preferencias) y model soup (fusion de pesos de varios checkpoints). El modelo base es ZETIC-ai/Qwen4-35B-A3B-Korean, una adaptacion al coreano de Qwen4, lo que sugiere que el entrenamiento incluyo datos en coreano e ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles del codificador multimodal.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con etiqueta conversational en el Hub.
- Razonamiento (etiqueta reasoning), probablemente con modo de pensamiento mediante etiquetas think.
- Capacidades multimodales: la presencia de ficheros mmproj Q8_0 y f16 indica soporte de entrada de imagenes, aunque no se detalla el tipo.
- Fine-tuning alineado mediante SFT, DPO y RPO, lo que sugiere mejor adherencia a instrucciones.
- Model soup, que suele mejorar la robustez y la generalizacion frente a checkpoints individuales.
- No se menciona explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se detalla soporte de codigo o matematicas mas alla de las capacidades generales de Qwen4.

## Casos de uso

- Asistente conversacional en coreano para atencion al cliente: el modelo puede mantener dialogos multi-turno en coreano e ingles, y su naturaleza MoE con 3B activos permite desplegarlo en hardware local con latencia baja.
- Traduccion y localizacion coreano-ingles: el entrenamiento bilingue y el ajuste con DPO/RPO lo hacen adecuado para tareas de traduccion y adaptacion de contenido entre ambos idiomas.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede utilizarse para extraer informacion de capturas, formularios o documentos escaneados en coreano.
- Razonamiento asistido en local: el modo de razonamiento (etiqueta reasoning) permite usarlo para tareas de analisis y resolucion de problemas en entornos sin conexion, por ejemplo en estaciones de trabajo con GPU consumer.
- Prototipado rapido de aplicaciones de IA en coreano: con cuantizaciones Q4_K_M (36,7 GB) o Q5_K_M (41,6 GB) se puede integrar en llama.cpp u Ollama para validar productos antes de pasar a inferencia en la nube.
- Investigacion sobre modelos MoE cuantizados: la disponibilidad de 11 niveles de cuantizacion (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB) permite estudiar el impacto de la cuantizacion en calidad y velocidad para un MoE de 35B.
- Generacion de contenido bilingue para marketing o soporte: el ajuste por preferencias (DPO/RPO) favorece respuestas mas naturales y alineadas en conversaciones abiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q2_K ocupa 25,7 GB, Q4_K_M 36,7 GB, Q5_K_M 41,6 GB y Q8_0 60,4 GB. Hay que anadir el contexto KV cache, que crece con la longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M o Q5_K_M, una GPU de 48 GB (A6000, L40S) o dos RTX 4090 de 24 GB. Para Q8_0, una A100 80 GB o H100. Para Q2_K o Q3_K, una RTX 4090 de 24 GB puede ser insuficiente por el margen de contexto; se recomienda al menos 32 GB.
- Cabe en GPU consumer: si, en configuraciones multi-GPU. Una unica RTX 4090 de 24 GB no es suficiente para ninguna cuantizacion (la mas pequena es Q2_K con 25,7 GB), salvo con offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si el soporte de la arquitectura Qwen4 MoE esta disponible.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, el throughput deberia ser notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-GGUF | 35B nominales (56,4B en metadatos) | ~3B | No disponible | No disponible | GGUF |
| ZETIC-ai/Qwen4-35B-A3B-Korean | 35B nominales | ~3B | No disponible | No disponible | Safetensors |
| Qwen4-35B-A3B (base, si existe) | 35B nominales | ~3B | No disponible | No disponible | Safetensors |

No se dispone de datos de benchmarks ni de contexto para comparar con alternativas como Mixtral 8x7B o DeepSeek MoE, por lo que la comparativa se limita a la relacion entre el modelo cuantizado y su base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base ZETIC-ai/Qwen4-35B-A3B-Korean antes de usarlo en produccion.
- Discrepancia en el numero de parametros: el nombre indica 35B pero los metadatos del Hub registran 56.376.690.560 parametros. Verificar con el modelo base antes de planificar el hardware.
- Idiomas limitados a coreano e ingles: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, especialmente en tareas de razonamiento y generacion abierta; no hay datos de evaluacion de factualidad.
- Contexto desconocido: no se ha publicado la longitud de contexto, lo que dificulta planificar aplicaciones con documentos largos.
- Cuantizaciones agresivas (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- El modelo es una adaptacion de terceros (ZETIC-ai) sobre Qwen4; no hay informacion sobre la composicion del dataset de ajuste ni sobre posibles sesgos introducidos en el proceso de SFT/DPO/RPO.
- No se menciona soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad sin pruebas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Korean-GGUF
- Modelo base: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Korean-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Korean-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de la cuantizacion: https://www.nethype.de/
