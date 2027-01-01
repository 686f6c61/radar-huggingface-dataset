# HeOCR/heocr-reader-fullypointed

## Resumen

HeOCR/heocr-reader-fullypointed es un modelo OCR especializado en hebreo con puntuación vocálica completa (niqqud), desarrollado por HeOCR. Lee una línea de texto impreso cada vez y está pensado para digitalizar libros o láminas escaneadas en las que todas las palabras llevan marcas vocálicas hebreas. Se distribuye en formato ONNX y funciona como lector opcional dentro de la herramienta HeOCR, que se encarga del recorte de líneas, la selección de convención (moderna, bíblica o litúrgica), la decodificación CTC y el orden de lectura hebreo.

El modelo pertenece a una familia de lectores de línea de HeOCR y se obtuvo adaptando el lector de líneas impresas (heocr-reader-print) mediante escaneos y fotografías de texto hebreo impreso, líneas generadas con distintas tipografías y un ajuste final de las predicciones de marcas y del token en blanco CTC mientras se mantenía fija la red base. Es relevante porque cubre un caso práctico concreto: documentos con puntuación vocálica completa, un escenario habitual en material didáctico, litúrgico o bíblico impreso.

Se publica con licencia Apache 2.0, sin restricción de uso comercial, y con un tamaño de repositorio de 0.0 GB, por lo que su integración es ligera dentro de pipelines OCR existentes. La fecha de creación en el repositorio es 2026-12-29 y actualmente no registra descargas (0 descargas, 1 me gusta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para reconocimiento de línea con salida CTC (familia heocr-reader, derivada de heocr-reader-print); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de imagen a texto por línea; entrada de una línea de ancho variable) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el modelo card no indica variantes cuantizadas) |
| Idiomas soportados | hebreo (he), con puntuación vocálica (niqqud) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

Especificaciones adicionales de entrada y salida, según la model card:

| Aspecto | Valor |
|---|---|
| Entrada de imagen | Escala de grises float32, forma `[1, 1, 48, ancho]`, reescalada a 48 píxeles de alto con interpolación bilineal |
| Entrada auxiliar | Índice de convención int64 con forma `[1]`: 0 moderna, 1 bíblica, 2 litúrgica |
| Salida | Logits CTC en orden visual |
| Metadatos | El modelo registra el alfabeto y el umbral de confianza |
| Versión HeOCR requerida | 0.4.30 o posterior (en desarrollo; la 0.4.29 no soporta la opción) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de línea de texto con decodificación CTC: toma una imagen de una sola línea y devuelve logits CTC en orden visual, mientras HeOCR gestiona el recorte, la elección de convención, la decodificación y el reordenado a la lectura hebrea de derecha a izquierda. La arquitectura interna (tipo de backbone, número de capas o parámetros) no está detallada en la información disponible; la model card solo indica que deriva del lector de líneas impresas de HeOCR.

El entrenamiento partió de heocr-reader-print y se adaptó con escaneos y fotografías de hebreo impreso, además de líneas generadas con distintas tipografías. La última fase de entrenamiento ajustó las predicciones para las marcas y el token en blanco CTC manteniendo fija la red de impresión subyacente. El listado exacto de datos de entrenamiento del lector de impresión original ya no está disponible. Parte del texto sintético de entrenamiento fue puntuado con DictaBERT-large-char-menaked de Dicta (Israel Center for Text Analysis), bajo CC BY 4.0. Se reportan tres convenciones de entrada para la salida: moderna, bíblica y litúrgica.

## Capacidades

- Reconocimiento de texto hebreo impreso con puntuación vocálica completa (niqqud) línea a línea.
- Clasificación por convención de escritura: moderna, bíblica y litúrgica, seleccionable mediante el índice de entrada.
- Salida CTC en orden visual, con decodificación y orden de lectura hebreo gestionados por HeOCR.
- Lectura de vértices vocálicos mediante un ajuste fino específico sobre marcas y token en blanco CTC.
- Integración con la herramienta HeOCR para el procesamiento de documentos completos (por ejemplo, PDF).
- Funcionamiento como lector opcional: instalarlo no modifica el lector por defecto de HeOCR.
- Específico para material escaneado con puntuación vocálica en toda la página; no está diseñado para texto manuscrito.

