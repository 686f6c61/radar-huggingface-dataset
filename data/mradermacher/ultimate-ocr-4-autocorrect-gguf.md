# mradermacher/Ultimate-OCR-4-Autocorrect-GGUF

## Resumen

Ultimate-OCR-4-Autocorrect es un modelo multimodal especializado en reconocimiento óptico de caracteres (OCR) y corrección ortográfica y gramatical, desarrollado originalmente por el usuario Lucasgitguy-co y cuantizado a formato GGUF por mradermacher. El modelo parte de una base Qwen3.5 y está afinado para transcribir texto impreso y manuscrito en inglés, además de corregir errores de escritura en el texto reconocido. Con 752 millones de parámetros totales, es un modelo compacto orientado a tareas de extracción de texto y posprocesado lingüístico.

La relevancia de esta ficha reside en su formato de distribución: mradermacher publica cuantizaciones estáticas en GGUF (desde Q2_K hasta f16, además de los ficheros mmproj para la torre multimodal), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama. El modelo está pensado para flujos de digitalización de documentos, procesamiento de formularios y limpieza automática de transcripciones.

La licencia Apache 2.0 facilita su integración en productos comerciales, aunque el soporte se limita al inglés y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5) con torre de visión y proyector mmproj |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo se construye sobre una base Qwen3.5, un transformer multimodal con una torre de visión conectada mediante un proyector (mmproj) al modelo de lenguaje. El repositorio GGUF incluye los ficheros mmproj en f16 y Q8_0, necesarios para procesar imágenes junto con el modelo de lenguaje cuantizado. La cuantización se ha realizado con el pipeline de mradermacher (quantize_version 2, convert_type hf), generando cuantizaciones estáticas sin versiones ponderadas/imatrix disponibles en el momento de la publicación.

El entrenamiento se ha realizado sobre tres conjuntos de datos orientados a OCR y escritura manuscrita: radhakrishnadeshpande/gnhk-pagelevel, vklinhhh/iam_paragraph y nielsr/funsd. Estos datasets cubren texto manuscrito a nivel de página y párrafo, así como formularios escaneados (FUNSD), lo que explica el enfoque del modelo hacia la transcripción y la corrección posterior. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, incluido texto impreso y manuscrito.
- Transcripción a nivel de página y de párrafo, según los datasets de entrenamiento.
- Extracción de texto de formularios escaneados (estilo FUNSD).
- Corrección ortográfica del texto reconocido.
- Corrección gramatical del texto transcrito.
- Procesamiento multimodal: entrada de imagen junto con instrucciones de texto.
- Conversación multi-turno (etiqueta conversational en el repo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión, audio: visión sí (torre multimodal); thinking y audio no disponibles.

## Casos de uso

- Digitalización de archivos manuscritos: el modelo transcribe páginas y párrafos completos, adecuado para proyectos de preservación documental en inglés que requieran texto plano corregido.
- Procesamiento de formularios escaneados: extrae el contenido de documentos tipo FUNSD (formularios administrativos) y devuelve texto limpio listo para indexar.
- Limpieza de transcripciones OCR heredadas: dado un texto con errores ortográficos y gramaticales, el modelo aplica corrección automática, útil como paso de posprocesado en pipelines existentes.
- Automatización de entrada de datos: integración en flujos que reciben imágenes de documentos y necesitan texto estructurado sin intervención manual, ejecutable en local con llama.cpp.
- Preprocesado para RAG documental: convertir escaneos en texto corregido antes de la fragmentación e indexación en un sistema de recuperación aumentada.
- Despliegue en hardware de consumo: con cuantizaciones de 0,5-0,9 GB, puede ejecutarse en portátiles o equipos sin GPU dedicada para tareas de OCR por lotes.
- Herramienta de accesibilidad: transcripción de documentos impresos o manuscritos a texto digital para lectores de pantalla, con corrección incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB para cuantizaciones Q2_K a Q8_0; 1,6 GB para f16; añadir 0,2-0,3 GB para el proyector mmproj.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo es tan pequeño que la GPU no es imprescindible.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj; el repo base usa transformers.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 752M parámetros, se espera una latencia baja en hardware moderno, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect (GGUF) | 752M | no disponible | en | Apache 2.0 | GGUF |
| Modelo base Lucasgitguy-co/Ultimate-OCR-4-Autocorrect | 752M | no disponible | en | Apache 2.0 | safetensors |
| Alternativas OCR especializadas (p. ej. TrOCR, Donut) | no disponible en esta ficha | no disponible | en/multilingüe según variante | variable | safetensors/ONNX |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real en OCR y corrección es desconocido.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar texto ausente en la imagen o "corregir" contenido que era correcto en el original.
- La corrección automática puede alterar nombres propios, terminología técnica o cifras; conviene revisar el resultado en dominios sensibles.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad del OCR y de la corrección; se recomienda Q4_K_M o superior para producción.
- Es necesario descargar los ficheros mmproj junto con el modelo de lenguaje para procesar imágenes; sin ellos el modelo no puede realizar OCR.
- No hay cuantizaciones ponderadas/imatrix disponibles según la model card.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ultimate-OCR-4-Autocorrect-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Página de descargas de mradermacher: https://hf.tst.eu/model#Ultimate-OCR-4-Autocorrect-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Dataset gnhk-pagelevel: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset iam_paragraph: https://huggingface.co/datasets/vklinhhh/iam_paragraph
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
