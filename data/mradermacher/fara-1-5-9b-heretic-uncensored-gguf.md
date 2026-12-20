# mradermacher/Fara-1.5-9B-Heretic-Uncensored-GGUF

## Resumen

Fara-1.5-9B-Heretic-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo FerroLoop/Fara-1.5-9B-Heretic-Uncensored, un modelo de lenguaje de 9.000 millones de parametros orientado a tareas de computer-use (CUA), automatizacion de navegador y agentes web, con capacidades multimodales de vision-lenguaje. La cuantizacion la realiza mradermacher, un conocido proveedor de conversiones GGUF para llama.cpp y ecosistemas derivados.

El modelo base es una variante "heretic uncensored" (abliterated/decensored) del modelo Fara, con tecnicas declaradas de capability-healing y authorization-healing mediante LoRA. Esto implica que se ha eliminado o reducido el filtrado de contenido del modelo original, con tecnicas de reparacion de capacidades para mitigar la perdida de rendimiento tipica de la ablacion.

El repositorio GGUF ofrece 11 cuantizaciones estaticas (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB) mas dos ficheros mmproj (multi-modal supplement) necesarios para el procesamiento de vision. La licencia es MIT y el idioma declarado es unicamente ingles. El modelo esta pensado para despliegues locales de agentes que interactuan con interfaces graficas y navegadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal vision-lenguaje; detalles de transformer no especificados en la informacion proporcionada) |
| Parametros totales | 9B (segun nombre del modelo; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones). Por los tags del repositorio (computer-use, cua, web-agent, multimodal, vision-language, browser-automation, magentic) se deduce que es un modelo multimodal vision-lenguaje disenado para agentes que operan sobre interfaces graficas y navegadores web.

El modelo base ha sido sometido a un proceso de "abliteration" o decensoring (tags heretic, uncensored, decensored, abliterated) que elimina las capas de rechazo del modelo original. Adicionalmente se mencionan tecnicas de capability-healing y authorization-healing mediante LoRA, orientadas a recuperar capacidades perdidas durante la ablacion. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multimodal vision-lenguaje: interpretacion de capturas de pantalla e imagenes de interfaz.
- Computer-use y control de interfaz grafica (CUA): interaccion con aplicaciones de escritorio.
- Automatizacion de navegador (browser-automation) y agentes web.
- Soporte de agentes y razonamiento multi-paso (tag agent, magentic).
- Capacidad de tool calling / function calling: no confirmada explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo sin censura (uncensored/decensored): respuestas sin filtrado de rechazo.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Automatizacion de navegador para tareas repetitivas: rellenado de formularios, extraccion de datos de webs y navegacion guiada mediante el modelo vision-lenguaje, que interpreta capturas de pantalla y decide la siguiente accion.
- Agentes de computer-use en escritorio: control de aplicaciones mediante vision, adecuado por su entrenamiento especifico en CUA y su capacidad de razonamiento multi-paso.
- Testing end-to-end de interfaces web: el modelo puede actuar como usuario sintetico que verifica flujos de UI en pipelines de integracion.
- Asistencia a personas con discapacidad motriz: interpretacion de pantalla y generacion de acciones de control de interfaz.
- RPA (automatizacion robotica de procesos) local: despliegue en cuantizacion Q4_K_M (5,8 GB) en GPU consumer para tareas de automatizacion sin dependencia de la nube.
- Investigacion en seguridad de agentes: al ser un modelo "uncensored" con capacidad de control de interfaz, es util para estudiar riesgos de agentes autonomos en entornos aislados.
- Extraccion estructurada de informacion visual: lectura de tablas, graficos e interfaces para convertir contenido visual en datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,8 GB; Q3_K_L ~5,1 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_S ~6,4 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB.
- Para vision, anadir el fichero mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: el modelo en Q4_K_M cabe en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060, RTX 2080) con margen para contexto moderado; Q8_0 requiere 12 GB o mas (RTX 3060 12GB, RTX 4070); f16 requiere 24 GB (RTX 3090, RTX 4090). Para despliegue en servidor, A100 o H100 son sobredimensionadas para un modelo de 9B.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj permiten vision en llama.cpp y derivados.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones en la informacion proporcionada).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de modelos vision-lenguaje de ~9B orientados a agentes y computer-use, donde existen alternativas como Qwen2.5-VL-7B o modelos de la familia Fara original, pero no se dispone de datos verificados para establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fara-1.5-9B-Heretic-Uncensored (GGUF) | 9B | no disponible | MIT | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated/decensored): no aplica filtros de rechazo, lo que incrementa el riesgo de contenido inapropiado, sesgado o danino. No recomendado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- La ablacion puede degradar capacidades; aunque se declaran tecnicas de capability-healing, no hay benchmarks que cuantifiquen la recuperacion.
- Riesgo de alucinacion: inherente a modelos de 9B; mayor en tareas de vision y control de interfaz donde errores de percepcion se propagan a acciones.
- Idioma: solo ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible; puede limitar conversaciones multi-turno o paginas web largas.
- La informacion de parametros (9B) proviene del nombre del modelo y no esta verificada; el recuento de parametros del repositorio no es fiable.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad del contenido generado sin filtrado.
- La cuantizacion Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; se recomienda Q4_K_M o superior para produccion.
- No se dispone de informacion sobre sesgos especificos del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fara-1.5-9B-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-9B-Heretic-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Fara-1.5-9B-Heretic-Uncensored-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Fara-1.5-9B-Heretic-Uncensored-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
