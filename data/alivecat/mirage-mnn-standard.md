# alivecat/mirage-mnn-standard

## Resumen

Mirage MNN Standard es una conversión del modelo multimodal Mirage de Cactus-Compute a grafos MNN estándar, publicada por el usuario alivecat. El paquete permite ejecutar tareas de visión por computador (OCR, localización de objetos, segmentación y extracción de campos estructurados) íntegramente en local usando únicamente el paquete oficial de MNN para Python, NumPy y Pillow, sin necesidad de compilaciones personalizadas ni plugins nativos. El modelo base es Cactus-Compute/mirage, y esta edición lo redistribuye como seis grafos MNN independientes acompañados de tablas de búsqueda, tokenizador y un script de inferencia.

La relevancia de esta publicación radica en su enfoque "on-device": el paquete completo ocupa 209,51 MiB tras la extracción (0,3 GB de repositorio comprimido) y funciona sin conexión una vez descargados los ficheros. Se ofrece como alternativa a la edición Compact (26,64 MiB), que requiere un runtime específico de Mirage pero consume menos memoria y termina antes escenas completas; la edición Standard es más rápida en OCR de solo texto y es compatible con el paquete oficial de MNN.

El modelo no es un LLM de propósito general: es un sistema de visión y OCR con un decodificador autorregresivo que mantiene un contexto de 1.536 tokens. La información disponible no detalla el número de parámetros ni la arquitectura interna del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal de visión con decodificador autorregresivo; convertido a 6 grafos MNN) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.536 tokens (contexto del decodificador) |
| Tipos de cuantizacion | Cuantización de activaciones original (a8) y pesos en codebook empaquetado, expandidos en los grafos MNN |
| Idiomas soportados | No disponible (el lector OCR cubre letras latinas, dígitos y símbolos seleccionados) |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`.mnn`), tablas `lookups.npz`, `runtime_metadata.json`, `config.json` |

## Arquitectura y entrenamiento

La información disponible describe la estructura de despliegue, no la arquitectura de entrenamiento del modelo base. El paquete Standard se compone de seis grafos MNN independientes: `mirage-vision-generic.mnn` (codifica un lienzo de 512 × 512 con padding y propone regiones), `mirage-memory-generic.mnn` (combina características espaciales y slots de región), `mirage-cross-a8.mnn` (prepara claves y valores de atención cruzada), `decoder.mnn` (ejecuta un paso de decodificación con contexto de 1.536 tokens mantenido por el llamador), `mirage-mask-generic.mnn` (predice máscaras de objeto) y `mirage-ocr.mnn` (reconoce texto en recortes de línea). Los pesos de visión están embebidos en el grafo correspondiente.

La conversión a MNN expande los pesos del codebook empaquetado y expresa en el grafo la cuantización de activaciones, la atención y la normalización iterativa originales, de modo que todas las operaciones del decodificador usan operadores MNN estándar. El autor advierte explícitamente de que expandir los pesos no recupera la precisión perdida en la cuantización original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- OCR de texto en imágenes: devuelve líneas de texto, cajas delimitadoras normalizadas (0–1000) y puntuaciones de propuesta de región. Las puntuaciones miden propuestas de región, no exactitud ortográfica.
- Localización de objetos: modo `boxes`, con atributos de escena y objetos nombrados con sus cajas.
- Segmentación de objetos: modo `scene` por defecto, con máscaras bitmap codificadas como longitudes de secuencia alternas fondo/primer plano en orden column-major; también contornos en formato polígono.
- Extracción de campos estructurados: decodificador de campos que admite enumeraciones, enteros acotados y cadenas acotadas definidos por el usuario en un `form.json`.
- Descripciones de escena, regiones y relaciones entre objetos en la salida de segmentación.
- Reconocimiento de texto en recortes de línea mediante el grafo OCR dedicado.
- Decodificación autorregresiva opcional: el modo `ocr` omite por completo la decodificación autorregresiva.
- Ejecución offline tras la descarga, sin conexión de red.
- No se menciona soporte de tool calling, function calling, agentes ni capacidades multilingües más allá del alfabeto latino del OCR.

## Casos de uso

