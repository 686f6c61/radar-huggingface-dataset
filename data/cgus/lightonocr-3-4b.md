# cgus/LightOnOCR-3-4B

## Resumen

LightOnOCR-3-4B es el modelo de mayor tamano de la familia LightOnOCR-3 de LightOn AI, una nueva generacion de modelos OCR ligeros y end-to-end con comprension de layout y capacidad visual. Frente a la generacion anterior, anade funciones de grounding visual: devuelve coordenadas de bounding box con etiquetas para cada elemento del documento, descripciones cortas de imagenes y tablas HTML con los datos numericos extraidos de graficos y figuras. Esto lo convierte en una alternativa lista para usar a los pipelines complejos de document understanding.

El modelo se distribuye bajo licencia Apache 2.0 para investigacion y uso comercial, y adopta la arquitectura vision-lenguaje de Qwen3.5, lo que simplifica la integracion con herramientas existentes y aporta una mejora significativa de velocidad respecto a LightOnOCR-2. La familia se completa con variantes de 1B (arquitectura de LightOnOCR-2, actualizacion directa) y 0.8B (rapida y eficiente).

La ficha que sigue describe el repositorio cgus/LightOnOCR-3-4B, una cuantizacion EXL3 del modelo original de LightOn AI, publicada con variantes de 4, 5, 6 y 8 bits por peso. Es relevante para desarrolladores que quieran ejecutar el modelo en GPU de consumo: el autor indica que incluso la cuantizacion de 8 bpw con contexto completo cabe en una RTX 4060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (transformer multimodal) |
| Parametros totales | 2.185.401.856 (dato real de safetensors); el nombre comercial indica 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4 bpw, 5 bpw, 6 bpw y 8 bpw (h8 v16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3); libreria transformers |
| Modelo base | lightonai/LightOnOCR-3-4B |
| Tamano del repositorio | 20,6 GB |
| Herramienta de cuantizacion | Exllamav3 1.6.6 |

## Arquitectura y entrenamiento

LightOnOCR-3-4B emplea la arquitectura vision-lenguaje de Qwen3.5, que combina un codificador visual con un modelo de lenguaje para procesar imagenes de documentos y generar texto estructurado. La familia LightOnOCR-3 incluye tres tamanos: el 1B conserva la arquitectura de LightOnOCR-2, mientras que el 0.8B y el 4B adoptan Qwen3.5, lo que aporta una mejora notable de velocidad y facilita la integracion con herramientas existentes. El modelo funciona de forma end-to-end: una sola pasada sustituye a los pipelines tradicionales de deteccion de layout, OCR y extraccion de tablas.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card original referencia dos papers (arXiv:2601.14251 y arXiv:2412.13663) donde presumiblemente se detalla el proceso de entrenamiento. La innovacion tecnica destacable es el modo grounding: el modelo antepone a cada bloque de contenido un placeholder con su tipo y su bounding box en coordenadas normalizadas de 0 a 1000, con etiquetas como text, title, list, header, footer, page_number, footnote, caption, formula, code, table, image y chart.

La cuantizacion EXL3 de este repositorio se genero con Exllamav3 1.6.6. El autor senala que la diferencia de tamano entre las variantes de vision v16 y v8 era de solo 150 MB, por lo que opto por mantener v16 en todas. Incluso la variante de 8 bpw con contexto completo y sin cache cuantizada cabe en una RTX 4060 Ti de 16 GB.

## Capacidades

