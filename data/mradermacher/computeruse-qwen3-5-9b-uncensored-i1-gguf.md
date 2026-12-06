# mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF es un conjunto de cuantizaciones GGUF, generadas por mradermacher, del modelo base master-is-six/ComputerUse-Qwen3.5-9B-Uncensored. El modelo subyacente es un derivado afinado de la familia Qwen3.5, orientado a tareas de computer use y GUI grounding (identificar y manipular elementos de interfaz grafica a partir de capturas de pantalla), con un proceso de "abliteration" o "uncensoring" que elimina las capas de rechazo del modelo original. Segun los tags de la model card, incorpora innovaciones como nsp-moe, geocoord-loss y spectral-heretic, aunque no se detalla su funcionamiento.

El modelo cuenta con 8.953.803.264 parametros totales (aproximadamente 9B), lo que lo situa en la gama media dentro de los modelos de vision-lenguaje para agentes de escritorio. Esta publicado bajo licencia Apache 2.0, admite conversacion multi-turno y declara soporte para ingles y chino. Es relevante para quienes necesitan desplegar agentes de automatizacion de interfaz grafica en hardware modesto mediante llama.cpp u Ollama, con cuantizaciones que van desde 3,8 GB hasta 5,8 GB.

El repositorio que nos ocupa contiene unicamente pesos GGUF cuantizados con imatrix (metodo i1), no los pesos originales en safetensors. Para la version de vision se indica que los ficheros mmproj, si existen, estan en el repositorio estatico de cuantizaciones del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (según tags: nsp-moe, geocoord-loss, spectral-heretic); detalles no disponibles |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q3_K_M, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M (y variantes adicionales listadas en la model card: Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ1_S, IQ1_M, IQ3_XS, IQ3_S, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); pesos originales no incluidos en este repo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags de la model card, que indican que el modelo base pertenece a la familia Qwen3.5 y que incorpora componentes etiquetados como nsp-moe, geocoord-loss y spectral-heretic. No se especifica si se trata de un transformer denso o de mezcla de expertos, ni el numero de parametros activos. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de "abliteration" o "uncensoring" aplicado al modelo base elimina los mecanismos de rechazo, lo que implica que el modelo no filtrara contenido sensible por defecto. El repositorio actual es una cuantizacion del modelo base: mradermacher ha generado cuantizaciones ponderadas con fichero imatrix, un metodo que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas. No se aportan detalles sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Computer use: interpretacion de capturas de pantalla y generacion de acciones sobre interfaces graficas.
- GUI grounding: localizacion de elementos de interfaz, con soporte declarado para el benchmark Screenspot-v2.
- Automatizacion de linea de comandos (tag cli-anything).
- Capacidades de vision (el autor indica que es un modelo de vision; los ficheros mmproj estarian en el repositorio estatico).
- Soporte multilingue limitado a ingles y chino.
- Modelo "uncensored"/"abliterated": no aplica rechazo por defecto ante peticiones sensibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: implicitas en el caso de uso de computer use, sin detalles tecnicos.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede analizar capturas de pantalla y generar acciones de raton y teclado para operar aplicaciones, adecuado por su entrenamiento especifico en computer use y GUI grounding.
- Testing de interfaces graficas: uso del modelo para recorrer flujos de UI y detectar elementos rotos o mal etiquetados, aprovechando su capacidad de grounding sobre Screenspot-v2.
- Asistentes de soporte tecnico guiado: el modelo puede describir pasos sobre una interfaz a partir de una captura, util en entornos de ayuda remota con contexto visual.
- Automatizacion de pipelines CLI: gracias al tag cli-anything, puede emplearse para generar y encadenar comandos de terminal en tareas de administracion de sistemas.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (5,8 GB) permiten ejecutar el modelo en GPUs consumer con 8 GB de VRAM mediante llama.cpp u Ollama, lo que facilita prototipos locales de agentes visuales.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados.
- Procesamiento de documentacion tecnica en ingles y chino: util para equipos bilingues que necesiten resumir o transformar textos tecnicos en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 3,8 GB (i1-IQ2_M), 4,1 GB (i1-IQ3_XXS), 4,8 GB (i1-Q3_K_M), 5,5 GB (i1-Q4_K_S), 5,8 GB (i1-Q4_K_M).
- Para el modelo de vision se requiere ademas el fichero mmproj correspondiente, disponible segun el autor en el repositorio estatico; su tamano no se especifica.
- GPU consumer: cabe en tarjetas con 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) usando cuantizaciones Q4; en 6 GB (RTX 2060, GTX 1660 Ti) solo con cuantizaciones Q2/IQ2 y contexto reducido.
- GPU profesionales: A100, H100 y RTX 4090 pueden ejecutar el modelo en cuantizaciones altas (Q5_K_M, Q6_K) con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia, sin mas detalle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored (este) | ~9B | no disponible | Apache 2.0 | Computer use, GUI grounding, sin censura |
| Qwen2.5-VL-7B (referencia de la familia Qwen) | ~7B | no disponible en esta ficha | Apache 2.0 | Vision-lenguaje general |
| Otros modelos de GUI grounding de la familia Qwen | no disponible | no disponible | no disponible | Grounding de interfaz |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. La comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": no aplica filtros de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado; no es apto para produccion orientada al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; en tareas de grounding visual puede seleccionar coordenadas o elementos inexistentes.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones o capturas de pantalla de gran resolucion.
- El repositorio contiene solo cuantizaciones GGUF; no incluye pesos en safetensors ni el fichero mmproj de vision, que esta en otro repositorio.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, la condicion de modelo derivado de Qwen3.5 puede estar sujeta a las condiciones de la licencia original de Qwen, no verificadas en esta ficha.
- Fecha de creacion del repositorio (2026-12-06) y ausencia de descargas y likes: modelo muy reciente y sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
