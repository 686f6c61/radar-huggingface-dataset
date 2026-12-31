# meotian/adyge-nano-ocr

## Resumen

AdygeNanoOCR es un modelo OCR compacto desarrollado por el usuario meotian para el reconocimiento de texto en cirílico circasiano, cubriendo específicamente el cabardino (kbd) y el adigué (ady). Resuelve un problema de nicho mal cubierto por los OCR generalistas: la transcripción de libros impresos en estas dos lenguas caucásicas, que emplean caracteres poco frecuentes como la barra vertical `Ӏ`. El modelo convierte imágenes de líneas de texto en cadenas mediante una arquitectura CTC y se distribuye como un único fichero ONNX de 3,9 MB, pensado para ejecutarse en CPU.

Su relevancia radica en la combinación de tamaño mínimo, licencia permisiva (Apache-2.0) y métricas publicadas sobre corpus reales: 1,16 % CER en una muestra de 12 páginas y 2,28 % CER en 91 páginas con segmentación automática por Tesseract. El modelo tiene un vocabulario de 91 símbolos más el token blank, con mayúsculas, minúsculas, dígitos y puntuación. Se publicó en diciembre de 2026 y el repositorio ocupa aproximadamente 0,0 GB según Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR CTC (red convolucional con DSConv + BiGRU + capa lineal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-text por líneas; entrada de altura 48 px y anchura libre) |
| Tipos de cuantizacion | int8 (ONNX, 3,85 MB) y fp32 (ONNX, 3,93 MB; también fichero .pth) |
| Idiomas soportados | kbd (cabardino) y ady (adigué) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo sigue un esquema clásico de reconocimiento de texto por líneas con decodificación CTC greedy. El pipeline descrito en la model card es: extracción de página a 300 dpi en escala de grises con pymupdf (o pdftoppm), segmentación de líneas mediante Tesseract con el paquete de idioma `kbd` o, en su defecto, mediante un perfil de proyección integrado, autocontraste y escalado a altura 48 px manteniendo proporciones, y finalmente inferencia sobre un tensor de forma (1, 1, 48, W). La red interna se describe como tres bloques DSConv seguidos de una BiGRU de 160 unidades por dirección y una capa lineal de salida con 92 clases (91 símbolos más blank).

No se informa en la model card del número de tokens de entrenamiento, de la composición exacta del dataset ni de si se aplicaron técnicas de RLHF o DPO (no son habituales en modelos OCR CTC). Sí se indica que una de las tres obras evaluadas («Адыгэ нарт лӀыхъужьищ», tomo 2) quedó fuera del conjunto de entrenamiento, lo que permite medir generalización: en esa obra el CER sube a 2,18 % en la muestra de 12 páginas y a 3,78 % en la de 91 páginas, frente al 0,50–1,45 % de las obras vistas durante el entrenamiento.

## Capacidades

- Reconocimiento de líneas de texto impreso en cabardino (kbd) y adigué (ady), incluyendo mayúsculas y minúsculas, la barra `Ӏ`, dígitos y puntuación (91 símbolos más blank).
- Entrada en escala de grises con altura fija de 48 px y anchura variable, lo que permite procesar líneas de longitud arbitraria.
- Segmentación de líneas integrada por perfil de proyección, con opción de usar cajas de línea de Tesseract (`--seg auto|tesseract|projection`).
- Lectura de PDF completo por lotes de páginas (`--pages 1-10`) con extracción a 300 dpi.
- Salida en texto plano mediante decodificación CTC greedy.
- Ejecución en CPU en un único fichero ONNX de 3,85 MB en int8.
- Interfaz de línea de comandos (`adyge-nano-ocr` tras `pip install .`) y API de Python (`AdygeNanoOCR.ocr_pdf`, `ocr_line`).
- No se documentan capacidades de tool calling, agentes, visión general ni otros idiomas distintos de kbd y ady.

## Casos de uso

- Digitalización de libros en cabardino y adigué: el modelo convierte escaneos de libros impresos en texto buscable con un CER de aproximadamente 1–2 % cuando hay cajas de línea de Tesseract, un nivel suficiente para indexación y búsqueda sin revisión manual intensiva.
- Archivística y preservación lingüística: con una licencia Apache-2.0 y un fichero de menos de 4 MB, puede desplegarse en servidores sin GPU para procesar fondos documentales en lenguas circasianas a bajo coste.
- Procesamiento por lotes en CPU: la inferencia int8 en ONNX permite ejecutar la transcripción en máquinas sin acelerador gráfico, lo que encaja en proyectos con presupuesto de cómputo limitado.
- Integración en pipelines documentales: la API de Python (`ocr_pdf` con selección de páginas) facilita incorporar la transcripción como paso previo a tareas de búsqueda, análisis o publicación web.
- Flujo asistido por agente: el repositorio incluye `AGENT_PROMPT.md` con un prompt listo en ruso e inglés para que un agente instale dependencias y ejecute la transcripción, útil para usuarios sin perfil técnico.
- Evaluación reproducible como referencia: los scripts `benchmark/benchmark.py` y `benchmark/large_eval.py` descargan los libros y reproducen los números publicados, lo que sirve como línea base para comparar otros OCR en estas lenguas.
- Extracción de texto de páginas con estructuras complicadas: aunque con peor rendimiento, el modelo maneja índices, notas al pie y páginas poéticas con CER inferior al 5 % en la mayoría de los casos de la muestra completa.

## Benchmarks y rendimiento

Los resultados publicados provienen de tres libros con capa de texto en el PDF como referencia independiente. La segmentación usada es Tesseract `kbd` salvo indicación contraria.

