# hon-lu/OverOCR-JA-PP-OCRv6

## Resumen

OverOCR-JA-PP-OCRv6 es un reconocedor de texto (OCR) especializado en líneas horizontales de japonés renderizado en pantalla, desarrollado por el usuario hon-lu dentro del proyecto OverOCR. Está pensado para texto pequeño de diálogos, trazos finos y UIs de juegos de baja resolución, y se distribuye como grafo ONNX en FP32 ejecutable en CPU o en DirectML de Windows. No es un modelo generativo de extremo a extremo: recibe un recorte de una sola línea y devuelve la transcripción mediante decodificación CTC.

Técnicamente es un merge de dos reconocedores derivados de PP-OCRv6: la rama `PaddlePaddle/PP-OCRv6_small_rec_onnx` y la rama `Kellenok/PP-OCRv6_manga`, ambas ajustadas previamente con texto sintético. El paquete incluye además un detector opcional de filas de píxeles (`pixel-det.onnx`, 0,51 MB) entrenado de forma separada para paneles bitmap a resolución nativa.

Su relevancia inmediata es práctica: en la evaluación interna del autor sobre 3.914 líneas horizontales de japonés extraídas de 967 capturas de juego, sustituir el lector estándar de PP-OCRv6 small y su ruta de decodificación mejoró los aciertos exactos normalizados de 2.626 a 3.014, reduciendo el CER del 9,58 % al 6,95 %. Es un modelo muy ligero (21,34 MB el reconocedor principal) orientado a inferencia offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR tipo PP-OCRv6 small (red de reconocimiento de texto con decodificación CTC), exportado a ONNX |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada de imagen: líneas a altura 48 px; variante fija de 640 px de ancho para DirectML) |
| Tipos de cuantización | FP32 (únicos pesos publicados; no se distribuyen variantes INT8 ni FP16) |
| Idiomas soportados | Japonés (`ja`), únicamente texto horizontal |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`rec.onnx`, `rec-640.onnx`, `pixel-det.onnx`) más `dict.txt` (76 KB) |

Artefactos publicados:

| Fichero | Tamaño | Uso |
|---|---:|---|
| `rec.onnx` | 21,34 MB | Reconocedor principal en CPU; ancho variable, probabilidades CTC completas |
| `dict.txt` | 76 KB | Diccionario requerido por ambos grafos de reconocimiento |
| `rec-640.onnx` | 21,30 MB | Exportación fija para Windows DirectML; mismos pesos aprendidos |
| `pixel-det.onnx` | 0,51 MB | Detector opcional de filas para paneles de píxeles pequeños |

## Arquitectura y entrenamiento

El modelo sigue el esquema de los reconocedores PP-OCRv6: una red convolucional de reconocimiento de texto que procesa la línea de imagen normalizada a altura 48 píxeles y produce logits por paso temporal, decodificados con CTC. El grafo `rec.onnx` admite anchos variables con máscaras de longitud, mientras que `rec-640.onnx` fija el ancho a 640 píxeles para ser compatible con DirectML. Las líneas que, tras el redimensionado a altura 48, superan 640 píxeles de ancho deben usar el grafo dinámico de CPU según la guía de integración del autor.

El modelo es un merge de dos ramas afinadas sobre texto sintético: `PaddlePaddle/PP-OCRv6_small_rec_onnx` y `Kellenok/PP-OCRv6_manga`. La segunda se entrenó con Manga109-s y material adicional web y sintético, según se documenta en el modelo base. El autor indica que no se distribuyen imágenes de entrenamiento, capturas de juego ni ficheros de fuentes, y que el material web usado por la rama Manga tiene un inventario de derechos no detallado. El detector de filas `pixel-det.onnx` es un componente entrenado por separado, no forma parte del merge. No se documentan detalles como número de tokens de entrenamiento, composición exacta del dataset, ajuste con RLHF/DPO o técnicas de decodificación especulativa; en este caso no aplican, al tratarse de un modelo discriminativo de OCR.

## Capacidades

- Reconocimiento de texto japonés horizontal en recortes de una sola línea.
- Optimizado para texto pequeño de diálogos, trazos finos y UIs de juegos de baja resolución.
- Detección opcional de filas de texto en paneles bitmap a resolución nativa mediante `pixel-det.onnx`.
- Decodificación CTC personalizada con probabilidades completas en el grafo de ancho variable.
- Ejecución offline en CPU con ONNX Runtime, NumPy y Pillow como dependencias de referencia.
- Ejecución acelerada en Windows mediante DirectML con el grafo `rec-640.onnx`.
- Procesamiento por lotes reutilizando una única instancia del lector.
- No soporta: texto vertical (manga vertical), OCR multilingüe general, detección de líneas en capturas completas (requiere detector aparte), ni generación de texto libre.

## Casos de uso

- Traducción de juegos retro o de PC con texto renderizado en pantalla: el modelo transcribe líneas horizontales de baja resolución y trazos finos, escenario para el que fue ajustado, y su tamaño de 21,34 MB permite incrustarlo en herramientas de parcheo de traducciones.
- Digitalización de diálogos de aventuras visuales y RPG en japonés: al trabajar sobre recortes de una línea obtenidos por un detector previo, se integra en un pipeline de extracción de guiones con un lector único reutilizado por lote.
- OCR de paneles bitmap con fuentes de píxeles: el detector `pixel-det.onnx` localiza filas a resolución nativa y el reconocedor transcribe cada fila, cubriendo HUDs y menús de juegos con sprites de texto.
- Herramientas de accesibilidad por captura de pantalla: transcripción en tiempo casi real de texto japonés en UIs de juegos en CPU, sin dependencia de servicios en la nube ni conexión a internet.
- Análisis de corpus de capturas para investigación sobre localización: extracción masiva de líneas japonesas de 967 capturas como las de la evaluación interna, con CER del 6,95 % en ese conjunto.
- Automatización de pruebas de regresión en localización: `verify.py` y los ejemplos incluidos actúan como comprobaciones de instalación para validar la transcripción esperada en cada versión del paquete.
- Aplicaciones de escritorio en Windows con aceleración por GPU: el grafo `rec-640.onnx` sobre DirectML reduce la latencia de reconocimiento de líneas cortas sin necesidad de CUDA.

