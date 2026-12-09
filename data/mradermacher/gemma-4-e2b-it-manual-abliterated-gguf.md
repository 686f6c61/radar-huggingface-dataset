# mradermacher/gemma-4-E2B-it-manual-abliterated-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo `sujansharma2060/gemma-4-E2B-it-manual-abliterated`, una variante "abliterated" (es decir, con el comportamiento de rechazo atenuado o eliminado mediante intervención sobre los pesos) de un modelo de la familia Gemma 4 de Google, en su variante E2B e instruida (it). El trabajo de cuantización lo firma mradermacher, un autor habitual en el ecosistema GGUF conocido por publicar versiones estáticas de modelos populares para su uso con llama.cpp y derivados. El modelo base cuenta con 4.628.569.635 parámetros totales según los pesos en safetensors, lo que lo sitúa en la gama de modelos pequeños-medianos ejecutables en hardware de consumo.

La relevancia de este artefacto es doble. Por un lado, ofrece el modelo en formatos GGUF listos para usar con llama.cpp, Ollama o LM Studio, con un abanico amplio de cuantizaciones que van desde Q2_K (3,1 GB) hasta f16 (9,4 GB), pasando por las recomendadas Q4_K_M y Q4_K_S (3,5 GB). Por otro, incluye ficheros mmproj (Q8_0 y f16) que actúan como suplemento multimodal, lo que indica que el modelo base conserva capacidades de visión que pueden habilitarse en el runtime adecuado.

Conviene subrayar que la model card del repositorio es puramente operativa: describe los ficheros, sus tamaños y recomendaciones de uso, pero no aporta información sobre arquitectura, datos de entrenamiento, licencia o idiomas. La mayor parte de las especificaciones técnicas de esta ficha se derivan del recuento de parámetros y de los ficheros publicados, no de documentación oficial del autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, variante E2B; transformer, detalles no publicados en la información disponible) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; adicionalmente mmproj-Q8_0 y mmproj-f16 para el componente multimodal |
| Idiomas soportados | en (inglés, según la model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. Por el nombre (`gemma-4-E2B-it`) se infiere que pertenece a la familia Gemma 4 de Google en una variante E2B e instruida, pero la model card no detalla si se trata de un transformer denso, un modelo con mezcla de expertos o una arquitectura híbrida. El recuento de parámetros (4,63 mil millones) corresponde al modelo base en precisión completa según los safetensors del repositorio de origen.

El aspecto diferencial de esta variante es el proceso de "abliteration" aplicado por el autor del modelo base: una intervención sobre los pesos orientada a reducir o eliminar los comportamientos de rechazo aprendidos durante el ajuste por instrucciones. La model card no documenta la metodología concreta, el volumen de datos de entrenamiento, la composición del corpus ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible a partir de las fuentes consultadas.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat instruido (`it`).
- Capacidades multimodales: la presencia de ficheros `mmproj` sugiere soporte de entrada de imágenes cuando se carga el proyector correspondiente en llama.cpp.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que amplía el rango de respuestas generadas pero incrementa el riesgo de contenido no filtrado.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base instruido.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso agéntico en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card del modelo base.
- No se confirma modo "thinking" ni otras capacidades especiales más allá de la multimodalidad implícita.

## Casos de uso

- Experimentación con modelos abliterated en local: investigadores que estudian el efecto de la eliminación del rechazo sobre la distribución de respuestas pueden cargar la cuantización Q4_K_M en llama.cpp y comparar con el modelo original.
- Prototipado de asistentes conversacionales en inglés sobre hardware de consumo: con 3,5 GB en Q4_K_M, el modelo cabe en GPUs de 6-8 GB y permite iterar rápidamente en el diseño de prompts.
- Análisis de imágenes en pipelines ligeros: cargando el fichero `mmproj-f16` junto con la cuantización de texto, se puede emplear para descripción de imágenes o extracción de información visual en entornos con recursos limitados.
- Evaluación de seguridad y red teaming: la naturaleza abliterated lo convierte en un sujeto útil para probar filtros y clasificadores de contenido, ya que genera respuestas que un modelo alineado rechazaría.
- Generación de texto creativo sin restricciones de estilo: escritura de ficción, guiones o material divulgativo donde el modelo alineado tendería a autocensurarse.
- Despliegue en entornos air-gapped: al ser GGUF y ejecutable con llama.cpp, puede operar sin conexión en estaciones de trabajo con GPU modesta, útil para laboratorios con requisitos de confidencialidad.
- Fine-tuning ligero o experimentación con LoRA sobre el modelo base: las cuantizaciones Q8_0 y f16 sirven como referencia de calidad para comparar con adaptaciones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo texto): aproximadamente 3,5 GB en Q4_K_M, 3,1 GB en Q2_K, 5,0 GB en Q8_0 y 9,4 GB en f16 (los tamaños de fichero son una cota inferior razonable de la VRAM necesaria).
- Para uso multimodal hay que sumar el tamaño del proyector: 0,7 GB (mmproj-Q8_0) o 1,1 GB (mmproj-f16).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 no son necesarias para este tamaño, pero funcionarían con throughput muy alto.
- Cabe en GPUs de consumo: sí, desde una GTX 1660 6 GB con Q4_K_S hasta una RTX 4090 con f16 sin problemas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. Para el componente multimodal se requiere una versión de llama.cpp con soporte de `mmproj` (llava/clip).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán de la GPU, del backend y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-E2B-it-manual-abliterated-GGUF (este) | 4,63 B | no disponible | no disponible | GGUF | Variante abliterated, multimodal via mmproj |
| sujansharma2060/gemma-4-E2B-it-manual-abliterated | 4,63 B | no disponible | no disponible | safetensors | Modelo base del que se derivan estas cuantizaciones |
| Modelo Gemma original de Google (variante equivalente) | no disponible | no disponible | Gemma Terms of Use (habitual en la familia) | safetensors, GGUF | Alineado, sin abliteration; licencia y contexto no confirmados para esta variante concreta |

La comparación con alternativas de la misma categoría (por ejemplo, Llama 3.2 3B, Qwen2.5 3B o Phi-3.5-mini) no puede completarse con rigor porque no se dispone de benchmarks ni de la licencia del modelo base en la información consultada.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio ni en la model card; no se puede asumir uso comercial sin verificar los términos del modelo base de Google (habitualmente los Gemma Terms of Use).
- El proceso de abliteration elimina o reduce los rechazos del modelo, lo que implica un riesgo elevado de generar contenido dañino, sesgado o inapropiado sin filtros. No es adecuado para aplicaciones orientadas al público sin capas adicionales de moderación.
- Riesgo de alucinación inherente a un modelo de 4,6 B parámetros; la cuantización Q2_K y Q3_K_M degradan aún más la calidad según advierte el propio autor.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está garantizado.
- La información sobre arquitectura, contexto y entrenamiento no está publicada; cualquier decisión de producción basada en estas especificaciones debe validarse empíricamente.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo día (2026-12-06), lo que sugiere un artefacto reciente y sin validación comunitaria extensa.
- Las cuantizaciones son estáticas; el autor indica que no hay versiones ponderadas/imatrix disponibles en el momento de publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-E2B-it-manual-abliterated-GGUF
- Modelo base: https://huggingface.co/sujansharma2060/gemma-4-E2B-it-manual-abliterated
- Página de overview del autor: https://hf.tst.eu/model#gemma-4-E2B-it-manual-abliterated-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
