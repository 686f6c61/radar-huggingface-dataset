# mlboydaisuke/Racine-late-LiteRT

## Resumen

Racine-late-LiteRT es una conversión no oficial del modelo de recuperación Linkup-Platform/linkup-racine-late a formato LiteRT (TFLite), realizada por el usuario mlboydaisuke. El modelo original, desarrollado por Linkup, implementa una arquitectura de late interaction multi-vector: convierte cada texto en vectores de 64 dimensiones (aproximadamente uno por token) y puntúa un documento según la similitud máxima (MaxSim) entre los vectores de la consulta y los del documento. Su tarea es el ranking de documentos en inglés para una pregunta dada.

La relevancia de esta conversión radica en que permite ejecutar el modelo de recuperación en dispositivos locales (on-device), incluyendo teléfonos Android, sin necesidad de infraestructura de servidor. Se distribuye en dos variantes: float32 (596 MB) e int8 (152 MB), ambas con licencia Apache 2.0. El repositorio incluye un tokenizador en Python puro (sin necesidad de `trust_remote_code`) y un script de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Late interaction multi-vector (basada en el modelo original Linkup-Platform/linkup-racine-late) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (el texto restante se trunca) |
| Tipos de cuantizacion | float32 y int8 (pesos de 8 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT): `racine_late_fp32.tflite` (596 MB) y `racine_late_int8.tflite` (152 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de late interaction multi-vector, en la que cada texto se codifica en vectores de 64 dimensiones, aproximadamente uno por token. La puntuación entre consulta y documento se calcula mediante MaxSim, que mide la coincidencia máxima entre los vectores de la consulta y los del documento. Esta conversión no incluye información sobre el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO); dichos datos no están disponibles en la información proporcionada.

La conversión a LiteRT mantiene el tokenizador original en Python puro (archivos `bpe.py`, `normalize.py`, `stopwords.py`, `snowball_en/` y `tokenizer.json`), con `normalize.py` modificado únicamente para usar el stemmer y la lista de stopwords incluidas. La conversión se realizó desde la revisión `420dec11` del modelo base. Según las comprobaciones del autor, el archivo float32 difiere del original en menos de 0,000002 en las puntuaciones, y el archivo int8 en hasta 0,054, manteniendo el mismo orden de documentos en las ocho consultas de prueba.

## Capacidades

