# latchamatte/MiMo-V2.6-Flash-MOPD

## Resumen
MiMo-V2.6-Flash-MOPD es un checkpoint multimodal de generacion de texto desarrollado por Xiaomi (familia MiMo). Se trata de la version MOPD del checkpoint MiMo-V2.6-Flash-RL, en la que se destilan varios profesores especializados por dominio sobre el estudiante (on-policy) y se corrige el fallo de repeticion de llamadas a herramientas detectado tras el lanzamiento de MiMo-V2.6.

El modelo emplea una arquitectura de mezcla de expertos dispersa (Sparse MoE) con 309.000 millones de parametros totales y 15.000 millones activados por token, con una ventana de contexto de 1M tokens. Ademas del texto, procesa imagen, video y audio mediante codificadores propios (un ViT de 681M parametros para vision y un AudioTokenizer de 308M mas un patch encoder de 127M para audio), e incorpora un decodificador especulativo de prediccion multi-token (MTP) de 5 capas.

Su relevancia radica en dos aspectos: la mitigacion del bucle de llamadas repetidas a herramientas en entornos agente, un fallo silencioso que consume contexto y tiempo sin avanzar, y la extension via MOPD2 a dominios donde la verificacion en tiempo de entrenamiento es dificil (desarrollo de juegos de largo horizonte, investigacion cientifica e inteligencia encarnada). La licencia MIT permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE (Mixture of Experts), backbone hibrido SWA/GA, decodificador especulativo MTP |
| Parametros totales | 309B (309.000 millones) |
| Parametros activos | 15B (15.000 millones) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8-bit, FP8 (segun tags del repo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas (total / SWA / GA) | 48 / 39 / 9 |
| Hidden size | 4096 |
| Cabeceras SWA (Q/KV) | 64 / 8 |
| Codificador de vision | MiMo ViT de 681M parametros (28 capas: 24 SWA + 4 Full) |
| Codificador de audio | AudioTokenizer de 308M + patch encoder de 127M |
| Prediccion multi-token (MTP) | Decodificador especulativo de 5 capas |
| Pipeline | text-generation |
| Tamano del repo | 177,8 GB |

## Arquitectura y entrenamiento
El backbone es un transformer de mezcla de expertos dispersa con atencion hibrida: de las 48 capas, 39 usan atencion de ventana deslizante (SWA) y 9 usan atencion global completa (GA), con un tamano oculto de 4096 y 64 cabeceras de consulta frente a 8 cabeceras KV en las capas SWA. Esta combinacion reduce el coste computacional del contexto largo (1M tokens) manteniendo acceso global en un subconjunto de capas. El codificador de vision, un ViT de 681M parametros con 28 capas (24 SWA + 4 Full), y el subsistema de audio (AudioTokenizer de 308M y patch encoder de 127M) permiten el procesamiento de imagen, video y audio. Para acelerar la decodificacion se integra un decodificador especulativo MTP de 5 capas.

El entrenamiento parte del checkpoint MiMo-V2.6-Flash-RL y aplica una etapa MOPD2 (Multi-Teacher On-Policy Distillation) en la que varios profesores especializados distillan sobre el estudiante en modo on-policy. Los profesores se dividen en dos familias: profesores mixRL, entrenados con tareas verificables, y profesores SFT, entrenados con demostraciones sinteticas para dominios abiertos carentes de recompensa fiable. Cada actualizacion combina tres flujos: MOPD estandar (los profesores mixRL supervisan rollouts autonomos completos), Teacher-Prefix OPD (se toman prefijos de rollouts del profesor y el estudiante genera el siguiente turno, puntuado por el profesor) y SFT-Prefix OPD (prefijos tomados de demostraciones SFT). Esta etapa amplia la cobertura a dominios donde la verificacion es dificil (desarrollo de juegos de largo horizonte, investigacion cientifica, inteligencia encarnada) y, en paralelo, elimina la repeticion de llamadas a herramientas con una pasada breve de profesor especializado. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos y comportamiento agente con uso de herramientas (tool calling / function calling).
- Comprension de imagen mediante el codificador MiMo ViT.
- Comprension de video como modalidad soportada.
- Comprension de audio mediante AudioTokenizer y patch encoder.
- Contexto largo de hasta 1M tokens para conversaciones y documentos extensos.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Mitigacion especifica de la repeticion de llamadas a herramientas en entornos agente.
- Capacidades reforzadas por MOPD2 en desarrollo de juegos de largo horizonte, investigacion cientifica e inteligencia encarnada.

## Casos de uso
- Agentes autonomos con uso intensivo de herramientas: el checkpoint corrige la repeticion de llamadas identicas o muy similares, por lo que es adecuado para pipelines agente de larga duracion donde una llamada redundante no falla de forma visible pero agota contexto y tiempo. Se desplegaria con un harness agente y los 1M tokens de ventana disponibles.
- Revision de documentacion tecnica extensa con evidencia visual: gracias al ViT de 681M parametros y al contexto de 1M tokens, puede analizar manuales completos con capturas, diagramas y tablas y responder preguntas sobre puntos concretos sin trocear el documento.
- Analisis de grabaciones de video con transcripcion y audio: la combinacion de video y audio permite resumir sesiones grabadas, detectar acciones especificas o extraer conclusiones de reuniones con material audiovisual.
- Investigacion cientifica asistida: la etapa MOPD2 amplia el rendimiento en dominios donde la verificacion automatica es dificil, de modo que el modelo resulta adecuado para tareas de sintesis, formulacion de hipotesis y asistencia a la redaccion de articulos.
- Desarrollo de juegos y simulacion: el MOPD2 incluye profesores especializados en desarrollo de juegos de largo horizonte, por lo que el modelo puede sostener bucles de generacion y refinamiento de codigo de juego a lo largo de muchas iteraciones.
- Robots y sistemas embebidos (inteligencia encarnada): el MOPD2 cubre este dominio, y el modelo puede servir como cerebro de planificacion de alto nivel que interpreta imagenes de sensores y emite ordenes de accion.
- Asistente multilingue para mercados de China y paises de habla inglesa: el modelo esta entrenado y etiquetado para en y zh, lo que permite atender conversaciones en ambos idiomas sin modelos separados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numericos en la informacion disponible, mas alla de los gráficos de tasa de repeticion de llamadas a herramientas citados en la model card, que no incluyen valores numericos. No se inventan cifras.

## Requisitos de hardware
- VRAM estimada: el repo pesa 177,8 GB (cuantizacion 8-bit/FP8), de modo que la inferencia en este formato exige al menos dos GPUs de 80 GB (por ejemplo, 2 x H100 80 GB o 2 x A100 80 GB) para cargar los pesos, mas memoria adicional para KV cache con contexto de 1M tokens.
- Para cuantizaciones de 4 bits no disponibles publicamente, el requisito estimado rondaria los 90-100 GB de VRAM, aun fuera del alcance de una unica GPU consumer.
- GPU recomendadas: multiples H100 80 GB o A100 80 GB para produccion; una RTX 4090 de 24 GB no puede albergar el modelo completo.
- No cabe en GPU de consumo: 177,8 GB de pesos en 8-bit superan la VRAM de cualquier tarjeta consumer actual.
- Opciones de despliegue: el modelo usa transformers con custom_code (requiere trust_remote_code), por lo que vLLM y TGI son las vias habituales de servicio; no se indica compatibilidad con llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa via MTP de 5 capas esta diseñada para reducir la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-MOPD | 309B totales / 15B activos | 1M tokens | texto, imagen, video, audio | MIT | Hugging Face, ModelScope |
| MiMo-V2.6-Flash-RL | no disponible | 1M tokens | texto, imagen, video, audio | no disponible | Hugging Face, ModelScope |
| MiMo-V2.6-Pro-RL | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face, ModelScope |
| MiMo-V2.6-Pro-MOPD | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face, ModelScope |

Los datos de parametros, contexto y modalidades de los modelos Pro no aparecen en la informacion proporcionada; solo se confirma su existencia y su publicacion en Hugging Face y ModelScope. No hay datos de benchmarks comparativos.

## Limitaciones y advertencias
- Idioma: solo se declaran en y zh, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- La arquitectura usa custom_code en transformers; es necesario confiar en el codigo remoto del repositorio al cargarlo.
- Los datos de parametros, contexto y benchmarks del resto de la familia Pro no estan disponibles, lo que impide una comparacion cuantitativa completa.
- Riesgo de alucinacion: propio de los modelos de generacion de texto de gran escala; no se publican evaluaciones especificas de factualidad en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Aunque la licencia MIT permite uso comercial, los modelos base de la familia MiMo-V2.6 no incluyen datos sobre restricciones adicionales en la informacion disponible; debe revisarse el repositorio original de XiaomiMiMo antes de produccion.
- El repositorio parece ser una copia comunitaria (latchamatte) del checkpoint oficial; se recomienda verificar la integridad de los pesos frente al repositorio oficial XiaomiMiMo/MiMo-V2.6-Flash-MOPD antes de desplegar.
- El tamaño de pesos de 177,8 GB en 8-bit exige infraestructura multigpu; no es viable en una unica GPU consumer.
- La ventana de 1M tokens implica costes elevados de KV cache si se llena; el rendimiento numerico con contextos muy largos no esta documentado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/latchamatte/MiMo-V2.6-Flash-MOPD
- Repositorio oficial: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- Checkpoint base MiMo-V2.6-Flash-RL: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Blog de Xiaomi MiMo: https://mimo.xiaomi.com/mimo-v2-6
- Informe tecnico: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Blog sobre repeticion de llamadas a herramientas: https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition
- Plataforma API: https://platform.xiaomimimo.com
- Studio: https://aistudio.xiaomimimo.com
- Desktop: https://mimo.xiaomimimo.com/desktop/
- Repositorio GitHub de MiMo: https://github.com/XiaomiMiMo/MiMo
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+3T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
- ModelScope (Flash-MOPD): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- ModelScope (Flash-RL): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Flash-RL
- ModelScope (Pro-RL): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-RL
- ModelScope (Pro-MOPD): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-MOPD
