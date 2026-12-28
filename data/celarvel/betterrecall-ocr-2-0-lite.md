# Celarvel/BetterRecall-OCR-2.0-Lite

## Resumen

BetterRecall-OCR-2.0-Lite es un modelo de reconocimiento de texto (OCR de línea, no de página completa) desarrollado por Celarvel, fine-tuneado a partir de PaddlePaddle/PP-OCRv6_small_rec bajo licencia Apache 2.0. Su tarea concreta es convertir una imagen recortada de una sola línea de texto en la cadena correspondiente; la detección de texto es un modelo aparte. Está distribuido únicamente en formato ONNX (opset 17) con un tamaño de repositorio de 0,1 GB y pesos de 5,7 a 21,2 MB según precisión.

El modelo cubre 27 idiomas de la familia de etiquetas conu: vietnamita, inglés, chino, japonés y 23 idiomas de escritura latina. Su principal aporte frente a la versión 1.0-Lite es la mejora en fotografías reales (vintext-dev pasa de 53,1% a 65,2%; jawild-dev de 48,8% a 64,0%; textocr-val de 55,6% a 61,3%), manteniendo prácticamente intacta la precisión sobre texto de pantalla. Es relevante porque corrige las carencias del backbone original en vietnamita (el diccionario de PP-OCRv6_small carece de 88 letras vietnamitas) y ofrece una alternativa ligera, entrenada solo con conjuntos de datos de licencia permisiva, para pipelines de captura de pantalla y OCR de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional con capas de atención y cabeza CTC (derivada de PaddleOCR PP-OCRv6_small_rec) |
| Parametros totales | no disponible (tamaño del repo 0,1 GB; pesos fp32 de 21,2 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable; entrada de una línea, tensor [N, 3, 48, W] con W variable y relleno a múltiplos de 64 px |
| Tipos de cuantizacion | fp32, fp16 (pesos fp16 con entrada y salida fp32) e int8 estático (ONNX Runtime QDQ, escalado por canal, calibrado con 600 líneas de entrenamiento) |
| Idiomas soportados | 27: vi, en, zh, ja, ca, cs, da, de, es, et, fi, fr, hr, hu, id, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) rec-fp32.onnx, rec-fp16.onnx, rec-int8.onnx; más un modelo de inferencia Paddle en paddle/ |

## Arquitectura y entrenamiento

El modelo parte de PP-OCRv6_small_rec (PaddleOCR, Apache 2.0) y mantiene su arquitectura de reconocimiento de línea: entrada BGR normalizada como x/127.5 − 1 con altura fija de 48 píxeles y anchura variable, red convolucional con atención, y salida CTC softmax sobre el vocabulario compuesto por el token blank, el diccionario (dict-vi.txt) y el espacio. El tamaño, el diccionario y el formato de entrada son idénticos a los de 1.0-Lite, por lo que es un reemplazo directo sin cambios de código.

El entrenamiento consistió en dos pasadas sobre 1,46 y 1,33 millones de líneas, con una mezcla aproximada de mitad texto de pantalla y mitad fotografías o texto renderizado sobre fotografías. Se usaron tres profesores en destilación parcial, aplicada solo en las líneas en las que cada profesor lee correctamente: BetterRecall-OCR-2.0 (fotos de japonés, inglés y vietnamita), PP-OCRv6_medium (fotos de chino) y BetterRecall-OCR-1.0-Lite (texto de pantalla). Los pesos entrenados mejoraban aún más las fotos, pero perdían de 2 a 4 puntos en japonés de pantalla, por lo que la publicación es una media ponderada de los pesos: 40% primera pasada, 40% segunda pasada y 20% de 1.0-Lite. Los datos de entrenamiento proceden de fuentes con licencia permisiva: Wikipedia (CC BY-SA), Wiktionary vietnamita (CC BY-SA), Tatoeba (CC BY 2.0 FR), la biblioteca estándar de Python (PSF), TextOCR, JaWildText (Apache 2.0), Open Images (CC BY 2.0) y DOCCI (CC BY 4.0).

## Capacidades

