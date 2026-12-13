# golden217/mt_slm_doc_parse-4b-general

## Resumen

doc_parse-4b es un ajuste fino completo (full fine-tune) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario golden217 bajo el identificador `golden217/mt_slm_doc_parse-4b-general`. El modelo está especializado en una única tarea: recibir la imagen de una página de documento y devolver su contenido estructurado en Markdown, incluyendo tablas HTML, ecuaciones en LaTeX, datos de gráficos convertidos a tablas Markdown y cabeceras y pies de página envueltos en comentarios HTML. Está pensado para el arena `doc_parse-4b-general` de Microtensor.

La relevancia del modelo reside en su enfoque de especialización estrecha: en lugar de competir como modelo generalista, reutiliza toda la arquitectura, configuración, tokenizador y nombres y formas de tensores del modelo base Qwen3.5-4B, de modo que cualquier infraestructura ya validada para el base funciona sin cambios. Los pesos se distribuyen en safetensors en bf16 y el repositorio ocupa 18,7 GB, coherente con los 4.659.865.088 parámetros que reportan los metadatos del Hub.

Se trata de un modelo de nicho con muy poca tracción pública (2 descargas y 0 likes en el momento de la consulta), orientado a pipelines de digitalización documental más que a uso conversacional general. Su licencia Apache 2.0, heredada del base, facilita la integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text, idéntica al base Qwen/Qwen3.5-4B (la model card no detalla la configuración interna) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo conserva íntegramente la arquitectura, configuración, tokenizador y todos los nombres y formas de tensores del modelo base Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a). Se trata, por tanto, de un transformer multimodal capaz de procesar imagen y texto, ajustado mediante full fine-tune sobre los pesos del base en precisión bf16.

El entrenamiento se realizó sobre el conjunto público `microtensor-io/doc-parse-4b-general`, compuesto por páginas de documento renderizadas y recortes de elementos individuales. El prompt de entrenamiento e inferencia sigue un formato fijo: la instrucción de parseo del arena como mensaje de sistema, la imagen de la página junto con la cadena `Page N` como mensaje de usuario, y el modo de razonamiento (thinking) desactivado. La model card no especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco documenta innovaciones técnicas adicionales más allá del ajuste supervisado sobre el base.

## Capacidades

- Parsing de documentos: convierte la imagen de una página en Markdown estructurado.
- Extracción de tablas: genera tablas en HTML dentro del Markdown de salida.
- Reconocimiento de ecuaciones: emite fórmulas en LaTeX.
- Interpretación de gráficos: transforma los datos de gráficos en tablas Markdown.
- Detección de cabeceras y pies de página: los incluye como comentarios HTML.
- Procesamiento multimodal imagen-texto: entrada de imagen de página más instrucción textual.
- Modo de razonamiento desactivado por diseño en el flujo de inferencia documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Capacidades especiales adicionales (visión general, audio, thinking mode): no disponible.

## Casos de uso

- Digitalización masiva de archivos administrativos: el modelo recibe cada página escaneada y devuelve Markdown con tablas HTML, lo que permite indexar el contenido en buscadores internos sin post-procesado manual de tablas.
- Extracción de tablas financieras: informes anuales y balances suelen contener tablas complejas; la salida HTML preserva la estructura de filas y columnas mejor que una conversión a texto plano.
- Conversión de artículos científicos a Markdown: la emisión de ecuaciones en LaTeX facilita la reutilización del contenido en plataformas de publicación técnica o wikis internas.
- Procesamiento de gráficos en informes: al convertir los datos de gráficos en tablas Markdown, se habilita su análisis posterior con herramientas de datos sin necesidad de lectura manual.
- Limpieza de cabeceras y pies repetidos: al envolverlos en comentarios HTML, los pipelines posteriores pueden eliminarlos de forma programática y evitar duplicados en la extracción.
- Construcción de corpus de entrenamiento: la salida estructurada sirve para generar datasets de texto de alta calidad a partir de PDFs corporativos, manteniendo trazabilidad de página mediante la etiqueta `Page N`.
- Integración en flujos RAG documentales: el Markdown resultante se trocea y se embebe directamente, con la ventaja de que las tablas conservan su semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.659.865.088 parámetros en bf16, los pesos ocupan aproximadamente 9,3 GB, por lo que se necesita margen adicional para activaciones y caché KV.
- GPU recomendadas: no disponible en la documentación; por tamaño, el modelo encaja en GPUs con al menos 16-24 GB de VRAM en bf16.
- ¿Cabe en GPU de consumo? No confirmado por el autor; por la cifra de parámetros es plausible en tarjetas de 24 GB, pero no hay validación publicada.
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints según los tags del Hub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| golden217/mt_slm_doc_parse-4b-general | 4.659.865.088 | no disponible | Parsing documental imagen a Markdown | apache-2.0 | Hugging Face (2 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Modelo multimodal generalista | no disponible en la información | Hugging Face |
| Alternativas especializadas en OCR/parsing | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de otras alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado exclusivamente para parsing de páginas de documento; su uso como modelo conversacional general no está validado.
- Idioma: los metadatos declaran únicamente inglés, por lo que el rendimiento en documentos en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido en tablas, ecuaciones o gráficos poco legibles; conviene validar la salida en dominios críticos.
- Formato de prompt rígido: el flujo documentado exige la instrucción del arena como mensaje de sistema, la imagen y `Page N` como mensaje de usuario, y thinking desactivado; desviarse de este formato puede degradar la calidad.
- Tracción mínima: con 2 descargas y 0 likes, no hay evidencia comunitaria de robustez en producción.
- Sin benchmarks publicados: no es posible comparar su calidad objetivamente con alternativas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el cumplimiento de las condiciones del base Qwen3.5-4B debe verificarse por separado.
- Tamaño del repositorio de 18,7 GB: requiere planificación de almacenamiento y ancho de banda para su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/golden217/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general
- Repositorio de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/golden217/mt_slm_doc_parse-4b-general/tree/main/training)
- Papers, blogs y demos adicionales: no disponible