## Benchmarks y rendimiento

Evaluación interna del autor sobre 3.914 líneas horizontales de japonés procedentes de 967 capturas de juego, sustituyendo el lector PP-OCRv6 small estándar en OverTranslate 2.16.0:

| Métrica | PP-OCRv6 small estándar | OverOCR-JA-PP-OCRv6 |
|---|---:|---:|
| Coincidencias exactas normalizadas | 2.626 | 3.014 |
| Líneas corregidas | — | 467 |
| Líneas previamente correctas rotas | — | 79 |
| CER | 9,58 % | 6,95 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La evaluación citada mide el lector dentro de un pipeline anfitrión, incluye datos de desarrollo y etiquetas asistidas por IA, y no establece precisión sobre títulos arbitrarios.

## Requisitos de hardware

- VRAM: no aplica en la ruta CPU; en DirectML, el grafo `rec-640.onnx` ocupa una fracción mínima de VRAM, muy por debajo de 1 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas: cualquier GPU con soporte DirectML en Windows para `rec-640.onnx`; no se documenta soporte CUDA en el paquete.
- GPU de consumo: cabe en cualquier GPU de consumo actual y en equipos sin GPU, ya que la ruta de referencia es CPU.
- Despliegue: ONNX Runtime (CPU o DirectML), con código de referencia en Python 3.11 usando NumPy y Pillow. No se distribuyen pesos GGUF ni integraciones para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el autor indica que la velocidad en GPU depende de la longitud de la línea, los controladores y las cargas concurrentes.
- Restricción práctica: las líneas más anchas de 640 píxeles tras redimensionar a altura 48 deben ejecutarse en el grafo dinámico de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Enfoque |
|---|---|---:|---|---|---|
| OverOCR-JA-PP-OCRv6 | Reconocedor OCR ONNX | 21,34 MB (`rec.onnx`) | Japonés horizontal | Apache-2.0 | Texto de pantalla y píxel art en juegos |
| PaddlePaddle/PP-OCRv6_small_rec_onnx | Reconocedor OCR ONNX | No disponible | Multilingüe | No disponible en la información | Reconocedor base genérico de PP-OCRv6 |
| Kellenok/PP-OCRv6_manga | Reconocedor OCR | No disponible | Japonés (manga) | No disponible en la información | Manga, entrenado con Manga109-s y material web |

Frente a sus dos modelos base, OverOCR-JA-PP-OCRv6 combina ambas ramas y añade un detector de filas de píxeles y una ruta de decodificación orientada a texto de pantalla. No se dispone de cifras comparativas públicas de los modelos base en este conjunto de evaluación, solo la mejora del propio modelo frente al lector estándar.

## Limitaciones y advertencias

- Solo japonés horizontal: el manga vertical y el OCR multilingüe general quedan fuera del alcance previsto.
- Requiere un detector externo para capturas completas; `pixel-det.onnx` solo localiza filas en paneles bitmap a resolución nativa.
- Dificultades documentadas: kana pequeños, puntuación, nombres poco comunes y líneas mal recortadas.
- Riesgo de error: el CER del 6,95 % en la evaluación interna implica que aproximadamente una de cada catorce caracteres puede salir mal en ese dominio; en títulos arbitrarios puede ser mayor.
- La evaluación incluye datos de desarrollo y etiquetas asistidas por IA, y no garantiza precisión fuera de ese conjunto.
- Licencia Apache-2.0, con obligación de conservar LICENSE y NOTICE al redistribuir; el código de referencia es independiente del paquete.
- Procedencia de datos: el material web usado por la rama Manga109-s carece de inventario de derechos detallado, lo que podría afectar al uso comercial de los modelos derivados según el criterio legal del usuario.
- El repositorio figura con 0.0 GB y 0 descargas y likes en el momento de la consulta; los artefactos están versionados en la revisión `v1.0.0`.
- No se publican cifras oficiales de latencia ni de VRAM en DirectML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6
- Repositorio GitHub del proyecto: https://github.com/Hon-Lu/OverOCR
- Release v1.0.0: https://github.com/Hon-Lu/OverOCR/releases/tag/v1.0.0
- ZIP de la release: https://github.com/Hon-Lu/OverOCR/releases/download/v1.0.0/OverOCR-JA-PP-OCRv6-v1.0.0.zip
- Manifiesto de ficheros: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.0/manifest.json
- Guía de integración e inferencia: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.0/docs/INFERENCE.md
- Evaluación interna: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.0/docs/EVALUATION.md
- Procedencia del modelo: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.0/docs/PROVENANCE.md
- Licencia: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.0/LICENSE
- Avisos: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.0/NOTICE
- Grafo reconocedor: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/resolve/v1.0.0/rec.onnx
- Diccionario: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/resolve/v1.0.0/dict.txt
- Modelo base 1: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Modelo base 2: https://huggingface.co/Kellenok/PP-OCRv6_manga
- Discusión sobre datos de entrenamiento del modelo base 2: https://huggingface.co/Kellenok/PP-OCRv6_manga/discussions/3
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
