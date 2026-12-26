# LOGOS-Hub/LOGOSv1.5

## Resumen

LOGOS v1.5 es un modelo de lenguaje cientifico de tipo mixture-of-experts desarrollado por LOGOS-Hub, construido como un ajuste fino de Qwen/Qwen3.5-35B-A3B. Su propuesta central es integrar lenguaje natural y "lenguaje cientifico" (secuencias de proteinas, moleculas pequenas, reacciones quimicas, materiales, DNA y RNA) en un unico vocabulario compartido y un unico conjunto de parametros, de modo que un solo modelo pueda cubrir tareas de modelado de secuencias cientificas que tradicionalmente requieren modelos especialistas.

La version 1.5 amplia la gramatica cientifica unificada de LOGOS v1 para incluir DNA y RNA, y entrena sobre flujos de datos paralelos: texto general, secuencias cientificas nativas y ejemplos emparejados que representan el mismo objeto cientifico en ambos "idiomas". El entrenamiento parte de dos corpus que suman 394,38 mil millones de tokens (250B de corpus general y 144,38B de corpus cientifico).

Es relevante ahora porque propone una alternativa a la fragmentacion actual de modelos cientificos especializados: un modelo base de 35.107.181.936 parametros totales con arquitectura MoE (prefijo A3B en el modelo base, indicativo de parametros activos reducidos), licencia CC-BY-4.0 y pesos en safetensors, publicado el 22 de diciembre de 2026 con un informe tecnico en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts autoregresiva (base: Qwen3.5-35B-A3B, familia qwen3_5_moe) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | No disponible en la informacion proporcionada (el nombre del modelo base sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 70,2 GB |
| Modelo base | Qwen/Qwen3.5-35B-A3B |
| Dominios cientificos cubiertos | DNA, RNA, proteinas, anticuerpos, moleculas, retrosintesis, ciencia de materiales |

## Arquitectura y entrenamiento

LOGOS v1.5 parte de Qwen3.5-35B-A3B, un transformer autoregresivo con mezcla de expertos, y lo adapta a un espacio compartido de vocabulario entre lenguaje natural y secuencias cientificas. La innovacion clave es el uso de una gramatica cientifica unificada: proteinas, moleculas pequenas, reacciones quimicas, materiales, DNA y RNA se representan como secuencias que el modelo procesa con los mismos parametros que el texto natural, sin cabeceras ni modelos especialistas separados.

El entrenamiento utiliza cuatro flujos de preentrenamiento: texto general, secuencias cientificas nativas y dos flujos que conectan ambos dominios mediante el vocabulario compartido. El primero es un flujo de preguntas y respuestas cientificas de tres partes (prompt en lenguaje natural, declaraciones en gramatica LOGOS y respuesta en texto plano o estructurado). El segundo es un flujo de texto libre cientifico en el que las entidades incrustadas (proteinas, moleculas) se delimitan con los mismos tokens de frontera que las secuencias aisladas. Tras estos flujos se aplica un ajuste fino conjunto.

El corpus total asciende a 394,38 miles de millones de tokens. El corpus general (250B) se compone de matematicas (35,1%), texto general (30,8%), codigo (22,3%), STEM (8,4%) y otras fuentes (3,4%). El corpus cientifico (144,38B) incluye pares de pregunta-respuesta cientificos (35,2%), entidades cientificas (33,7%), descripciones de objetos (25,6%) y articulos cientificos (5,5%). No se detalla si se aplico RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto en lenguaje natural con retencion de capacidades generales del modelo base (matematicas, codigo, STEM).
- Modelado de secuencias biologicas: DNA, RNA, proteinas y anticuerpos representados en la gramatica cientifica unificada.
- Modelado de moleculas pequenas, reacciones quimicas, retrosintesis y ciencia de materiales.
- Razonamiento cientifico en lenguaje natural, con evidencia declarada por el autor de mejora en preguntas cientificas gracias a los patrones aprendidos de las secuencias.
- Traduccion bidireccional entre representacion secuencial cientifica y descripcion en lenguaje natural (flujos emparejados).
- Plantillas de tarea especificas para seis tareas de lenguaje cientifico documentadas en el informe tecnico (seccion 3.1).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado; no disponible informacion sobre otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Diseno y filtrado de proteinas: el modelo puede generar y evaluar secuencias proteicas en la gramatica LOGOS a partir de prompts en lenguaje natural, lo que permite usarlo como generador y clasificador dentro de pipelines de protein design sin cambiar de modelo entre la parte conversacional y la secuencial.
- Ingenieria de anticuerpos: al cubrir la etiqueta antibody junto con proteinas, permite consultar y proponer variantes de secuencia de anticuerpos desde una unica interfaz, integrando descripciones funcionales en texto con la representacion secuencial.
- Analisis de DNA y RNA: la extension de la gramatica en v1.5 a acidos nucleicos habilita tareas de anotacion, generacion y comparacion de secuencias genomicas o transcriptomicas usando el mismo modelo que responde preguntas en lenguaje natural sobre ellas.
- Retrosintesis y planificacion de rutas quimicas: el modelo combina moleculas pequenas y reacciones quimicas, por lo que puede proponer descomposiciones retrosinteticas y justificarlas en texto, util en asistencia a quimicos de sintesis.
- Descubrimiento de materiales: la cobertura de materials-science permite plantear consultas sobre composiciones y estructuras y obtener respuestas en formato secuencial y en lenguaje natural, util para cribado inicial de candidatos.
- Asistente de preguntas y respuestas cientificas: el flujo Q&A y los 144,38B tokens de corpus cientifico lo orientan a responder preguntas de dominio con citas de entidades en gramatica LOGOS, aprovechable en herramientas de busqueda cientifica interna.
- Extraccion estructurada de entidades cientificas: a partir de articulos o descripciones, el flujo de texto libre con tokens de frontera permite delimitar proteinas y moleculas mencionadas y normalizarlas a la gramatica unificada, util en pipelines de curacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia una seccion de evaluacion y un informe tecnico (arXiv:2612.37338), pero sin cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. Como referencia estructural, un modelo safetensors de 35,1B parametros ocupa ~70 GB en precision bf16/fp16, por lo que la inferencia completa en 16 bits requiere del orden de 70 GB de VRAM mas overhead de cache KV.
- Con cuantizacion de 8 bits el peso rondaria los 35 GB; con 4 bits, del orden de 17-18 GB. Estas cifras son estimaciones generales basadas en el numero de parametros, no datos publicados del modelo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo en 16 bits no cabe en GPUs de consumo como la RTX 4090 (24 GB); una cuantizacion agresiva a 4 bits si podria caber en GPUs de 24 GB, aunque no esta confirmado ni documentado.
- Para despliegue en precision completa se necesitarian aceleradores de centro de datos con 80 GB por GPU (A100 80GB, H100 80GB) o multiples GPUs.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Dominio cientifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOGOS v1.5 | 35,1B (MoE) | no disponible | DNA, RNA, proteinas, anticuerpos, moleculas, retrosintesis, materiales | CC-BY-4.0 | Hugging Face (LOGOS-Hub/LOGOSv1.5) |
| LOGOS v1 (LOGOS-8B) | 8B | no disponible | proteinas, moleculas pequenas, reacciones, materiales (sin DNA/RNA) | no disponible | Hugging Face (LOGOS-Hub/LOGOS-8B) |
| Qwen3.5-35B-A3B (modelo base) | 35,1B (MoE) | no disponible | proposito general, sin gramatica cientifica unificada | no disponible | Hugging Face (Qwen/Qwen3.5-35B-A3B) |

La comparativa con modelos especialistas de biologia o quimica (por ejemplo, modelos de proteinas o de retrosintesis dedicados) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible informacion especifica; al derivar de un modelo generalista se heredan los sesgos del corpus base y de los corpus cientificos, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de secuencias biologicas y quimicas, la salida generada debe validarse con herramientas externas de estructura, energia o reactividad antes de uso experimental.
- Idioma: solo soporta ingles declarado; no hay datos de rendimiento en castellano.
- Contexto: la longitud de contexto no esta documentada en el material disponible, lo que impide planificar tareas de razonamiento con ventanas largas sin verificacion previa.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero exige cumplir las condiciones de la licencia y no incluye garantias; revisar tambien las condiciones del modelo base Qwen3.5-35B-A3B.
- Uso en produccion: al ser una version 1.5 recien publicada (22 de diciembre de 2026) con 47 descargas y 3 likes, la validacion comunitaria es muy reducida.
- Las tareas cientificas requieren plantillas de tarea especificas; un uso fuera de las seis plantillas documentadas puede degradar la calidad de las respuestas.
- No se han publicado datos de cuantizacion ni de requisitos de hardware oficiales, por lo que las estimaciones de despliegue deben validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LOGOS-Hub/LOGOSv1.5
- Organizacion LOGOS-Hub en Hugging Face: https://huggingface.co/LOGOS-Hub/models
- Modelo anterior LOGOS v1 (LOGOS-8B): https://huggingface.co/LOGOS-Hub/LOGOS-8B
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.37338
- Repositorio GitHub: https://github.com/LOGOS-Hub/LOGOS-v1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
