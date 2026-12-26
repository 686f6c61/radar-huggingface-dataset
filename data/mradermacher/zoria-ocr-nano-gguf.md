# mradermacher/Zoria-OCR-Nano-GGUF

## Resumen

Zoria-OCR-Nano es un modelo multimodal de reconocimiento óptico de caracteres (OCR) y reconocimiento de texto manuscrito (HTR) especializado en ucraniano, desarrollado por zoria-lm. La versión aquí documentada es una conversión a GGUF realizada por mradermacher a partir del modelo base `zoria-lm/Zoria-OCR-Nano`, orientada a su ejecución local con llama.cpp y herramientas compatibles. El modelo resuelve la extracción de texto de documentos, incluyendo escritura manual, y el análisis de maquetación (layout analysis) en el contexto de document AI, un caso de uso con alta demanda en archivos históricos, instituciones públicas y digitalización de fondos ucranianos.

Los metadatos del Hub indican 4.205.751.296 parámetros en los pesos completos (aproximadamente 4,2 mil millones), con soporte declarado para ucraniano (`uk`) y licencia Apache 2.0. El repositorio GGUF oferta cuantizaciones estáticas desde Q2_K (2,1 GB) hasta f16 (8,5 GB), además de dos variantes del proyector multimodal (`mmproj`) en Q8_0 y f16, lo que permite desplegar el modelo en equipos con recursos muy variados, desde una GPU de consumo hasta servidores de mayor capacidad.

Su relevancia actual radica en cubrir una carencia notable del ecosistema: los modelos OCR generalistas no rinden bien en alfabeto cirílico manuscrito, y este modelo se entrena específicamente sobre el dataset `UkrainianCatholicUniversity/rukopys`. La publicación de pesos GGUF facilita integrarlo en pipelines locales sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (OCR/HTR con soporte de layout analysis); no disponible el detalle exacto de backbone |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Se trata de un modelo multimodal con proyector visual independiente (los ficheros `mmproj` incluidos en el repo GGUF confirman la presencia de un encoder de visión acompañado de un modelo de lenguaje). El tamaño total de ~4,2 mil millones de parámetros y la inclusión de las etiquetas `ocr`, `htr`, `handwritten-text-recognition`, `document-ai` y `layout-analysis` indican que el modelo está entrenado para aceptar imágenes de documentos y producir transcripción, así como para razonar sobre su estructura.

El entrenamiento declara el dataset `UkrainianCatholicUniversity/rukopys` como fuente principal, un corpus centrado en texto manuscrito ucraniano. No se dispone en la información proporcionada de datos sobre número de tokens, composición detallada del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La model card de esta conversión GGUF no describe la arquitectura interna del modelo base. Se desconoce también si el entrenamiento fue supervisado exclusivamente o combinado con etapas posteriores de instrucción, aunque la etiqueta `conversational` sugiere soporte para diálogo o formato instructivo.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre documentos impresos en ucraniano.
- Reconocimiento de texto manuscrito (HTR) en ucraniano, con foco en documentos históricos y archivísticos.
- Análisis de maquetación de documentos (layout analysis), útil para segmentación de bloques, columnas o regiones.
- Procesamiento multimodal de imagen y texto (entry de `mmproj` en las cuantizaciones).
- Uso conversacional (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub).
- Capacidades de texto general en ucraniano serían posibles como efecto colateral del backbone, pero no están documentadas explícitamente.

## Casos de uso

