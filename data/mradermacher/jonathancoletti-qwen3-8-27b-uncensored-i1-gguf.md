# mradermacher/JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF

## Resumen

JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF es la versión cuantizada en formato GGUF del modelo JonathanColetti-Qwen3.8-27B-Uncensored, publicado por el usuario jaromer en Hugging Face. La cuantización la firma mradermacher, un actor conocido en el ecosistema por producir quants con matriz de importancia (imatrix) para modelos de gran tamano. El modelo base parte de la familia Qwen 3.8 (27.320.697.856 parametros reales segun los safetensors del repositorio) y ha sido sometido a un proceso de "abliteration" que elimina los rechazos aprendidos por alineamiento, dando lugar a un modelo etiquetado como uncensored.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un mismo paquete: un tamano de 27B apto para hardware de consumo con cuantizaciones agresivas, soporte declarado de vision (con ficheros mmproj en el repositorio estatico hermano) y una ventana de contexto que, aunque no se explicita en la model card, hereda las capacidades del Qwen subyacente. La licencia Apache 2.0 facilita su uso comercial sin las restricciones tipicas de otros modelos abliterated.

El repositorio acumula 26.291 descargas y un tamano total de 280,5 GB, lo que refleja el conjunto completo de cuantizaciones disponibles (desde i1-Q2_K de 11 GB hasta i1-Q6_K de 22,5 GB). La model card es minimalista: no incluye datos de entrenamiento, benchmarks ni detalles de arquitectura mas alla de las etiquetas, por lo que buena parte de las especificaciones tecnicas de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen 3.8; detalles no disponibles) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen 3.8 y de la etiqueta "mtp" (multi-token prediction), que sugiere el uso de cabeceras de prediccion multi-token durante el entrenamiento o la inferencia. El modelo es un transformer decoder-only de 27,3B parametros, sin indicios de que sea una mezcla de expertos. La etiqueta "vision" confirma que el modelo incorpora capacidad multimodal, con ficheros mmproj distribuidos en el repositorio estatico hermano (JonathanColetti-Qwen3.8-27B-Uncensored-GGUF).

El proceso de "abliteration" aplicado al modelo base consiste en la modificacion de las direcciones de rechazo en el espacio de activaciones para eliminar las respuestas de negativa aprendidas durante el alineamiento. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO posteriores. Las cuantizaciones i1 de mradermacher emplean una matriz de importancia (imatrix) generada con el propio modelo, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano; la model card incluye recomendaciones explicitas (por ejemplo, IQ3_XXS sobre Q2_K, o IQ3_S sobre Q3_K_M).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones sin las restricciones de rechazo tipicas de modelos alineados (comportamiento "uncensored").
- Capacidad de vision declarada mediante la etiqueta "vision" y los ficheros mmproj del repositorio estatico.
- Prediccion multi-token (etiqueta "mtp"), potencialmente util para decodificacion especulativa.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") para despliegue como servicio.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Idiomas adicionales al ingles y chino: no disponibles.

## Casos de uso

- Generacion creativa sin filtros: el proceso de abliteration permite usar el modelo para escritura de ficcion con tematicas adultas o violentas sin que el modelo se niegue, algo que los modelos alineados estandar bloquean con frecuencia.
- Investigacion sobre alineamiento y seguridad: util para estudiar como responde un modelo sin rechazos aprendidos frente a prompts sensibles, comparandolo con su contrapartida alineada y midiendo diferencias en tasas de negativa.
- Procesamiento de documentos en chino e ingles: con 27B parametros y capacidad multimodal declarada, puede emplearse para extraer y resumir informacion de documentos e imagenes en entornos bilingues.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1-Q4_K_M (16,9 GB) e i1-IQ4_XS (15,4 GB) caben en GPUs de consumo con 24 GB de VRAM, permitiendo inferencia privada sin dependencia de APIs externas.
- Prototipado de asistentes conversacionales: la ventana de contexto (no especificada) y el soporte multi-turno lo hacen adecuado para construir demos de chatbots con llama.cpp u Ollama antes de migrar a un modelo mayor.
- Analisis de imagenes en pipelines internos: si se carga junto con el mmproj correspondiente, puede emplearse para descripcion de imagenes o extraccion de texto en flujos donde no se requiere el filtrado de un modelo alineado.
- Fine-tuning posterior: al estar bajo Apache 2.0 y disponible en safetensors en el modelo base, puede servir como punto de partida para ajustes especificos de dominio sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo completo en GPU): entre 11 GB (i1-Q2_K) y 22,5 GB (i1-Q6_K) solo para los pesos, mas overhead de contexto y cache KV.
- Cuantizaciones recomendadas por el autor: i1-Q4_K_M (16,9 GB) como opcion equilibrada y i1-IQ4_XS (15,4 GB) como alternativa de menor tamano.
- GPU de consumo: cabe en RTX 4090 (24 GB) con i1-Q4_K_M o i1-Q5_K_M (19,6 GB); en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB solo entran las cuantizaciones Q3 o IQ3.
- GPU profesionales: A100 (40/80 GB) y H100 permiten cargar i1-Q6_K con contexto amplio y mayor throughput; tambien permiten ejecutar el modelo base en bf16 (aproximadamente 55 GB de pesos).
- Despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; vLLM y TGI no soportan GGUF de forma nativa y requeririan los pesos safetensors del modelo base.
- Vision: requiere cargar el fichero mmproj del repositorio estatico junto con el GGUF principal en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF | Vision, abliterated, quants i1 con imatrix |
| JonathanColetti-Qwen3.8-27B-Uncensored-GGUF (mradermacher) | 27,3B | no disponible | Apache 2.0 | GGUF | Mismo modelo con quants estaticos y ficheros mmproj |
| JonathanColetti-Qwen3.8-27B-Uncensored (jaromer) | 27,3B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar, requiere ~55 GB en bf16 |
| Qwen 3.8 27B original (familia Qwen) | ~27B | no disponible | no disponible | safetensors | Modelo alineado de referencia; rechaza contenido sensible |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, ilegal o sexualmente explicito sin filtros; no es adecuado para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser un derivado abliterated, la degradacion de capacidades respecto al modelo original es posible y no esta cuantificada.
- Idiomas limitados: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto no especificado: se desconoce la ventana real de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Sin benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, por lo que la calidad real es una incognita.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado; conviene revisar las obligaciones de atribucion del modelo base.
- Repositorio de 280,5 GB: descargar el conjunto completo es costoso; conviene seleccionar solo la cuantizacion necesaria.
- Ficheros mmproj en repositorio separado: quien quiera usar la vision debe descargar tambien el repositorio estatico, no solo este.
- Sin garantias de mantenimiento: el modelo fue creado en agosto de 2026 y actualizado en diciembre de 2026, pero no hay indicios de soporte continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/jaromer/JonathanColetti-Qwen3.8-27B-Uncensored
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/JonathanColetti-Qwen3.8-27B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
