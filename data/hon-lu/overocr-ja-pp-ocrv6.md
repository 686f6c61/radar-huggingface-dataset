# hon-lu/OverOCR-JA-PP-OCRv6

## Resumen

OverOCR-JA-PP-OCRv6 es un reconocedor OCR especializado en texto horizontal de pantalla en japones, exportado a ONNX en FP32 y distribuido por el usuario hon-lu dentro del proyecto OverOCR. El modelo se construye mediante un merge de dos ramas afinadas: el reconocedor base PaddlePaddle/PP-OCRv6_small_rec_onnx y la variante Kellenok/PP-OCRv6_manga, orientada a manga. Su objetivo es leer lineas cortas de dialogo, trazos finos y interfaces de videojuegos de baja resolucion, incluyendo paneles de texto bitmap/pixel-art a resolucion nativa.

La relevancia practica esta en la inferencia completamente offline: el paquete se ejecuta con ONNX Runtime sobre CPU, con una exportacion opcional fija de 640 px de ancho para DirectML en Windows, y en el caso de pixel-art incorpora un detector de filas propio de 0.51 MB. El reconocedor recibe imagenes ya recortadas de una linea horizontal (altura 48) y devuelve texto mediante decodificacion CTC.

El autor reporta una evaluacion interna sobre 3,914 lineas japonesas horizontales extraidas de 967 capturas de videojuegos: los emparejamientos exactos normalizados pasan de 2,626 a 3,014 al sustituir el reconocedor estandar de PP-OCRv6 small, con una tasa de error de caracteres que baja del 9.58% al 6.95%. La ficha corresponde a un modelo de vision muy pequeno, no a un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR PP-OCRv6 small sobre ONNX, con decodificacion CTC |
| Parametros totales | No disponible (peso del grafo `rec.onnx`: 21.34 MB en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen variable en anchura con altura 48 px y salida por CTC |
| Tipos de cuantizacion | No disponible; distribucion en FP32 segun la model card |
| Idiomas soportados | Japones (ja), horizontal |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`rec.onnx`, `rec-640.onnx`, `pixel-det.onnx`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de una sola linea basado en la arquitectura PP-OCRv6 small, heredada de PaddlePaddle/PP-OCRv6_small_rec_onnx, y fusionado con la rama Kellenok/PP-OCRv6_manga. Ambas ramas se afinaron sobre texto sintetico; la rama manga empleo ademas el dataset Manga109-s y material web y sintetico adicional. El resultado es un unico grafo reconocedor (`rec.onnx`) con anchura variable y probabilidades CTC completas, mas una exportacion fija de 640 px (`rec-640.onnx`) que reutiliza el mismo reconocedor aprendido y anade mascaras de anchura para DirectML.

El paquete incorpora prepocesamiento definido localmente en `config.json` (nombres de fichero, normalizacion y mapeo CTC), un diccionario `dict.txt` de 76 KB obligatorio para ambos grafos, y un detector opcional `pixel-det.onnx` de 0.51 MB entrenado de forma separada para localizar filas de texto en paneles pixel-art a resolucion nativa. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion exacta del dataset ni sobre etapas de RLHF o DPO: en este modelo no aplican las tecnicas habituales de modelos de lenguaje, dado que la salida se produce por decodificacion CTC.

## Capacidades

- Reconocimiento de texto japones horizontal en imagenes de una sola linea, con anchura variable.
- Lectura de dialogos cortos, trazos finos y tipografias de interfaces de juego de baja resolucion.
- Deteccion opcional de filas de texto en paneles bitmap o pixel-art a resolucion nativa mediante `pixel-det.onnx`.
- Decodificacion CTC completa a partir de probabilidades por fotograma, configurable en `config.json`.
- Inferencia offline con ONNX Runtime, NumPy y Pillow, sin llamadas a red durante la ejecucion.
- Ejecucion en CPU y aceleracion opcional en Windows mediante DirectML.
- Entrada por recorte de linea (no realiza deteccion de texto en capturas completas; requiere un detector externo).

## Casos de uso

- Traduccion automatica de videojuegos japoneses: el reconocedor lee cada linea recortada de dialogo o de interfaz y alimenta un pipeline de traduccion, tal y como demuestra la integracion en OverTranslate 2.16.0 donde se redujo la CER del 9.58% al 6.95%.
- Extraccion de texto en pixel-art: el detector `pixel-det.onnx` localiza las filas de texto a resolucion nativa y las envia al reconocedor, adecuado para juegos retro con fuentes bitmap.
- Digitalizacion de capturas de menu y UI: al no necesitar GPU ni conexion, se pueden procesar lotes de capturas en un equipo modesto con ONNX Runtime en CPU.
- Pipelines de extraccion de datos para investigacion sobre juegos japoneses: lectura automatizada de dialogos para construir corpus anotados.
- Herramientas de escritorio offline para usuarios: el lector se inicializa una vez y se reutiliza sobre las imagenes del usuario, sin dependencias de red tras la instalacion.
- Accesibilidad: transcripcion a texto de lineas de dialogo en pantallas de juegos para lectores de pantalla, aprovechando el bajo coste computacional del modelo.
- Automatizacion de pruebas de QA: verificacion automatica de que determinadas lineas esperadas aparecen en una captura de interfaz.

## Benchmarks y rendimiento

El autor publica una evaluacion interna (no un benchmark estandar) sobre 3,914 lineas japonesas horizontales procedentes de 967 capturas de videojuegos, comparando su reconocedor con el de PP-OCRv6 small de referencia dentro del pipeline OverTranslate 2.16.0:

| Metrica | PP-OCRv6 small estandar | OverOCR-JA-PP-OCRv6 |
|---|---|---|
| Emparejamientos exactos normalizados | 2,626 | 3,014 |
| Tasa de error de caracteres (CER) | 9.58% | 6.95% |

El autor indica que el reemplazo corrigio 467 lineas y rompio 79 que antes eran correctas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc., no aplican) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; el grafo `rec.onnx` pesa 21.34 MB en FP32 y el detector `pixel-det.onnx` 0.51 MB, por lo que el modelo es muy ligero tanto en CPU como en GPU.
- GPU recomendadas: no se especifican modelos concretos; el autor documenta la ruta DirectML en Windows, donde el rendimiento depende de la longitud de linea, los drivers y la carga concurrente.
- Compatibilidad con GPU de consumo: si, practicamente cualquier GPU con DirectML o con versiones compatibles de ONNX Runtime, dado el pequeno tamano de los grafos.
- Opciones de despliegue: ONNX Runtime en CPU (referencia con `overocr.py`), ONNX Runtime con DirectML en Windows (`--device dml`), y el codigo de lector OverOCR en Python.
- Latencia y throughput: no se publican cifras concretas; el autor indica que las lineas de mas de 640 px tras redimensionar a altura 48 usan el grafo dinamico de CPU en lugar del fijo para DirectML.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OverOCR-JA-PP-OCRv6 | No publicado (rec.onnx 21.34 MB FP32) | Linea de imagen, altura 48 px, anchura variable | CER 6.95% en evaluacion interna de 3,914 lineas | Apache-2.0 | Hugging Face y GitHub |
| PaddlePaddle/PP-OCRv6_small_rec_onnx | No publicado | Linea de imagen, altura 48 px | CER 9.58% en el mismo pipeline de evaluacion | Apache-2.0 (segun repositorio de origen) | Hugging Face |
| Kellenok/PP-OCRv6_manga | No publicado | Linea de imagen | No disponible | No disponible | Hugging Face |

