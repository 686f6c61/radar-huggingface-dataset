# mradermacher/Qwen4-35B-A3B-Uncensored-RP-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-RP-i1-GGUF` es una cuantizacion GGUF en formato i1 (imatrix) de un modelo derivado de la familia Qwen4, concretamente la variante MoE de 35B parametros totales y 3B activos (A3B). El modelo base, `Shifusen/Qwen4-35B-A3B-Uncensored-RP`, es un fine-tuning de tipo roleplay sobre Qwen4-35B-A3B con tecnicas de abliteration y fusion de LoRA, orientado a conversacion sin restricciones de contenido.

El autor de la cuantizacion es mradermacher, un publicador habitual de pesos GGUF optimizados con imatrix para su uso en llama.cpp y derivados. El repositorio ofrece mas de veinte variantes de cuantizacion (desde IQ1_S hasta Q6_K) para adaptarse a distintos presupuestos de VRAM, lo que resulta relevante para desplegar un modelo MoE grande en hardware de consumo o en servidores con GPU de gama media.

La relevancia actual radica en la combinacion de arquitectura MoE (eficiente en inferencia por activar solo una fraccion de parametros), capacidad vision-language y un ajuste especifico para roleplay y generacion creativa sin censura, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, vision-language |
| Parametros totales | 35B (segun denominacion del modelo; no verificado) |
| Parametros activos | 3B (segun denominacion A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (formato i1, imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix i1); el modelo base en transformers/safetensors |
| Tamano del repo | 687.6 GB |
| Descargas | 12.323 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia comparable a un modelo denso de 3B pese a la capacidad de representacion de uno de 35B. La variante es vision-language, lo que implica que el modelo base incorpora un codificador visual y proyecciones multimodales; los ficheros `mmproj` necesarios para el procesamiento de imagen se distribuyen en el repositorio estatico del autor.

El modelo base `Shifusen/Qwen4-35B-A3B-Uncensored-RP` se obtuvo mediante abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y fusion de adaptadores LoRA orientados a roleplay. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1 utiliza una matriz de importancia (imatrix) generada por el autor para minimizar la perdida de calidad en los tipos de cuantizacion bajos.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y narrativa.
- Capacidades vision-language: procesamiento de imagenes mediante ficheros mmproj (disponibles en el repositorio estatico).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4.
- Soporte multilingue limitado al ingles segun la model card.
- Comportamiento sin censura (uncensored/abliterated): menor tasa de rechazos ante contenido sensible.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Roleplay conversacional y generacion de ficcion interactiva: el ajuste especifico sobre Qwen4-35B-A3B con abliteration y LoRA de roleplay permite mantener personajes y escenas sin rechazos, aprovechando la eficiencia del MoE para sesiones largas en GPU de consumo.
- Asistente creativo para escritura narrativa: la combinacion de contexto amplio (no documentado) y ausencia de filtros restrictivos lo hace adecuado para borradores de novela, guiones y dialogos.
- Analisis de imagenes en entornos editoriales: al ser vision-language, puede describir, etiquetar o comentar imagenes en flujos de trabajo de contenido, con la salvedad de que el mmproj debe descargarse del repositorio estatico.
- Despliegue local en estaciones de trabajo con 24-48 GB de VRAM: las cuantizaciones Q4_K_M (36,7 GB) o IQ4_XS (31,6 GB) permiten ejecutar el modelo en una RTX 4090 o A6000 con llama.cpp, manteniendo calidad aceptable y velocidad propia de un MoE de 3B activos.
- Generacion de dialogos para videojuegos o simulaciones: la naturaleza MoE reduce la latencia por token respecto a un denso de 35B, lo que facilita respuestas en tiempo real en motores de juego.
- Investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio para comparar el comportamiento de un modelo abliterated frente a la version original en tareas de seguridad y rechazo.
- Prototipado de chatbots sin restricciones tematicas en entornos controlados: util para pruebas de robustez o generacion de datos sinteticos adversarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20 GB (IQ1_S, 20,1 GB) y 52 GB (Q6_K, 51,8 GB) segun la cuantizacion. Las opciones recomendadas (Q4_K_M, 36,7 GB; IQ4_XS, 31,6 GB) requieren aproximadamente 32-40 GB de VRAM o RAM combinada.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB), RTX 4090 (24 GB) solo con cuantizaciones IQ2/IQ3 o descarga parcial a RAM.
- Cabe en consumer GPU: si, en RTX 4090 o RTX 3090 con cuantizaciones IQ2_M (24,4 GB) o IQ3_XXS (26,4 GB) recurriendo a offload parcial; en GPUs de 24 GB conviene Q2_K o IQ3_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base puede ejecutarse con transformers y vLLM si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, se espera un throughput notablemente superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-Uncensored-RP-i1-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF i1 | Cuantizacion imatrix de un fine-tuning roleplay abliterated |
| Shifusen/Qwen4-35B-A3B-Uncensored-RP | 35B totales / 3B activos | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar |
| mradermacher/Qwen4-35B-A3B-Uncensored-RP-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas y ficheros mmproj |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original de Qwen, con alineacion estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste abliterated/uncensored reduce los rechazos de contenido, lo que implica mayor riesgo de generar material sensible, ofensivo o inapropiado; no es apto para productos orientados al publico general sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente agravado por la eliminacion de direcciones de rechazo.
- Soporte idiomatico limitado al ingles segun la model card; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada, por lo que no se puede asegurar el comportamiento en conversaciones muy largas.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan notablemente la calidad; solo se recomiendan en escenarios con VRAM muy limitada.
- El tamano del repositorio (687,6 GB) implica descargas muy voluminosas; conviene seleccionar una unica cuantizacion.
- Los ficheros mmproj para vision no estan en este repositorio sino en el estatico; sin ellos no funcionan las capacidades de imagen.
- El recuento de parametros no esta verificado por Hugging Face; las cifras de 35B/3B proceden de la denominacion del modelo.
- Aunque la licencia es Apache 2.0, el modelo base y los datos de entrenamiento pueden tener restricciones adicionales no documentadas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-i1-GGUF
- Modelo base: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-RP-i1-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
