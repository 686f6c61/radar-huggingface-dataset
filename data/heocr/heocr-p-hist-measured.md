# HeOCR/heocr-p-hist-measured

## Resumen

`HeOCR/heocr-p-hist-measured` (renombrado posteriormente como `heocr-tess-oldprint v1.2`) es un modelo de reconocimiento óptico de caracteres (OCR) basado en Tesseract, especializado en hebreo impreso histórico sin puntuación vocálica (unpointed historical printed Hebrew). Lo desarrolla HeOCR, un proyecto centrado en digitalización de textos hebreos antiguos, y deriva mediante fine-tuning de `Rivok/tesseract-heb-rivok` (Rivok Full), un modelo Tesseract en hebreo.

El modelo resuelve un problema concreto: la transcripción automática de libros escaneados de dominio público en hebreo antiguo, donde los modelos OCR genéricos tienen un rendimiento pobre debido a la tipografía, el desgaste del papel y la ausencia de marcas vocálicas. Se distribuye como un único archivo de pesos `.traineddata` en cuantización int8, extraído del checkpoint de 40.000 pasos de entrenamiento, con licencia Apache-2.0.

La relevancia actual radica en su enfoque en reproducibilidad y decontaminación: el autor documenta la eliminación de líneas de entrenamiento procedentes de las páginas del benchmark Rivok, así como de un libro cuyo estatus de dominio público en Israel no pudo confirmarse. La evaluación held-out de esta versión está pendiente en el momento de publicar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tesseract (LSTM OCR, modelo int8) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR por línea de imagen) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | Tesseract `.traineddata` (`heocr-tess-oldprint-v1.2.traineddata`, alias `phist_v2.traineddata`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Tesseract sobre el modelo padre `Rivok/tesseract-heb-rivok` (Rivok Full), el mismo que la versión v1.1. Tesseract emplea una red LSTM para el reconocimiento de líneas de texto a partir de imágenes; el archivo distribuido está cuantizado a int8 y proviene del checkpoint en el paso 40.000 de entrenamiento.

Los datos de entrenamiento consisten en pares de líneas (imagen real + transcripción) procedentes del banco de entrenamiento depurado de HeOCR: imágenes reales de líneas de libros escaneados de dominio público (incluyendo escaneos de Commons transcritos en Wikisource, con etiquetas CC BY-SA), recortes de replay de Rivok v2 y líneas de impresión histórica renderizadas por HeOCR. Respecto a v1.1, se eliminaron todas las líneas de entrenamiento cortadas de las páginas escaneadas que componen el benchmark Rivok, así como las líneas de un libro cuyo estatus de dominio público en Israel no pudo confirmarse; las líneas eliminadas se sustituyeron por líneas de las mismas fuentes públicas y de la misma cohorte. Todos los conjuntos de entrenamiento pasaron la comprobación de decontaminación de HeOCR contra todos sus conjuntos de evaluación held-out, sin descartes: ninguna imagen de página de un conjunto held-out está en los datos de entrenamiento. Antes de la publicación, el archivo se comparó con v1.1 en un conjunto de desarrollo sin encontrar un rendimiento peor; las cifras de desarrollo son internas y no se publican.

## Capacidades

- Reconocimiento OCR de texto hebreo impreso histórico sin puntuación vocálica (unpointed).
- Procesamiento de líneas de imagen procedentes de libros escaneados de dominio público.
- Salida de transcripción de texto hebreo por línea.
- No dispone de generación de texto, razonamiento, código ni matemáticas: es un modelo OCR puro.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al hebreo (`he`).
- No dispone de modo de pensamiento, visión general ni audio; la única entrada es imagen de línea de texto.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo transcribe líneas de libros escaneados de dominio público sin puntuación vocálica, un caso donde los OCR genéricos fallan por la tipografía antigua y el desgaste del papel.
- Construcción de corpus de investigación: investigadores de estudios judaicos o lingüística histórica pueden procesar lotes de escaneos para obtener texto plano buscable y analizable.
- Integración en pipelines de Tesseract: al ser un archivo `.traineddata` estándar, se puede cargar directamente en Tesseract con `-l` apuntando al modelo, sin infraestructura adicional de inferencia.
- Proyectos de Wikisource y Commons: el modelo encaja en flujos de transcripción asistida de escaneos con etiquetas CC BY-SA, reduciendo el trabajo manual de corrección.
- Preservación digital en bibliotecas: instituciones con fondos hebreos antiguos pueden aplicar el modelo a lotes de escaneos para generar metadatos y texto indexable.
- Evaluación comparativa de OCR histórico: al estar documentada la decontaminación frente al benchmark Rivok, el modelo sirve como referencia reproducible en experimentos de evaluación de OCR en hebreo histórico.
- Procesamiento en entornos con recursos limitados: la cuantización int8 y el formato Tesseract permiten ejecución en CPU sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluación held-out de esta versión (v1.2) está pendiente según la model card; las cifras de la versión v1.1 no son trasladables a este archivo. Las cifras de desarrollo son internas y no se reportan.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; Tesseract ejecuta en CPU y el modelo int8 es de tamaño reducido (el repositorio ocupa 0.0 GB según Hugging Face).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier equipo consumer: sí, sin requisitos de GPU.
- Opciones de despliegue: Tesseract (carga directa del archivo `.traineddata`); no aplica vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR/heocr-p-hist-measured (v1.2) | Tesseract int8, OCR histórico | he | no aplica | Apache-2.0 | Hugging Face |
| Rivok/tesseract-heb-rivok (Rivok Full) | Tesseract, OCR hebreo | he | no aplica | no disponible | Hugging Face |
| HeOCR/heocr-tess-oldprint v1.1 | Tesseract int8, OCR histórico | he | no aplica | Apache-2.0 | Hugging Face + Zenodo |
| Tesseract hebreo estándar (tessdata) | Tesseract, OCR hebreo | he | no aplica | Apache-2.0 | Repositorio tessdata |

El modelo se diferencia de Rivok Full por estar especializado en impresión histórica sin puntuación vocálica y cuantizado a int8; frente a v1.1, incorpora la eliminación de contaminación del benchmark Rivok y de un libro de estatus incierto. Frente al Tesseract hebreo estándar, está fine-tuneado específicamente para tipografía histórica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero el OCR puede producir transcripciones erróneas en líneas degradadas o tipografías no vistas.
- Limitaciones de contexto o idioma: solo hebreo (`he`) y solo texto impreso histórico sin puntuación vocálica; no cubre hebreo manuscrito ni hebreo puntuado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card remite a un archivo NOTICE para atribución y licencias de los datos de entrenamiento (incluyendo etiquetas CC BY-SA de escaneos de Commons), que conviene revisar antes de uso en producción.
- Caveat importante: la evaluación held-out de v1.2 está pendiente; las cifras de v1.1 no son válidas para este archivo. El modelo se renombró de `heocr-p-hist-measured` a `heocr-tess-oldprint v1.2`, lo que puede afectar a referencias antiguas.
- El repositorio figura con 0 descargas y 0 likes, y tamaño 0.0 GB en Hugging Face, lo que sugiere que los pesos pueden no estar publicados en el repositorio principal en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-p-hist-measured
- Versión v1.2 (árbol): https://huggingface.co/HeOCR/heocr-tess-oldprint/tree/v1.2
- Versión v1.1 (árbol): https://huggingface.co/HeOCR/heocr-tess-oldprint/tree/v1.1
- Versión v1.0 (árbol): https://huggingface.co/HeOCR/heocr-tess-oldprint/tree/v1.0
- Modelo padre Rivok Full: https://huggingface.co/Rivok/tesseract-heb-rivok
- Archivo Zenodo v1.1: https://doi.org/10.5281/zenodo.24581274
- Archivo Zenodo v1.0: https://doi.org/10.5281/zenodo.24578440