- Recuperación y ranking de documentos en inglés para una consulta dada (feature-extraction / retrieval).
- Codificación de textos en vectores multi-vector de 64 dimensiones (uno por token aproximadamente).
- Puntuación de similitud mediante MaxSim entre consulta y documento.
- Ejecución on-device en CPU mediante LiteRT (probado en Pixel 8a y Pixel 11 Pro con el archivo float32).
- Tokenizador en Python puro incluido, sin necesidad de `trust_remote_code`.
- Almacenamiento de vectores de documentos para búsquedas posteriores mediante la API `Encoder` y `maxsim`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: el modelo puede codificar consultas y documentos directamente en el dispositivo (probado en Pixel 8a y Pixel 11 Pro) gracias a su formato TFLite y a su ejecución en CPU, eliminando la necesidad de enviar datos a un servidor.
- Ranking de resultados en motores de búsqueda personales: con la API `Encoder` y `maxsim`, se pueden precalcular y almacenar los vectores de los documentos y puntuarlos contra cada consulta en tiempo de búsqueda.
- Asistentes de preguntas y respuestas sobre documentación técnica en inglés: el modelo puntúa fragmentos de documentación según su relevancia para la pregunta, con un límite de 8.192 tokens por texto.
- Sistemas de recuperación en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, es adecuado para aplicaciones donde los documentos no pueden salir del dispositivo.
- Prototipado de pipelines RAG en inglés: puede usarse como recuperador inicial en un pipeline de generación aumentada por recuperación, dado su bajo consumo de memoria (aproximadamente 320 MB con int8 y 980 MB con float32 en el equipo de prueba).
- Aplicaciones de escritorio o servidor ligero en Linux x86-64: el script de inferencia funciona con Python 3.12 y `ai-edge-litert==2.5.0`, con tiempos de 1,1 segundos (float32) y 0,6 segundos (int8) para tres documentos en un Intel Core Ultra 9 386H con 4 hilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los benchmarks de recuperación del modelo original no se ejecutaron sobre estos archivos. Las únicas comprobaciones publicadas son de consistencia con el original: ocho consultas en inglés (cinco preguntas y tres afirmaciones), cada una con tres o cuatro documentos, donde ambos archivos reprodujeron el orden del original en las ocho consultas. La diferencia de puntuaciones frente al original fue menor de 0,000002 para float32 y de hasta 0,054 para int8. En Pixel 8a y Pixel 11 Pro, el archivo float32 codificó la pregunta sobre el planeta rojo en CPU con LiteRT 1.4.2, con puntuaciones dentro de 0,000001 respecto a Linux.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 980 MB de pico de memoria con el archivo float32 y aproximadamente 320 MB con el archivo int8 (medido en un Intel Core Ultra 9 386H). Por cálculo del autor, un texto en el límite de 8.192 tokens requiere más de 3 GB.
- GPU recomendadas: no disponible; el autor indica explícitamente que se use la CPU, ya que el archivo float32 no cargó en la GPU de los teléfonos probados.
- Cabe en dispositivos consumer: sí, probado en Pixel 8a y Pixel 11 Pro (solo el archivo float32 y solo la codificación de la consulta). No probado en Macs, Windows, iPhone, NPUs ni otros teléfonos.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0`) con Python 3.12 en Linux x86-64; el script `racine_late_litert.py` incluye la CLI y las funciones `Encoder` y `maxsim`. Para una app Android sería necesario portar el tokenizador y las funciones `prepare()`, `Encoder` y `maxsim()`.
- Latencia y throughput: en un Intel Core Ultra 9 386H con 4 hilos, tres documentos tardaron 1,1 segundos con float32 (incluida la carga del modelo) y 0,6 segundos con int8; un texto de 720 palabras tardó 1,5 segundos con float32 (incluida la carga del modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Racine-late-LiteRT (esta ficha) | no disponible | 8.192 tokens | TFLite (float32, int8) | Apache 2.0 | Hugging Face |
| Linkup-Platform/linkup-racine-late (modelo base) | no disponible | 8.192 tokens | no disponible | Apache 2.0 | Hugging Face |
| Otras alternativas de recuperación multi-vector | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada por el autor del modelo original (Linkup).
- Solo inglés: el modelo está entrenado y etiquetado únicamente para inglés.
- Límite de contexto: los textos que superan los 8.192 tokens se truncan; el consumo de memoria crece rápidamente con la longitud (más de 3 GB en el límite según cálculo del autor).
- Uso de CPU obligatorio: el archivo float32 no cargó en la GPU de los teléfonos probados.
- Benchmarks de recuperación del original no ejecutados sobre estos archivos; solo se verificó la consistencia de orden en ocho consultas.
- No probado en Macs, Windows, iPhone, NPUs ni teléfonos distintos de Pixel 8a y Pixel 11 Pro; en esos dos teléfonos no se probó el archivo int8 ni textos distintos de la pregunta sobre el planeta rojo.
- Sin código de aplicación Android: una app debe portar el tokenizador y las funciones `prepare()`, `Encoder` y `maxsim()`.
- El rendimiento (velocidad) sigue en ajuste según el autor.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero el ranking puede verse afectado por la cuantización int8 (diferencias de puntuación de hasta 0,054 frente al original).
- Licencia Apache 2.0: permite uso comercial; la lista de stopwords proviene de bm25s (MIT) y el stemmer de Snowball (BSD 3-Clause), con sus licencias incluidas en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Racine-late-LiteRT
- Modelo base: https://huggingface.co/Linkup-Platform/linkup-racine-late
- Revisión del modelo base usada en la conversión: https://huggingface.co/Linkup-Platform/linkup-racine-late/tree/420dec117e3178b4bab2e5939ecf6ef63ca5d59b
- Licencia: https://huggingface.co/mlboydaisuke/Racine-late-LiteRT/blob/main/LICENSE
