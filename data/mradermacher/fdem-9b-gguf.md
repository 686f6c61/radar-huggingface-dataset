# mradermacher/fdem-9b-GGUF

## Resumen

fdem-9b es un modelo de lenguaje de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) especializado en extracción de documentos, extracción estructurada y extracción de información. El modelo original fue desarrollado por davidleitw y esta ficha describe la versión cuantizada en formato GGUF publicada por mradermacher, un conocido cuantizador de la comunidad que distribuye versiones optimizadas para inferencia local. El modelo base declara estar construido sobre la arquitectura de Qwen 3.5, según las etiquetas de la model card.

La relevancia de esta publicación radica en que ofrece el modelo en múltiples niveles de cuantización GGUF (desde Q2_K hasta f16), lo que permite desplegarlo en hardware de consumo con requisitos de VRAM moderados. Está pensado para tareas de pipeline documental: extracción de campos estructurados, parsing de documentos y conversión de información no estructurada a JSON u otros formatos.

La licencia es Apache 2.0, lo que facilita su uso comercial. Los idiomas declarados son inglés, chino y japonés. La información pública disponible sobre el modelo base es limitada, por lo que varios datos técnicos se indican como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen 3.5, según etiquetas de la model card) |
| Parametros totales | 9.197.093.888 (≈9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj Q8_0 y f16 (suplemento multimodal) |
| Idiomas soportados | inglés (en), chino (zh), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base davidleitw/fdem-9b sigue una arquitectura transformer, según se deduce de las etiquetas que lo vinculan a Qwen 3.5 y del uso de la librería transformers. La model card de la versión cuantizada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se especifica si emplea innovaciones como decodificación especulativa o atención lineal.

La versión aquí descrita es una cuantización estática realizada por mradermacher mediante conversión a formato GGUF (convert_type: hf, output_tensor_quantised: 1). El autor indica que no ha generado cuantizaciones ponderadas/imatrix en el momento de la publicación, solo las estáticas. Se incluyen además ficheros mmproj (Q8_0 y f16) que actúan como suplemento multimodal, lo que sugiere que el modelo base podría tener capacidades de procesamiento de imágenes, aunque no se detalla en la información disponible.

## Capacidades

- Extracción de información y extracción estructurada de documentos (etiquetas document-extraction, structured-extraction, information-extraction).
- Generación de texto conversacional (etiqueta conversational).
- Procesamiento multilingüe en inglés, chino y japonés.
- Posible soporte multimodal gracias a los ficheros mmproj incluidos (no confirmado en detalle).
- Compatibilidad con endpoints y con vLLM según las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos estructurados de facturas y albaranes: el modelo convierte documentos no estructurados en JSON con campos definidos, adecuado por su especialización declarada en structured-extraction.
- Procesamiento de contratos y documentación legal: extracción de partes, fechas, cláusulas y montos para alimentar sistemas de gestión documental.
- Digitalización de formularios en inglés, chino y japonés: su soporte trilingüe permite procesar lotes de documentos internacionales en un mismo pipeline.
- Enriquecimiento de bases de datos: conversión de correos, informes y PDFs en registros estructurados para ETL y analítica.
- Asistente conversacional sobre documentos: al ser un modelo conversational con contexto de documento, puede responder preguntas sobre el contenido extraído.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (5,6 y 5,9 GB) permiten ejecución en GPU de consumo para prototipos y pruebas.
- Extracción de metadatos en pipelines de ingestión documental: integración en flujos automatizados que requieren clasificación y extracción previa al almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño de fichero GGUF):
  - Q2_K: ~4,1 GB
  - Q3_K_S: ~4,5 GB; Q3_K_M: ~4,9 GB; Q3_K_L: ~5,3 GB
  - IQ4_XS: ~5,5 GB; Q4_K_S: ~5,6 GB; Q4_K_M: ~5,9 GB
  - Q5_K_S: ~6,6 GB; Q5_K_M: ~6,8 GB
  - Q6_K: ~7,7 GB
  - Q8_0: ~9,9 GB
  - f16: ~18,5 GB
  - Suplemento multimodal mmproj: ~0,7 GB (Q8_0) o ~1,0 GB (f16)
- GPU recomendadas: no especificadas por el autor. Por tamaño, las cuantizaciones Q4 y Q5 caben en GPU de consumo con 8-12 GB de VRAM; Q8_0 requiere ~10 GB o más; f16 requiere GPU de 24 GB o superior (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: sí, en cuantizaciones Q2 a Q5 en tarjetas de 8-12 GB; Q6 y Q8 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, etc.) por el formato GGUF; también vLLM y endpoints compatibles según las etiquetas del repositorio (para el modelo base en safetensors).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada. A continuación se ofrece una comparación estructural limitada:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fdem-9b (esta ficha) | ~9,2 B | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en extracción documental, trilingüe en/zh/ja |
| Modelos comparables de extracción documental | no disponible | no disponible | no disponible | no disponible | No se dispone de información en la búsqueda |
| Alternativas Qwen 3.5 de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados |

No se han podido identificar alternativas concretas con datos verificables en la información disponible.

## Limitaciones y advertencias

- La información pública sobre el modelo base es escasa: no se detallan datos de entrenamiento, contexto máximo ni evaluación, lo que dificulta estimar su fiabilidad en producción.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en extracción documental donde un campo inventado puede propagarse a sistemas posteriores.
- Cobertura lingüística limitada a inglés, chino y japonés; no se declara soporte de español, lo que limita su uso en entornos hispanohablantes.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de extracción; se recomienda Q4_K_M o superior para tareas sensibles.
- El autor no ha generado cuantizaciones ponderadas/imatrix, que suelen ofrecer mejor relación calidad/tamaño que las estáticas equivalentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base davidleitw/fdem-9b por si hubiera restricciones adicionales no reflejadas.
- No se dispone de información sobre sesgos conocidos ni sobre el contexto máximo real, lo que impide garantizar el comportamiento en documentos largos.

## Enlaces

- Repositorio Hugging Face (esta versión): https://huggingface.co/mradermacher/fdem-9b-GGUF
- Modelo base: https://huggingface.co/davidleitw/fdem-9b
- Página de descargas del cuantizador: https://hf.tst.eu/model#fdem-9b-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
