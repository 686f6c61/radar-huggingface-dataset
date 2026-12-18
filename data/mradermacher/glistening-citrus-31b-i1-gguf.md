# mradermacher/Glistening-Citrus-31B-i1-GGUF

## Resumen

Glistening-Citrus-31B-i1-GGUF es una coleccion de cuantizaciones GGUF con calibracion imatrix del modelo Vortex5/Glistening-Citrus-31B, un modelo de lenguaje de aproximadamente 30.700 millones de parametros (30,7 B) orientado a roleplay, narrativa y contenido conversacional para adultos (etiqueta nsfw). La publica mradermacher, un conocido generador de cuantizaciones GGUF de la comunidad, a partir del modelo base de Vortex5.

El modelo resuelve el problema de ejecutar un modelo de 31 B en hardware de consumo mediante cuantizaciones de 1 a 6 bits, desde ficheros de 7,3 GB (IQ1_S) hasta 25,3 GB (Q6_K). Las cuantizaciones i1 (imatrix) suelen ofrecer mejor perplejidad que las estaticas de tamano equivalente, lo que permite desplegar el modelo en GPUs de 12-24 GB de VRAM con perdida controlada de calidad.

Su relevancia radica en que democratiza el acceso a un modelo de roleplay de 31 B en local, con licencia Apache 2.0 y compatibilidad con el ecosistema GGUF (llama.cpp, Ollama, LM Studio, etc.), aunque con una advertencia clara: los contenidos son no aptos para todos los publicos y el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 30.697.345.596 (aprox. 30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix .gguf adicional para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Vortex5/Glistening-Citrus-31B en la documentacion proporcionada: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset), ni sobre procesos de ajuste como RLHF, DPO o fine-tuning supervisado.

Lo unico documentado es el proceso de cuantizacion: mradermacher genera cuantizaciones ponderadas con imatrix (i1), usando un fichero imatrix derivado del modelo base para mejorar la asignacion de bits por tensor. La model card menciona que el modelo es de vision ("This is a vision model") y que los ficheros mmproj, si existen, estarian en el repositorio de cuantizaciones estaticas; sin embargo, no se detalla el componente visual ni su arquitectura.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y narrativa (storytelling).
- Contenido para adultos (nsfw), segun las etiquetas declaradas por el autor.
- Conversaciones multi-turno (etiqueta conversational).
- Capacidad de vision declarada por el autor de la cuantizacion, aunque los ficheros mmproj no estan en este repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Roleplay interactivo en local: el modelo esta etiquetado especificamente para roleplay; con cuantizaciones Q4_K_M (18,8 GB) o IQ4_XS (16,8 GB) puede ejecutarse en una GPU de 24 GB y mantener personajes consistentes en conversaciones largas, siempre que la ventana de contexto del modelo base lo permita.
- Escritura creativa y narrativa asistida: generacion de ficcion, dialogos y tramas en ingles; la etiqueta storytelling y el entrenamiento orientado a conversacion lo hacen adecuado para borradores de relatos o guiones.
- Generacion de contenido para adultos: el modelo declara explicitamente soporte nsfw, por lo que puede usarse en plataformas de ficcion para adultos con las salvaguardas legales y de moderacion oportunas.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones IQ3_M (14,5 GB) o Q3_K_M (15,4 GB) caben en GPUs consumer de 16 GB, y las IQ2_M (11,0 GB) o Q2_K (12,0 GB) en GPUs de 12 GB, permitiendo inferencia local con llama.cpp.
- Integracion en pipelines de generacion de texto por lotes: usando el formato GGUF con llama.cpp o servidores compatibles (por ejemplo, llama-server con API compatible con OpenAI), se pueden procesar lotes de prompts narrativos en un servidor propio.
- Experimentacion con cuantizaciones: el fichero imatrix incluido (0,1 GB) permite a investigadores generar sus propias cuantizaciones y comparar curvas de perplejidad entre tipos de cuantizacion.
- Evaluacion de modelos de roleplay en investigacion: util para estudiar comportamiento conversacional, sesgos y seguridad en modelos de 31 B ajustados para roleplay, comparando variantes de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): desde 7,3 GB (IQ1_S) hasta 25,3 GB (Q6_K); las cuantizaciones recomendadas Q4_K_M (18,8 GB) e IQ4_XS (16,8 GB) requieren aproximadamente 19-21 GB de VRAM incluyendo overhead y contexto moderado.
- GPU recomendadas: para Q6_K, Q5_K_M o Q4_K_M, GPUs de 24 GB o mas (RTX 3090, RTX 4090, A6000, A100 40/80 GB, H100). Para IQ3_M o Q3_K_M, GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB). Para IQ2_M o Q2_K, GPUs de 12 GB (RTX 3060 12 GB, RTX 4070).
- Cabe en GPU consumer: si, en RTX 3060 12 GB con cuantizaciones IQ2/Q2, en RTX 4080/4060 Ti 16 GB con IQ3/Q3, y en RTX 3090/4090 24 GB con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-server y cualquier runtime compatible con GGUF; el modelo tambien declara compatibilidad con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion.
- Nota: el repositorio completo ocupa 334,8 GB porque contiene todas las variantes; conviene descargar solo el fichero GGUF deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-i1-GGUF | 30,7 B | no disponible | Apache 2.0 | GGUF (i1/imatrix) | Roleplay/nsfw, solo ingles |
| Glistening-Citrus-31B (base) | 30,7 B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original de Vortex5 |
| Glistening-Citrus-31B-GGUF (estaticas) | 30,7 B | no disponible | Apache 2.0 | GGUF estatico | Mismo modelo, cuantizaciones sin imatrix |
| Otros modelos de roleplay de ~30 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion |

La comparativa con alternativas concretas de la misma categoria (modelos de roleplay de 30-34 B en GGUF) no esta disponible en la informacion proporcionada. Las unicas alternativas documentadas son las otras dos variantes del mismo modelo base.

## Limitaciones y advertencias

- Contenido no apto para todos los publicos: el modelo esta etiquetado como nsfw y not-for-all-audiences; no debe desplegarse en entornos sin moderacion ni para usuarios no adultos.
- Solo ingles: el modelo declara exclusivamente el idioma en; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: al ser un modelo de roleplay y narrativa, es probable que genere contenido ficticio convincente; no debe usarse como fuente factual sin verificacion.
- Sesgos conocidos: no documentados en la informacion; los modelos de roleplay ajustados con datos de ficcion suelen arrastrar sesgos de genero y estereotipos, pero no hay datos especificos de este modelo.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar despliegues que dependan de ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido nsfw puede incumplir politicas de plataformas o normativa local; revisar antes de produccion.
- Cuantizaciones de baja precision: IQ1_S, IQ1_M, IQ2_XXS y Q2_K_S tienen calidad muy reducida segun el propio autor ("for the desperate", "very low quality"); no son adecuadas para produccion.
- Vision: aunque el autor menciona que es un modelo de vision, los ficheros mmproj no estan en este repositorio, por lo que la capacidad visual no esta disponible directamente aqui.
- Repositorio de 334,8 GB: requiere seleccionar el fichero concreto; descargar el repo completo es impractical en la mayoria de entornos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Glistening-Citrus-31B-i1-GGUF
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Glistening-Citrus-31B-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Glistening-Citrus-31B-i1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
