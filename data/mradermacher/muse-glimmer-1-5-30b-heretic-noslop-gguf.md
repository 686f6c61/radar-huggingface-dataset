# mradermacher/Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF es la version cuantizada en formato GGUF del modelo SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop, publicada por mradermacher. El modelo base es un LLM de tipo vision-language de aproximadamente 27.850 millones de parametros (etiquetado comercialmente como 30B), con pesos en safetensors y arquitectura de transformers, orientado a conversacion multirronda. La model card lo etiqueta como "heretic", "abliterated" y "uncensored", lo que indica que se ha aplicado tecnicas de ablacion para reducir rechazos y restricciones de alineamiento, junto con el calificativo "NoSlop" que sugiere un ajuste orientado a reducir respuestas genericas o de relleno.

Esta publicacion es relevante para desarrolladores que quieran ejecutar el modelo en hardware local o en infraestructura moderada mediante runtimes compatibles con GGUF (llama.cpp, Ollama, LM Studio, etc.). El repositorio ofrece un abanico completo de cuantizaciones estaticas, desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), ademas de ficheros mmproj (Q8_0 y f16) para el componente multimodal. La licencia declarada es Apache-2.0 y el idioma principal es el ingles.

El modelo se publico el 21 de diciembre de 2026 y lleva actualizado desde el 22 de diciembre de 2026, con 16.150 descargas y 2 likes en el momento de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo multimodal vision-language; detalles concretos no disponibles) |
| Parametros totales | 27.854.794.240 (~27,9B; etiquetado como 30B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (segun model card; no disponible el detalle multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); el modelo base esta en safetensors / transformers |

Tamano del repositorio: 197,5 GB. Tamanos de fichero por cuantizacion:

| Cuantizacion | Tamano (GB) | Notas de la model card |
|---|---:|---|
| Q2_K | 10,8 | |
| Q3_K_S | 12,6 | |
| Q3_K_M | 13,8 | Calidad mas baja |
| Q3_K_L | 14,8 | |
| IQ4_XS | 15,4 | |
| Q4_K_S | 16,2 | Rapida, recomendada |
| Q4_K_M | 17,0 | Rapida, recomendada |
| Q5_K_S | 19,4 | |
| Q5_K_M | 19,9 | |
| Q6_K | 23,0 | Muy buena calidad |
| Q8_0 | 29,7 | Rapida, mejor calidad |
| mmproj-Q8_0 | 2,2 | Suplemento multimodal |
| mmproj-f16 | 3,9 | Suplemento multimodal |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop mas alla de que se distribuye bajo la libreria transformers y que esta etiquetado como vision-language. Los metadatos del repositorio cuantizado indican que se ha generado con un proceso de conversion y cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), lo que implica que el modelo fuente venia en formato Hugging Face. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre tecnicas de alineamiento como RLHF o DPO.

Las etiquetas "heretic" y "abliterated" apuntan a un procesado posterior de ablacion de direcciones de rechazo, y "NoSlop" parece referirse a un ajuste para evitar respuestas genericas. Del componente vision se sabe unicamente que existen ficheros mmproj (proyeccion multimodal) separados, compatibles con llama.cpp. No se ha publicado informacion sobre decodificacion especulativa, atencion lineal ni otras innovaciones tecnicas en la documentacion disponible.

## Capacidades

