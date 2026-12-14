# mradermacher/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3-GGUF

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3-GGUF es la version cuantizada en formato GGUF del modelo Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3, un ajuste fino especializado en reconocimiento automatico del habla (ASR) para cantonés. El modelo parte de la familia Qwen3-ASR de Alibaba, con 1.720.574.976 parametros (aproximadamente 1,7 mil millones), y ha sido adaptado para transcribir audio en cantonés (yue) y chino (zh), incluyendo salida en romaji segun las etiquetas de la model card. Las cuantizaciones han sido generadas por mradermacher, un conocido publicador de versiones GGUF de la comunidad.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo ASR especializado en cantonés en hardware de consumo, algo poco habitual dado que la mayoria de los sistemas ASR comerciales estan optimizados para mandarin o ingles. El formato GGUF permite su despliegue con llama.cpp y herramientas derivadas, sin necesidad de GPU de datacenter.

No obstante, la informacion publicada es muy limitada: la model card original del modelo base no esta incluida en la informacion proporcionada, y la del repositorio GGUF se limita a la lista de cuantizaciones. Por ello, numerosos datos tecnicos se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-ASR; detalles no disponibles) |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | zh (chino), yue (cantonés); salida en romaji segun etiquetas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para el componente multimodal) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de la familia Qwen3-ASR, orientado a reconocimiento automatico del habla. La presencia de ficheros `mmproj` (multi-modal projection) en el repositorio GGUF indica que el modelo incorpora un codificador de audio acoplado a un transformer de lenguaje, siguiendo el patron habitual de los modelos ASR multimodales: el audio se proyecta al espacio de embeddings del modelo de lenguaje, que genera la transcripcion como texto. No se dispone de detalles sobre el numero de capas, dimensiones ocultas ni mecanismo de atencion concretos.

En cuanto al entrenamiento, la model card solo indica un dataset de tipo "custom" y la etiqueta "fine-tuned". No se especifican el numero de horas de audio, la composicion del corpus, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) en cantonés (yue) y chino (zh).
- Transcripcion con salida potencial en romaji, segun las etiquetas del repositorio.
- Procesamiento multimodal audio-texto mediante el proyector mmproj incluido en el repositorio GGUF.
- Inferencia en formato GGUF compatible con llama.cpp y ecosistema derivado.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documentan modos de razonamiento extendido (thinking) ni otras capacidades especiales.
- Cobertura multilingue limitada a los idiomas indicados; no se confirma soporte de otros idiomas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en cantonés: el modelo puede convertir audio de conversaciones multi-hablante en texto, aprovechando su especializacion en yue para reducir errores frente a modelos genericos entrenados principalmente en mandarin.
- Subtitulado automatico de contenido audiovisual: integrado en un pipeline de extraccion de audio y decodificacion, permite generar subtitulos para videos en cantonés, un nicho con poca cobertura en herramientas comerciales.
- Atencion al cliente en centros de llamadas de la region de Cantón: transcripcion de llamadas para analitica, control de calidad y busqueda posterior, ejecutable en infraestructura local gracias al tamano reducido del modelo.
- Archivado y digitalizacion de material historico en cantonés: transcripcion de grabaciones de audio de archivos, entrevistas o radio, con despliegue en servidores modestos mediante cuantizaciones Q4 o Q5.
- Investigacion linguistica: generacion de transcripciones en romaji para estudios de fonetica y variacion dialectal del cantonés, aprovechando la salida en romanizacion.
- Prototipado rapido en entornos con recursos limitados: al caber en cuantizaciones de aproximadamente 1 GB, permite probar flujos ASR en portatiles o equipos sin GPU dedicada usando llama.cpp.
- Integracion en aplicaciones de accesibilidad: transcripcion en tiempo casi real de conversaciones para personas con dificultades auditivas en contextos de habla cantonesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q2_K, 1,2 GB con Q4_K_M, 1,5 GB con Q6_K y 3,5 GB con f16, a lo que hay que sumar el proyector mmproj (0,5-0,7 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para las cuantizaciones habituales; para f16 se recomienda al menos 6 GB. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp y sus interfaces (llama-server, Ollama si se adapta el modelo); no se documenta compatibilidad con vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas ASR | Licencia | Formato |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3-GGUF | 1,7 B | no disponible | zh, yue | Apache 2.0 | GGUF |
| Whisper large-v3 (OpenAI) | 1,55 B | 30 s de audio por ventana | multilingue (99 idiomas) | MIT | safetensors, GGUF, etc. |
| Qwen3-ASR base (Alibaba) | no disponible | no disponible | multilingue | no disponible | safetensors |

Whisper large-v3 es el referente generico multilingue con tamano comparable, pero su cobertura del cantonés es limitada en comparacion con un ajuste fino especifico. El modelo Qwen3-ASR original sirve como base, aunque no se dispone de sus especificaciones completas. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card del repositorio GGUF no documenta sesgos conocidos; al ser un ajuste fino sobre datos "custom", existe riesgo de sesgo hacia el dominio y acento del corpus de entrenamiento.
- Riesgo de alucinacion en pasajes de audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- Cobertura limitada a chino y cantonés; no se garantiza un comportamiento correcto en otros idiomas.
- No se especifican limitaciones de longitud de contexto ni de duracion maxima de audio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original y de los datos de entrenamiento.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la precision de transcripcion; para produccion se recomienda Q5_K_M o superior.
- El repositorio tiene pocas descargas (635) y cero likes, lo que sugiere validacion comunitaria escasa; conviene evaluar el modelo en el dominio objetivo antes de desplegarlo.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines complejos sin verificacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3-GGUF
- Modelo base: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3
- Pagina de descargas del autor: https://hf.tst.eu/model#Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