No se han encontrado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Ambito restringido a japones horizontal; el manga vertical y el OCR multilingue general quedan fuera del alcance previsto por el autor.
- No realiza deteccion sobre capturas completas; para pantallas completas debe usarse un detector separado.
- Dificultad documentada con kana pequena, puntuacion, nombres poco comunes y lineas mal recortadas.
- La evaluacion interna incluye datos de desarrollo y etiquetas asistidas por IA, por lo que no establece precision sobre titulos arbitrarios.
- Riesgo de alucinacion de caracteres propio de la decodificacion CTC: el modelo puede producir texto plausible no presente en la imagen.
- La aceleracion DirectML depende de drivers y longitud de linea; las lineas anchas caen al grafo dinamico de CPU.
- Requiere conservar `LICENSE` y `NOTICE` al redistribuir; la licencia Apache-2.0 permite uso comercial con las obligaciones de atribucion.
- El paquete se instala en un entorno Python 3.11 limpio y usa un unico paquete de ONNX Runtime por entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6
- Repositorio GitHub: https://github.com/Hon-Lu/OverOCR
- Release v1.0.1: https://github.com/Hon-Lu/OverOCR/releases/tag/v1.0.1
- Manifest de ficheros: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.1/manifest.json
- Guia de integracion: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.1/docs/INFERENCE.md
- Evaluacion interna: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.1/docs/EVALUATION.md
- Licencia: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.1/LICENSE
- Avisos legales: https://huggingface.co/hon-lu/OverOCR-JA-PP-OCRv6/blob/v1.0.1/NOTICE
- Modelo base PaddlePaddle: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Modelo base manga: https://huggingface.co/Kellenok/PP-OCRv6_manga
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