- Digitalización de documentos en dispositivos sin conexión: el modo `ocr` extrae líneas de texto y cajas delimitadoras de tarjetas o documentos escaneados, y funciona offline una vez descargado el paquete, lo que encaja en entornos con requisitos de privacidad o sin red.
- Extracción de campos de formularios: con un `form.json` que defina enumeraciones, enteros acotados y cadenas acotadas, el modelo devuelve valores estructurados (por ejemplo, `setting` como indoor/outdoor o `n_people` como entero 0–20), útil para procesar formularios y fichas en pipelines ligeros.
- Análisis de escenas en aplicaciones de visión embebida: el modo `boxes` localiza objetos con cajas y atributos de escena, adecuado para prototipos de inventario, conteo de objetos o clasificación de entornos con imágenes de hasta 4096 píxeles en el lado mayor (el script redimensiona por encima de ese límite).
- Segmentación de objetos para anotación asistida: el modo `scene` con `--mask-format polygons` devuelve contornos, descripciones, regiones y relaciones, aprovechable para generar máscaras iniciales en flujos de etiquetado.
- OCR en pipelines de accesibilidad: lectura de texto en carteles, etiquetas o capturas para generar transcripciones con cajas delimitadoras que permitan resaltar la región reconocida en la interfaz.
- Procesamiento por lotes en CPU: al ejecutarse sobre el paquete oficial de MNN con backend CPU y un hilo configurable, el modelo puede integrarse en scripts de servidor o estaciones de trabajo sin GPU para tareas de OCR y extracción de campos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona pruebas comparativas con la edición Compact sobre las mismas entradas (menor memoria pico y menor tiempo total en escenas completas para Compact; Standard más rápido en OCR de solo texto), pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete está orientado a ejecución en CPU mediante MNN (`backend: CPU`, `numThread` configurable).
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en hardware consumer: sí, al ser un paquete de 209,51 MiB tras extracción y ejecutarse en CPU con el wheel oficial de MNN (probado con Python 3.13).
- Opciones de despliegue: paquete oficial de MNN para Python (`MNN` 3.6.2 en PyPI), NumPy y Pillow; script `mirage.py` incluido; descarga mediante Hugging Face CLI con la revisión `v1.0.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras concretas. El autor indica que los tiempos publicados cubren un proceso completo desde el lanzamiento hasta la salida, incluyendo importaciones, carga del modelo e inferencia, pero los valores no aparecen en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirage MNN Standard (este) | 209,51 MiB tras extracción | 1.536 tokens (decodificador) | OCR, detección, segmentación, extracción de campos; MNN oficial | Apache 2.0 | Hugging Face, revisión v1.0.0 |
| Mirage MNN Compact | 26,64 MiB de datos | No disponible | Mismo modelo cuantizado empaquetado; requiere runtime Mirage propio | Apache 2.0 | Hugging Face |
| Cactus-Compute/mirage (base) | No disponible | No disponible | Modelo base multimodal de visión | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El OCR cubre letras latinas, dígitos y símbolos seleccionados; no se documenta soporte para otros alfabetos.
- Las puntuaciones OCR miden propuestas de región, no exactitud ortográfica; el autor recomienda verificar las predicciones contra la imagen cuando la precisión importa.
- La expansión de pesos durante la conversión a MNN no recupera la precisión perdida en la cuantización original.
- El decodificador de campos admite solo enumeraciones, enteros acotados y cadenas acotadas; los valores nulos deben preservarse como desconocidos, distintos de cero.
- Las imágenes mayores de 4096 píxeles en el lado mayor se redimensionan antes de la inferencia, lo que puede afectar a texto pequeño.
- El script sobrescribe el fichero de salida especificado; hay que elegir rutas distintas para conservar resultados.
- El contexto del decodificador está limitado a 1.536 tokens.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación más allá de la advertencia general de verificar predicciones.
- La licencia Apache 2.0 permite uso comercial, pero la información no detalla restricciones adicionales del modelo base Cactus-Compute/mirage.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/alivecat/mirage-mnn-standard
- Modelo base: https://huggingface.co/Cactus-Compute/mirage
- Edición Compact: https://huggingface.co/alivecat/mirage-mnn-compact
- Descarga del ZIP v1.0.0: https://huggingface.co/alivecat/mirage-mnn-standard/resolve/bundle-v1.0.0/Mirage-MNN-v1.0.0.zip?download=true
- Ficheros del modelo (v1.0.0): https://huggingface.co/alivecat/mirage-mnn-standard/tree/v1.0.0/models
- Paquete MNN en PyPI: https://pypi.org/project/MNN/3.6.2/
