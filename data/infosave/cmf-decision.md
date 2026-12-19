# infosave/cmf-decision

## Resumen

CMF Decision es un modelo de clasificación de texto y toma de decisiones estructurada desarrollado por infosave, distribuido como un fichero portable en formato CMF (Cortiq Model Format) y ejecutado mediante la librería y CLI `cortiq`. Su propósito no es generar texto, sino convertir una entrada en lenguaje natural en una etiqueta o acción concreta —enrutado de peticiones, clasificación de intención o selección de herramienta— y abstenerse cuando la confianza es insuficiente, todo ello sin generar tokens localmente y con latencias del orden de milisegundos.

El modelo se distribuye con skills preentrenadas para los conjuntos `banking77`, `clinc150` y `massive`, y permite entrenar skills propias. Opcionalmente se puede conectar un "oráculo" (por ejemplo, un LLM remoto vía OpenRouter) para los casos desconocidos, cuyas respuestas se almacenan en auto-skills que luego se resuelven localmente. El repositorio ocupa 2,9 GB y el pipeline declarado en Hugging Face es `text-classification`, con soporte para CPU, Metal (Apple Silicon) y Vulkan.

Su relevancia actual radica en que ofrece una alternativa determinista y de baja latencia al enrutado basado en LLM generativo: en las pruebas publicadas por el autor, una skill entrenada de CMF alcanza un 93,34 % de precisión en BANKING77 con 3,10 ms de mediana, frente a los 917,59 ms de un checkpoint base de Laya evaluado con las 77 etiquetas a la vez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (formato propietario CMF, ejecutado por `cortiq`; no se describe la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye un fichero `.cmf` único de 2,9 GB de repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format), fichero `cortiq-decision.cmf` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo: no se indica si es un transformer, un encoder, un modelo de resonancia o una combinación. Lo que sí se describe es el mecanismo de funcionamiento a nivel de sistema: el modelo opera sobre "skills" entrenadas para un conjunto cerrado de etiquetas, selecciona una etiqueta o se abstiene cuando la incertidumbre es alta, y expone métricas de confianza y de error de reconstrucción en la demo interactiva. La mención a "resonance-routing" en los tags sugiere un mecanismo de enrutado por resonancia semántica, pero no se aportan detalles técnicos.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El entrenamiento relevante para el usuario es el de skills: el modelo base se acompaña de skills para `banking77`, `clinc150` y `massive`, y el flujo de trabajo permite añadir skills propias. A partir de la versión 0.8.6 de Cortiq, las preguntas cuyas opciones no cubre ninguna skill se aprenden de las respuestas del oráculo en una "auto-skill" y pasan a responderse localmente; las etiquetas que el oráculo rara vez elige quedan en cuarentena y siguen alimentando el aprendizaje.

## Capacidades

- Clasificación de intención y enrutado semántico sobre conjuntos de etiquetas definidos por skill.
- Selección de herramienta (tool selection) y salida estructurada para pipelines de decisión.
- Abstención explícita cuando la confianza es baja, con métricas de confianza y error de reconstrucción expuestas.
- Toma de decisiones local sin generación de tokens, con latencias de milisegundos.
- Aprendizaje de auto-skills a partir de un oráculo opcional para casos no cubiertos.
- Adaptador opt-in compatible con el formato de peticiones TypeSafe System One (`/v1/systemone`), que acepta `jev-latest` y `typesafe/jev-1.13` solo como alias de petición; las respuestas se identifican como `cmf-decision-0.8.5`.
- Ejecución en CPU sin configuración, y aceleración por GPU en Metal (Apple Silicon) y Vulkan.
- Servidor HTTP mediante `cortiq serve` y descubrimiento de modelos vía `GET /v1/models`.
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.

## Casos de uso

- Enrutado de peticiones de atención al cliente: el modelo clasifica un mensaje entrante en una de las etiquetas de la skill `banking77` (por ejemplo, `card_arrival` para "I still have not received my new card") y lo dirige al departamento o flujo correspondiente en milisegundos, sin invocar un LLM generativo.
- Clasificación de intención en asistentes de voz o chat en tiempo real: al resolver la decisión localmente con una mediana de 1,10–1,24 ms en RTX PRO 4000 y 2,28–2,58 ms en Apple M4, es adecuado para bucles de interacción donde la latencia percibida es crítica.
- Selección de herramienta en agentes: el modelo elige qué función o API invocar a partir de la petición del usuario, actuando como router determinista previo a la ejecución de la herramienta.
- Filtrado y abstención en producción: con la abstención activada, las respuestas aceptadas son correctas entre el 97,24 % y el 98,70 % de los casos, lo que permite derivar al oráculo o a revisión humana solo el 7,89–45,70 % de las peticiones según la tarea.
- Despliegue en dispositivo (on-device): el fichero CMF portable se ejecuta en CPU sin configuración y en GPU vía Metal o Vulkan, lo que permite integrarlo en aplicaciones de escritorio o edge sin dependencia de la nube.
- Enrutado híbrido con oráculo: para dominios nuevos, se conecta un oráculo (por ejemplo, OpenRouter) que responde a los casos desconocidos; sus respuestas se consolidan en auto-skills que después se resuelven localmente, reduciendo progresivamente el coste de inferencia remota.
- Servicio de routing como API: el proyecto ofrece la Routing API de allaigate, construida sobre el formato CMF, para quienes prefieren no desplegar el modelo localmente.

## Benchmarks y rendimiento

| Tarea | CMF Decision (skill entrenada) | Jev 1.13 |
|---|---|---|
| BANKING77 (exactitud, todos los tests) | 93,34 % | 85,58 % |
| CLINC150 (exactitud, todos los tests) | 96,18 % | 96,76 % |
| MASSIVE (exactitud, todos los tests) | 86,15 % | 85,78 % |

