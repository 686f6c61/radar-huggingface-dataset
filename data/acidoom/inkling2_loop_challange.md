# acidoom/Inkling2_Loop_Challange

## Resumen

Inkling2_Loop_Challange es un repositorio de pesos publicado por el usuario acidoom que contiene una colección de adaptadores o subsistemas (denominados p2v34 hasta p2v45) entrenados sobre activaciones del modelo Inkling 2 Mini. No se trata de un modelo base completo, sino de un conjunto de módulos especializados que operan sobre las representaciones internas de Inkling 2 Mini para tareas concretas: hechos en dos pasos, relaciones léxicas, problemas aritméticos con texto, preguntas generales, descripción de imágenes y generación de rimas.

La relevancia de este repositorio radica en su enfoque de investigación: demuestra cómo se pueden entrenar cabezales ligeros sobre activaciones congeladas de un modelo base para añadir capacidades específicas sin reentrenar el modelo completo. El repositorio ocupa 4,4 GB y se publica bajo licencia MIT, aunque no se distribuyen los datos de entrenamiento, solo los pesos resultantes. La model card documenta con detalle las fuentes de datos utilizadas, las limitaciones conocidas y el proceso de validación seguido en la última versión (p2v45).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores o cabezales entrenados sobre activaciones de Inkling 2 Mini (no se especifica la arquitectura interna del base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (los datos de entrenamiento son en su mayoria en ingles; no se declaran idiomas oficiales) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene directorios p2v34/ a p2v45/ con pesos; no se especifica el formato exacto) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo base entrenado desde cero, sino una serie de versiones (p2v34 a p2v45) de módulos entrenados sobre las activaciones internas de Inkling 2 Mini. Según la model card, estos pesos aprenden a mapear representaciones del modelo base hacia salidas específicas: hechos de dos pasos, relaciones entre palabras, problemas de palabras, preguntas de conocimiento general, descripciones de imágenes y rimas. La versión más reciente, p2v45, añade un mapa desde el estado tras las primeras seis capas hacia 12.323 palabras para predecir rimas, entrenado con 495.724 finales de línea generados por Inkling 2 Mini, 232.209 finales modificados por script, 78.240 líneas nuevas y 142.712 primeras líneas para 3.674 palabras cotidianas. La fonética de las palabras se derivó de eSpeak NG 1.51 (GPL 3 o posterior) únicamente para construir los objetivos de entrenamiento.

