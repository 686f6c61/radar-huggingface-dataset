# mradermacher/Fara-1.5-4B-Heretic-Uncensored-GGUF

## Resumen

Fara-1.5-4B-Heretic-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Fara-1.5-4B-Heretic-Uncensored, publicado por el usuario mradermacher. El modelo base es un ajuste fino (LoRA) de tipo "abliterated" o "decensored" sobre Fara-1.5-4B, un modelo vision-language de 4.205.751.296 parametros orientado a tareas de computer-use (CUA), automatizacion de navegador y agentes web multimodales. La cuantizacion la realiza mradermacher de forma estatica, sin imatrix, y se distribuye bajo licencia MIT.

El interes de esta ficha reside en que combina dos lineas de trabajo: por un lado, el modelo Fara de Microsoft Research, disenado para operar interfaces graficas y navegadores mediante razonamiento visual; por otro, la tecnica "heretic" de eliminacion de rechazos (abliteration) que busca retirar las capas de alineacion de seguridad del modelo original. El resultado es un modelo de 4B de parametros con capacidades de agente visual, pero sin los filtros de rechazo habituales, lo que plantea consideraciones importantes para su uso en produccion.

La version GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.), con cuantizaciones que van desde 2,1 GB (Q2_K) hasta 8,5 GB (f16), e incluye los ficheros mmproj necesarios para el procesamiento multimodal de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base vision-language transformer; detalles de la arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por los tags y el nombre, se trata de un modelo vision-language (multimodal) de aproximadamente 4.200 millones de parametros, disenado para tareas de computer-use y automatizacion de navegador. El modelo base lmcfarlin/Fara-1.5-4B-Heretic-Uncensored es, a su vez, un ajuste LoRA de tipo "abliterated" sobre Fara-1.5-4B, orientado a eliminar los comportamientos de rechazo del modelo original ("capability-healing" y "authorization-healing" segun los tags).

La cuantizacion la realiza mradermacher mediante conversion a formato GGUF con cuantizaciones estaticas (sin imatrix); el autor indica que dispone de cuantizaciones ponderadas/imatrix en un repositorio separado (Fara-1.5-4B-Heretic-Uncensored-i1-GGUF). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes junto con texto, lo que habilita la comprension de capturas de pantalla e interfaces.
- Computer-use (CUA): interaccion con interfaces graficas mediante clics, escritura y navegacion.
- Automatizacion de navegador (web-agent): ejecucion de tareas en entornos web.
- Soporte de agentes: orientado a flujos de trabajo multi-paso y razonamiento agentico.
- Capacidades multimodales: vision-language, con ficheros mmproj para el procesamiento de imagenes en llama.cpp.
- Modelo "uncensored"/"abliterated": sin los rechazos de seguridad del modelo original, segun los tags del autor.
- Idiomas: unicamente ingles segun la model card.

## Casos de uso

- Automatizacion de tareas de navegador: el modelo puede interpretar capturas de pantalla de un navegador y decidir acciones (clic, escritura, navegacion) para completar flujos como rellenar formularios o extraer datos de portales, gracias a su naturaleza de web-agent.
- Testing de interfaces de usuario: uso del modelo como agente que recorre una aplicacion web y verifica que los elementos interactivos responden, integrable en pipelines de QA.
- Asistencia en escritorio remoto: interpretacion visual de la pantalla para guiar o ejecutar acciones en entornos de escritorio, util en soporte tecnico automatizado.
- Extraccion de datos de aplicaciones legacy: agentes que operan sobre interfaces sin API, leyendo la pantalla y emitiendo acciones, adecuado por su soporte multimodal.
- Investigacion sobre alineacion y abliteration: el modelo permite estudiar el efecto de la eliminacion de rechazos en un modelo de 4B con capacidades de agente, comparandolo con el Fara original.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF (desde 2,1 GB), puede ejecutarse en portatiles y equipos sin GPU dedicada de gama alta para prototipos de agentes visuales.
- Entornos de investigacion con contenido sensible: al carecer de filtros de rechazo, puede emplearse en estudios que requieran respuestas sin censura, siempre bajo las responsabilidades legales y eticas del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,1 GB; Q4_K_M ~2,8 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. Anadir aproximadamente 0,5-0,8 GB para el fichero mmproj si se usa entrada visual.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090. Para f16 completo se recomienda al menos 10-12 GB de VRAM. En entornos profesionales, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores; incluso puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede servirse con vLLM o TGI, pero esta version GGUF esta pensada para llama.cpp y derivados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fara-1.5-4B-Heretic-Uncensored-GGUF (este) | 4,2B | no disponible | MIT | GGUF | Vision-language, computer-use, sin rechazos |
| Fara-1.5-4B (original, Microsoft) | ~4B | no disponible | no disponible | safetensors | Modelo base con alineacion de seguridad |
| mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF | 4,2B | no disponible | MIT | GGUF (imatrix) | Misma base, cuantizaciones ponderadas de mayor calidad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": la eliminacion de rechazos implica que el modelo puede generar contenido que el original rechazaria; no debe desplegarse en produccion sin una capa de moderacion externa.
- Riesgo de alucinacion: como todo modelo generativo de 4B, puede inventar acciones, elementos de interfaz o resultados; en tareas de agente web esto puede provocar ejecuciones erroneas.
- Solo ingles: la model card declara unicamente el idioma ingles, por lo que el rendimiento en castellano no esta garantizado.
- Contexto no documentado: se desconoce la ventana de contexto, lo que dificulta planificar tareas de agente de largo horizonte.
- Licencia MIT: permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica sobre el contenido generado por un modelo sin filtros.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar notablemente las capacidades de razonamiento visual; el autor recomienda Q4_K_S o Q4_K_M.
- La informacion sobre la arquitectura interna y el entrenamiento del modelo base es escasa; conviene consultar el repositorio original de Fara-1.5-4B antes de usarlo en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/lmcfarlin/Fara-1.5-4B-Heretic-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Fara-1.5-4B-Heretic-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
