# kavayam/kannada-ocr

## Resumen

`kavayam/kannada-ocr` es un modelo de reconocimiento óptico de caracteres (OCR) para texto impreso en cannáda (script kannada), desarrollado por KavayaM Technologies (Bengaluru) y publicado bajo licencia Apache-2.0. La versión v0.1 cubre únicamente la etapa de reconocimiento: recibe la imagen de una sola línea de texto impreso y devuelve la transcripción junto con una puntuación de confianza. La detección de líneas y el orden de lectura a nivel de página están anunciados para la v0.2.

El modelo emplea una arquitectura CRNN (capas convolucionales, dos capas de LSTM bidireccional y una capa lineal) decodificada con CTC, entrenada desde cero sin pesos preentrenados. Se distribuye en ONNX (opset 15) y safetensors, con un vocabulario de 174 clases. Su relevancia radica en que ofrece una alternativa con licencia permisiva y limpia frente a Tesseract y PaddleOCR para OCR en cannáda: sobre el conjunto de test MILE (IISc) obtiene un CER de 0,040 frente a 0,043 de Tesseract `kan` y aproximadamente 0,35-0,41 de PaddleOCR `ka_PP-OCRv3_mobile_rec`, con un coste de unos 0,04 s por línea en un solo hilo de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + 2 capas BiLSTM + capa lineal, decodificacion CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: imagen de linea en escala de grises, altura 32 px, anchura proporcional entre 8 y 1600 px) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX opset 15 y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | cannáda (`kn`); digitos occidentales 0-9 dentro de texto en cannáda |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`rec/model.onnx`, opset 15, softmax incluido) y safetensors (`rec/model.safetensors`, para PyTorch) |

## Arquitectura y entrenamiento

El modelo es una CRNN clásica: una pila de capas convolucionales extrae características de la imagen de línea, dos capas de LSTM bidireccional modelan la secuencia y una capa lineal produce probabilidades por columna sobre 174 clases (la clase 0 es el blank de CTC y la clase *i* corresponde a la línea *i* de `rec/keys.txt`). La decodificación se realiza con CTC y la salida de texto se normaliza en NFC, eliminando ZWNJ/ZWJ y colapsando espacios consecutivos. El preprocesado espera una imagen de línea en escala de grises con altura fija de 32 px, tinta a 1 y papel a 0, y anchura proporcional entre 8 y 1600 px.

El entrenamiento se hizo desde cero, sin pesos preentrenados, con datos de dominio público o con licencias compatibles con la publicación: los splits de train y validación de Mozhi-Kannada (CVIT, IIIT Hyderabad, CC BY 4.0; 80.085 + 10.088 imágenes de palabras) y dos libros de dominio público escaneados en Wikimedia Commons y transcritos por colaboradores de Kannada Wikisource (10.860 + 1.367 líneas). Los conjuntos de test se usaron solo para evaluación y no se redistribuyen; el archivo `sources.tsv` del repositorio detalla cada fuente con su licencia y recuento de líneas.

## Capacidades

- Reconocimiento de texto impreso en cannáda a nivel de línea individual.
- Salida de transcripción acompañada de una puntuación de confianza por línea (`infer.py` imprime `<file> <text> <score>`).
- Manejo de dígitos occidentales 0-9 insertados en texto en cannáda.
- Normalización de texto: NFC, eliminación de ZWNJ/ZWJ y colapso de espacios múltiples.
- Ejecución en CPU con ONNX Runtime (unos 0,04 s por línea en un hilo).
- No soporta detección de líneas, layout ni orden de lectura en la v0.1.
- No soporta escritura manuscrita ni texto en escena (*scene text*).
- No soporta otros alfabetos, incluido el latino/inglés.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales más allá de imagen-a-texto.

## Casos de uso

- Digitalización de libros impresos en cannáda: tras segmentar las líneas de una página escaneada, cada recorte se pasa al modelo y se reconstruye el texto; el CER de 0,040 en MILE lo hace adecuado para corpus de libros de imprenta con fuentes convencionales.
- Extracción de campos en formularios en cannáda: con recortes por línea o por campo y un margen de unos 4 px alrededor del texto, se obtiene la transcripción de cada campo; conviene validar por el CER más alto en formularios sintéticos (0,090).
- Indexación y búsqueda en archivos administrativos: el modelo convierte imágenes de documentos en cannáda en texto indexable, con procesamiento en CPU a 0,04 s por línea, apto para lotes grandes sin GPU.
- Pipeline de OCR con licencia permisiva en producto comercial: al ser Apache-2.0 y no depender de pesos preentrenados de terceros, encaja en productos que exigen cadena de licencias limpia, a diferencia de alternativas con condiciones más restrictivas.
- Transcripción de prensa y publicaciones periódicas históricas en cannáda: los libros de dominio público usados en entrenamiento (imprenta de la época) cubren parte de este dominio; el modelo sirve para digitalizar hemerotecas con fuentes de imprenta.
- Integración en herramientas de accesibilidad: lectura en voz alta de documentos impresos en cannáda mediante un pipeline que detecte líneas y llame al reconocedor por línea.
- Evaluación comparativa de motores OCR: el modelo sirve como referencia abierta en cannáda para comparar frente a Tesseract y PaddleOCR en conjuntos propios, dado que su código y pesos son reproducibles.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, menor es mejor):