Los datos de entrenamiento provienen de fuentes públicas diversas: TwoHopFact, Relations (LRE), GSM8K, NQ-open, TriviaQA, Wikipedia en inglés (1 de noviembre de 2023), WordNet 3.0, SCOWL, Visual Genome 1.4, Open Images V7, TextOCR 0.1 y un conjunto de puentes públicos de Inkling 2 Mini ("bravo"). También se incluyen datos generados específicamente para el proyecto: aritmética, textos con números, dibujos, descripciones de objetos y versos producidos por Inkling 2 Mini. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Predicción de hechos en dos pasos y relaciones léxicas (a partir de activaciones de Inkling 2 Mini).
- Resolución de problemas aritméticos expresados en texto (entrenado con GSM8K).
- Responder preguntas de conocimiento general (NQ-open, TriviaQA).
- Descripción de imágenes y reconocimiento de nombres de objetos en fotos (Visual Genome, Open Images, TextOCR).
- Generación de rimas en inglés: p2v45 incorpora un mapa que predice palabras que riman con el final de una línea de verso, basado en fonética real (eSpeak NG).
- Capacidad de lectura de la última y primera parte de una imagen (con una limitación conocida en dibujos propios).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso general ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación en interpretabilidad y adaptación ligera: usar los módulos como ejemplo de cómo entrenar cabezales sobre activaciones congeladas de un modelo base para tareas específicas sin reentrenar el modelo completo.
- Generación de rimas y poesía asistida: p2v45 permite predecir palabras que riman con el final de una línea, útil en herramientas de composición de versos en inglés.
- Resolución de problemas matemáticos de primaria: el módulo entrenado con GSM8K puede aplicarse a la resolución de problemas aritméticos en texto, como parte de un pipeline educativo.
- Respuesta a preguntas de conocimiento general: los módulos entrenados con NQ-open y TriviaQA pueden integrarse en sistemas de QA sobre dominios generales en inglés.
- Descripción automática de imágenes: los módulos basados en Visual Genome y Open Images permiten generar nombres de objetos y descripciones breves a partir de fotos, útil en etiquetado asistido.
- Análisis de relaciones léxicas: el módulo entrenado con Relations (LRE) y WordNet puede emplearse en tareas de sinonimia, antonimia y definiciones.
- Evaluación de desafíos de razonamiento: el repositorio incluye un conjunto de diez preguntas de práctica del "challenge", de las cuales p2v45 acierta 7, lo que permite usarlo como banco de pruebas para medir mejoras entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona únicamente que, de las diez preguntas de práctica del desafío, p2v45 acierta 7, y que en una validación con 787 primeras líneas nuevas escritas por un asistente de IA (2.359 preguntas en total) se cumplieron todos los límites predefinidos. No se proporcionan métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio pesa 4,4 GB, pero no se especifica el modelo base ni el formato de los pesos).
- GPU recomendadas: no disponible.
- Si cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Este repositorio no es un modelo base autónomo, sino un conjunto de adaptadores sobre Inkling 2 Mini, por lo que la comparación directa con modelos de la misma categoría no está disponible.

## Limitaciones y advertencias

- El repositorio contiene solo pesos, no los datos de entrenamiento; la reproducibilidad completa no es posible sin acceso a las fuentes originales.
- La model card reconoce una debilidad conocida de p2v35 que persiste en p2v45, y que el lector de la última y primera parte de una imagen tiene un límite no cubierto para dibujos propios.
- En versiones anteriores (p2v38 a p2v44), el mapa de rimas fallaba a menudo: en el 0,276 de las preguntas, menos de tres de las diez palabras más probables rimaban con la palabra final; p2v45 corrige esto, pero la model card no cuantifica la mejora final más allá de la validación mencionada.
- Los datos de entrenamiento son mayoritariamente en inglés; no se declaran capacidades multilingües.
- Aunque la licencia del repositorio es MIT, las fuentes de datos tienen licencias diversas (CC BY-SA, CC BY, ODbL, GPL con excepción de fuentes, etc.) que pueden imponer restricciones adicionales al uso de los pesos derivados.
- No se especifica el formato de los pesos ni los requisitos de hardware, lo que dificulta su despliegue en producción sin información adicional.
- El modelo base Inkling 2 Mini no se describe en detalle en la información disponible; su arquitectura, tamaño y contexto son desconocidos.

## Enlaces

- Hugging Face: https://huggingface.co/acidoom/Inkling2_Loop_Challange
- TwoHopFact: https://huggingface.co/datasets/soheeyang/TwoHopFact
- Relations (LRE): https://github.com/evandez/relations
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- NQ-open: https://huggingface.co/datasets/google-research-datasets/nq_open
- TriviaQA: https://huggingface.co/datasets/mandarjoshi/trivia_qa
- Wikipedia (1 noviembre 2023): https://huggingface.co/datasets/wikimedia/wikipedia
- WordNet 3.0: https://wordnet.princeton.edu/license-and-commercial-use
- SCOWL: http://wordlist.sourceforge.net/
- Visual Genome 1.4: https://homes.cs.washington.edu/~ranjay/visualgenome/index.html
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- TextOCR 0.1: https://textvqa.org/textocr/
- Puentes públicos de Inkling 2 Mini "bravo": https://huggingface.co/datasets/garipovroma/inkling2-mini-public-bridges-bravo
- Noto Color Emoji: https://github.com/googlefonts/noto-emoji
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