## Casos de uso

- Digitalización de libros didácticos de hebreo con niqqud: se procesa cada página con `heocr book.pdf --ocr-pointed fullypointed` y se obtiene texto hebreo puntuado; es adecuado porque el modelo está ajustado específicamente para predicciones de marcas vocálicas en texto impreso.
- Recuperación de textos litúrgicos o bíblicos impresos: la convención de entrada permite seleccionar bíblica o litúrgica, y la salida se aproxima a la ortografía con puntos del material original.
- Archivística y bibliotecas: digitalización de fondos hebreos escaneados con puntuación completa como primer paso antes de la indexación y búsqueda de texto completo.
- Extracción de texto para análisis académico de vocalización: investigadores que estudian patrones de niqqud pueden obtener transcripciones puntuadas sin adjuntar meteg en las marcas, útil como entrada a herramientas de análisis.
- Integración en pipelines OCR existentes: al ser un modelo ONNX ligero, puede incrustarse en servicios que ya usan HeOCR y elevar la calidad de lectura solo en páginas con puntuación completa.
- Generación de datasets de entrenamiento o evaluación: lectores corregidos según umbral de confianza para crear corpus hebreos anotados a partir de escaneos con puntuación integral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es un ONNX de redes CNN ligeras (al no existir lista de pesos ni parámetros, no se puede dar una cifra).
- GPU recomendadas: no disponible; por la naturaleza del modelo (entrada de línea de 48 píxeles de alto), ejecución en CPU con ONNX Runtime es una opción razonable, aunque no hay medidas publicadas.
- ¿Cabe en GPU de consumo?: sí, previsiblemente, dado que el tamaño del repositorio es de 0.0 GB y la entrada es una única línea; sin datos oficiales de memoria.
- Opciones de despliegue: ONNX Runtime (la librería declarada es `onnx`), a través de la herramienta HeOCR 0.4.30 o posterior; no se indican otras integraciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR/heocr-reader-fullypointed | OCR de línea con niqqud completo | hebreo | no aplica | Apache 2.0 | Hugging Face, ONNX |
| HeOCR/heocr-reader-pointed v2.0 | OCR de línea con puntuación parcial (lector por defecto) | hebreo | no aplica | no disponible | Hugging Face |
| HeOCR/heocr-reader-print | OCR de línea impresa (base de esta adaptación) | hebreo | no aplica | no disponible | Hugging Face |
| DictaBERT-large-char-menaked | Modelo de caracteres para puntuación (usado en datos sintéticos) | hebreo | no aplica | CC BY 4.0 | Dicta |

La comparativa de rendimiento entre estos modelos no está disponible.

## Limitaciones y advertencias

- Puede omitir marcas en páginas solo parcialmente puntuadas; para esos casos, y para fotografías de móvil, el autor recomienda mantener el lector por defecto (heocr-reader-pointed v2.0).
- Puede perder puntos vocálicos tenues o dañados.
- No distingue qamats qatan de qamats y no transcribe cantilación ni meteg.
- No está pensado para páginas manuscritas; el autor recomienda un lector de escritura a mano en ese caso.
- Está limitado a hebreo; no se han publicado capacidades multilingües.
- Riesgo de alucinación: no se documenta una tasa medida; la salida se basa en CTC con un umbral de confianza registrado en los metadatos, pero no se publican métricas de precisión.
- Requiere HeOCR 0.4.30 o posterior, versión en desarrollo; la versión actual (0.4.29) no soporta la opción `--ocr-pointed fullypointed`.
- Licencia Apache 2.0, sin restricciones de uso comercial; se recomienda consultar NOTICE y los créditos de fuentes de heocr-reader-print por licencias de las ediciones de origen.
- Sesgos conocidos: no disponible (no se publica información sobre sesgos o dominios de entrenamiento detallados).

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-reader-fullypointed
- Repositorio de HeOCR: https://github.com/HeOCR/heocr
- Lector por defecto: https://huggingface.co/HeOCR/heocr-reader-pointed
- Lector base de impresión: https://huggingface.co/HeOCR/heocr-reader-print
- DictaBERT-large-char-menaked (Dicta): https://huggingface.co/dicta-il/dictabert-large-char-menaked
