# MHamdan/hand-read2016-mixed-page

## Resumen

hand-read2016-mixed-page es un modelo de reconocimiento de texto manuscrito (HTR) y análisis de maquetación documental publicado por MHamdan (M. H. Hamdan) dentro del proyecto Faster-HAND. Su particularidad es que procesa en una sola pasada imágenes que contienen de una a tres páginas de un mismo documento colocadas en horizontal, y decide a partir de la propia imagen dónde termina el documento, emitiendo tokens de página que delimitan la salida.

Se trata de un modelo de imagen a texto de 7.033.700 parámetros, con encoder totalmente convolucional y decoder transformer de ocho capas, sin cabezas de borrador (*draft heads*). Sobre el modelo de página individual `hand-read2016-page` se entrenó durante 60 épocas con páginas simples, dobles y triples del corpus READ 2016 más documentos sintéticos, seleccionando el checkpoint de menor CER.

Es relevante ahora porque resuelve el problema de la segmentación en documentos históricos digitalizados donde varias páginas conviven en un mismo escaneo, evitando pipelines de detección de página independientes y manteniendo un error de carácter (CER) del 3,23 % en página única y por debajo del 3,7 % en dobles y triples, con el 100 % de acierto en el recuento de páginas sobre el conjunto de test.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder totalmente convolucional + decoder transformer de 8 capas |
| Parametros totales | 7.033.700 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (límites de decodificación: 9.000 símbolos, 1.000 líneas, 150 símbolos por línea) |
| Tipos de cuantizacion | No disponible (pesos en precisión completa en safetensors) |
| Idiomas soportados | No disponible en metadatos; entrenado y evaluado únicamente con alemán histórico (READ 2016) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería pytorch; repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo mantiene sin cambios la arquitectura de página de Faster-HAND: un encoder totalmente convolucional que procesa la imagen RGB de entrada y un decoder transformer de ocho capas que genera un único flujo de salida con caracteres y tokens de maquetación (página, número de página, sección, anotación y cuerpo). No emplea cabezas de borrador ni decodificación especulativa. La imagen de entrada consiste en entre una y tres páginas concatenadas horizontalmente, remuestreadas a 150 dpi.

El entrenamiento partió de los pesos de `hand-read2016-page` (inicializados a su vez con el encoder del Document Attention Network de Coquenet, fichero `fcn_read_2016_line_syn.pt`) y se extendió 60 épocas sobre 350 imágenes de página única, 169 de página doble y 116 de página triple del conjunto de entrenamiento de READ 2016, complementadas con documentos sintéticos de una a tres páginas. El checkpoint publicado corresponde a la semilla 1, seleccionada en la época 35 tras 22.860 muestras vistas, con un CER de validación del 4,23 % sobre el conjunto mixto de 90 imágenes. Las ramas `seed-0`, `seed-1` y `seed-2` del repositorio contienen las tres semillas reportadas en el artículo.

## Capacidades

- Reconocimiento de texto manuscrito histórico (HTR) sobre imágenes de documentos escaneados.
- Análisis de maquetación en un solo flujo de salida: tokens de página, número de página, sección, anotación y cuerpo.
- Segmentación implícita de documentos de una, dos o tres páginas concatenadas horizontalmente, decidiendo a partir de la imagen dónde acaba el documento.
- Recuento correcto del número de páginas en el 100 % de las imágenes de test (50 simples, 24 dobles y 16 triples).
- Inferencia con caché de clave-valor (`kv_cache=True`), en precisión mixta y con tamaño de lote 1.
- No soporta tool calling, agentes, visión general, audio ni razonamiento multi-paso fuera del propio flujo autorregresivo de decodificación.
- Capacidad multilingüe no disponible: solo se ha entrenado y evaluado en alemán histórico (Ratsprotokolle, 1470–1805).

## Casos de uso

- Digitalización de archivos históricos con escaneos de doble página: el modelo lee directamente la imagen con dos páginas yuxtapuestas y devuelve el texto de ambas con los tokens de página correctos, sin necesidad de recortar previamente.
- Procesamiento de legajos con pliegos triples: en libros abiertos o microfilmes que capturan tres páginas en una toma, el modelo segmenta y transcribe las tres con un CER del 3,59 % en el conjunto de test, reduciendo pasos de preprocesado.
- Extracción de estructura documental para catálogos archivísticos: los tokens de sección, anotación y número de página permiten reconstruir la jerarquía del documento y poblar metadatos de forma automática.
- Pipelines de transcripción masiva con verificación de integridad: comprobar que el número de tokens de apertura y cierre de página coincide con las páginas esperadas sirve como control de calidad automático sobre cada escaneo.
- Investigación en HTR histórico: al publicarse tres semillas con sus resultados por imagen, el modelo sirve como línea base reproducible para comparar nuevas arquitecturas sobre READ 2016 en los tres formatos de página.
- Integración en herramientas de lectura asistida para paleógrafos: la API `HANDRecognizer.read()` acepta una imagen con una a tres páginas y devuelve texto y recuento de páginas, lo que permite construir visores con transcripción alineada por página.
- Generación de datos sintéticos para aumento: el mismo pipeline de documentos sintéticos de una a tres páginas empleado en el entrenamiento puede reutilizarse para evaluar robustez frente a composiciones de página no vistas.

