# mradermacher/molmoweb2_27B-i1-GGUF

## Resumen

`mradermacher/molmoweb2_27B-i1-GGUF` es la colección de cuantizaciones GGUF (generadas con imatrix, prefijo `i1`) del modelo multimodal `allenai/molmoweb2_27B` de AI2 (Allen Institute for AI), un modelo de 26.895.998.464 parámetros (aproximadamente 27B) especializado en tareas de agente web, computer use y automatización de navegador. El modelo base está entrenado sobre los datasets `allenai/MolmoWebMix2`, `MolmoWebMix2-VQA` y `MolmoWebMix2-Grounding`, lo que indica un enfoque en comprensión visual de páginas web, respuesta a preguntas visuales (VQA) y grounding de elementos de interfaz.

La relevancia de esta ficha radica en que ofrece el modelo en formatos GGUF cuantizados desde 7,8 GB (IQ1_S) hasta 22,2 GB (Q6_K), lo que permite ejecutar un modelo multimodal de 27B en hardware de consumo mediante llama.cpp y derivados, algo imposible con los pesos originales en safetensors. La licencia Apache 2.0 del modelo base facilita su uso comercial, y el repositorio incluye el fichero imatrix para que el usuario pueda generar sus propias cuantizaciones.

El modelo está etiquetado exclusivamente en inglés (`language: en`) y su pipeline no está especificado en los metadatos del Hub. Los archivos `mmproj` (proyección multimodal necesaria para el procesamiento de imágenes) no están en este repositorio, sino en el repositorio estático `mradermacher/molmoweb2_27B-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de visión; arquitectura exacta no especificada en la información proporcionada) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; más fichero imatrix |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones del modelo base en safetensors `allenai/molmoweb2_27B`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada. Los metadatos indican que se trata de un modelo multimodal (`multimodal`, `web-agent`, `computer-use`, `browser-automation`) con componente de visión, ya que el autor señala que los ficheros `mmproj` se alojan en el repositorio estático. El modelo fue entrenado o ajustado con los datasets `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`, lo que sugiere un entrenamiento orientado a tres tareas: interacción web general, respuesta visual a preguntas y localización (grounding) de elementos en pantalla.

Las cuantizaciones de este repositorio son de tipo `i1`, es decir, generadas con importancia matricial (imatrix) calculada con el fichero `molmoweb2_27B.imatrix.gguf` de 0,1 GB. La model card indica que el proceso de cuantización usó `quantize_version: 2` y `output_tensor_quantised: 1`, con conversión de tipo `hf`. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto multimodal: el modelo procesa imágenes junto con texto, orientado a la comprensión de capturas de pantalla y páginas web.
- Agente web y automatización de navegador: etiquetado explícitamente como `web-agent`, `computer-use` y `browser-automation`.
- Grounding visual: entrenado con `MolmoWebMix2-Grounding`, lo que implica capacidad de localizar elementos (botones, enlaces, campos) en una página.
- Respuesta visual a preguntas (VQA): entrenado con `MolmoWebMix2-VQA`.
- Conversación: etiqueta `conversational` en los metadatos del Hub.
- Compatible con endpoints: etiqueta `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Modo de razonamiento (thinking mode), audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas repetitivas en navegador: el modelo puede recibir capturas de pantalla de una web y decidir la siguiente acción (clic, escritura, desplazamiento) gracias a su entrenamiento en `MolmoWebMix2` y `MolmoWebMix2-Grounding`, integrándose en un bucle de agente con Playwright o Selenium.
- Extracción de datos estructurados de páginas web: usando la capacidad de VQA y grounding, el modelo puede localizar y leer campos concretos (precios, tablas, formularios) a partir de capturas, útil para scraping asistido por visión cuando el HTML es dinámico u ofuscado.
- Agente de soporte para tareas de escritorio (computer use): al estar etiquetado como `computer-use`, puede emplearse para interpretar el estado de una aplicación de escritorio y sugerir o ejecutar acciones sobre la interfaz.
- Evaluación de accesibilidad y usabilidad: el modelo puede analizar capturas de una interfaz y responder preguntas sobre la presencia y posición de elementos, sirviendo como herramienta de auditoría visual automatizada.
- Rellenado de formularios web: combinando grounding y VQA, el modelo identifica campos y valores en pantalla, lo que permite construir pipelines de rellenado semiautomático de formularios en portales internos.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_XS (15,5 GB) o Q4_K_M (16,9 GB) permiten ejecutar el modelo en una GPU de consumo de 24 GB (por ejemplo, RTX 4090) con llama.cpp, habilitando prototipos de agentes web en local sin depender de la nube.
- Investigación en agentes multimodales: el fichero imatrix y la disponibilidad de 23 niveles de cuantización permiten estudiar el compromiso entre tamaño, velocidad y calidad en tareas de grounding y VQA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 8 GB (i1-IQ1_S, 7,8 GB) y 22,2 GB (i1-Q6_K) solo para los pesos; hay que sumar la memoria del contexto KV y, en su caso, el `mmproj` para procesamiento de imágenes (alojado en el repositorio estático).
- Cuantizaciones recomendadas por el autor: i1-Q4_K_M (16,9 GB, "fast, recommended") e i1-Q4_K_S (15,7 GB, "optimal size/speed/quality").
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, las cuantizaciones Q4_K_M y Q5_K_M (19,5 GB) encajan en GPUs de 24 GB; las cuantizaciones IQ2/IQ3 (9-13 GB) permiten GPUs de 12-16 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) con cuantizaciones Q4/Q5; en tarjetas de 12-16 GB con cuantizaciones IQ2/IQ3, a costa de calidad.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, kobold.cpp) son los entornos naturales para GGUF; también es posible usar llama-cpp-python. No se menciona compatibilidad con vLLM o TGI para estos ficheros GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| allenai/molmoweb2_27B (base) | ~27B | no disponible | Apache 2.0 | safetensors | Modelo multimodal de agente web |
| mradermacher/molmoweb2_27B-i1-GGUF (este) | ~27B | no disponible | Apache 2.0 | GGUF (23 cuantizaciones + imatrix) | Cuantizaciones imatrix del base |
| mradermacher/molmoweb2_27B-GGUF | ~27B | no disponible | Apache 2.0 | GGUF estáticas + mmproj | Repositorio estático con ficheros mmproj |
| Alternativas de agente web multimodal | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas concretas en la información proporcionada |

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente en inglés (`language: en`); su rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se han publicado evaluaciones; en tareas de grounding y VQA, los modelos multimodales pueden localizar elementos inexistentes o leer texto incorrectamente en capturas de baja resolución.
- Cuantizaciones extremas: el autor advierte explícitamente de que IQ1_S es "for the desperate", IQ1_M "mostly desperate", Q2_K_S "very low quality" y Q2_K "IQ3_XXS probably better". Para producción se recomienda Q4_K_M o superior.
- Ficheros mmproj ausentes: este repositorio no incluye los ficheros de proyección multimodal; sin ellos, el modelo no puede procesar imágenes. Deben descargarse del repositorio estático `mradermacher/molmoweb2_27B-GGUF`.
- Contexto desconocido: no se especifica la longitud de contexto del modelo base, lo que dificulta planificar agentes con historiales largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `allenai/molmoweb2_27B` y de los datasets de entrenamiento (`MolmoWebMix2`, `MolmoWebMix2-VQA`, `MolmoWebMix2-Grounding`) antes de un despliegue comercial.
- Tamaño del repositorio: 306,6 GB en total; la descarga selectiva de un único fichero GGUF es imprescindible en entornos con ancho de banda limitado.
- Pipeline no especificado: el campo `pipeline` del Hub figura como no disponible, por lo que la integración con `transformers` puede requerir configuración manual.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/molmoweb2_27B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_27B
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/molmoweb2_27B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#molmoweb2_27B-i1-GGUF
- FAQ y peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento: https://huggingface.co/datasets/allenai/MolmoWebMix2 , https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA , https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
