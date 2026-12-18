# mradermacher/unslopper-grpo-i1-GGUF

## Resumen

`mradermacher/unslopper-grpo-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo `akhilaaa3/unslopper-grpo`, un modelo afinado con GRPO (Group Relative Policy Optimization) sobre la familia Gemma 4. El modelo base tiene 7.463.013.674 parametros (aproximadamente 7,5 mil millones) y esta orientado a tareas de tipo conversacional en ingles, con etiquetas que lo vinculan a la competicion "white-circle-halo" y al proyecto "unslopper".

El repositorio proporciona cuantizaciones con metodo imatrix (etiqueta `i1`) en un rango muy amplio de precisiones, desde IQ1_S (3,4 GB) hasta Q6_K (6,3 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo. El autor indica que el modelo base es un modelo de vision, aunque los ficheros mmproj se distribuyen en el repositorio estatico hermano (`mradermacher/unslopper-grpo-GGUF`).

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo afinado con RL (GRPO) en entornos locales mediante llama.cpp y derivados, con licencia Gemma y compatibilidad con endpoints. El repo acumula 4197 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (detalles de capas y atencion no disponibles) |
| Parametros totales | 7.463.013.674 (aproximadamente 7,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix, prefijo i1) |
| Idiomas soportados | ingles (segun la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers/safetensors |
| Tamano del repo | 111,0 GB |
| Modelo base | akhilaaa3/unslopper-grpo |
| Dataset | akhilaaa3/unslopper-ft-gemma-data |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4, segun las etiquetas del repositorio (`gemma4`), y ha sido afinado mediante GRPO, una tecnica de optimizacion de politica por grupo relativo que se emplea habitualmente para ajuste con refuerzo sobre respuestas generadas y evaluadas por recompensa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO; el dataset referenciado es `akhilaaa3/unslopper-ft-gemma-data`.

El repositorio aqui descrito no contiene el modelo original, sino cuantizaciones GGUF producidas con metodo imatrix (fichero `unslopper-grpo.imatrix.gguf` de 0,1 GB), lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas. El autor indica que el modelo base es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico `mradermacher/unslopper-grpo-GGUF`. No se dispone de informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline de transformers.
- Capacidad de vision declarada por el autor de las cuantizaciones (requiere ficheros mmproj del repositorio estatico).
- Afinado con GRPO, lo que sugiere optimizacion para tareas con recompensa verificable, aunque no se especifican cuales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte de otros idiomas.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Ejecucion local de un modelo afinado con RL en equipos de consumo: las cuantizaciones Q4_K_M (5,4 GB) o IQ4_XS (5,1 GB) permiten cargar el modelo en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, algo inviable con el modelo en precision completa.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y afinado con GRPO, por lo que es adecuado para experimentar con respuestas ajustadas por recompensa en entornos de desarrollo sin infraestructura cloud.
- Evaluacion de tecnicas de cuantizacion imatrix: el repositorio incluye el fichero imatrix y 24 variantes de cuantizacion, lo que permite comparar calidad y tamano en un mismo modelo para investigacion sobre compresion.
- Despliegue en entornos con recursos muy limitados: las variantes IQ1_S (3,4 GB) e IQ2_XXS (3,6 GB) permiten ejecutar el modelo en GPUs de 4-6 GB o incluso en CPU, a costa de calidad, para tareas de generacion sencilla.
- Integracion en pipelines de inferencia compatibles con endpoints: la etiqueta `endpoints_compatible` indica que el modelo puede servirse mediante infraestructura de endpoints de Hugging Face o servidores compatibles con la API de transformers.
- Experimentacion con modelos de vision en local: si se descargan los ficheros mmproj del repositorio estatico, el modelo puede emplearse para tareas de comprension de imagenes en ingles, aunque no se detallan capacidades concretas.
- Fine-tuning posterior o destilacion: al estar disponible el modelo base `akhilaaa3/unslopper-grpo` en transformers, se puede usar como punto de partida para ajustes adicionales antes de cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 3,4 GB para IQ1_S, 3,9 GB para IQ2_M, 4,8 GB para IQ3_M, 5,1 GB para IQ4_XS, 5,4 GB para Q4_K_M y 6,3 GB para Q6_K, mas overhead de contexto y KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q6; A100 y H100 para el modelo en precision completa o para servir en produccion.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones IQ2-IQ3, y de forma comoda en 12 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| unslopper-grpo-i1-GGUF (este) | 7,5 B | no disponible | gemma | GGUF (24 cuantizaciones) | Afinado con GRPO, etiqueta de vision, solo ingles |
| mradermacher/unslopper-grpo-GGUF | 7,5 B | no disponible | gemma | GGUF estatico | Mismo modelo base, cuantizaciones estaticas y mmproj |
| akhilaaa3/unslopper-grpo | 7,5 B | no disponible | gemma | transformers/safetensors | Modelo base sin cuantizar |
| Gemma 4 (familia base) | no disponible | no disponible | gemma | safetensors, GGUF | Modelo original de Google del que deriva la arquitectura |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma y entrenarse solo en ingles, es probable que herede sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no cuantificado; las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad y aumentan el riesgo de respuestas incoherentes.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no se especifica, por lo que no se debe asumir una ventana concreta sin verificar el modelo base.
- Restricciones de licencia: la licencia es Gemma, que impone condiciones de uso (politica de uso prohibido de Google); es necesario revisar los terminos antes de uso comercial.
- Caveat importante: este repositorio contiene cuantizaciones, no el modelo original; para tareas de vision hay que descargar los ficheros mmproj del repositorio estatico `mradermacher/unslopper-grpo-GGUF`.
- El modelo base esta asociado a una competicion ("white-circle-halo-competition") y a un dataset especifico; su generalizacion fuera de ese dominio no esta documentada.
- El tamano del repo (111,0 GB) incluye todas las variantes; descargar el repositorio completo no es necesario si solo se quiere una cuantizacion concreta.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/unslopper-grpo-i1-GGUF
- Repositorio GGUF estatico (incluye mmproj): https://huggingface.co/mradermacher/unslopper-grpo-GGUF
- Modelo base: https://huggingface.co/akhilaaa3/unslopper-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/akhilaaa3/unslopper-ft-gemma-data
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#unslopper-grpo-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