- Reconocimiento de texto de una sola línea ya recortada, devolviendo la cadena completa; la detección es responsabilidad de un modelo separado.
- Cobertura de vietnamita con tildes y diacríticos completos, inglés, chino, japonés y 23 idiomas de escritura latina (español, francés, alemán, polaco, checo, turco, etc.).
- Robustez mejorada en fotografías reales frente a 1.0-Lite en vietnamita, inglés y japonés.
- Inferencia en ONNX Runtime con tres niveles de precisión intercambiables (fp32, fp16, int8).
- Soporte de transcripción de texto de pantalla de alta precisión (97,3% en vietnamita y 98,4% en chino en el conjunto de validación de pantalla).
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades de visión genéricas más allá del reconocimiento de texto.

## Casos de uso

- Indexación de capturas de pantalla para búsqueda posterior: BetterRecall lo emplea precisamente para leer lo que había en pantalla y permitir busquarlo; los 97,3 puntos de precisión en texto de pantalla vietnamita y sus cerca de 96-98% en inglés, chino y otros idiomas latinos lo hacen idóneo para este escenario.
- Procesamiento de facturas, tickets y recibos en idiomas latinos: con TextOCR (61,3%) como referencia de foto real, puede integrarse tras un detector de líneas para digitalizar formularios impresos en cualquiera de los 24 idiomas latinos.
- Digitalización de cartelería y señalización japonesa: jawild-dev (64,0%) está orientado a rótulos fotografiados; combinado con un detector de texto, sirve en aplicaciones de traducción o archivo de carteles.
- Aplicaciones de OCR en vietnamita: con vietnamitas cubiertos por dict-vi.txt (94,9-97,3% en texto de pantalla y 65,2% en fotos reales), es una opción viable para digitalizar documentos vietnamitas, donde PP-OCRv6_small falla (20-51%).
- OCR embebido en dispositivos o navegador: el archivo int8 de 5,7 MB con pérdida media de 0,2 puntos permite ejecución en CPU o WebAssembly sin GPU.
- Limpieza asistida de datos y código: las líneas de código de la biblioteca estándar de Python estaban en el conjunto de entrenamiento, por lo que es útil para transcribir fragmentos de código en capturas.

## Benchmarks y rendimiento

Precisión por línea en %, coincidiendo exactamente todos los caracteres, sobre un conjunto de 40.198 líneas no vistas en entrenamiento (40,198 líneas totales; relleno a múltiplos de 64 px como hace la app):

| Conjunto | Descripcion | Stock (PP-OCRv6_small) | 1.0-Lite | 2.0-Lite |
|---|---|---|---|---|
| **Texto de pantalla** | | | | |
| val | vietnamita y mixto | 51,3 | **97,7** | 97,3 |
| eval-text | vietnamita, texto no visto | 20,9 | 94,7 | **94,9** |
| eval-fonts | vietnamita, fuentes no vistas | 20,0 | 92,9 | **93,0** |
| eval-wikt | palabras vietnamitas | 25,7 | 94,3 | **94,4** |
| gate-en | ingles | 91,1 | **97,0** | 96,8 |
| gate-zh | chino | 85,8 | **98,8** | 98,4 |
| gate-ja | japones | 50,1 | **93,4** | 92,8 |
| latin | 24 idiomas latinos | 88,9 | **96,1** | **96,1** |
| **Fotos reales** | | | | |
| vintext-dev | vietnamita (VinText) | 43,5 | 53,1 | **65,2** |
| textocr-val | ingles (TextOCR) | 57,7 | 55,6 | **61,3** |
| jawild-dev | japones (JaWildText) | 58,5 | 48,8 | **64,0** |
| bctr-dev | chino (BCTR) | **63,6** | 25,0 | 36,2 |

Comparativa de cuantización int8 frente a fp32 sobre las mismas 40.198 líneas:

