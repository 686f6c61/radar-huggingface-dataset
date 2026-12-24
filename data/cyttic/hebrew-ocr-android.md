# cyttic/hebrew-ocr-android

## Resumen

`cyttic/hebrew-ocr-android` es un paquete de artefactos ONNX publicado por el usuario cyttic para reconocimiento óptico de caracteres (OCR) de escritura manuscrita en hebreo, pensado para ejecutarse íntegramente en un dispositivo Android dentro de la aplicación `github.com/cyttic/android-hwrg`. No es un modelo único, sino un conjunto de ficheros: dos modelos CTC de línea basados en TrOCR (encoders ViT de tamaño base y large) cuantizados dinámicamente a int8, un modelo de lenguaje de caracteres de 6-gramas, un vocabulario WordPiece y un modelo de comprobación lingüística derivado de `dicta-il/dictabert-tiny`.

El núcleo del reconocimiento son el modelo CTC de línea `trOCR-base` (encoder ViT de 384×384 entradas, cabeza CTC de 2 capas con 198 clases) y su variante `large` de 24 capas, ambos exportados a ONNX opset 17 con cuantización dinámica int8 en la mayoría de las operaciones MatMul. La decodificación combina el decodificador CTC con fusión de un modelo de lenguaje de 6-gramas de caracteres (Kneser-Ney interpolado) y una segunda pasada opcional con un modelo enmascarado (DictaBERT-tiny) para desambiguar entre las 16 mejores hipótesis.

