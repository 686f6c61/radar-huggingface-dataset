# mradermacher/Qwen3.5-9B-Aggressive-RP-i1-GGUF

## Resumen

`mradermacher/Qwen3.5-9B-Aggressive-RP-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por mradermacher (el conocido "quantizer" de la comunidad open source) a partir del modelo `yesessesa/Qwen3.5-9B-Aggressive-RP`, un modelo de 8.953.803.264 parámetros obtenido mediante fusión (mergekit) sobre la familia Qwen3.5-9B y afinado para roleplay ("RP") con un estilo descrito como "agresivo" por su nombre. El repositorio original no es el modelo base de Qwen, sino un merge comunitario derivado, y esta versión i1 aplica cuantización con matriz de importancia (imatrix) para mejorar la calidad de los formatos de baja precisión.

El interés práctico de esta ficha radica en que permite ejecutar un modelo de ~9B parámetros en hardware de consumo mediante formatos GGUF que van de 3,0 GB (IQ1_S) a 7,5 GB (Q6_K), con la opción recomendada Q4_K_M en torno a 5,8 GB. La model card indica además que se trata de un modelo con capacidad de visión, con ficheros `mmproj` disponibles en el repositorio estático del autor. No se dispone de información sobre licencia, idiomas oficiales ni longitud de contexto en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (detalles exactos no disponibles); modelo de fusión vía mergekit |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantización i1 con imatrix) |
| Idiomas soportados | Inglés (`en` en la model card); resto no disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base se distribuye en formato transformers |
| Tamano del repo | 112,0 GB (incluye todas las cuantizaciones) |
| Modelo base | yesessesa/Qwen3.5-9B-Aggressive-RP |
| Herramienta de cuantizacion | mradermacher (imatrix / i1) |

## Arquitectura y entrenamiento

El modelo subyacente es un merge de la familia Qwen3.5-9B (etiquetas `mergekit` y `merge` en la model card), lo que implica que `yesessesa/Qwen3.5-9B-Aggressive-RP` se construyó combinando los pesos de dos o más checkpoints derivados de Qwen3.5-9B, presumiblemente para reforzar un estilo de respuesta de roleplay "agresivo" o dominante. La model card no documenta los componentes concretos del merge, los hiperparámetros de mergekit ni si hubo un posterior ajuste fino supervisado o RLHF/DPO.

La cuantización i1 de mradermacher utiliza una matriz de importancia (`imatrix.gguf`, 0,1 GB) calculada sobre un corpus de calibración para asignar más bits a los tensores más sensibles, lo que mejora la perplejidad de los formatos IQ frente a las cuantizaciones estándar de igual tamaño. La model card menciona además que se trata de un modelo de visión, con ficheros `mmproj` (proyector multimodal) alojados en el repositorio estático `mradermacher/Qwen3.5-9B-Aggressive-RP-GGUF`. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni innovaciones de decodificación.

## Capacidades

- Generación de texto en inglés, orientada a conversación de roleplay con un tono descrito por el autor como "agresivo".
- Capacidad multimodal de visión declarada por la model card (requiere el fichero `mmproj` del repositorio estático).
- Ejecución local en CPU, GPU o entornos híbridos mediante llama.cpp y derivados.
- Compatible con endpoints tipo OpenAI (`endpoints_compatible` en los tags), lo que facilita su integración en servidores de inferencia.
- No se documentan capacidades específicas de tool calling, function calling, agentes o razonamiento multi-paso; no disponibles.
- Capacidades multilingües limitadas al inglés según la model card; resto no disponible.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- **Roleplay y ficción interactiva local**: el modelo está afinado específicamente para conversación de personajes con tono agresivo, por lo que es adecuado para proyectos de narrativa interactiva o chatbots de personaje ejecutados en un portátil con GPU de 8 GB usando Q4_K_M (~5,8 GB).
- **Prototipado de asistentes conversacionales en inglés**: gracias a la compatibilidad con endpoints OpenAI, puede desplegarse detrás de un servidor llama.cpp u Ollama para probar flujos de chat multi-turno antes de pasar a un modelo mayor.
- **Investigación sobre merges y cuantización**: el repositorio sirve como caso de estudio reproducible de cómo un merge comunitario de Qwen3.5-9B se degrada (o no) al aplicar cuantizaciones IQ de 1 a 4 bits, con la matriz de importancia incluida para recalcular cuantizaciones propias.
- **Evaluación de visión en modelos pequeños**: si se descarga el `mmproj` del repositorio estático, puede usarse para probar descripción de imágenes y diálogo multimodal en hardware de consumo con llama.cpp.
- **Generación de diálogo de personaje para videojuegos indie**: el tamaño de 3 a 6 GB permite incrustar el modelo en un pipeline de escritorio para generar líneas de NPC en inglés sin depender de APIs externas.
- **Banco de pruebas de seguridad y filtrado**: al ser un modelo explícitamente orientado a un estilo "agresivo", resulta útil como caso adversario para calibrar filtros de contenido y clasificadores de toxicidad en pipelines de moderación.
- **Despliegue en entornos sin conexión**: las cuantizaciones Q2_K a IQ3_M (3,9-4,6 GB) permiten ejecutar el modelo en máquinas con 8 GB de RAM y sin GPU, útil para demos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (solo pesos, sin KV cache): IQ1_S ~3,0 GB; IQ2_M ~3,8 GB; IQ3_M ~4,6 GB; IQ4_XS ~5,4 GB; Q4_K_M ~5,8 GB (recomendado); Q5_K_M ~6,6 GB; Q6_K ~7,5 GB.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 12 GB para Q4_K_M con contexto moderado; RTX 4090 24 GB para Q5_K_M/Q6_K con contexto amplio; A100/H100 solo si se necesita servir muchas peticiones concurrentes.
- **Cabe en GPU de consumo**: sí, desde GPUs de 6-8 GB con cuantizaciones IQ3/IQ4, y en GPUs de 12 GB o más con Q4_K_M o Q5_K_M.
- **Opciones de despliegue**: llama.cpp (recomendado para GGUF), Ollama, LM Studio, llama-cpp-python, servidores compatibles con la API de OpenAI; los ficheros `mmproj` requieren llama.cpp con soporte multimodal.
- **Latencia y throughput estimados**: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.
- **Nota**: el repositorio ocupa 112 GB en total, pero solo es necesario descargar el fichero GGUF de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen3.5-9B-Aggressive-RP-i1-GGUF | ~8,95B | No disponible | No disponible | GGUF i1 | Merge comunitario de Qwen3.5-9B afinado para RP; cuantizaciones de 3,0 a 7,5 GB |
| yesessesa/Qwen3.5-9B-Aggressive-RP | ~8,95B | No disponible | No disponible | Transformers | Modelo base sin cuantizar del que deriva este repositorio |
| mradermacher/Qwen3.5-9B-Aggressive-RP-GGUF | ~8,95B | No disponible | No disponible | GGUF estático | Cuantizaciones estáticas (no i1) del mismo modelo; incluye `mmproj` |
| Qwen3.5-9B (modelo oficial de la familia) | ~9B | No disponible en la información | No disponible en la información | Transformers / GGUF | Modelo original sin el ajuste de roleplay; referencia para comparar la deriva del merge |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas variantes frente a otros modelos de ~9B.

## Limitaciones y advertencias

- **Licencia no especificada**: la model card no indica licencia; antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base `yesessesa/Qwen3.5-9B-Aggressive-RP` y de la familia Qwen3.5-9B original.
- **Sesgos y contenido**: el ajuste "Aggressive-RP" puede producir respuestas hostiles, soeces o sexualmente explícitas según el prompt; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- **Riesgo de alucinación**: al ser un merge de ~9B sin benchmarks publicados, la fiabilidad factual no está verificada; no debe usarse para tareas de conocimiento crítico sin validación.
- **Idioma**: la model card solo declara inglés; el rendimiento en castellano no está garantizado.
- **Contexto desconocido**: no se documenta la longitud de contexto soportada, por lo que hay que probarla empíricamente antes de usarla en conversaciones largas.
- **Cuantizaciones muy bajas**: IQ1_S e IQ1_M (3,0-3,1 GB) están marcadas por el propio autor como "for the desperate" y "mostly desperate"; Q2_K_S se etiqueta como "very low quality". No se recomiendan para producción.
- **Visión condicionada**: la capacidad multimodal requiere descargar el `mmproj` del repositorio estático; sin él, el modelo funciona solo como texto.
- **Origen comunitario**: no es un modelo oficial de Qwen; el soporte y la trazabilidad del merge son limitados.
- **Repositorio de 112 GB**: descargar el repositorio completo es innecesario y costoso; hay que seleccionar un único fichero GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-9B-Aggressive-RP-i1-GGUF
- Modelo base: https://huggingface.co/yesessesa/Qwen3.5-9B-Aggressive-RP
- Repositorio de cuantizaciones estáticas (incluye `mmproj`): https://huggingface.co/mradermacher/Qwen3.5-9B-Aggressive-RP-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Qwen3.5-9B-Aggressive-RP-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad por tipo de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
