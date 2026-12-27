# GreenNode/GreenOCR

## Resumen

GreenOCR es un modelo de vision-lenguaje (image-text-to-text) desarrollado por GreenNode y publicado en Hugging Face con fecha de creacion el 9 de noviembre de 2026. Se trata de un fine-tune de LightOnOCR-3-0.8B (un modelo de 0,8 mil millones de parametros de la familia LightOnOCR, construido sobre la arquitectura Qwen 3.5) especializado en extraccion de texto de imagenes, parsing de documentos, tablas y formulas.

El modelo resuelve el problema del OCR estructurado en produccion: no solo transcribe caracteres, sino que devuelve salida conversacional con estructura semantica, lo que permite integrarlo directamente en pipelines de extraccion de datos, digitalizacion de facturas, procesamiento de formularios y conversion de PDF a Markdown. Su tamano compacto (0,8B, repo de 3.9 GB) lo hace desplegable en GPUs de consumo.

Su relevancia actual radica en la combinacion de licencia Apache 2.0 (permisiva, apta para uso comercial), soporte bilingue vietnamita-ingles y la apuesta por un modelo pequeno y eficiente frente a alternativas OCR-VL de mayor escala. El acceso al repositorio esta restringido (gated) en Hugging Face: es necesario aceptar condiciones antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen 3.5 (derivada de LightOnOCR-3-0.8B) |
| Parametros totales | No disponible (modelo de 0,8B segun el nombre del base model) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

GreenOCR es un fine-tune de `lightonai/LightOnOCR-3-0.8B`, modelo perteneciente a la familia Qwen 3.5 con pipeline `image-text-to-text`. La arquitectura de origen es un transformer multimodal que combina un encoder de vision con un decoder de lenguaje, orientado a tareas de lectura de documentos. El tag `qwen3_5` confirma la base arquitectonica.

No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas del fine-tune de GreenNode. Los tags de la model card indican capacidades de parsing de documentos, tablas, formulas y modo conversacional, lo que sugiere un ajuste orientado a OCR estructurado y salida conversacional multi-turno, pero no se detalla el procedimiento de entrenamiento.

## Capacidades

- OCR de imagenes y documentos, con salida en formato texto.
- Parsing de documentos estructurados: tablas y formulas matematicas.
- Pipeline conversacional `image-text-to-text`, compatible con endpoints.
- Capacidad multilingue limitada a vietnamita (vi) e ingles (en).
- Integrable en la libreria `transformers` mediante `safetensors`.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructura de inferencia gestionada.

## Casos de uso

- Digitalizacion de facturas y recibos: GreenOCR extrae texto, tablas y totales de imagenes de factura y devuelve una salida estructurada que puede volcarse a un sistema contable. El soporte de tablas y formulas lo hace especialmente util para lineas de detalle y desgloses impositivos.
- Procesamiento de formularios escaneados: al tener modo conversacional e input image-text, se pueden encadenar preguntas del estilo "extrae los campos X, Y, Z" sobre una misma imagen sin re-procesar el documento.
- Conversion de PDF e imagenes a Markdown: encaja en pipelines de ingestion de knowledge base o RAG, donde el modelo convierte paginas escaneadas a texto estructurado antes de indexarlas.
- Traduccion asistida de documentos vietnamita-ingles: al cubrir ambos idiomas, puede transcribir documentos vietnamitas y mantener el contenido en ingles para su posterior procesamiento.
- Extraccion de formulas de apuntes y articulos academicos: el tag de formulas indica capacidad para transcribir expresiones matematicas a texto o LaTeX, util en digitalizacion de material tecnico.
- Automatizacion en CI/CD de documentos: al ser un modelo de 0,8B con licencia Apache 2.0, puede desplegarse junto a servicios de validacion para comprobar que los OCR de salida cumplen esquemas antes de publicarlos.
- Atencion al cliente con confirmacion de documentos: en banca o seguros, el modelo puede leer un justificante enviado por el usuario y responder preguntas sobre los datos extraidos en una conversacion guiada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el modelo base es de 0,8B y el repo ocupa 3.9 GB, por lo que en precision completa (fp16/bf16) se situa aproximadamente en el rango de 2-4 GB de VRAM, con margen adicional para imagenes y contexto de salida.
- Modelos de GPU recomendados: no disponible. Por tamano, cualquier GPU con >= 6-8 GB de VRAM deberia ser suficiente, aunque no hay datos oficiales de soporte.
- Cabida en GPU de consumo: previsiblemente si (tarjetas con 8 GB o mas como RTX 3060/4060 o superiores), aunque no confirmado por documentacion.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints gestionados por compatibilidad `endpoints_compatible`. No hay confirmacion de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| GreenOCR | ~0,8B (base model) | No disponible | vi, en | Apache 2.0 | Gated, 1 descarga |
| LightOnOCR-3-0.8B | 0,8B | No disponible | No disponible | No disponible | Modelo base |
| Alternativas OCR-VL de mayor tamano | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas. El diferencial identificable es el fine-tune especifico para vietnamita e ingles y la licencia Apache 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinacion: como modelo generativo de OCR, puede inventar texto, filas de tabla o expresiones matematicas en documentos de baja calidad. Se recomienda validacion post-extraccion.
- Limitaciones de idioma: solo soporta vietnamita e ingles. No hay soporte declarado de castellano, lo que lo invalida para documentos en espanol.
- Contexto: se desconoce la longitud de contexto oficial, lo que impide planificar documentos largos sin pruebas empiricas.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso a los pesos esta gated y exige aceptar condiciones en Hugging Face.
- Advertencia de produccion: el modelo es reciente (creado en noviembre de 2026) y solo registra 1 descarga y 0 likes en el momento de la ficha; su madurez y estabilidad en produccion no estan validadas por la comunidad.
- No hay garantia de exactitud en tablas complejas con celdas fusionadas, ni en idiomas distintos de los declarados.

## Enlaces

- Hugging Face: https://huggingface.co/GreenNode/GreenOCR
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
