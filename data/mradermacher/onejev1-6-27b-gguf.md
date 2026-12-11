# mradermacher/OneJev1.6-27B-GGUF

## Resumen

OneJev1.6-27B es un modelo multimodal de 27.000 millones de parámetros (26.895.998.464 exactamente, según los pesos en safetensors) desarrollado por OmniJev y distribuido en formato GGUF por mradermacher. El modelo está etiquetado por su autor como un "decision-model" de tipo "system-one", con capacidades declaradas de calibración, interacción con agentes de interfaz gráfica (GUI-agent), procesamiento de vídeo y una funcionalidad denominada "flide". La model card original no detalla la arquitectura interna más allá de las etiquetas, por lo que muchos datos técnicos quedan como no disponibles.

La relevancia de esta ficha reside en la disponibilidad de cuantizaciones GGUF estáticas que permiten ejecutar un modelo de 27B con capacidades multimodales en hardware de consumo, algo imposible con los pesos originales en precisión completa. El repositorio GGUF ocupa 187,9 GB e incluye desde cuantizaciones Q2_K de 10,8 GB hasta Q8_0 de 28,7 GB, además de dos variantes del proyector multimodal (mmproj) en Q8_0 y f16.

La licencia Apache 2.0 y el soporte declarado de transformers facilitan su integración en pipelines existentes. Sin embargo, la información pública es escasa: no hay benchmarks publicados en la información disponible, el pipeline no está definido y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetada como "decision-model", "system-one", multimodal) |
| Parametros totales | 26.895.998.464 (aprox. 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |
| Tamano del repo | 187,9 GB |
| Modelo base | OmniJev/OneJev1.6-27B |
| Libreria | transformers |
| Descargas | 2009 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Las etiquetas del modelo indican que se trata de un modelo multimodal ("multimodal") con capacidades de agente de interfaz gráfica ("gui-agent") y procesamiento de vídeo ("video"), lo que sugiere la presencia de un codificador visual acoplado a un transformer de lenguaje. El repositorio GGUF incluye ficheros mmproj separados, lo que confirma la existencia de un proyector multimodal que debe cargarse junto con los pesos del lenguaje para habilitar la entrada de imágenes.

El modelo se describe como "decision-model" y "system-one", términos que en la literatura de razonamiento aluden a sistemas de respuesta rápida e intuitiva frente a sistemas de razonamiento deliberativo. La etiqueta "calibration" sugiere que el entrenamiento pudo incluir técnicas de calibración de confianza o de probabilidades. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o similares. Tampoco se documenta ninguna innovación técnica concreta como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational".
- Procesamiento multimodal de imágenes mediante el proyector mmproj incluido en el repositorio.
- Procesamiento de vídeo, según la etiqueta "video".
- Interacción con interfaces gráficas como agente (GUI-agent): interpretación de pantallas y toma de decisiones de acción.
- Modelo orientado a la toma de decisiones ("decision-model") con capacidades declaradas de calibración.
- Funcionalidad etiquetada como "flide", sin documentación adicional disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no confirmado explícitamente más allá de la etiqueta GUI-agent.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Automatización de tareas de escritorio: el modelo puede actuar como GUI-agent interpretando capturas de pantalla y emitiendo acciones sobre la interfaz, adecuado para pruebas de regresión de aplicaciones y automatización de flujos repetitivos.
- Análisis de vídeo para moderación de contenido: la etiqueta "video" sugiere capacidad de procesar secuencias, útil para clasificar o resumir clips en pipelines de revisión.
- Asistente conversacional en inglés: con la etiqueta "conversational", puede desplegarse como chatbot de atención al cliente en inglés, ejecutándose localmente gracias a las cuantizaciones Q4_K_M de 16,6 GB.
- Toma de decisiones asistida con calibración: en entornos donde se requiere una estimación de confianza además de la respuesta, la etiqueta "calibration" apunta a este uso, por ejemplo en triaje de tickets o clasificación de incidencias.
- Prototipado de agentes multimodales en investigación: al ser Apache 2.0 y estar disponible en GGUF, sirve para experimentar con arquitecturas de decisión system-one en laboratorios con GPUs de consumo.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse con llama.cpp u Ollama en hardware propio, permite procesar imágenes y texto sin enviar datos a la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantización más dos proyectores, lo que facilita estudios de degradación de calidad frente a tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y proyector):
  - Q2_K: ~11-12 GB.
  - Q4_K_M: ~17-18 GB.
  - Q5_K_M: ~20 GB.
  - Q6_K: ~23 GB.
  - Q8_0: ~29-30 GB.
  - Añadir ~0,7-1 GB si se carga el proyector mmproj para entrada multimodal.
- GPU recomendadas:
  - Q4_K_M y superiores: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB.
  - Q2_K y Q3_K_S: RTX 4080 (16 GB) o RTX 4070 Ti Super (16 GB) con margen ajustado.
  - Q5_K_M en adelante: requiere 24 GB o más; Q8_0 encaja en A100 40 GB y H100.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers. No se documenta soporte específico de vLLM o TGI para esta cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. La información proporcionada no incluye modelos comparables con parámetros, contexto y rendimiento verificables. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Arquitectura y entrenamiento opacos: sin datos de tokens, dataset ni fases de alineación, no es posible evaluar sesgos de entrenamiento ni calidad de alineación.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks publicados, no puede estimarse su fiabilidad en tareas factuales.
- Calibración: la etiqueta "calibration" no viene acompañada de métricas (ECE, Brier) que permitan verificar la calidad de las probabilidades emitidas.
- Cuantizaciones de baja precisión: Q2_K y Q3_K_M pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- Licencia: Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo base de terceros conviene verificar la licencia del modelo original OmniJev/OneJev1.6-27B antes de producción.
- Repositorio grande: 187,9 GB de tamaño total; la descarga completa no es práctica, debe seleccionarse la cuantización concreta.
- Sin cuantizaciones imatrix: el autor indica que las cuantizaciones ponderadas con imatrix no están disponibles en el momento de la publicación, lo que puede afectar a la calidad relativa de las variantes IQ.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OneJev1.6-27B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-27B
- Página de descargas del autor: https://hf.tst.eu/model#OneJev1.6-27B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