Con abstención activada, las respuestas aceptadas son correctas entre el 97,24 % y el 98,70 %, y el modelo responde localmente entre el 54,30 % y el 92,11 % de las peticiones según la tarea.

Comparación de latencia en BANKING77 con 77 opciones simultáneas (Apple M4, 3.080 filas, ambos locales, sin oráculo):

| Modelo | Exactitud | Latencia p50 |
|---|---|---|
| CMF Decision (skill entrenada) | 93,34 % | 3,10 ms |
| Laya (checkpoint base en inglés, 77 etiquetas a la vez) | 35,65 % | 917,59 ms |

El autor advierte de que se trata de una prueba de estrés con 77 opciones y no del mejor resultado alcanzable por Laya: no se probaron shortlisting ni multilingüe, y las condiciones de entrenamiento difieren.

Latencia del camino completo texto-a-decisión con aceleración GPU: 1,10–1,24 ms en RTX PRO 4000 y 2,28–2,58 ms en Apple M4. Los 10.554 ejemplos de test conservan las mismas decisiones y abstenciones que en CPU, sin reentrenamiento. En M4 se alternan peticiones CPU/GPU; en RTX se usa un flujo continuo precalentado. El tráfico disperso en RTX es más lento y Metal puede presentar peores colas bajo carga de escritorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,9 GB, pero no se desglosa el tamaño del fichero `.cmf` ni su huella en memoria.
- GPU recomendadas: RTX PRO 4000 (Vulkan) y Apple M4 (Metal) son las configuraciones medidas por el autor. No se publican requisitos mínimos ni otras GPU validadas.
- CPU: funciona sin configuración adicional; es el modo por defecto.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: CLI `cortiq-cli` (instalable con `cargo install cortiq-cli --locked`, requiere Rust 1.88 o superior), servidor `cortiq serve` con API HTTP y adaptador System One opt-in (`--jev-compatible`), y la Routing API alojada de allaigate. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 1,10–1,24 ms en RTX PRO 4000 y 2,28–2,58 ms en Apple M4 para el camino completo; 3,10 ms p50 en M4 para la skill de BANKING77. No se publica throughput (peticiones por segundo).
- Variables de entorno relevantes: `CORTIQ_DECISION_DEVICE` (`metal` o `vulkan`) y `CORTIQ_DECISION_VULKAN_ADAPTER` para seleccionar adaptador en hosts multi-GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | BANKING77 | CLINC150 | MASSIVE | Licencia |
|---|---|---|---|---|---|---|---|
| CMF Decision | Clasificador / router CMF | No disponible | No disponible | 93,34 % | 96,18 % | 86,15 % | Apache 2.0 |
| Jev 1.13 | Router / modelo de decisión | No disponible | No disponible | 85,58 % | 96,76 % | 85,78 % | No disponible |
| Laya (checkpoint base en inglés) | Modelo de decisión | No disponible | No disponible | 35,65 % (77 etiquetas simultáneas) | No disponible | No disponible | No disponible |

La comparación con Laya debe interpretarse con cautela: se evaluó su checkpoint base en inglés con las 77 etiquetas de BANKING77 a la vez, sin shortlisting ni ajuste, por lo que no representa su mejor resultado posible. No se dispone de datos de parámetros, contexto ni licencia de Jev ni de Laya en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés; no hay soporte multilingüe documentado.
- Arquitectura y tamaño no documentados: no se publican parámetros, contexto ni detalles del mecanismo interno, lo que dificulta evaluar su comportamiento fuera de las skills incluidas.
- Dependencia de skills: el rendimiento está ligado a la skill entrenada; las cifras de exactitud publicadas corresponden a skills específicas y no son extrapolables a dominios nuevos sin entrenamiento.
- Abstención como contrapartida: con abstención activada, entre el 7,89 % y el 45,70 % de las peticiones no se responden localmente y deben derivarse al oráculo o a revisión humana.
- El adaptador System One acepta `jev-latest` y `typesafe/jev-1.13` solo como alias de petición; el autor indica explícitamente que no sirve ni pretende ser Jev, por lo que no debe asumirse compatibilidad funcional completa.
- Condiciones de las comparativas: las pruebas con Laya no son equivalentes en condiciones de entrenamiento y no cubren shortlisting ni multilingüe; las cifras de latencia GPU dependen del host y del protocolo (alternancia CPU/GPU en M4, flujo continuo en RTX).
- Tráfico disperso en Vulkan es más lento y Metal puede presentar colas peores bajo carga de escritorio.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan cláusulas adicionales ni avisos sobre datos de entrenamiento.
- Riesgo de alucinación: al ser un clasificador con abstención, el riesgo se traslada a la selección de etiqueta incorrecta cuando la confianza supera el umbral; no se publican tasas de error por clase.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/cmf-decision
- Demo interactiva (Space): https://huggingface.co/spaces/infosave/cmf-decision
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Routing API de allaigate: https://api.allaigate.com/
- Guía de integración de la API: https://api.allaigate.com/en/docs
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Repositorio GitHub del proyecto: https://github.com/infosave2007/cmf
- Documentación de oráculo (ORACLE.md): https://github.com/infosave2007/cmf/blob/main/ORACLE.md
- Documentación de API (API.md): https://github.com/infosave2007/cmf/blob/main/API.md
- Benchmarks (BENCHMARKS.md): https://github.com/infosave2007/cmf/blob/main/BENCHMARKS.md
- Guía de GPU (GPU.md): https://github.com/infosave2007/cmf/blob/main/GPU.md
- Análisis de Laya (LAYA.md): https://github.com/infosave2007/cmf/blob/main/LAYA.md
- README en ruso: https://github.com/infosave2007/cmf/blob/main/README_RU.md