- Generacion de texto y conversacion multirronda (el repo esta etiquetado como conversational).
- Capacidades vision-language: existe un proyector multimodal (mmproj) que habilita la entrada de imagenes, segun la etiqueta "vision-language".
- Modelo sin censura relativa (etiquetas "abliterated" y "uncensored"), orientado a reducir rechazos en dominios sensibles.
- Comportamiento ajustado para reducir respuestas de relleno ("noslop").
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y modo de razonamiento explicito: no disponible.
- Capacidades multilingues: el modelo declara solo ingles; no hay evidencia de soporte robusto de otros idiomas.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistentes conversacionales en local para desarrolladores: desplegando el modelo con llama.cpp u Ollama en cuantizacion Q4_K_M (17 GB) se obtiene un asistente generalista sin dependencia de APIs externas. Es adecuado porque la cuantizacion reduces el pico de VRAM a un rango asequible para GPUs de 24 GB.
- Analisis de imagenes en flujos de trabajo internos: usando el mmproj (Q8_0, 2,2 GB) junto con un modelo cuantizado se pueden procesar capturas de pantalla, diagramas o documentos escaneados para extraer texto o descripciones. Es util en entornos donde no se pueden subir imagenes a servicios en la nube.
- Generacion de contenido sin restricciones de filtros: el ajuste abliterated/uncensored permite aplicaciones editoriales (ficcion adulta, contenido sensible) donde los modelos alineados estandar rechazan peticiones. El operador debe asumir la responsabilidad de moderacion.
- Investigacion sobre alineamiento y seguridad: este tipo de modelo sirve como referencia para estudiar el efecto de la ablacion en el comportamiento, la utilidad y los sesgos, comparandolo con el modelo base original no abliterado.
- Prototipado de agentes multimodales offline: en pipelines experimentales donde se requieren agentes que vean imagenes y conversen sin latencia de red, el modelo puede ejecutarse en un servidor local con llama.cpp y exponer una API estilo OpenAI.
- Evaluacion de cuantizaciones: el repositorio ofrece 11 variantes GGUF y dos proyector multimodales, ideales para medir la relacion calidad/tamano y decidir el equilibrio para produccion segun el hardware disponible.
- Despliegue en portatiles o estaciones de trabajo con 32-64 GB de RAM: en Q2_K o Q3_K se puede ejecutar en CPU/RAM, util para tareas de generacion de texto y vision en entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes. El autor mradermacher menciona un grafico de perplejidad de ikawrakow (enlace incluido en la card) para comparar tipos de cuantizacion de baja calidad, pero no se aportan numeros concretos del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (incluyendo overhead de contexto, aprox.):
  - Q2_K (10,8 GB): ~12-14 GB de VRAM.
  - Q4_K_M (17,0 GB): ~19-22 GB de VRAM.
  - Q8_0 (29,7 GB): ~32-36 GB de VRAM.
- Sumar ~2,2 GB (mmproj-Q8_0) o ~3,9 GB (mmproj-f16) si se usa el componente vision.
- GPUs recomendadas:
  - Consumer: RTX 4090 (24 GB) puede ejecutar Q4_K_S o Q4_K_M en inferencia de texto; con vision habra que reducir contexto o cuantizacion.
  - Profesional: A100 40/80 GB, H100, RTX A6000 (48 GB); tambien multiples GPUs en paralelo.
  - Para Q8_0 se recomienda una GPU de 40 GB o superior.
- Cabe en consumer GPU: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q2_K a Q4_K_M (texto); en GPUs de 12-16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime que soporte GGUF; para versiones i-quant, mradermacher publica el repo i1-GGUF (enlace abajo). vLLM y TGI no consumen GGUF directamente, por lo que se deberia usar el modelo base en safetensors con esas herramientas.
- Latencia y throughput: no disponibles. No se han publicado mediciones.
- Traslado de ficheros multiparte: la card remite al README de TheBloke para concatenar ficheros divididos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF | ~27,9B | No disponible | No disponible | Apache-2.0 | Hugging Face (GGUF) |
| Modelo base sin cuantizar (SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop) | ~27,9B | No disponible | No disponible | Apache-2.0 | Hugging Face (safetensors) |
| Versiones i-quant (mradermacher/Muse-Glimmer-1.5-30B-Heretic-NoSlop-i1-GGUF) | ~27,9B | No disponible | No disponible | Apache-2.0 | Hugging Face (i1-GGUF) |
| Otros 30B abliterated en GGUF | No disponible | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables alternativos evaluados con los mismos benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored": puede generar contenido sensible (violencia, contenido sexual, instrucciones peligrosas) que otros modelos filtran. Requiere moderacion externa en produccion.
- Sesgos conocidos: no disponibles; al tratarse de un modelo de entrenamiento principalmente en ingles, es previsible un sesgo cultural anglosajon, aunque no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; se debe asumir riesgo estandar de un LLM de este tamano.
- Limitacion de idioma: el modelo declara solo ingles; el rendimiento en castellano no esta verificado y puede degradarse.
- Contexto maximo desconocido: no se ha documentado la longitud de contexto, lo que complica dimensionar el KV cache y las tareas de contexto largo.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M, Q3_K_S) pueden degradar notablemente la calidad; la card las etiqueta explicitamente como de calidad mas baja o desaconsejada.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar por separado la licencia del modelo base original y las obligaciones de atribucion al cuantizador y al autor original.
- El componente vision solo se ha probado, presumiblemente, con llama.cpp; el soporte en otros runtimes puede variar.
- Al ser una cuantizacion estatica generada automaticamente, no ha pasado una validacion cualitativa publicada por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF
- Modelo base: https://huggingface.co/SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop
- Versiones i-quant (weighted/imatrix): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Heretic-NoSlop-i1-GGUF
- Pagina de resumen de descargas del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF
- README de referencia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
