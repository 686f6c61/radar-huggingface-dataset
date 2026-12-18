# mradermacher/spoomplesmaxx-stagemaker-35B-A3B-GGUF

## Resumen

`spoomplesmaxx-stagemaker-35B-A3B-GGUF` es la version cuantizada en formato GGUF del modelo `aimeri/spoomplesmaxx-stagemaker-35B-A3B`, publicada por mradermacher. Se trata de un modelo de tipo Mixture of Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de roleplay, escritura creativa y conversacion en ingles con formato ChatML.

El modelo original esta etiquetado como `qwen4` y su licencia remite al fichero LICENSE de `Qwen/Qwen4-35B-A3B`, lo que indica que deriva de la familia Qwen 4. La publicacion de mradermacher ofrece un amplio abanico de cuantizaciones estaticas (desde Q2_K hasta Q8_0) y ficheros mmproj para capacidades multimodales, facilitando su despliegue en entornos locales con llama.cpp y herramientas compatibles.

Es relevante ahora porque permite ejecutar un modelo MoE de gran tamano con solo ~3B parametros activos, lo que reduce drasticamente el coste computacional por token frente a un modelo denso de 35B, manteniendo una ventana de contexto y capacidades conversacionales orientadas a generacion creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, familia Qwen 4 |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); 35B nominales segun el nombre del modelo |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato transformers/HF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) de tipo transformer, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta configuracion permite que cada inferencia active solo una fraccion de los parametros, reduciendo el coste de computo y memoria en comparacion con un modelo denso del mismo tamano total. La etiqueta `qwen4` sugiere que la arquitectura base proviene de la familia Qwen 4 de Alibaba, aunque la model card no detalla la configuracion exacta de expertos, numero de capas ni dimensiones de atencion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo cuantizado no incluye detalles del proceso de entrenamiento del modelo base. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El formato de prompt indicado es ChatML, orientado a conversacion y roleplay.

## Capacidades

- Generacion de texto en ingles orientada a conversacion, roleplay y escritura creativa.
- Formato de prompt ChatML, compatible con pipelines conversacionales.
- Capacidades multimodales: la presencia de ficheros `mmproj` (Q8_0 y f16) indica soporte de entrada multimodal (vision) en el modelo base.
- Arquitectura MoE con ~3B parametros activos, lo que favorece la eficiencia en inferencia.
- No se documentan capacidades especificas de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- Soporte multilingue limitado al ingles segun los metadatos (`language: en`).

## Casos de uso

- Roleplay conversacional: el modelo esta etiquetado explicitamente para `roleplay` y `creative-writing`, por lo que es adecuado para chatbots de personajes con prompts ChatML y contexto conversacional multi-turno.
- Escritura creativa asistida: generacion de relatos, dialogos y ficcion en ingles, aprovechando el ajuste del modelo base hacia tareas creativas.
- Prototipado de chatbots locales: gracias a las cuantizaciones GGUF (Q4_K_S de 35,3 GB, Q4_K_M de 36,7 GB), puede desplegarse en estaciones de trabajo con GPU consumer de alta gama o en CPU con llama.cpp.
- Evaluacion de modelos MoE en entornos de investigacion: permite estudiar el comportamiento de un MoE de ~3B activos frente a modelos densos equivalentes en tareas de generacion.
- Generacion de contenido multimodal (si se usa con los ficheros mmproj): descripcion de imagenes y conversacion sobre ellas en ingles, siempre que el runtime soporte el proyector multimodal.
- Servicio de chat con requisitos de eficiencia: al activar solo ~3B parametros por token, es viable servir conversaciones en hardware modesto comparado con un modelo denso de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos): Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. A estos valores hay que sumar el overhead de contexto KV cache y el proyector multimodal (0,7-1,0 GB) si se usa.
- GPU recomendadas: para Q4_K_M (~36,7 GB) se requiere al menos una GPU de 48 GB (A6000, L40S) o dos GPU de 24 GB (RTX 3090/4090) en configuracion multi-GPU; para Q8_0 (~60,4 GB) se recomienda A100 80 GB o H100 80 GB.
- GPU consumer: las cuantizaciones Q2_K y Q3_K (~25-31 GB) pueden caber en una RTX 4090 de 24 GB solo parcialmente (offload parcial a CPU); no caben completas en una unica GPU consumer de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE con ~3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| spoomplesmaxx-stagemaker-35B-A3B-GGUF | 56,4B (metadatos) / 35B nominales | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (modelo base referenciado) | ~35B | ~3B | no disponible | Apache 2.0 (segun license_link) | transformers |
| aimeri/spoomplesmaxx-stagemaker-35B-A3B | ~35B | ~3B | no disponible | Apache 2.0 | transformers |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria. Los unicos modelos comparables identificables en la informacion son el modelo base del que deriva y la referencia a Qwen4-35B-A3B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo ajustado para roleplay y escritura creativa, puede presentar sesgos propios del dataset de ajuste.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos orientados a creatividad suelen priorizar fluidez sobre precision factual.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles (`en`); la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia remite al fichero LICENSE de `Qwen/Qwen4-35B-A3B`, por lo que conviene verificar los terminos exactos del modelo base antes de uso comercial.
- Caveats para produccion: el repo ocupa 413 GB por la cantidad de cuantizaciones; el modelo tiene ~56,4B parametros segun metadatos del Hub frente a los 35B nominales del nombre, lo que puede deberse a parametros no activos o embeddings; verificar el requisito real de memoria antes de desplegar.
- El modelo es una cuantizacion estatica de terceros (mradermacher), no la version oficial del autor original; la calidad puede variar respecto al modelo base en funcion de la cuantizacion elegida.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/spoomplesmaxx-stagemaker-35B-A3B-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#spoomplesmaxx-stagemaker-35B-A3B-GGUF
- Licencia de referencia (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