- Transcripcion OCR completa de paginas a Markdown mediante prompt vacio (modo transcripcion, compatible sin cambios con LightOnOCR-2).
- Grounding visual: con el prompt `grounding`, cada bloque devuelve etiqueta de tipo y bounding box en coordenadas normalizadas 0-1000.
- Comprension de layout: distingue texto, titulos, listas, cabeceras, pies de pagina, numeros de pagina, notas al pie, leyendas, formulas, codigo, tablas, imagenes y graficos.
- Descripcion de imagenes: genera una descripcion corta para cada region de imagen, lo que hace accesible el contenido visual a pipelines de recuperacion y question-answering.
- Extraccion de datos de graficos: convierte figuras y charts en tablas HTML con los puntos de datos numericos.
- Manejo de tablas, recibos, formularios, layouts multicolumna y notacion matematica.
- Generacion de texto estructurado en Markdown y HTML.
- Capacidad multimodal imagen-texto (pipeline image-text-to-text).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de documentos: el modelo transcribe paginas completas a Markdown en una sola pasada, sustituyendo pipelines de deteccion de layout, OCR y postprocesado por un unico modelo end-to-end, lo que reduce el mantenimiento y los puntos de fallo.
- Extraccion de datos de facturas y recibos: en modo grounding, cada campo queda etiquetado con su tipo y coordenadas, lo que permite mapear importes, fechas y emisores a un esquema estructurado con trazabilidad visual de donde se encontro cada dato.
- Procesamiento de formularios: la deteccion de bloques text, header y footer junto con las coordenadas permite localizar campos y valores en formularios escaneados y validar su posicion en la pagina.
- Conversion de graficos a datos: los bloques chart se devuelven como tablas HTML con los puntos de datos, lo que permite alimentar dashboards o bases de datos a partir de informes en PDF con figuras.
- Accesibilidad documental: las descripciones cortas de imagenes permiten generar texto alternativo para contenido visual en documentos, util en pipelines de publicacion y en sistemas de lectura asistida.
- Indexacion y RAG sobre documentos: la salida estructurada con etiquetas y bounding boxes facilita el troceado semantico por bloques y la recuperacion con referencia a la region de la pagina de origen.
- Procesamiento de articulos cientificos y documentacion tecnica: el modelo maneja formulas, codigo y layouts multicolumna, lo que resulta adecuado para extraer contenido de papers y manuales.
- Despliegue en hardware de consumo: las cuantizaciones EXL3 de 4 a 8 bpw permiten ejecutar el modelo en una GPU de 16 GB con contexto completo, habilitando prototipos y procesamiento por lotes en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante de 8 bpw con contexto completo y sin cache cuantizada cabe en una RTX 4060 Ti de 16 GB, segun el autor de la cuantizacion. Las variantes de 4, 5 y 6 bpw reducen el requisito por debajo de esa cifra.
- GPU recomendadas: RTX 4060 Ti 16 GB o superiores para las variantes de mayor precision; GPU profesionales (A100, H100) para despliegues de alto throughput o contexto largo.
- Cabe en GPU de consumo: si, al menos la variante de 8 bpw en 16 GB; las variantes de 4 a 6 bpw amplian el margen.
- Opciones de despliegue: el repositorio esta etiquetado como compatible con endpoints y usa la libreria transformers; las cuantizaciones EXL3 requieren Exllamav3 (version 1.6.6 o superior). Para el modelo original en safetensors completos pueden usarse vLLM o TGI, aunque no se documenta explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 20,6 GB, que incluye las distintas variantes de cuantizacion en ramas separadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-4B (este repo, EXL3) | 2,19B reales (4B nominal) | No disponible | Si | Apache 2.0 | Hugging Face (cuantizado) |
| LightOnOCR-3-1B | No disponible | No disponible | Si | Apache 2.0 | Hugging Face |
| LightOnOCR-3-0.8B | No disponible | No disponible | Si | Apache 2.0 | Hugging Face |
| LightOnOCR-2-1B | No disponible | No disponible | No | Apache 2.0 | Hugging Face |

Las tres variantes de LightOnOCR-3 comparten las capacidades de grounding y comprension visual; se diferencian en tamano y velocidad. El 1B mantiene la arquitectura de LightOnOCR-2 como actualizacion directa, mientras que el 0.8B y el 4B usan Qwen3.5. No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion inherente a los modelos generativos: en tareas OCR puede producir texto plausible que no aparece en la imagen, especialmente en documentos de baja calidad o layouts poco comunes.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de paginas muy densas o de documentos de varias paginas en una sola llamada.
- Los idiomas soportados no estan especificados; conviene validar el rendimiento en el idioma de destino antes de usarlo en produccion.
- El modelo nominal se denomina 4B, pero el recuento real de parametros en safetensors es de 2.185.401.856; hay que tenerlo en cuenta al estimar requisitos de memoria y al comparar con otros modelos.
- Las cuantizaciones EXL3 requieren Exllamav3 y no son directamente compatibles con vLLM, llama.cpp u Ollama, lo que limita las opciones de despliegue a ese runtime.
- La licencia Apache 2.0 permite uso comercial, pero la cuantizacion es un artefacto derivado del modelo original de LightOn AI; conviene conservar la atribucion y revisar los terminos del modelo base.
- El repositorio cuantizado tiene pocas descargas y ningun like en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- El modo grounding devuelve coordenadas normalizadas 0-1000; cualquier integracion debe aplicar la conversion a pixeles de la imagen original.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/cgus/LightOnOCR-3-4B
- Modelo original: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Modelo LightOnOCR-2-1B: https://huggingface.co/lightonai/LightOnOCR-2-1B
- Paper: https://arxiv.org/pdf/2601.14251
- Paper de referencia: https://arxiv.org/abs/2412.13663
- Blog: https://huggingface.co/blog/lightonai/lightonocr-3
- Demo: https://huggingface.co/spaces/lightonai/LightOnOCR-3-Demo
- GitHub: https://github.com/lightonai/LightOnOCR
- Web de LightOn: https://lighton.ai
