# mradermacher/Manina-4B-HD-2.0-GGUF

## Resumen

Manina-4B-HD-2.0-GGUF es la distribucion en formato GGUF de cuantizacion estatica del modelo Manina-4B-HD-2.0, un modelo vision-language de 4,3 mil millones de parametros orientado a GUI grounding, computer use y agentes moviles. El modelo original lo desarrolla Manina AI y esta construido sobre la familia Qwen3.5; esta version la publica mradermacher, conocido por generar cuantizaciones GGUF de modelos abiertos para su uso con llama.cpp, Ollama y otros motores de inferencia local.

El modelo resuelve la tarea de localizar y operar elementos de interfaz grafica (botones, campos, iconos) a partir de capturas de pantalla, tanto en entornos de escritorio como moviles. Es relevante porque los agentes de computer use necesitan modelos especializados en grounding visual que puedan ejecutarse en hardware modesto; una cuantizacion GGUF de 4B permite desplegar este tipo de capacidades en GPUs de consumo.

La model card esta etiquetada como vision-language, con soporte solo en ingles y licencia manina-research-1.0, orientada a investigacion. El repositorio ocupa 41,3 GB e incluye los ficheros mmproj necesarios para el componente multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en transformer (familia Qwen3.5, segun etiquetas del repo) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | manina-research-1.0 (etiqueta "other") |
| Formato de pesos | GGUF (con fichero mmproj para el componente multimodal) |

## Arquitectura y entrenamiento

Se trata de un modelo vision-language de aproximadamente 4,3 mil millones de parametros, etiquetado como perteneciente a la familia Qwen3.5. Al ser un modelo multimodal, combina un codificador de vision con un modelo de lenguaje basado en transformer; en el formato GGUF el codificador visual se distribuye por separado como fichero mmproj (disponible en Q8_0 y f16).

La model card de esta cuantizacion no aporta detalles sobre el proceso de entrenamiento del modelo base: no se indica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. Las etiquetas del repositorio apuntan a un entrenamiento orientado a benchmarks de grounding de interfaz: ScreenSpot-Pro, ScreenSpot-v2, OSWorld-G, MMBench-GUI y UI-Vision. No se describen innovaciones tecnicas adicionales en la informacion disponible.

## Capacidades

- GUI grounding: localizacion de elementos de interfaz (botones, campos de texto, iconos) a partir de capturas de pantalla, tarea principal del modelo segun sus etiquetas.
- Computer use y automatizacion de escritorio: interpretacion de pantallas para ejecutar acciones sobre aplicaciones.
- Agentes moviles: etiquetado explicito como mobile-agent.
- Procesamiento de imagenes combinado con lenguaje natural (vision-language).
- Generacion de texto conversacional (etiqueta conversational).
- Evaluacion en benchmarks de interfaz grafica: ScreenSpot-Pro, ScreenSpot-v2, OSWorld-G, MMBench-GUI y UI-Vision.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles en la informacion proporcionada.
- Multilingue: no; el unico idioma soportado es el ingles.

## Casos de uso

- Agentes de computer use autocontenidos: el modelo puede analizar capturas de pantalla y localizar el elemento objetivo para que un orquestador ejecute clics o entradas de texto; su tamano de 4B en GGUF permite ejecutarlo en local sin depender de una API.
- Automatizacion de pruebas de interfaz: en pipelines de QA, el modelo puede identificar controles en capturas de la aplicacion para validar que los elementos esperados existen y estan en la posicion correcta.
- Asistentes de accesibilidad: dado que localiza elementos de pantalla, puede alimentar funciones de descripcion y navegacion asistida sobre interfaces de escritorio o moviles.
- Automatizacion RPA de escritorio: integrado en flujos de automatizacion de procesos, permite que un agente decida sobre que control interactuar en cada paso a partir de la pantalla actual.
- Investigacion en grounding visual: el modelo sirve como punto de partida para experimentos sobre ScreenSpot y benchmarks relacionados, al ser de tamano manejable y con pesos cuantizados para iteracion rapida.
- Agentes moviles en investigacion: para prototipar agentes que operan apps Android, el modelo cubre la parte de identificacion de objetivos en pantalla dentro de un pipeline mayor.
- Despliegue local en edge: las cuantizaciones Q4 y Q5 con mmproj Q8_0 permiten ejecutar el componente de vision en portatiles con GPU de consumo para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas del repositorio mencionan los benchmarks ScreenSpot-Pro, ScreenSpot-v2, OSWorld-G, MMBench-GUI y UI-Vision como contexto del modelo, pero no se incluyen cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para Q4_K_M, 4,5-5,5 GB para Q5_K_M y 5-6 GB para Q6_K, sumando el fichero mmproj (0,5-0,8 GB). En f16 el modelo ronda los 8-9 GB mas el mmproj.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090) para cuantizaciones Q4-Q6 con el componente de vision. Para f16, GPU de 12-16 GB o superior.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizaciones Q4_K_M o inferiores; las cuantizaciones Q2/Q3 reducen aun mas el requisito a costa de calidad.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF y ficheros mmproj (llama-server). El repo declara compatibilidad con endpoints y la libreria transformers para el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-2.0-GGUF | ~4,3B | no disponible | GUI grounding y computer use | manina-research-1.0 (other) | GGUF en Hugging Face |
| Modelos GUI grounding comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables concretos de la misma categoria y tamano; la comparativa queda pendiente de datos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- Licencia manina-research-1.0 (etiqueta "other"): orientada a investigacion; revisar el texto completo de la licencia antes de cualquier uso comercial.
- Riesgo de alucinacion en la localizacion de elementos: como modelo de grounding visual, puede señalar coordenadas o controles inexistentes, especialmente en interfaces no vistas durante el entrenamiento.
- Es una cuantizacion estatica: las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad respecto al modelo en f16, y no se ofrecen cuantizaciones ponderadas/imatrix segun la model card.
- El uso con llama.cpp requiere cargar el fichero mmproj correspondiente para conservar la capacidad multimodal; su omision desactiva la vision.
- No hay datos de contexto maximo, tool calling ni benchmarks publicados en la informacion disponible, lo que limita la evaluacion para Produccion.
- El repo ocupa 41,3 GB y contiene multiples cuantizaciones; descargar solo el fichero deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Manina-4B-HD-2.0-GGUF
- Modelo base: https://huggingface.co/manina-ai/Manina-4B-HD-2.0
- Licencia: https://huggingface.co/manina-ai/Manina-4B-HD-2.0/blob/main/LICENSE
- Lista de descargas y vista general: https://hf.tst.eu/model#Manina-4B-HD-2.0-GGUF
- Guia de uso de GGUF en READMEs de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
