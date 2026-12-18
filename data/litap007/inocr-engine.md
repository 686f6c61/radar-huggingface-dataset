# Litap007/inocr-engine

## Resumen

InOCR Engine es una aplicación de inspección visual de OCR publicada por el usuario Litap007 (Rohit Manikrao Patil) en Hugging Face. No es un modelo de lenguaje ni un modelo de visión entrenado desde cero: es una interfaz Streamlit empaquetada como Space de Docker que envuelve el motor OCR Indra de Datalab para extraer texto de imágenes y PDF, superponer cajas delimitadoras sobre los resultados y exportar el contenido extraído.

El proyecto se orienta a la inteligencia documental en contextos multilingües, con etiquetas que declaran soporte para hindi (hi), inglés (en) y maratí (mr). Su propuesta diferencial no es el reconocimiento en sí, sino la capa de inspección: visualización de bounding boxes, revisión línea a línea, diagnóstico de bloques de maquetación y exportación en Markdown, TXT y JSON.

Es relevante ahora porque los pipelines de extracción documental necesitan herramientas de auditoría para validar la calidad del OCR antes de alimentar sistemas posteriores (RAG, indexación, digitalización de archivos). La aplicación es ligera de evaluar y su código propio está bajo licencia MIT, aunque las dependencias y pesos del motor subyacente mantienen sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (aplicación que envuelve el motor OCR Indra de Datalab; no se especifica la arquitectura del modelo subyacente) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi), inglés (en), maratí (mr) |
| Licencia | MIT (código de la aplicación); el software y los pesos upstream de Indra mantienen sus licencias propias |
| Formato de pesos | No disponible (no se distribuyen pesos en el repositorio; la aplicación depende del motor Indra) |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura de red, datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste (RLHF, DPO u otros). La model card no describe ningún modelo entrenado por el autor: describe una aplicación de inspección OCR construida sobre Datalab's Indra OCR, un motor de terceros alojado en el repositorio github.com/datalab-to/indra.

La aplicación se distribuye como Space de Hugging Face con SDK Docker y una interfaz Streamlit (punto de entrada `main.py`, instalación mediante `requirements.txt` y ejecución con `python -m streamlit run main.py`). Las funcionalidades técnicas documentadas son: procesamiento OCR de imágenes y PDF, inspector visual con superposición de bounding boxes, inspección de texto a nivel de línea, diagnóstico de bloques de maquetación y exportación en Markdown, TXT y JSON. No se documentan innovaciones de decodificación, atención lineal ni técnicas de entrenamiento propias.

## Capacidades

- Extracción de texto (OCR) de imágenes y documentos PDF.
- Inspección visual de resultados con superposición de cajas delimitadoras (bounding-box overlays).
- Revisión de texto a nivel de línea.
- Diagnóstico de bloques de maquetación (layout block diagnostics).
- Exportación del contenido extraído en tres formatos: Markdown, TXT y JSON.
- Interfaz interactiva basada en Streamlit para carga de documentos y revisión de resultados.
- Cobertura declarada de tres idiomas: hindi, inglés y maratí.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión generativa ni audio.

## Casos de uso

- Digitalización de archivos administrativos en hindi y maratí: la aplicación permite cargar PDF escaneados, revisar visualmente las cajas delimitadoras sobre cada línea detectada y exportar el texto en JSON o Markdown para su posterior indexación.
- Auditoría de calidad de OCR antes de alimentar un pipeline RAG: el inspector visual y el diagnóstico de bloques permiten detectar líneas mal segmentadas o bloques de maquetación mal interpretados antes de que el texto llegue al índice vectorial.
- Extracción de texto de formularios y documentos escaneados en inglés: la exportación a JSON facilita el consumo estructurado por parte de sistemas downstream que necesitan texto por línea junto con su posición.
- Revisión humana asistida de documentos históricos: la inspección línea a línea con superposición de bounding boxes permite corregir manualmente errores de reconocimiento sin salir de la interfaz.
- Prototipado rápido de flujos de inteligencia documental: al ejecutarse localmente con Streamlit y Docker, sirve para validar la calidad del motor Indra sobre un corpus propio antes de comprometerse con una integración en producción.
- Generación de transcripciones en Markdown para publicación o archivo: la exportación directa a Markdown reduce el trabajo manual de formateo de documentos digitalizados.
- Evaluación comparativa de motores OCR: la capa de inspección visual permite contrastar resultados de Indra frente a otros motores sobre el mismo conjunto de imágenes en hindi, inglés y maratí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no especifica requisitos de GPU ni tamaño de los pesos del motor Indra.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se documenta si el motor subyacente requiere GPU o puede ejecutarse en CPU.
- Opciones de despliegue: ejecución local con Streamlit (`python -m streamlit run main.py` tras instalar `requirements.txt` en un entorno virtual) y despliegue como Space de Hugging Face con SDK Docker.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo / herramienta | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| InOCR Engine (Litap007) | Aplicación de inspección OCR sobre Indra | hi, en, mr | MIT (código propio); dependencias upstream con licencias propias | Hugging Face Space (Docker) |
| Datalab Indra OCR | Motor OCR upstream | No disponible en la información proporcionada | Sujeta a su licencia propia | Repositorio github.com/datalab-to/indra |
| Tesseract OCR | Motor OCR | Multilingüe (no verificado en esta ficha) | Apache 2.0 (no verificado en esta ficha) | No disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones de parámetros para establecer una comparativa cuantitativa con alternativas. La única comparación documentada es la dependencia directa de InOCR Engine respecto a Datalab's Indra OCR.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es una interfaz sobre un motor de terceros (Datalab's Indra OCR). Cualquier limitación de precisión del OCR subyacente se hereda.
- La model card declara explícitamente que InOCR Engine no está afiliado ni respaldado por Datalab.
- La licencia MIT cubre únicamente el código original de la aplicación; el software upstream y los pesos del modelo subyacente están sujetos a sus propias licencias y requisitos de atribución, que deben revisarse antes de un uso comercial.
- Cobertura lingüística declarada limitada a hindi, inglés y maratí; no se documenta comportamiento en otros idiomas.
- No se publican benchmarks, métricas de precisión ni comparativas de rendimiento, por lo que la calidad del OCR no puede evaluarse a priori.
- No se especifican requisitos de hardware ni latencia, lo que dificulta planificar despliegues en producción.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al tratarse de un pipeline OCR, el riesgo principal es de errores de reconocimiento y segmentación, no de generación.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La fecha de creación registrada (2026-12-18) es posterior a la fecha habitual de referencia; conviene verificar la vigencia del Space antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Litap007/inocr-engine
- Motor OCR upstream (Datalab's Indra): https://github.com/datalab-to/indra
