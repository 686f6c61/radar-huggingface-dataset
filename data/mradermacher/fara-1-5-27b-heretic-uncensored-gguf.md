# mradermacher/Fara-1.5-27B-Heretic-Uncensored-GGUF

## Resumen

Fara-1.5-27B-Heretic-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Fara-1.5-27B-Heretic-Uncensored, publicado por el usuario mradermacher a partir del modelo base de FerroLoop. Se trata de un modelo multimodal de vision-lenguaje orientado a agentes de navegador y computer-use (CUA), con 26.895.998.464 parametros (aproximadamente 27B) y licencia MIT. La variante "Heretic-Uncensored" indica que el modelo ha sido sometido a un proceso de abliteration o decensoring para eliminar mecanismos de rechazo.

El modelo esta disenado para tareas de automatizacion web y agentes que interactuan con interfaces graficas mediante vision y texto. La cuantizacion GGUF permite ejecutarlo en hardware de consumo con llama.cpp y herramientas compatibles, reduciendo el peso desde aproximadamente 54 GB en precision completa (f16) hasta 11,2 GB en Q2_K.

Este repositorio es relevante para desarrolladores que necesitan desplegar un agente de navegador multimodal en local sin depender de APIs en la nube, aunque con las salvedades propias de un modelo abliterado y de las cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje basado en transformer; detalles no especificados en la informacion disponible) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (con ficheros mmproj para la parte multimodal) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones ocultas) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se deduce de los metadatos es que se trata de un modelo multimodal de vision-lenguaje, con capacidad de procesar imagenes junto con texto, orientado a tareas de computer-use y automatizacion de navegador. Los ficheros mmproj (proyeccion multimodal) confirman la presencia de un componente visual separado que se carga junto con los pesos principales.

El sufijo "Heretic-Uncensored" indica que el modelo ha sido modificado mediante tecnicas de abliteration o decensoring para reducir los mecanismos de rechazo del modelo original. Esta modificacion afecta al comportamiento del modelo y debe tenerse en cuenta en produccion. No se dispone de informacion sobre el proceso de entrenamiento original ni sobre el metodo exacto de abliteration aplicado.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen).
- Computer-use y agentes de navegador: automatizacion de interacciones con interfaces web.
- Vision-lenguaje: interpretacion de capturas de pantalla y elementos visuales de interfaz.
- Soporte de agentes y razonamiento multi-paso (segun las etiquetas del repositorio: agent, magentic, browser-automation).
- Capacidad conversacional (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).

## Casos de uso

- Automatizacion de navegador web: el modelo puede interpretar capturas de pantalla y decidir acciones sobre interfaces web, adecuado para flujos de trabajo repetitivos como rellenado de formularios o extraccion de datos.
- Agentes computer-use en local: al estar cuantizado en GGUF, puede desplegarse en estaciones de trabajo sin conexion a la nube para agentes que operan sobre aplicaciones de escritorio.
- Pruebas de interfaz automatizadas: generacion de acciones y verificacion visual de resultados en pipelines de QA de aplicaciones web.
- Asistentes de accesibilidad: interpretacion de contenido visual de pantallas para generar descripciones o guiar la interaccion.
- Prototipado de agentes magentic: el modelo esta etiquetado como compatible con el paradigma magentic, util para experimentar con orquestacion de agentes multi-paso.
- Investigacion en seguridad de modelos: la variante abliterada permite estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (15,7 GB) y Q4_K_M (16,8 GB) permiten ejecucion local en GPUs de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (11,2 GB): aproximadamente 12-14 GB de VRAM.
  - Q3_K_S (12,2 GB) a Q3_K_L (14,8 GB): aproximadamente 13-17 GB.
  - IQ4_XS (15,5 GB), Q4_K_S (15,7 GB), Q4_K_M (16,8 GB): aproximadamente 16-19 GB.
  - Q5_K_S (18,8 GB), Q5_K_M (19,4 GB): aproximadamente 19-22 GB.
  - Q6_K (22,2 GB): aproximadamente 23-25 GB.
  - Q8_0 (28,7 GB): aproximadamente 29-32 GB.
  - Ficheros mmproj adicionales: 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, las cuantizaciones Q4 y Q5 encajan en GPUs de 24 GB (RTX 4090, RTX 3090); Q8_0 requiere GPUs de 32 GB o superiores (A100 40GB, H100). Las cuantizaciones Q2 y Q3 pueden caber en GPUs de 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, text-generation-webui) por el formato GGUF; el modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa detallada no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Fara-1.5-27B-Heretic-Uncensored-GGUF | ~27B | no disponible | MIT | GGUF | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo abliterado/decensored: la eliminacion de mecanismos de rechazo puede provocar respuestas inapropiadas o inseguras; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible; no se puede planificar el uso en tareas que requieran ventanas largas sin verificacion previa.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar significativamente la calidad; el autor recomienda Q4_K_S o Q4_K_M como equilibrio rapido/calidad.
- Licencia MIT: permite uso comercial, pero el modelo base y el proceso de abliteration pueden tener implicaciones legales o eticas que el usuario debe evaluar.
- Repositorio de 189,4 GB: contiene todas las cuantizaciones; descargar solo los ficheros necesarios.
- Sin datos de benchmarks: no es posible comparar objetivamente su rendimiento con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-27B-Heretic-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Fara-1.5-27B-Heretic-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
