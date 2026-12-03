# ibm-granite/granite-vision-5.0-4b-GGUF

## Resumen

Granite-vision-5.0-4b es un modelo multimodal (visión y lenguaje) desarrollado por IBM dentro de la familia Granite. Esta ficha concreta corresponde a la versión en formato GGUF del modelo base `ibm-granite/granite-vision-5.0-4b`, cuantizada para su ejecución con llama.cpp. El modelo está especializado en tareas de comprensión de documentos: extracción de texto, interpretación de gráficos, tablas y pares clave-valor (KVP), y está pensado para integrarse en pipelines de procesamiento documental como Docling.

El modelo cuenta con 3.402.836.480 parámetros (aproximadamente 3,4 mil millones), lo que lo sitúa en la gama compacta de modelos de visión-lenguaje. Su licencia Apache 2.0 y su disponibilidad en GGUF lo hacen adecuado para despliegues en hardware modesto, incluyendo GPUs de consumo, sin depender de infraestructura en la nube.

La relevancia actual del modelo radica en su enfoque específico hacia la extracción estructurada de información a partir de documentos visuales, un caso de uso crítico en automatización de procesos empresariales, digitalización de archivos y análisis de informes financieros o científicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal visión-lenguaje de la familia Granite) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con varias cuantizaciones (Q8_0 documentada en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye `mmproj-model-bf16.gguf` para el proyector de visión) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Se trata de un modelo multimodal de la familia Granite, que combina un codificador de visión con un modelo de lenguaje para procesar imágenes y texto conjuntamente. El repositorio GGUF incluye un proyector de visión separado (`mmproj-model-bf16.gguf`), lo que confirma la separación entre el codificador visual y el modelo de lenguaje, un patrón habitual en modelos visión-lenguaje.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card remite al modelo base para detalles completos, pero dicha información no está incluida en los datos proporcionados. La build de llama.cpp utilizada para la conversión es la `b11798` y la versión de Transformers es la `5.20.2`.

## Capacidades

- Comprensión de imágenes: descripción de imágenes y extracción de información visual.
- Comprensión de documentos: extracción de texto y estructura de documentos escaneados o digitales.
- Interpretación de gráficos (chart understanding): lectura y descripción de gráficos y visualizaciones de datos.
- Comprensión de tablas: extracción y estructuración de datos tabulares presentes en imágenes.
- Extracción de pares clave-valor (KVP): identificación de campos y valores en formularios y documentos estructurados.
- Conversación multi-turno: el modelo es de tipo conversacional y soporta diálogo con imágenes intercaladas.
- Integración con Docling: etiquetado explícito para pipelines de procesamiento documental.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de documentos empresariales: el modelo puede procesar imágenes de facturas, formularios y contratos para extraer texto y pares clave-valor, integrándose en pipelines de Docling para automatizar la captura de datos.
- Análisis de informes financieros: interpretación de gráficos y tablas en informes anuales o balances, extrayendo series de datos y tendencias directamente de las imágenes de las páginas.
- Extracción de tablas de artículos científicos: conversión de tablas presentes en PDFs escaneados a formato estructurado para su posterior análisis o carga en bases de datos.
- Procesamiento de formularios administrativos: identificación de campos clave-valor en documentos oficiales, facilitando la validación y el registro automático de datos.
- Asistencia en investigación documental: descripción y resumen de figuras y gráficos en publicaciones, útil para revisiones sistemáticas o generación de metadatos.
- Automatización de atención al cliente con documentos: análisis de capturas o imágenes enviadas por usuarios (recibos, comprobantes) para extraer información relevante en conversaciones multi-turno.
- Despliegue en entornos con recursos limitados: al estar disponible en GGUF y con 3,4 mil millones de parámetros, puede ejecutarse en GPUs de consumo para tareas de extracción documental en local, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q8_0 (aproximadamente 8 bits por parámetro), el modelo de 3,4 mil millones de parámetros ocuparía alrededor de 3,4-4 GB, más el proyector de visión en bf16 (tamaño no especificado) y el overhead de contexto. En total, se estima un consumo de VRAM de entre 5 y 8 GB según la longitud de contexto y el tamaño del proyector.
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090; GPUs profesionales como A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM en cuantizaciones Q8_0 o inferiores. En cuantizaciones más agresivas (Q4) podría caber en 6 GB.
- Opciones de despliegue: llama.cpp (documentado en la model card), con soporte para `llama cli` y `llama serve` con API compatible con OpenAI. No se mencionan vLLM, TGI u Ollama en la información disponible, aunque al ser GGUF es compatible con el ecosistema llama.cpp.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas en la información proporcionada. Como referencia cualitativa, se puede comparar con otros modelos visión-lenguaje de tamaño similar, pero sin datos de rendimiento no es posible establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Granite-vision-5.0-4b (GGUF) | 3,4 B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web, puede presentar sesgos inherentes.
- Riesgo de alucinación: no cuantificado en la documentación; en tareas de extracción documental, la alucinación de texto o valores inexistentes es un riesgo relevante que requiere validación posterior.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada, lo que impide evaluar su idoneidad para documentos extensos o entornos multilingües.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, modificación y distribución, siempre que se mantenga el aviso de copyright y la licencia.
- Caveats para producción: al ser una conversión GGUF no oficial del modelo base, la calidad puede variar respecto al modelo original en precisión completa. Se recomienda validar la cuantización elegida para la tarea concreta. La model card remite al modelo base para detalles completos, pero no se incluyen en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ibm-granite/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Documentación de llama.cpp: https://github.com/ggml-org/llama.cpp
- Referencia de `llama cli`: https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md
- Referencia de `llama serve`: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