Es relevante porque ilustra un pipeline de OCR manuscrito hebreo completamente on-device, con licencias mixtas (MIT para los ficheros propios, CC BY 4.0 para los derivados de DictaBERT) y con un compromiso explícito de cuantización para caber en memoria móvil. El repo ocupa 0,5 GB y tiene 0 descargas y 0 likes en el momento de la consulta (actualizado el 17/12/2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder ViT + cabeza CTC de 2 capas Transformer) exportado a ONNX; modelos auxiliares: LM de caracteres 6-gramas y DictaBERT-tiny (MLM) en ONNX |
| Parametros totales | no disponible (repo de 0,5 GB; no se declara el numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de imagen 384x384 y salida de 288 pasos temporales CTC (clase blank + 198) |
| Tipos de cuantizacion | int8 dinamico en las MatMul de peso constante (algunas fc2 se mantienen en fp32); tabla de palabras de 128k x 312 en int8 con una escala por fila |
| Idiomas soportados | he (hebreo) |
| Licencia | cc-by-nc-sa-4.0 para el repo; MIT para ficheros propios; CC BY 4.0 para los derivados de DictaBERT |
| Formato de pesos | ONNX (opset 17) y binario BSON/gzip para el LM (`heb_char6_kn.bin.gz`) |

## Arquitectura y entrenamiento

El pipeline se compone de tres etapas. Primero, un detector de líneas `PaddlePaddle/PP-OCRv5_server_det_onnx` (licencia Apache-2.0, descargado de su propio repositorio) localiza las líneas de texto. Después, cada línea se pasa por uno de los dos modelos CTC: `line_int8.onnx` usa un encoder ViT de TrOCR-base con entrada `pixel_values` (B, 3, 384, 384) en rango [-1, 1] y un tensor `cols` (B,) int64, y produce `log_probs` (B, 288, 198); `line_large_int8.onnx` usa un encoder ViT de 24 capas (TrOCR-large) con las mismas entradas y salidas. Ambos fueron exportados a ONNX opset 17 con cuantización int8 dinámica, dejando en fp32 una única fc2 por modelo (capa 2 del MLP en base, capa 0 en large).

El postprocesado mezcla el log-prob de la cabeza CTC con un modelo de lenguaje de caracteres de 6-gramas con suavizado Kneser-Ney interpolado (alpha 0,3, beta 0,6, LM sobre letras hebreas y espacio, entrenado con textos Ben-Yehuda y DictaGen). Como verificación opcional de segunda pasada, `mlm_tiny_int8.onnx` (conversión ONNX de `dicta-il/dictabert-tiny`, CC BY 4.0, Shmidman et al., DictaBERT 2023) y `dictabert_vocab.txt` (vocabulario WordPiece con 128k entradas x 312 dimensiones) puntúan candidatos: de las 16 mejores hipótesis del decodificador se elige la de mayor `beam score + 0,25 × PLL + 2,0 × word pieces`. El autor no declara número de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento de escritura manuscrita en hebreo por líneas completas, con 198 clases (blank CTC más caracteres) y soporte de puntuación.
- Detección de líneas dentro de la imagen mediante PP-OCRv5 (modelo externo incluido en el pipeline de la app).
- Reordenamiento y desambiguación de hipótesis mediante LM de 6-gramas y, opcionalmente, un MLM enmascarado de DictaBERT-tiny.
- Ejecución completamente on-device en Android mediante ONNX; no requiere red para inferir.
- Dos presupuestos de cómputo: variante base (encoder ViT pequeño, fc2 la capa 2) y variante large (24 capas, fc2 la capa 0), seleccionables según el dispositivo.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo thinking.

## Casos de uso

- Digitalización de documentos históricos hebreos en dispositivo: la app `android-hwrg` detecta líneas con PP-OCRv5 y las decodifica con el modelo CTC base o large, permitiendo transcribir fotos de manuscritos sin subirlas a la nube.
- Reconocimiento de notas manuscritas en formularios hebreos en un móvil: se captura la imagen, se detectan líneas y se devuelven cadenas hebreas con puntuación, usando la fusión de LM para corregir caracteres ambiguos.
- Aplicaciones educativas para aprendizaje del hebreo: el alumno fotografía un ejercicio escrito a mano y el modelo devuelve una transcripción que la app puede comparar con la respuesta esperada, aprovechando la puntuación para la corrección.
- Archivo en tablets sin conectividad: el pipeline ONNX int8 permite transcribir lotes de imágenes en un dispositivo sin red, útil en archivos o museos con espacios sin cobertura.
- Extracción de texto en apps de accesibilidad: lectura en voz alta del texto hebreo manuscrito de una fotografía, usando el modelo base por su menor coste y la segunda pasada de DictaBERT solo cuando el dispositivo lo permite.
- Integración en flujos de preservación digital: como paso previo a la indexación de corpus hebreos, se ejecuta en Android y se emite el texto para revisión humana, con coste cero de API y sin enviar documentos sensibles a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de CER/WER ni comparaciones con otros sistemas; solo describe la arquitectura y los artefactos.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; la variante base con cuantización int8 está pensada para ejecutarse en un teléfono Android, y la variante large (24 capas) requiere presumiblemente más memoria y cómputo.
- GPU recomendadas: no disponible; el destino es aceleración on-device en Android mediante ONNX (NNAPIs, GPU o CPU según el runtime de la app).
- Cabe en GPU de consumo: es plausible en GPUs modernas con suficiente VRAM para el encoder ViT large int8, pero el autor no aporta cifras de memoria ni de latencia.
- Opciones de despliegue: runtime ONNX en Android (app `github.com/cyttic/android-hwrg`); también puede cargarse en ONNX Runtime para escritorio o servidor, aunque no está documentado.
- Latencia y throughput: no disponible. La cuantización int8 dinámica y la estructura CTC (288 pasos por línea) sugieren un coste dominado por el encoder ViT; no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparaciones con otros modelos de OCR manuscrito hebreo ni con alternativas de TrOCR; los únicos modelos mencionados son los componentes del propio pipeline (PP-OCRv5, DictaBERT-tiny) y el checkpoint de origen de los CTC (`cyttic/exp35-trocr-base-en-ctc-seqhead-allreal-synpunct` y su variante large), cuyos resultados no se detallan.

## Limitaciones y advertencias

- Licencia mixta: el repo se publica como CC BY-NC-SA 4.0, lo que restringe el uso comercial; además, el fichero `mlm_tiny_int8.onnx` y `dictabert_vocab.txt` derivan de `dicta-il/dictabert-tiny` bajo CC BY 4.0 y deben respetar esa licencia (la model card aclara que no es MIT pese a que algunos ficheros propios sí lo sean).
- Solo hebreo como idioma soportado; no hay multilingüismo declarado.
- El modelo está orientado a escritura manuscrita por líneas; no se documenta OCR de página completa, tablas, texto impreso o layout complejo (el detector de líneas, sin embargo, es PP-OCRv5).
- Entrada de imagen fija a 384×384; no se especifica comportamiento ante líneas muy largas, texto vertical o idiomas mixtos.
- Riesgo de alucinación o de sustitución de caracteres en escritura muy degradada: la fusión con LM de 6-gramas y la segunda pasada con DictaBERT pueden "corregir" hacia una palabra válida aunque no sea la escrita.
- El LM de caracteres y DictaBERT están entrenados con corpus hebreos (Ben-Yehuda, DictaGen); sesgos de dominio hacia hebreo moderno o estándar son previsibles, aunque no se documentan sesgos específicos.
- No se han publicado métricas de error (CER/WER), por lo que no se puede evaluar su calidad de forma objetiva antes de desplegarlo.
- Fechas de creación/actualización recientes (octubre y diciembre de 2026) con 0 descargas y 0 likes: versión poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/hebrew-ocr-android
- App Android que consume los ficheros: https://github.com/cyttic/android-hwrg
- Modelo TrOCR-base de origen (referenciado en la model card): https://huggingface.co/cyttic/exp35-trocr-base-en-ctc-seqhead-allreal-synpunct
- Modelo TrOCR-large de origen (referenciado en la model card): https://huggingface.co/cyttic/exp35-trocr-large-en-ctc-seqhead-allreal-synpunct
- Modelo DictaBERT-tiny (CC BY 4.0): https://huggingface.co/dicta-il/dictabert-tiny
- Detector de líneas PP-OCRv5 ONNX (Apache-2.0): https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det_onnx
