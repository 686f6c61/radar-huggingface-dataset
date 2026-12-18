# mradermacher/Fara-1.5-4B-Heretic-Uncensored-GGUF

## Resumen

Fara-1.5-4B-Heretic-Uncensored-GGUF es una coleccion de cuantizaciones GGUF publicadas por mradermacher a partir del modelo FerroLoop/Fara-1.5-4B-Heretic-Uncensored, un modelo de lenguaje y vision de 4.000 millones de parametros orientado a agentes de uso de ordenador (computer-use), automatizacion de navegador y tareas web multimodales. El modelo base deriva de la familia Fara, disenada para operar como agente capaz de interpretar capturas de pantalla y ejecutar acciones sobre interfaces graficas.

La variante "Heretic-Uncensored" aplica tecnicas de abliteracion y decensurado, junto con LoRA de "capability-healing" y "authorization-healing" segun las etiquetas de la model card, con el objetivo de eliminar rechazos de contenido y recuperar capacidades tras el proceso de abliteracion. Esta publicacion concreta ofrece unicamente pesos en formato GGUF (y el proyector multimodal mmproj) para ejecucion local con llama.cpp y derivados, con licencia MIT y soporte exclusivo de ingles.

Su relevancia radica en que permite desplegar un agente multimodal de 4B en hardware de consumo, con cuantizaciones desde 2,1 GB (Q2_K) hasta 8,5 GB (f16), lo que facilita experimentacion con automatizacion de navegador y agentes CUA sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje; detalles de arquitectura no publicados en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (con mmproj para la parte multimodal) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Las etiquetas indican que se trata de un modelo multimodal vision-lenguaje (vision-language) con capacidad de computer-use y web-agent, lo que implica un codificador visual acoplado a un modelo de lenguaje, aunque no se especifican el tipo de transformer, el numero de capas ni la dimension de los estados ocultos.

El proceso de entrenamiento del modelo base tampoco esta documentado en la informacion disponible. Si se detalla que la variante "Heretic-Uncensored" incorpora tecnicas de abliteracion (eliminacion de direcciones de rechazo en los pesos), decensurado, y adaptadores LoRA etiquetados como "capability-healing" y "authorization-healing", presumiblemente para restaurar capacidades degradadas por la abliteracion y ajustar el comportamiento de autorizacion de acciones del agente. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y capturas de pantalla (vision-language).
- Computer-use (CUA): interpretacion de interfaces graficas y ejecucion de acciones sobre ellas.
- Automatizacion de navegador (browser-automation) y tareas de agente web.
- Razonamiento multi-paso orientado a agentes (etiqueta "agent", "magentic").
- Comportamiento decensurado/abliterado: ausencia de rechazos tipicos de modelos alineados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de navegador: el modelo puede actuar como agente web que interpreta capturas de pantalla y decide clics, escritura o navegacion, adecuado por su entrenamiento especifico en browser-automation y su tamano reducido para ejecucion local.
- Agentes de computer-use en escritorio: integracion en pipelines que controlan aplicaciones de escritorio mediante vision, aprovechando la etiqueta computer-use y el proyector multimodal mmproj.
- RPA (automatizacion robotica de procesos) asistida por IA: sustitucion de scripts fragiles por un agente que se adapta a cambios de interfaz, con coste de inferencia bajo al ser un modelo de 4B.
- Prototipado de agentes autonomos en estaciones de trabajo: experimentacion con agentes multi-paso (magentic) en entornos controlados, ejecutando en GPU de consumo gracias a cuantizaciones de 2,7-3,2 GB.
- Extraccion de informacion de interfaces web: lectura de pantallas y formularios para volcar datos estructurados, aprovechando la capacidad vision-language.
- Investigacion sobre alineacion y abliteracion: estudio comparativo del impacto de tecnicas de decensurado y LoRA de recuperacion de capacidades sobre el rendimiento en tareas de agente.
- Despliegue en entornos con requisitos de privacidad: ejecucion 100% local con llama.cpp sin envio de capturas de pantalla a servicios externos, relevante para automatizacion sobre sistemas internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB con Q2_K; 2,7-2,8 GB con Q4_K_S/IQ4_XS/Q4_K_M; 3,2 GB con Q5_K_M; 4,6 GB con Q8_0; 8,5 GB con f16. Anadir 0,5-0,8 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor margen de contexto y velocidad; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas de 4-8 GB con cuantizaciones Q4-Q8, y en CPU con llama.cpp para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el formato mmproj permite inferencia multimodal en llama.cpp. vLLM y TGI no estan soportados de forma nativa para GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fara-1.5-4B-Heretic-Uncensored-GGUF | 4B (no verificado) | no disponible | Agente CUA multimodal, decensurado | MIT | GGUF en Hugging Face |
| Modelos CUA de 4B de la familia Fara original | 4B | no disponible | Agente CUA multimodal | no disponible | no disponible en la informacion proporcionada |
| Alternativas de agente web open source de ~4B | no disponible | no disponible | Agente web | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; el proceso de abliteracion puede introducir degradaciones no controladas en el comportamiento.
- Riesgo de alucinacion: no cuantificado; en tareas de agente, las alucinaciones sobre el estado de la interfaz pueden provocar acciones erroneas.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no especificada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el modelo base y los adaptadores podrian tener condiciones adicionales no detalladas.
- Caveats para produccion: la variante "uncensored/abliterated" elimina filtros de seguridad, lo que incrementa el riesgo de contenido inapropiado o acciones no autorizadas en agentes autonomos; se recomienda supervision humana y sandboxing en despliegues reales.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El modelo es una cuantizacion de terceros (mradermacher) y no el modelo original; la calidad puede variar segun el tipo de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-4B-Heretic-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Fara-1.5-4B-Heretic-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
