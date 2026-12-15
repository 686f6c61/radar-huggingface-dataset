# mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher mediante el metodo imatrix (i1), del modelo base master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated. Este modelo base deriva de la familia Gemma 4 (variante E4B) de Google y ha sido modificado para eliminar los mecanismos de rechazo (abliteration), orientandolo a escritura creativa, roleplay y conversacion sin restricciones de contenido. La etiqueta "E4B" sugiere una variante de eficiencia (edge) con aproximadamente 4.000 millones de parametros activos, aunque los metadatos del Hub registran 7.463.013.674 parametros de pesos completos.

El modelo se distribuye en decenas de cuantizaciones GGUF (desde IQ1_S de 3,4 GB hasta Q6_K), lo que permite ejecutarlo en hardware de consumo y en entornos de borde (edge-ai). Su relevancia actual radica en que combina capacidades multimodales (vision y audio, segun las etiquetas del repositorio) con un enfoque "uncensored" y "dual-mode", orientado a usuarios de SillyTavern y generacion de texto creativo que necesitan un modelo local sin filtros de rechazo.

La ficha describe el modelo cuantizado; los datos de arquitectura, entrenamiento y contexto del modelo original no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, variante E4B; metadatos indican multimodal omni con vision y audio) |
| Parametros totales | 7.463.013.674 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); repositorio estatico separado con mmproj para vision |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Los metadatos y etiquetas indican que pertenece a la familia Gemma 4 de Google, en su variante E4B, y que es un modelo "omni" multimodal con soporte de vision y audio. El proceso de cuantizacion aplicado por mradermacher utiliza el metodo imatrix (i1), que emplea una matriz de importancia para reducir el error de cuantizacion en pesos sensibles, ofreciendo mejor calidad que las cuantizaciones estaticas equivalentes en tamano.

El modelo base (master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated) ha sido sometido a un proceso de abliteration, una tecnica que identifica y elimina la direccion de activacion asociada al rechazo de peticiones, permitiendo respuestas sin filtros de contenido ("zero-refusal", "dual-mode-uncensored"). No hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta si la cuantizacion i1 afecta a los modulos de vision/audio (mmproj), que se distribuyen por separado en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional y creativo, orientado a roleplay y escritura.
- Modo "dual-mode-uncensored" y "zero-refusal": respuestas sin rechazo de contenido.
- Capacidades multimodales segun etiquetas: vision y audio (los ficheros mmproj para vision estan en el repositorio estatico).
- Soporte multilingue limitado a ingles y chino (en, zh).
- Integracion con herramientas de conversacion como SillyTavern (etiqueta sillytavern).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Roleplay y narrativa interactiva en SillyTavern: el modelo esta optimizado para conversaciones de personaje sin filtros de rechazo, con cuantizaciones Q4_K_M (5,4 GB) que caben en GPUs de consumo y permiten sesiones largas en local.
- Escritura creativa sin restricciones: para autores que necesitan generar ficcion con temas sensibles, el modo uncensored evita rechazos que interrumpen el flujo creativo.
- Asistente conversacional local en hardware de borde: las cuantizaciones IQ1_S (3,4 GB) a IQ3_M (4,8 GB) permiten ejecutar el modelo en portatiles o mini-PC con 8-16 GB de RAM/VRAM.
- Prototipado de aplicaciones multimodales: con los ficheros mmproj del repositorio estatico, puede usarse para experimentar con entrada de imagen y audio en pipelines de vision por computador o transcripcion.
- Investigacion sobre abliteration y seguridad de modelos: el modelo sirve como caso de estudio para evaluar el efecto de eliminar la direccion de rechazo en modelos Gemma 4 y medir el impacto en calidad y seguridad.
- Generacion de contenido en ingles y chino: para aplicaciones bilingues en esos dos idiomas, el modelo cubre ambos sin necesidad de modelos separados.
- Despliegue en entornos con recursos limitados: la variedad de cuantizaciones permite elegir el equilibrio tamano/calidad (Q4_K_S de 5,3 GB como opcion equilibrada, IQ4_XS de 5,1 GB como alternativa de calidad similar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB (IQ1_S) hasta 5,4 GB (Q4_K_M) para los pesos; anadir 1-2 GB para contexto y overhead. Las cuantizaciones mayores (Q5_K_M, Q6_K) requieren mas memoria, no detallada en la informacion disponible.
- GPU recomendadas: no disponible de forma especifica; por tamano, caben en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con margen amplio.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M (5,4 GB) o inferiores en GPUs con 8 GB o mas de VRAM; las cuantizaciones IQ1/IQ2 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio, y cualquier runtime compatible con GGUF; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y la version estatica del mismo cuantizador:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF (este) | 7,46 B (metadatos) | no disponible | apache-2.0 | GGUF i1 (imatrix) | Cuantizacion i1, vision via mmproj en repo estatico |
| Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF | no disponible | no disponible | apache-2.0 | GGUF estatico | Mismo modelo base, cuantizaciones estaticas |
| master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated | no disponible | no disponible | apache-2.0 | safetensors/HF | Modelo base sin cuantizar |
| Gemma 4 E4B original (Google) | no disponible | no disponible | no disponible | no disponible | Modelo de referencia de la familia; no confirmado en la informacion |

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que puede aumentar el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion no evaluado; no hay benchmarks que cuantifiquen la fidelidad factual.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- La licencia apache-2.0 permite uso comercial, pero el modelo base deriva de Gemma 4 de Google; deben revisarse las condiciones de la licencia original de Gemma y las obligaciones de atribucion.
- Las cuantizaciones IQ1/IQ2 tienen calidad muy baja segun las notas del propio autor ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior.
- El repositorio i1 no incluye los ficheros mmproj de vision; para uso multimodal hay que descargarlos del repositorio estatico.
- No se documenta longitud de contexto, por lo que no se puede garantizar el rendimiento en conversaciones largas.
- El modelo esta orientado a roleplay y escritura creativa; su rendimiento en tareas tecnicas (codigo, matematicas) no esta documentado.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF
- Repositorio estatico del mismo cuantizador: https://huggingface.co/mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