| Conjunto | fp32 | int8 | Cambio |
|---|---|---|---|
| val | 97,3 | 97,3 | +0,0 |
| eval-text | 94,9 | 94,9 | +0,0 |
| eval-fonts | 93,0 | 93,1 | +0,1 |
| eval-wikt | 94,4 | 94,5 | +0,1 |
| gate-en | 96,8 | 96,7 | −0,1 |
| gate-zh | 98,4 | 98,3 | −0,1 |
| gate-ja | 92,8 | 92,2 | −0,5 |
| latin | 96,1 | 95,9 | −0,2 |
| vintext-dev | 65,2 | 64,6 | −0,6 |
| textocr-val | 61,3 | 61,1 | −0,2 |
| jawild-dev | 64,0 | 63,9 | −0,1 |
| bctr-dev | 36,2 | 35,3 | −0,9 |
| **Total (40.198 líneas)** | 83,9 | 83,8 | −0,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con pesos de 21,2 MB (fp32), 10,7 MB (fp16) y 5,7 MB (int8) más buffers de activación de una línea de 48 px de alto, el modelo cabe holgadamente incluso en memoria CPU.
- GPU recomendadas: no específicas; por tamaño, cualquier GPU con soporte de ONNX Runtime (incluidas gráficas integradas y móviles) es suficiente. No se indican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo: sí, con margen amplio; también en CPU y probablemente en dispositivos embebidos, dado el tamaño del modelo int8.
- Opciones de despliegue: ONNX Runtime (formato nativo de las tres variantes), y el modelo Paddle incluido en paddle/ para inferencia con PaddlePaddle. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo OCR de este tipo).
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se midió la velocidad para esta versión.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BetterRecall-OCR-2.0-Lite | 0,1 GB repo; 5,7-21,2 MB por archivo ONNX | Línea, [N, 3, 48, W] | 83,9% medio en 40.198 líneas; 96,1% en 24 idiomas latinos; 65,2% en vintext | Apache 2.0 | ONNX + Paddle |
| PP-OCRv6_small_rec (stock) | Mismo backbone | Línea, igual | 51,3% val, 20,9% eval-text (falla en vietnamita) | Apache 2.0 | Paddle |
| BetterRecall-OCR-1.0-Lite | Mismo tamaño y diccionario | Igual | 97,7% val, 53,1% vintext, 25,0% bctr | Apache 2.0 | ONNX |
| BetterRecall-OCR-2.0 | No disponible | No disponible | Superior en otros alfabetos (tailandés, árabe, hindi, coreano, ruso) | No disponible | Enlace público en la model card |

Frente a 1.0-Lite, 2.0-Lite gana 12,1 puntos en fotografías vietnamitas y 15,2 en japonesas, pero pierde 0,4 en chino de pantalla y 0,6 en japonés de pantalla.

## Limitaciones y advertencias

- Chino en fotografías reales muy por debajo del stock: 36,2% frente a 63,6% de PP-OCRv6_small. Es la debilidad principal del modelo, motivada por la falta de un conjunto de fotos chinas con licencia que permita entrenamiento.
- Regresión pequeña pero estadísticamente significativa en chino de pantalla: 98,4% frente a 98,8% de 1.0-Lite (12 líneas netas de 3.000), muchas veces por diferencias de espacio o puntuación.
- Regresión en japonés de pantalla: 92,8% frente a 93,4%, justo en el límite del ruido estadístico.
- El ratio de mezcla de datos se seleccionó usando los mismos conjuntos de evaluación, por lo que las cifras de 2.0-Lite pueden ser ligeramente optimistas.
- Cobertura limitada a 27 idiomas; scripts como tailandés, árabe, hindi, coreano o ruso no están soportados (requieren BetterRecall-OCR-2.0).
- Modelo de reconocimiento de línea: no detecta texto; requiere un modelo de detección previo y recortes correctamente alineados. Errores de detección o recortes inclinados degradan la precisión.
- No hay datos publicados sobre sesgos ni tasas de alucinación; al tratarse de CTC sobre un vocabulario cerrado (dict-vi.txt), el riesgo de alucinación de contenido es bajo, pero puede sustituir caracteres por otros del diccionario.
- Licencia Apache 2.0: permite uso comercial sin restricciones. Los conjuntos de datos usados no tienen restricciones de investigación ni de uso no comercial.
- No se midió velocidad ni latencia; deben evaluarse en el entorno destino antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Celarvel/BetterRecall-OCR-2.0-Lite
- BetterRecall-OCR-1.0-Lite: https://huggingface.co/Celarvel/BetterRecall-OCR-1.0-Lite
- BetterRecall-OCR-2.0 (otros alfabetos): https://huggingface.co/Celarvel/BetterRecall-OCR-2.0
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