## Benchmarks y rendimiento

Resultados en el conjunto de test de READ 2016 con decodificación voraz, tamaño de lote 1 y precisión mixta (CER y WER en porcentaje; LOER y mAP-CER como métricas de maquetación y recuento de páginas):

| Escala | Imagenes | CER | WER | LOER ↓ | mAP-CER ↑ | Paginas correctas |
|---|---:|---:|---:|---:|---:|---:|
| Página única (semilla 1) | 50 | 3,23 | 12,58 | 0,0382 | 0,9380 | 50 de 50 |
| Página doble (semilla 1) | 24 | 3,62 | 13,13 | 0,0380 | 0,9317 | 24 de 24 |
| Página triple (semilla 1) | 16 | 3,59 | 13,22 | 0,0555 | 0,9121 | 16 de 16 |

Media ± desviación estándar muestral sobre las tres semillas:

| Escala | CER | WER | LOER | mAP-CER |
|---|---:|---:|---:|---:|
| Página única | 3,44 ± 0,18 | 13,05 ± 0,41 | 0,0435 | 0,940 |
| Página doble | 3,63 ± 0,06 | 13,29 ± 0,17 | 0,0404 | 0,938 |
| Página triple | 3,67 ± 0,11 | 13,40 ± 0,17 | 0,0503 | 0,917 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 7,03 millones de parámetros, los pesos en precisión completa ocupan aproximadamente 28 MB, por lo que el consumo dominante será el de las activaciones del encoder convolucional sobre imágenes de hasta tres páginas a 150 dpi.
- GPU recomendadas: no disponibles en la información proporcionada. El modelo se evaluó con precisión mixta y tamaño de lote 1, lo que sugiere que una GPU consumer de gama media es suficiente.
- Cabe en GPU consumer: sí, por tamaño de parámetros (7 M), aunque no se especifican modelos concretos validados.
- Opciones de despliegue: la única vía documentada es el paquete `hand_release` del repositorio Faster-HAND (`HANDRecognizer.from_pretrained(..., kv_cache=True)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio en el Hub: 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (CER READ 2016) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hand-read2016-mixed-page | 7,03 M | 1–3 páginas concatenadas a 150 dpi | 3,23 % (simple), 3,62 % (doble), 3,59 % (triple) | CC BY 4.0 | Hugging Face (MHamdan) |
| hand-read2016-page | No disponible | 1 página | No disponible en la información proporcionada | CC BY 4.0 (según la model card, derivado del mismo proyecto) | Hugging Face (MHamdan) |
| DAN (Document Attention Network, Coquenet) | No disponible | Línea o página | No disponible en la información proporcionada | CC BY 4.0 (pesos `fcn_read_2016_line_syn.pt`) | Zenodo, DOI 10.5281/zenodo.7244382 |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo lee como máximo tres páginas: no extrapola y, ante imágenes de cuatro páginas, transcribe las tres primeras y se detiene.
- Los conjuntos de test de página doble y triple son pequeños (24 y 16 imágenes) y proceden de los mismos 50 escaneos que el conjunto de página única, por lo que las métricas tienen alta varianza.
- Entrenado y evaluado exclusivamente con alemán histórico (READ 2016, Ratsprotokolle, 1470–1805); no hay evidencia de generalización a otros idiomas, épocas, caligrafías o tipos de documento.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar los propios de un corpus histórico único.
- Riesgo de alucinación en texto manuscrito degradado: con WER en torno al 13 %, las sustituciones de palabra son frecuentes aunque el CER sea bajo.
- Restricciones de licencia: los pesos son CC BY 4.0, lo que exige atribución y permite uso comercial; el código que los carga es MIT con ficheros derivados de DAN bajo CeCILL-C, y su reutilización debe respetar `release/NOTICE.md`.
- Los pesos se suministran tal cual, sin garantía.
- Requiere remuestrear la entrada a 150 dpi; imágenes con otra resolución deben reescalarse antes de la inferencia.
- Límites de decodificación fijados en `config.json`: 9.000 símbolos, 1.000 líneas y 150 símbolos por línea; documentos más extensos quedarían truncados.
- El modelo no incluye detección previa ni corrección ortográfica; la calidad final depende del preprocesado de la imagen.

## Enlaces

- Hugging Face: https://huggingface.co/MHamdan/hand-read2016-mixed-page
- Repositorio Faster-HAND (código de inferencia y licencia): https://github.com/MHHamdan/Faster-HAND
- Repositorio HAND-Hierarchical (entrenamiento y evaluación): https://github.com/MHHamdan/HAND-Hierarchical
- Pesos preentrenados DAN (Coquenet), DOI 10.5281/zenodo.7244382: https://doi.org/10.5281/zenodo.7244382
- Dataset READ 2016 (Sánchez et al.), DOI 10.5281/zenodo.1297399: https://doi.org/10.5281/zenodo.1297399
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
