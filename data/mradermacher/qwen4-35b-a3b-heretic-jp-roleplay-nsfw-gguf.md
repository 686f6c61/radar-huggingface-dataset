# mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF es un repositorio de cuantizaciones GGUF publicadas por mradermacher sobre el modelo base `sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW`. Se trata de un fine-tuning de tipo LoRA (entrenado con Unsloth) sobre una variante "heretic" (abliterada, sin las capas de rechazo habituales) de un modelo Qwen4 de arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones de parametros activos, segun indica el propio nombre del checkpoint. El ajuste se ha realizado con el dataset `Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted` para conversacion de rol en japones, con caracteristicas NSFW.

El interes practico del repositorio es que ofrece los pesos ya convertidos a GGUF en un rango amplio de cuantizaciones (desde Q2_K hasta Q8_0, mas ficheros mmproj para el proyector multimodal), lo que permite ejecutar un modelo MoE de 35B en hardware de consumo usando llama.cpp u Ollama. La licencia declarada es Apache 2.0, aunque el contenido del dataset y la naturaleza "abliterated" del modelo implican consideraciones adicionales de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, segun tags `qwen4_moe`; detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del checkpoint) |
| Parametros activos | 3B (segun el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj-Q8_0 y mmproj-f16; cuantizaciones imatrix (i1) en repositorio separado |
| Idiomas soportados | ja, en, zh (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es una variante Qwen4 de arquitectura MoE con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso equivalente. Sobre esa base se ha aplicado una modificacion "heretic"/abliterated (eliminacion o neutralizacion de las direcciones de rechazo) y un LoRA de rol en japones entrenado con Unsloth sobre el dataset sintetico `Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted`, generado con DeepSeek-V3-0324 y formateado para conversacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El repositorio incluye ficheros `mmproj` (proyector multimodal) en Q8_0 y f16, lo que sugiere que el modelo base tiene capacidad de vision, aunque no se detalla su arquitectura.

## Capacidades

- Generacion de texto conversacional, orientada a roleplay en japones.
- Capacidad multilingue declarada en ja, en y zh.
- Modo conversacional multi-turno (tag `conversational`).
- Capacidad multimodal probable (presencia de ficheros mmproj), sin detalles sobre que modalidades cubre.
- Fine-tuning especifico para contenido NSFW y sin filtros de rechazo (abliterated), lo que elimina las negativas aprendidas del modelo original.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Roleplay conversacional en japones: el modelo esta ajustado especificamente con datos de rol japoneses, por lo que es adecuado para personajes y narrativa interactiva en ese idioma con coherencia de personaje a lo largo de turnos.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve como caso de estudio para medir el efecto de eliminar las capas de rechazo sobre el comportamiento del modelo y para evaluar tecnicas de red-teaming.
- Generacion de ficcion y narrativa adulta: el ajuste con el dataset NSFW permite producir texto creativo sin las negativas del modelo base, util en entornos editoriales o de entretenimiento con control de contenido.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece 11 cuantizaciones distintas del mismo modelo, lo que permite comparar calidad (perplejidad) frente a tamano en un MoE de 35B con solo 3B activos.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_S (35,3 GB) o Q3_K_M (29,6 GB), un MoE de 35B puede ejecutarse en estaciones con 24-48 GB de VRAM o con offload parcial a RAM.
- Experimentos de vision-lenguaje: los ficheros mmproj permiten probar el pipeline multimodal en llama.cpp si el modelo base soporta imagenes, aunque no hay documentacion al respecto.
- Fine-tuning posterior o LoRA adicional: al estar en GGUF no es ideal para reentrenar, pero el modelo base en safetensors (`sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW`) si lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero, sin contar overhead de contexto KV):
  - Q2_K: 25,7 GB
  - Q3_K_S: 27,9 GB
  - Q3_K_M: 29,6 GB
  - Q3_K_L: 31,0 GB
  - IQ4_XS: 31,8 GB
  - Q4_K_S: 35,3 GB
  - Q4_K_M: 36,7 GB
  - Q5_K_S: 40,8 GB
  - Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
- Proyector multimodal adicional: 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, Q4_K_S/Q4_K_M requieren del orden de 36-40 GB de VRAM (o offload parcial), lo que encaja en A100 40/80 GB, H100, o configuraciones multi-GPU; las cuantizaciones Q2_K/Q3_K_S podrian caber en GPUs de 24-32 GB con overhead reducido.
- Cabe en GPU de consumo: las cuantizaciones Q2_K y Q3_K_S (25,7-27,9 GB) son las unicas que se acercan a GPUs de consumo de 24 GB, y probablemente requieran offload parcial a RAM del sistema. Q4_K_S y superiores no caben en una unica RTX 4090.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; no se documenta vLLM ni TGI para este repositorio (el modelo base en safetensors si podria usarse con transformers/vLLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de contexto para comparar directamente. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de la misma categoria (MoE de ~30-40B con pocos parametros activos), indicando que los datos de rendimiento no estan disponibles.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW (este) | 35B / 3B | no disponible | Apache 2.0 | GGUF (y safetensors en el base) |
| Qwen3-30B-A3B | 30B / 3B | no disponible | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B / 12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B / 2,4B | no disponible | MIT | safetensors, GGUF |

Nota: los datos de contexto y rendimiento de los modelos comparados no forman parte de la informacion proporcionada y deben verificarse antes de usarse en produccion.

## Limitaciones y advertencias

- Contenido NSFW y etiqueta `not-for-all-audiences`: no es apto para uso general ni para entornos sin control de contenido.
- Modelo abliterated/heretic: las capas de rechazo han sido eliminadas o neutralizadas, por lo que el modelo puede generar contenido danino, ilegal o inapropiado sin las salvaguardas habituales. Requiere filtros externos si se expone a usuarios.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; los modelos de rol suelen priorizar coherencia narrativa sobre veracidad.
- Idioma: el ajuste principal es en japones; el rendimiento en castellano no esta documentado ni validado.
- Longitud de contexto: no disponible; el comportamiento en conversaciones largas no esta verificado.
- Licencia: Apache 2.0 en el repositorio, pero el dataset NSFW y la modificacion abliterated pueden tener implicaciones legales o de politica de uso en plataformas y empresas; conviene revisar los terminos del modelo base y del dataset.
- Al ser un MoE de 35B (aunque con 3B activos), el requisito de memoria es alto para uso en GPU de consumo: solo las cuantizaciones mas bajas (Q2_K, Q3_K_S) se acercan a 24 GB.
- El repositorio tiene 0 likes y 5.380 descargas en el momento de la consulta; no hay evaluaciones comunitarias publicadas.
- El recuento de parametros indicado en el nombre del checkpoint no esta verificado por el autor del repositorio GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
