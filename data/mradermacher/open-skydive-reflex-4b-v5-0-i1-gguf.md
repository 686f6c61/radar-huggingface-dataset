# mradermacher/Open-Skydive-Reflex-4B-v5.0-i1-GGUF

## Resumen

Open-Skydive-Reflex-4B-v5.0-i1-GGUF es una cuantización en formato GGUF, generada con método imatrix/weighted, del modelo multimodal Open-Skydive-Reflex-4B-v5.0, un VLM (vision-language model) orientado a computer use, gui grounding, streaming VLM y agentes de escritorio. El modelo original lo desarrolla zachreichert2000 y esta versión cuantizada la publica mradermacher, manteniendo la licencia Apache 2.0 del modelo base.

El modelo está construido sobre la familia Qwen3-VL, según las etiquetas de la model card, y está especializado en tareas de interacción con interfaces gráficas: localización de elementos en pantalla, comprensión de capturas y ejecución de acciones de escritorio. Su nombre comercial indica 4B de parámetros, aunque los metadatos del Hub informan de 1.920.204 parámetros de pesos completos, dato que debe tratarse con cautela.

La relevancia de esta publicación radica en que permite ejecutar un VLM especializado en agentes de escritorio en hardware local mediante llama.cpp u otros runtimes compatibles con GGUF, algo crítico para pipelines de automatización de GUI donde la latencia y la privacidad importan. La model card no documenta benchmarks, datos de entrenamiento ni detalles de arquitectura del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen3-VL (según etiquetas); detalles internos no disponibles |
| Parametros totales | 4B según nombre del modelo; metadatos del Hub: 1.920.204 parámetros de pesos completos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix/weighted (i1); la model card lista Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S; también hay versión estática en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix y mmproj en el repositorio estático) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Las etiquetas indican que se trata de un streaming VLM basado en Qwen3-VL, lo que sugiere un transformer multimodal con codificador visual y decodificador de lenguaje, pero no se proporcionan detalles sobre número de capas, dimensión de embeddings, mecanismo de atención ni estrategia de streaming.

Tampoco se documentan los datos de entrenamiento: no hay información sobre número de tokens, composición del dataset, uso de RLHF, DPO o técnicas de alineación. La única información técnica disponible es el proceso de cuantización: mradermacher ha generado cuantizaciones imatrix/weighted (denominadas i1) a partir del modelo original, usando un fichero imatrix de 0,1 GB para mejorar la calidad de las cuantizaciones de baja precisión. Los ficheros mmproj (proyección multimodal necesaria para el codificador visual) se encuentran en el repositorio estático, no en este repositorio i1.

## Capacidades

- Comprensión visual de capturas de pantalla y localización de elementos de interfaz (gui grounding).
- Soporte de computer use: interpretación de estados de escritorio y generación de acciones sobre GUI.
- Streaming VLM: procesamiento incremental de flujos visuales, según la etiqueta de la model card.
- Razonamiento multimodal orientado a agentes de escritorio.
- Generación de texto en inglés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: orientado a agentes de escritorio según etiquetas, pero sin documentación de mecanismos concretos.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades especiales: computer use, gui grounding, streaming VLM, desktop agent.

## Casos de uso

- Automatización de escritorio: el modelo puede interpretar capturas de pantalla y localizar elementos de interfaz para ejecutar clics, escrituras y navegación en aplicaciones de escritorio, gracias a sus capacidades de gui grounding.
- Agentes de navegador: integrado en un pipeline de automatización web, el modelo puede analizar el estado visual de una página y decidir la siguiente acción, usando el modo streaming para procesar cambios de pantalla de forma incremental.
- Testing de interfaces gráficas: en pipelines de QA, el modelo puede verificar visualmente que los elementos de una aplicación aparecen en la posición esperada y detectar regresiones de UI.
- Asistentes de accesibilidad: el modelo puede describir el contenido de una pantalla y guiar a usuarios con discapacidad visual mediante instrucciones paso a paso sobre elementos localizados.
- Automatización de tareas repetitivas en aplicaciones legacy: para software de escritorio sin API, el modelo actúa como capa de percepción y decisión en un agente que opera la GUI directamente.
- Prototipado de agentes locales: al estar en GGUF, permite ejecutar un VLM de computer use en estaciones de trabajo sin GPU de datacenter, útil para desarrollo y pruebas de agentes antes de desplegarlos en producción.
- Automatización de flujos RPA: combinado con un ejecutor de acciones, el modelo puede sustituir reglas frágiles por percepción visual del estado de la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa para un modelo de 4B en GGUF, las cuantizaciones Q4_K_M suelen ocupar del orden de 2,5-3 GB, y las Q8_0 en torno a 4-5 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 6-8 GB de VRAM o más para cuantizaciones bajas, pero no está confirmado en la documentación.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; el repositorio incluye fichero imatrix y referencia a ficheros mmproj en el repositorio estático para el componente visual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas. Como referencia cualitativa de la categoría (VLM para computer use en formato GGUF), podrían considerarse modelos de la familia Qwen2.5-VL o Qwen3-VL en cuantizaciones GGUF, pero no se dispone de datos comparativos verificados en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Open-Skydive-Reflex-4B-v5.0-i1-GGUF | 4B (según nombre) | no disponible | apache-2.0 | Hugging Face |
| Alternativas VLM GGUF (Qwen-VL, etc.) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no documentado; en tareas de gui grounding, una localización incorrecta de elementos puede provocar acciones erróneas en el escritorio, por lo que se recomienda validación en producción.
- Limitaciones de contexto o idioma: solo inglés declarado; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los componentes Qwen3-VL subyacentes.
- Discrepancia de parámetros: el nombre indica 4B pero los metadatos del Hub informan de 1.920.204 parámetros de pesos completos; conviene verificar el tamaño real antes de planificar recursos.
- Ficheros mmproj: el componente visual (mmproj) no está en este repositorio i1, sino en el repositorio estático; sin él, el modelo no puede procesar imágenes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación.
- La model card no documenta datos de entrenamiento, benchmarks ni arquitectura interna, lo que limita la evaluación rigurosa.

## Enlaces

- Repositorio Hugging Face (i1 GGUF): https://huggingface.co/mradermacher/Open-Skydive-Reflex-4B-v5.0-i1-GGUF
- Repositorio estático (GGUF con mmproj): https://huggingface.co/mradermacher/Open-Skydive-Reflex-4B-v5.0-GGUF
- Modelo base: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v5.0
- Página de overview de cuantizaciones: https://hf.tst.eu/model#Open-Skydive-Reflex-4B-v5.0-i1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