| Conjunto de test | Este modelo | Tesseract `kan` | PaddleOCR `ka_PP-OCRv3_mobile_rec` |
|---|---|---|---|
| MILE Kannada test set (MILE lab, IISc), lineas impresas | 0,040 | 0,043 | ~0,35-0,41 |
| Mozhi-Kannada test split (IIIT Hyderabad), palabras impresas | 0,008 | no disponible | ~0,35-0,41 |
| Formularios sinteticos en kannada (propios) | 0,090 | no disponible | ~0,35-0,41 |

Precisión exacta (líneas o palabras leídas sin ningún error): 31,1 % de las líneas de MILE, 95,3 % de las palabras de Mozhi y 32,7 % de las líneas de formularios. Sin contar espacios, el CER baja a 0,018 en MILE y 0,059 en los formularios, lo que indica que buena parte de los errores son cortes de palabra.

Rendimiento: aproximadamente 0,04 s por línea en un solo hilo de CPU con ONNX Runtime sobre MILE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo funciona en CPU con ONNX Runtime a unos 0,04 s por línea y un hilo.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU, dado el perfil de ejecución en CPU documentado.
- Opciones de despliegue: ONNX Runtime (vía `infer.py` de referencia) y PyTorch con `rec/model.safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo OCR de este tipo.
- Latencia y throughput: 0,04 s por línea en un hilo de CPU (MILE, ONNX Runtime); no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | CER en MILE (lineas impresas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kavayam/kannada-ocr` v0.1 | CRNN + CTC, ONNX/safetensors | cannáda | 0,040 | Apache-2.0 | Hugging Face |
| Tesseract `kan` | Motor OCR clasico | cannáda | 0,043 | Apache-2.0 (Tesseract) | Codigo abierto |
| PaddleOCR `ka_PP-OCRv3_mobile_rec` | Reconocedor PP-OCRv3 mobile | cannáda | ~0,35-0,41 | Apache-2.0 (PaddleOCR) | Codigo abierto |

En MILE, este modelo y Tesseract están prácticamente al mismo nivel (0,040 frente a 0,043), mientras que frente al reconocedor de cannáda de PaddleOCR comete entre cuatro y diez veces menos errores. En Mozhi-Kannada (palabras) el modelo alcanza 0,008 de CER, sin dato comparable publicado para Tesseract en la información disponible.

## Limitaciones y advertencias

- Solo procesa una línea a la vez: la v0.1 no incluye detección de líneas, layout ni orden de lectura; el OCR de página completa llega en la v0.2.
- Solo texto impreso: no está entrenado con escritura manuscrita ni texto en escena.
- Sensibilidad a la fuente y al layout: rinde peor en fuentes y maquetaciones distintas de la imprenta de libro, como formularios (CER 0,090).
- Sensibilidad al margen de recorte: los recortes ajustados degradan la precisión; hay que dejar unos 4 px de página alrededor del texto.
- Solo cannáda: no soporta otros alfabetos, incluido el inglés; letras y dígitos latinos pueden leerse como caracteres cannáda de aspecto similar (por ejemplo, `0` como ೦). Los dígitos occidentales 0-9 dentro de texto en cannáda sí están soportados.
- Riesgo de alucinación de caracteres: al ser un modelo generativo por CTC, puede producir transcripciones plausibles pero incorrectas en imágenes de baja calidad; conviene usar la puntuación de confianza devuelta por `infer.py` para filtrar.
- Restricciones de licencia: Apache-2.0 permite uso comercial; los créditos de las fuentes de datos están en `NOTICE` y el detalle de licencias por fuente en `sources.tsv`. Los datos de MILE no se redistribuyen, solo se reportan sus métricas.
- Caveat de implementación: `rec/keys.txt` contiene una línea con un único espacio (el espacio es una clase); debe leerse con `split("\n")` sin aplicar `strip`, o todas las claves posteriores se desplazan una posición.
- Sesgos conocidos: no se documentan sesgos específicos más allá de la dependencia del dominio de entrenamiento (imprenta de libro y palabras de Mozhi-Kannada).

## Enlaces

- Hugging Face: https://huggingface.co/kavayam/kannada-ocr
- Sitio del autor: https://kavayam.com
- Dataset Mozhi-Kannada (CVIT, IIIT Hyderabad): https://ilocr.iiit.ac.in/dataset/8/
- Cita asociada: Mathew, Mondal y Jawahar, "Towards Deployable OCR Models for Indic Languages", ICPR 2024