- Digitalización de archivos históricos ucranianos: el modelo está afinado sobre `UkrainianCatholicUniversity/rukopys`, lo que le hace apropiado para transcribir manuscritos cirílicos en proyectos de preservación documental con requisitos de idioma ucraniano específicos.
- Extracción de datos de actas y registros eclesiásticos o civiles: la combinación de OCR+HTR+layout analysis permite segmentar formularios y extraer campos estructurados de documentos de archivo.
- Procesamiento de expedientes administrativos en contextos públicos ucranianos: despliegue local en intranet institucional con pesos GGUF, evitando el envío de documentos sensibles a servicios en la nube.
- Integración en pipelines de document AI: el modelo puede actuar como etapa de extracción en un pipeline que luego aplique post-procesado, normalización o búsqueda sobre el texto resultante.
- Digitalización acelerada en equipos modestos: gracias a las cuantizaciones Q4_K_S/Q4_K_M (2,7–2,8 GB), se puede ejecutar en una RTX 3060 o similar para flujos de digitalización a pequeña escala.
- Investigación en HTR cirílico: el modelo proporciona una línea base cuantizada y reproducible para comparar técnicas de reconocimiento de manuscrito en ucraniano.
- Aplicaciones de lectura asistida para documentos impresos en ucraniano: dado el soporte multimodal, puede integrarse en herramientas de captura fotográfica en móvil o escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~2,1 GB, Q4_K_S/Q4_K_M ~2,7–2,8 GB, Q8_0 ~4,6 GB, f16 ~8,5 GB (más el proyector multimodal mmproj, entre 0,5 y 0,8 GB).
- GPU recomendadas: RTX 3060/4060 8 GB en Q4_K_M o Q5_K_M; RTX 4070/4080/4090 para Q8_0; A100/H100 para f16 o despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, desde cuantizaciones Q2_K hasta Q5_K_M en tarjetas con 6–8 GB de VRAM; Q6_K y Q8_0 en GPUs de 8–12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidor compatible con endpoints (tags del Hub). El modelo base también es ejecutable vía `transformers` con los ficheros safetensors originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros aprox. | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria-OCR-Nano (GGUF) | ~4,2 mil millones | No disponible | No publicado | Apache 2.0 | Hugging Face (GGUF) |
| Zoria-OCR-Nano (base) | ~4,2 mil millones | No disponible | No publicado | Apache 2.0 | Hugging Face (safetensors) |
| Modelos OCR cirílicos generalistas | No disponible | No disponible | No disponible | Varía | Varía |

No se han identificado en la información proporcionada modelos comparables específicos de OCR/HTR ucraniano con los que realizar una comparativa cuantitativa fiable. Se recomienda validar el rendimiento contra alternativas genéricas (Tesseract, modelos OCR multilingües) directamente sobre el dataset `rukopys` antes de adoptar el modelo en producción.

## Limitaciones y advertencias

- Sesgos: el entrenamiento se declara centrado en `UkrainianCatholicUniversity/rukopys`; cualquier distribución de estilo manuscrito, tipo de documento o fecha no representada en ese corpus puede degradar el rendimiento.
- Riesgo de alucinación: como modelo multimodal generativo, puede producir transcripciones plausibles pero incorrectas en regiones borrosas o con degradación visual; se recomienda validación por muestreo.
- Limitaciones de idioma: solo se declara soporte para ucraniano (`uk`). No hay evidencia en la información proporcionada de soporte para ruso, otros idiomas cirílicos o alfabeto latino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones de atribución y aviso correspondientes; no es necesario consultar al autor original para producción, pero conviene conservar los avisos de licencia.
- Caveat para producción: la model card de esta conversión GGUF es generada por mradermacher y no describe la arquitectura ni el entrenamiento; para entender la procedencia del modelo hay que consultar la model card del modelo base `zoria-lm/Zoria-OCR-Nano`.
- Caveat adicional: el repositorio incluye múltiples ficheros GGUF y dos mmproj; es imprescindible emparejar la cuantización de texto con un mmproj compatible y no omitirlo, ya que sin proyector visual el modelo pierde su capacidad principal.
- No hay resultados de benchmarks públicos en la información disponible; no se debe asumir calidad comparable a OCR comerciales sin medición propia.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Zoria-OCR-Nano-GGUF
- Modelo base: https://huggingface.co/zoria-lm/Zoria-OCR-Nano
- Página de descarga/overview de mradermacher: https://hf.tst.eu/model#Zoria-OCR-Nano-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ / solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
