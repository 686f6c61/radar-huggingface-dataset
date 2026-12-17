# mradermacher/cloudmini-3.3-GGUF

## Resumen

cloudmini-3.3-GGUF es la colección de cuantizaciones en formato GGUF del modelo waddie/cloudmini-3.3, publicada por mradermacher. El modelo base es un transformer multimodal de aproximadamente 7.463 millones de parámetros, etiquetado con la arquitectura gemma4 y licencia Gemma, orientado a conversación y tool calling. El autor de las cuantizaciones no ha publicado información sobre el entrenamiento del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~7,5B parámetros en hardware de consumo mediante cuantizaciones estáticas Q4_K_S (5,3 GB) y Q6_K (6,3 GB), junto con los suplementos multimodales mmproj en Q8_0 (0,7 GB) y f16 (1,1 GB). El repositorio ocupa 51,9 GB en total, aunque las descargas registradas en el Hub son 0 y no consta pipeline declarado.

No hay información pública sobre el dataset de entrenamiento, el contexto máximo ni resultados de benchmarks. Esta ficha documenta únicamente los datos verificables de los metadatos y la model card del repositorio de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta gemma4) |
| Parametros totales | 7.463.013.674 (~7,5B) |
| Parametros activos | No aplica (no es MoE segun los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S, Q6_K, f16, mmproj-Q8_0, mmproj-f16 (la model card menciona además Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS en comentarios internos) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma |
| Formato de pesos | GGUF (quantized_by: mradermacher) |

## Arquitectura y entrenamiento

Los metadatos indican que el modelo base waddie/cloudmini-3.3 sigue una arquitectura de tipo gemma4 con capacidades multimodales, conversacionales y de tool calling. El repositorio de cuantizaciones incluye ficheros mmproj (suplementos multimodales) en Q8_0 y f16, lo que confirma que el modelo incorpora un proyector multimodal para entrada de imágenes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card del repositorio de cuantizaciones no documenta innovaciones técnicas del modelo original. Las cuantizaciones son estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf); el autor indica que no había publicado cuantizaciones ponderadas o imatrix en el momento de la publicación.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta conversational).
- Tool calling / function calling (etiqueta tool-calling).
- Procesamiento multimodal de imágenes mediante los ficheros mmproj.
- Capacidades de razonamiento y agentes: no documentadas en la información disponible.
- Capacidades multilingües: solo inglés según los metadatos (language: en).
- Modo thinking, visión avanzada, audio: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno en inglés con tool calling, ejecutándose en una GPU de consumo mediante la cuantización Q4_K_S de 5,3 GB.
- Automatización con function calling: integrar el modelo en pipelines que requieran invocar herramientas o APIs externas desde un entorno local sin depender de servicios en la nube.
- Análisis de imágenes en local: combinando el GGUF principal con el suplemento mmproj-Q8_0 (0,7 GB), se pueden procesar imágenes y responder preguntas sobre ellas en hardware de consumo.
- Prototipado de agentes: usar Q6_K (6,3 GB) para obtener mayor calidad en tareas de razonamiento multi-paso con tool calling antes de pasar a producción.
- Despliegue en entornos con restricciones de red: al ser un GGUF ejecutable con llama.cpp u Ollama, permite inferencia completamente offline en estaciones de trabajo.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece Q4_K_S, Q6_K y f16 para medir el impacto de la cuantización en calidad y latencia sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,3 GB con Q4_K_S, ~6,3 GB con Q6_K y ~15 GB con f16, más ~0,7-1,1 GB adicionales si se usa el suplemento multimodal mmproj.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_S (RTX 3060 8GB, RTX 4060, RTX 4070); 16 GB o más para f16 (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando Q4_K_S o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los metadatos indican endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cloudmini-3.3-GGUF | ~7,5B | No disponible | gemma | GGUF | Multimodal, tool calling, solo inglés |
| Gemma 2 9B (referencia de la familia) | ~9B | No disponible en esta ficha | gemma | safetensors/GGUF | Misma familia de licencia; comparación orientativa |
| Llama 3.1 8B | ~8B | No disponible en esta ficha | Llama | safetensors/GGUF | Alternativa de tamaño similar; comparación orientativa |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos (language: en); no hay evidencia de capacidades en castellano.
- No se han publicado benchmarks ni información de entrenamiento, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación: no evaluado ni documentado.
- Licencia Gemma: existen restricciones de uso comercial y obligaciones de atribución asociadas a la licencia Gemma; revisar los términos antes de desplegar en producción.
- Las cuantizaciones son estáticas y el autor indica que no hay versiones ponderadas/imatrix disponibles, lo que puede afectar la calidad frente a cuantizaciones más avanzadas.
- El repositorio tiene 0 descargas y 0 likes en el Hub, sin pipeline declarado; el modelo base waddie/cloudmini-3.3 no tiene documentación pública verificable en esta ficha.
- Los ficheros mmproj son necesarios para el modo multimodal; sin ellos, el modelo solo procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/cloudmini-3.3-GGUF
- Modelo base: https://huggingface.co/waddie/cloudmini-3.3
- Página de descargas del autor: https://hf.tst.eu/model#cloudmini-3.3-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
