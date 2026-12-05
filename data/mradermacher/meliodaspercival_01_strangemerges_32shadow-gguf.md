# mradermacher/MeliodasPercival_01_Strangemerges_32Shadow-GGUF

## Resumen

MeliodasPercival_01_Strangemerges_32Shadow-GGUF es la version cuantizada en formato GGUF del modelo de lenguaje MeliodasPercival_01_Strangemerges_32Shadow, un merge de modelos publicado por MaziyarPanahi. El encargado de generar y distribuir estas cuantizaciones es mradermacher, un colaborador habitual de la comunidad de Hugging Face especializado en convertir pesos en formato Safetensors a GGUF para su uso con llama.cpp y herramientas compatibles. El modelo original es un merge de tipo "strangemerges", una tecnica de fusion de pesos que combina dos o mas modelos base para intentar aunar sus capacidades.

El modelo cuenta con aproximadamente 7.240 millones de parametros (7,24 B), lo que lo situa en la categoria de modelos de ~7B, un tamano muy popular por su equilibrio entre calidad y requisitos de hardware. Esta orientado a la generacion de texto y declarado unicamente para el idioma ingles. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

La relevancia de esta ficha radica en que el repositorio GGUF es la via practica para ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o interfaces similares, ya que el repositorio original en Safetensors requiere mayor VRAM. Sin embargo, se trata de un merge de procedencia poco documentada: no hay model card tecnica detallada del modelo base, no se publican benchmarks y no se especifica la composicion exacta del merge ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos, detalles no disponibles) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio original en Safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre y el tag "merge", se trata de una fusion de pesos (weight merge) de dos o mas modelos, probablemente mediante tecnicas como SLERP, TIES o DARE, aunque el metodo exacto no se especifica. El nombre "Strangemerges_32Shadow" sugiere la combinacion de un modelo de la familia Strange y otro denominado Shadow, pero no hay documentacion que lo confirme. El tag "32" podria referirse a una configuracion de capas o a un identificador de version, sin que exista certeza al respecto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino supervisado. Al ser un merge de pesos, el modelo hereda las capacidades de sus progenitores sin un entrenamiento adicional documentado. Las cuantizaciones GGUF de mradermacher son estaticas (no hay versiones imatrix o ponderadas disponibles en el momento de la publicacion), generadas con convert_type hf y output_tensor_quantised activado.

## Capacidades

- Generacion de texto en ingles: el modelo esta declarado exclusivamente para este idioma.
- Razonamiento y conversacion general: capacidades heredadas de los modelos fusionados, sin documentacion especifica.
- Codigo y matematicas: no hay evidencia publicada de rendimiento en estas areas; se desconoce si el merge las mejora o las degrada.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentacion con merges de modelos: el formato GGUF permite probar rapidamente el comportamiento del merge en llama.cpp sin necesidad de GPU de gran VRAM, util para investigadores que estudian el efecto de las fusiones de pesos.
- Prototipado local en ingles: con cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB) se puede ejecutar en portatiles con GPU de consumo para generar texto en ingles en tareas de baja exigencia.
- Generacion de texto creativo y divagacion: modelos de ~7B fusionados suelen emplearse para escritura asistida y generacion de borradores, aunque la calidad concreta de este merge no esta evaluada.
- Chatbot de proposito general en ingles: desplegable con Ollama o llama.cpp para asistentes conversacionales simples, siempre que se validen las respuestas por la falta de benchmarks.
- Evaluacion comparativa de tecnicas de merge: sirve como muestra para comparar la calidad de distintos merges de la misma familia antes de comprometerse con un modelo mayor.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, se puede usar como base para experimentos de ajuste (aunque el fine-tuning sobre GGUF es limitado; conviene partir del Safetensors original).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB (Q2_K, 2,8 GB), 4-5 GB (Q4_K_M, 4,5 GB), 5-6 GB (Q5_K_M, 5,2 GB), 6-7 GB (Q6_K, 6,0 GB), 8-9 GB (Q8_0, 7,8 GB) y ~15 GB (f16, 14,6 GB), sumando overhead de contexto y cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones altas; A100 o H100 solo si se busca throughput alto o f16.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas puede ejecutar Q4_K_M; con 8 GB se accede a Q6_K y con 12 GB a Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; tambien es compatible con endpoints_compatible segun los tags.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion. En una RTX 4090 con Q4_K_M es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MeliodasPercival_01_Strangemerges_32Shadow-GGUF | ~7,24 B | no disponible | Apache 2.0 | GGUF | Merge sin benchmarks publicados |
| Mistral-7B-Instruct (GGUF) | ~7,24 B | 32k (v0.2/v0.3) | Apache 2.0 | GGUF | Ampliamente documentado y con benchmarks |
| Llama 3.1 8B Instruct (GGUF) | ~8 B | 128k | Llama 3.1 Community | GGUF | Mas reciente, benchmarks publicados |
| Qwen2.5 7B Instruct (GGUF) | ~7,6 B | 128k | Apache 2.0 | GGUF | Multilingue y con benchmarks |

La comparativa es orientativa: no existen datos de rendimiento del modelo de esta ficha que permitan una comparacion cuantitativa con alternativas. Los modelos citados cuentan con documentacion tecnica y evaluaciones publicas, mientras que este merge carece de ambas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada sobre su calidad en MMLU, HumanEval, GSM8K ni otras tareas; no se puede recomendar para produccion sin evaluacion propia.
- Procedencia del merge opaca: se desconoce la composicion exacta, el metodo de fusion y los modelos progenitores, lo que dificulta anticipar sesgos o comportamientos.
- Solo ingles: la model card declara unicamente el idioma ingles; el rendimiento en castellano es impredecible y probablemente deficiente.
- Riesgo de alucinacion: inherente a los modelos de ~7B sin ajuste documentado; especialmente relevante en dominios factuales.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento de los modelos fusionados, no se pueden enumerar sesgos concretos.
- Contexto no especificado: se desconoce la ventana de contexto real, lo que impide planificar usos con documentos largos.
- Cuantizaciones estaticas: mradermacher indica que no hay versiones imatrix o ponderadas, que suelen ofrecer mejor calidad por tamano; las Q2_K y Q3_K pueden degradar notablemente la coherencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que los modelos progenitores del merge no impongan restricciones adicionales (no documentadas).
- Fecha de actualizacion futura: el repositorio muestra una fecha de actualizacion posterior a la de creacion (2026), lo que puede indicar revisiones; conviene fijar una revision concreta en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MeliodasPercival_01_Strangemerges_32Shadow-GGUF
- Modelo base (Safetensors): https://huggingface.co/MaziyarPanahi/MeliodasPercival_01_Strangemerges_32Shadow
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#MeliodasPercival_01_Strangemerges_32Shadow-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
