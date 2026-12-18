# mradermacher/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS-GGUF

## Resumen

MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS-GGUF es la version cuantizada en formato GGUF del modelo de fusion MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS, desarrollado por DavidAU y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 12.250 millones de parametros obtenido mediante tecnicas de merge (mergekit), orientado a generacion de texto conversacional en ingles. La ficha se centra en la distribucion GGUF, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta publicacion radica en que ofrece 11 variantes de cuantizacion (desde Q2_K de 4,9 GB hasta Q8_0 de 13,1 GB), lo que facilita el despliegue local en GPU consumer con distintos compromisos de calidad y memoria. El modelo base combina linajes Gutenberg y Lyra4, aunque la model card no detalla la receta de fusion ni los datos de entrenamiento.

No se dispone de informacion sobre licencia, arquitectura interna detallada, longitud de contexto ni resultados de benchmarks en la documentacion proporcionada, por lo que estos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible; modelo de fusion con mergekit) |
| Parametros totales | 12.247.782.400 (~12,25 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 84,7 GB con todas las variantes) |
| Modelo base | DavidAU/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS |
| Cuantizador | mradermacher |
| Libreria | transformers |
| Descargas / likes | 308 / 2 |
| Fecha de creacion | 2024-10-11 |

## Arquitectura y entrenamiento

El modelo es una fusion (merge) de modelos de lenguaje de tipo transformer, generada con mergekit segun las etiquetas del repositorio. Los nombres de los linajes (Gutenberg y Lyra4) sugieren la combinacion de dos modelos base de aproximadamente 12B, pero la model card no especifica la tecnica concreta de fusion (SLERP, TIES, DARE, etc.), ni la composicion exacta de los modelos de origen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o instruction tuning. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica adicional es que las cuantizaciones se generaron con quantize_version 2 y output_tensor_quantised 1, y que existe una version con cuantizaciones ponderadas/imatrix en el repositorio hermano i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" y el pipeline de transformers.
- Razonamiento y generacion de texto general, derivado de la naturaleza del modelo base (no verificado con benchmarks).
- Compatible con endpoints (etiqueta "endpoints_compatible"), lo que permite su uso en infraestructuras de inferencia estandar.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de texto creativo en local: el modelo puede ejecutarse en GPU consumer mediante llama.cpp con cuantizaciones Q4_K_M (7,6 GB), adecuado para escritura asistida y generacion de ficcion en ingles.
- Chat conversacional offline: con la variante Q5_K_M (8,8 GB) se puede desplegar un asistente conversacional en una RTX 4090 o similar, sin dependencia de servicios en la nube.
- Prototipado de aplicaciones de IA: al ser compatible con endpoints y transformers, sirve para validar pipelines de inferencia antes de migrar a modelos mayores.
- Educacion e investigacion: permite estudiar el efecto de las tecnicas de fusion de modelos comparando el modelo base con sus cuantizaciones.
- Evaluacion de cuantizaciones: el rango de 11 variantes permite analizar el compromiso entre tamano, velocidad y perplejidad en un mismo modelo.
- Despliegue en entornos con memoria limitada: la variante Q2_K (4,9 GB) o Q3_K_S (5,6 GB) permite ejecutar el modelo en GPU de 6-8 GB de VRAM, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,9 GB
  - Q3_K_S: ~5,6 GB
  - Q4_K_M: ~7,6 GB (recomendado por el autor como rapido)
  - Q5_K_M: ~8,8 GB
  - Q6_K: ~10,2 GB
  - Q8_0: ~13,1 GB
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4090 24 GB para Q6_K/Q8_0 con contexto amplio; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, desde GPUs de 6-8 GB con cuantizaciones bajas hasta 12-16 GB con cuantizaciones medias.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers y vLLM/TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS-GGUF | ~12,25 B | No disponible | No disponible | GGUF | Fusion con 11 cuantizaciones, solo ingles |
| Modelo base DavidAU/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS | ~12,25 B | No disponible | No disponible | safetensors (presumible) | Pesos originales sin cuantizar |
| Alternativas de ~12-13B (p. ej. Mistral-Nemo-12B) | ~12 B | 128K (en Mistral-Nemo) | Apache 2.0 (en Mistral-Nemo) | safetensors/GGUF | Datos no verificados en esta ficha; se citan como referencia de categoria |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de usarlo en produccion.
- Solo ingles: el modelo no esta orientado a otros idiomas, incluido el castellano.
- Riesgo de alucinacion: al no haber benchmarks publicados, no se puede evaluar su fiabilidad factual.
- Modelo de fusion sin documentacion de entrenamiento: la receta de merge y los datos de origen no estan detallados, lo que dificulta auditar sesgos o comportamientos.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; el propio autor recomienda Q4_K_M o superiores para uso practico.
- Repositorio de 84,7 GB: requiere espacio en disco considerable si se descargan todas las variantes.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS-GGUF
- Modelo base: https://huggingface.co/DavidAU/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
