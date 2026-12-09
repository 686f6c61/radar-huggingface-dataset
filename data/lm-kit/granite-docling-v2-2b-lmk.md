# lm-kit/granite-docling-v2-2b-lmk

## Resumen

Granite Docling V2 2B es un modelo vision-lenguaje desarrollado originalmente por IBM, especializado en transcripción de páginas y análisis de maquetación de documentos (parsing de documentos, OCR estructurado y conversión a formatos como Markdown, HTML o LaTeX). Esta ficha concreta corresponde al archivo publicado por lm-kit, que empaqueta el modelo base en formato GGUF y en su propio contenedor `.lmk` con cuantización Q4_K_M para el decodificador y Q4_0 para el proyector de visión, pensado para ejecutarse en el runtime de LM-Kit.

El modelo resuelve el problema de extraer estructura y contenido de documentos visuales (PDF, imágenes de páginas) preservando regiones, cajas delimitadoras, tablas y fórmulas, algo crítico en pipelines de digitalización, extracción documental y automatización de procesos. Frente a soluciones OCR clásicas, un modelo visión-lenguaje permite generar directamente representaciones semánticas estructuradas (DocLang, Markdown, HTML) sin post-procesado heurístico.

Con 1.941.389.312 parámetros (aproximadamente 2B), es un modelo de tamaño medio que puede desplegarse en hardware modesto cuando se cuantiza. La relevancia actual radica en la creciente demanda de parsing documental fiable para RAG, digitalización masiva y agentes que necesitan comprender documentos complejos. La información disponible no detalla la longitud de contexto ni la composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal con proyector de visión); detalles internos no disponibles |
| Parametros totales | 1.941.389.312 (aprox. 2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (decodificador), Q4_0 (proyector de visión), F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, LM-Kit (.lmk) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-docling-v2-2b`, un modelo visión-lenguaje de IBM orientado a transcripción de páginas y análisis de maquetación. La información disponible indica que combina un decodificador de lenguaje con un proyector de visión que alimenta representaciones visuales al modelo de lenguaje. El archivo de lm-kit conserva precisión de origen para las matrices de 4.304 columnas del proyector que quedan fuera de la alineación de bloques de cuantización de GGUF, lo que sugiere una arquitectura con dimensiones internas específicas en el componente visual.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card de lm-kit no aporta innovaciones técnicas más allá del empaquetado y la estrategia de cuantización del proyector. La salida del modelo se expresa en DocLang, un formato estructurado que codifica regiones, cajas delimitadoras y contenido categorizado.

## Capacidades

- Transcripción de páginas de documentos (PDF e imágenes) a texto estructurado.
- Análisis de maquetación: devuelve regiones categorizadas y cajas delimitadoras.
- Conversión a Markdown, texto plano, tablas HTML y fórmulas LaTeX.
- Extracción de texto posicionado (positioned text).
- Generación de DocLang como representación intermedia estructurada.
- Procesamiento de tablas y fórmulas matemáticas dentro de documentos.
- Pipeline image-text-to-text (entrada de imagen, salida de texto).
- Integración con runtime LM-Kit mediante identificador de catálogo `granite-docling-v2:2b`.
- Soporte conversacional según los tags del repositorio.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización masiva de archivos PDF: el modelo transcribe cada página a Markdown o texto estructurado, adecuado para convertir fondos documentales en corpus legibles por máquina.
- Construcción de pipelines RAG sobre documentos: la extracción de regiones y contenido estructurado permite fragmentar documentos respetando su maquetación antes de indexarlos en un sistema de recuperación.
- Extracción de tablas financieras o técnicas: la salida en tablas HTML facilita la conversión directa a hojas de cálculo o bases de datos estructuradas.
- Procesamiento de artículos científicos: la conversión de fórmulas a LaTeX permite preservar notación matemática en la digitalización de publicaciones.
- Automatización de ingesta documental en back office: clasificación y extracción de contenido de facturas, contratos o formularios mediante análisis de maquetación con cajas delimitadoras.
- Análisis de layout para sistemas de accesibilidad: la identificación de regiones y texto posicionado permite reconstruir la estructura de lectura de documentos complejos.
- Integración en aplicaciones .NET mediante LM-Kit: el ejemplo de la model card muestra cómo cargar el modelo y ejecutar OCR con intención `LayoutAnalysis` desde C#.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización Q4_K_M del decodificador y Q4_0 del proyector, el modelo de ~2B parámetros ocupa del orden de 1,5-2,5 GB de pesos, más overhead de contexto y activaciones; la estimación exacta no está disponible.
- GPU recomendadas: no disponibles de forma específica; por tamaño, cabría en GPUs consumer con 6-8 GB de VRAM o más.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090, entre otras), aunque no se confirma en la información.
- Opciones de despliegue: runtime LM-Kit (formato `.lmk`), llama.cpp u otros motores compatibles con GGUF (decodificador Q4_K_M/F16 + proyector mmproj Q4_0).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 2B (lm-kit) | ~2B | no disponible | Apache 2.0 | GGUF, LM-Kit | Especializado en parsing documental |
| ibm-granite/granite-docling-v2-2b | ~2B | no disponible | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar |
| Otros modelos de parsing documental | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

No se dispone de información sobre alternativas comparables con datos verificables de rendimiento en el material proporcionado.

## Limitaciones y advertencias

- Es un modelo especializado en documentos: no está pensado como modelo generalista de conversación o razonamiento abierto.
- Riesgo de alucinación en la transcripción de texto, tablas o fórmulas, especialmente en documentos de baja calidad o maquetaciones atípicas.
- No se dispone de información sobre sesgos conocidos ni sobre cobertura idiomática.
- La longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de páginas densas o documentos multipágina.
- El formato `.lmk` requiere un runtime LM-Kit con soporte específico para Granite Docling V2; los GGUF pueden usarse en otros motores compatibles, pero el proyector debe emparejarse correctamente.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones del modelo base de IBM antes de producción.
- El repositorio tiene un tamaño de 10,4 GB, lo que implica descargas considerablemente mayores que los pesos cuantizados efectivos.

## Enlaces

- Repositorio Hugging Face (lm-kit): https://huggingface.co/lm-kit/granite-docling-v2-2b-lmk
- Modelo base (IBM): https://huggingface.co/ibm-granite/granite-docling-v2-2b
