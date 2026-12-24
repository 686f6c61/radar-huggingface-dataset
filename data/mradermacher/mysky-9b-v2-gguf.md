# mradermacher/MySky-9B-v2-GGUF

## Resumen

MySky-9B-v2-GGUF es la version cuantizada en formato GGUF del modelo MySky-9B-v2, desarrollado originalmente por syding9 y convertido a GGUF por mradermacher. Se trata de un modelo de vision-lenguaje (VLM) de aproximadamente 8.950 millones de parametros, disenado especificamente para tareas de computer-use y agentes de escritorio (GUI agents), con soporte declarado de operacion full-duplex. El modelo base esta etiquetado como "merged", lo que sugiere que se trata de una fusion de pesos derivada de otros modelos.

La relevancia de este modelo radica en su orientacion a la automatizacion de interfaces graficas: agentes capaces de interpretar pantallas y ejecutar acciones sobre ellas. Al estar disponible en GGUF con cuantizaciones desde Q2_K hasta Q8_0, permite su despliegue en hardware de consumo mediante llama.cpp u Ollama, algo poco habitual en modelos de esta categoria orientados a computer-use.

El repositorio tiene un tamano de 83,5 GB e incluye el proyector multimodal (mmproj) en dos precisiones, lo que confirma su naturaleza vision-lenguaje. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (con mmproj para vision); el modelo base en transformers/safetensors |
| Modelo base | syding9/MySky-9B-v2 |
| Cuantizado por | mradermacher |

## Arquitectura y entrenamiento

El modelo es un vision-language model multimodal, segun las etiquetas de la model card (vision-language-model, gui-agent, desktop-agent, computer-use, full-duplex). La presencia de archivos mmproj (proyector multimodal) confirma que combina un codificador visual con un modelo de lenguaje: el proyector traduce las representaciones visuales al espacio de tokens del LLM. No se dispone de informacion sobre la arquitectura interna concreta (familia de transformer, atencion, numero de capas o dimensiones).

La etiqueta "merged" indica que el modelo base se obtuvo mediante fusion de pesos (model merging), una tecnica que combina checkpoints entrenados por separado. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La etiqueta "full-duplex" sugiere soporte para interaccion simultanea de entrada y salida, relevante en contextos de agente de escritorio, aunque no se detalla su implementacion tecnica.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y capturas de pantalla (vision-language model).
- Computer-use y control de interfaces graficas: interpretacion de pantallas y ejecucion de acciones sobre GUI.
- Agente de escritorio (desktop-agent): automatizacion de tareas sobre aplicaciones de escritorio.
- Operacion full-duplex, segun la etiqueta de la model card.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: implicito en las etiquetas de gui-agent y desktop-agent, sin detalles adicionales.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede observar capturas de pantalla y decidir acciones sobre ventanas, menus y controles, adecuado para RPA (automatizacion robotica de procesos) en entornos donde no existe API.
- Agentes GUI para testing de aplicaciones: interpretar la interfaz y ejecutar flujos de prueba sobre aplicaciones de escritorio o web, reduciendo la necesidad de scripts fragiles basados en selectores.
- Asistencia a usuarios mediante vision: analizar una captura de pantalla y guiar al usuario paso a paso en la resolucion de un problema en una aplicacion.
- Automatizacion de tareas repetitivas en entornos ofimaticos: leer pantallas, rellenar formularios y navegar menus en aplicaciones heredadas sin integracion programatica.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF (desde Q2_K de ~4 GB), puede ejecutarse en estaciones de trabajo con GPU consumer para prototipos de agentes de escritorio.
- Investigacion en agentes multimodales: servir como base para experimentos de computer-use y evaluacion de politicas de accion sobre entornos simulados.
- Integracion en pipelines de automatizacion con llama.cpp u Ollama: el formato GGUF y la disponibilidad de mmproj permiten incorporar el modelo a flujos existentes de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos del LLM): Q2_K ~4 GB; Q3_K_S/M/L ~4-5 GB; Q4_K_S/M ~5-6 GB; Q5_K_S/M ~6-7 GB; Q6_K ~7-8 GB; Q8_0 ~9-10 GB; f16 ~18 GB.
- Proyector multimodal adicional: mmproj-Q8_0 ~0,7 GB; mmproj-f16 ~1,0 GB.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) ofrece margen holgado; para Q8_0, una GPU de 16-24 GB es suficiente. Para f16 se recomienda A100 40 GB, H100 o similar.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con cuantizaciones Q4 o inferiores (con margen para el contexto y el proyector visual).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con modelos VLM de tamano similar, aunque sin datos de benchmarks:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MySky-9B-v2-GGUF | ~8,95 B | No disponible | No disponible | GGUF (+ mmproj) | Orientado a computer-use y GUI agents, solo ingles |
| Modelos VLM de ~7-9 B (p. ej. familia Qwen2-VL-7B) | ~7-9 B | No disponible en esta ficha | No disponible en esta ficha | safetensors, GGUF | Comparativa no verificada con datos de la busqueda |
| Modelos GUI-agent de ~9 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada alternativas concretas con datos verificables para una comparativa cuantitativa.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Licencia no disponible: no se puede confirmar si permite uso comercial; es imprescindible verificar la licencia del modelo base (syding9/MySky-9B-v2) antes de usarlo en produccion.
- Riesgo de alucinacion: como todo LLM/VLM, puede generar acciones o descripciones incorrectas sobre la pantalla; en computer-use esto puede provocar clics erroneos o acciones no deseadas.
- Modelo "merged": la fusion de pesos puede introducir degradaciones no documentadas en capacidades especificas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que limita el diseno de agentes con historial largo.
- Cuantizaciones agresivas (Q2_K, Q3_K) degradan la calidad; para tareas de computer-use se recomienda Q4_K_M o superior.
- El repositorio ocupa 83,5 GB en total; la descarga selectiva de un unico archivo GGUF es necesaria.
- No se indica si el modelo soporta tool calling nativo; en produccion habria que validarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MySky-9B-v2-GGUF
- Modelo base: https://huggingface.co/syding9/MySky-9B-v2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MySky-9B-v2-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