| Muestra | Idioma | Páginas | CER | WER |
|---|---|---:|---:|---:|
| Адыгэ литературэм и тхыдэ, t. 3 | kbd | 4 | 0,67 % | 4,9 % |
| Адыгэ нарт лӀыхъужьищ, t. 2 (fuera de entrenamiento) | kbd | 4 | 2,18 % | 9,9 % |
| Адыгэ литературэр, k. 1 | ady | 4 | 0,50 % | 5,4 % |
| Total (12 páginas, 23 016 caracteres) | — | 12 | 1,16 % | 6,7 % |
| Total sin Tesseract (segmentación por proyección) | — | 12 | 3,35 % | 18,4 % |

| Muestra ampliada | Páginas | CER | WER |
|---|---:|---:|---:|
| Адыгэ литературэм и тхыдэ, t. 3 | 42 | 1,45 % | 6,9 % |
| Адыгэ нарт лӀыхъужьищ, t. 2 (fuera de entrenamiento) | 33 | 3,78 % | 10,6 % |
| Адыгэ литературэр, k. 1 | 16 | 0,79 % | 5,6 % |
| Total (91 páginas, 171 766 caracteres) | 91 | 2,28 % | 8,02 % |
| Total sin Tesseract | 91 | 7,18 % | 23,8 % |

| Muestra completa | CER | WER |
|---|---:|---:|
| Reconocimiento con cajas de línea del PDF (techo del modelo) | 1,30 % | 5,86 % |
| Pipeline completo (cajas Tesseract kbd + modelo) | 1,95 % | 7,48 % |

En la muestra completa de 1 128 páginas (2 055 371 caracteres), el desglose por libro es: tomo 3, 1,37 % CER y 6,7 % WER; «Нарты» (fuera de entrenamiento), 2,90 % y 9,2 %; libro adigué, 1,22 % y 5,8 %. La mediana por página es de 1,05 % CER. En la muestra de 91 páginas, la mediana es de 1,35 % CER y 5,4 % WER, con 61 de 91 páginas por debajo del 2 % de CER y una única página por encima del 10 % (un índice bilingüe con puntos de relleno y números de página). Según la model card, en escaneos del mismo tipo que los usados en entrenamiento el CER baja a aproximadamente 0,3 %.

## Requisitos de hardware

- Inferencia en CPU: el modelo int8 en ONNX ocupa 3,85 MB y está diseñado para ejecutarse sin GPU; no se publica un requisito mínimo de VRAM porque no depende de acelerador.
- GPU: no se documentan GPU recomendadas. La dependencia declarada es `onnxruntime`, con ejecución en CPU por defecto.
- En tarjetas consumidoras: no disponible; la arquitectura es lo bastante pequeña para caber en cualquier GPU, pero no hay datos publicados.
- Despliegue: `onnxruntime` (dependencia de la librería `adygenanoocr`), Python ≥ 3.9, `numpy`, `pillow` y `pymupdf`. Opcionalmente Tesseract con el paquete `kbd` (`kbd.traineddata`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo OCR de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada. Los scripts de evaluación incluyen una opción `--workers` para paralelizar la evaluación de 1 128 páginas.

## Comparativa con modelos similares

No se ha publicado en la información disponible una comparativa con otros OCR para lenguas circasianas. Como referencia de categoría, Tesseract con `kbd.traineddata` aparece en el propio pipeline como segmentador de líneas, pero no se informan métricas de Tesseract como reconocedor puro.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdygeNanoOCR | no disponible (3,9 MB en disco) | no aplica (línea de ancho libre) | kbd, ady | Apache-2.0 | Hugging Face (meotian/adyge-nano-ocr) |
| Tesseract (`kbd`) | no disponible | no aplica | incluye kbd | Apache-2.0 (proyecto Tesseract) | Distribución estándar |
| Otros OCR multilingües | no disponible | no disponible | no cubren kbd/ady de forma verificada | variable | no disponible |

## Limitaciones y advertencias

- Rendimiento fuera de dominio: el CER pasa de 0,5–1,45 % en libros vistos en entrenamiento a 3,78 % en el libro excluido, por lo que conviene validar sobre muestras propias antes de uso en producción.
- Dependencia de la segmentación: sin Tesseract el CER sube de 1,16 % a 3,35 % en la muestra de 12 páginas y de 2,28 % a 7,18 % en la de 91; la calidad final está condicionada por la detección de líneas.
- Páginas problemáticas: los índices bilingües con puntos de relleno, las notas al pie y las composiciones poéticas concentran los errores; en la muestra de 1 128 páginas, 56 superan el 5 % de CER y una supera el 10 %.
- Sesgos: no se documenta análisis de sesgos por variedad dialectal, tipografía o calidad de escaneo; el entrenamiento se limita a tres obras de dos lenguas.
- Alucinación: en un modelo CTC limitado a 91 clases el riesgo es de sustituciones y omisiones de caracteres más que de texto inventado, pero no se publica una tasa de errores por tipo.
- Cobertura lingüística: solo kbd y ady; no se soporta ruso ni otras lenguas que aparezcan intercaladas en las páginas.
- Licencia: Apache-2.0 permite uso comercial y modificación con las obligaciones habituales de atribución y aviso; no se indican restricciones adicionales.
- Repositorio reciente: publicado el 28 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, con 0 descargas y 2 likes en el momento de la consulta; su madurez en producción es limitada.
- Descarga con git: si se clona el repositorio hay que ejecutar `git lfs install`; en caso contrario los ficheros ONNX y `.pth` quedan como punteros LFS. La model card recomienda `hf download`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meotian/adyge-nano-ocr
