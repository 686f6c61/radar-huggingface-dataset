# foliokestrel/folio-newspaper-fraktur

## Resumen

Folio Newspaper Fraktur es un modelo OCR especializado en la transcripción de líneas de texto de periódicos históricos alemanes impresos en tipografía fraktur (gótica). Lo desarrolla Folio Kestrel, un autor independiente, y se distribuye como un lector ONNX de 5,2 MB que funciona íntegramente en CPU. El modelo resuelve un problema muy concreto: la digitalización de prensa histórica en alemán, donde los motores OCR genéricos como Tesseract obtienen tasas de error muy elevadas sobre este tipo de letra.

Técnicamente es una red neuronal convolucional recurrente con decodificación CTC de solo 1.294.327 parámetros, fine-tuneada a partir del modelo de líneas de libro foliokestrel/folio-fraktur-line. Su relevancia actual reside en la combinación de precisión (0,90 % de CER en líneas de Luxemburgo y 8,52 % en páginas austríacas) con un coste computacional mínimo: unos 11,5 ms por línea en dos hilos de CPU, sin necesidad de GPU.

El modelo está pensado para integrarse en flujos de digitalización que ya dispongan de segmentación de líneas, por ejemplo mediante PAGE XML, y no cubre detección automática de maquetación ni escritura manuscrita.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional recurrente con decodificación CTC (CRNN-CTC) |
| Parametros totales | 1.294.327 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de una línea de imagen por inferencia) |
| Tipos de cuantizacion | no disponible (exportación ONNX de precisión estándar) |
| Idiomas soportados | alemán (de) |
| Licencia | CC BY-SA 4.0 para los pesos; Apache 2.0 para el código original |
| Formato de pesos | ONNX (model.onnx) y safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN-CTC de 1,29 millones de parámetros que procesa una única línea de imagen horizontal y emite texto Unicode mediante decodificación CTC. La entrada debe incluir acentos y descendentes y excluir las líneas adyacentes del recorte. El autor fine-tuneó el checkpoint foliokestrel/folio-fraktur-line sobre 9.137 líneas de periódicos luxemburgueses procedentes de 516 bloques de texto. La selección de época (época 11) se hizo con 1.918 líneas de validación de 110 bloques distintos, y el checkpoint se congeló antes de evaluar los paneles de test.

La validación cruzada entre la implementación PyTorch y la exportación ONNX para CPU produjo cadenas idénticas en las 1.918 líneas de validación. El alfabeto sigue la convención de transcripción luxemburguesa, que emplea la s ordinaria para ambas formas impresas de la s. El repositorio incluye además una herramienta (read_page.py) que lee las coordenadas de líneas existentes en PAGE XML y genera predicciones en JSONL con índice, identificador de línea, rectángulo de recorte y texto reconocido.

## Capacidades

- Reconocimiento óptico de caracteres sobre líneas de periódicos históricos impresos en fraktur.
- Salida de texto Unicode con acentos y signos de puntuación propios del alemán.
- Procesamiento por lotes de varias imágenes de línea con una sola carga del modelo.
- Lectura de páginas anotadas con PAGE XML: recorre todas las TextLine en orden de documento y emite coordenadas de recorte y texto reconocido.
- Gestión de errores por línea: las líneas con coordenadas ausentes o fuera de límites generan su propia fila de error.
- Inferencia offline en CPU, sin dependencia de servicios externos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Digitalización de hemerotecas históricas: integración en pipelines que ya dispongan de segmentación de líneas (PAGE XML o recortes propios) para transcribir prensa alemana del siglo XIX y principios del XX con un CER inferior al 1 % en material luxemburgués.
- Enriquecimiento de colecciones digitales con búsqueda a texto completo: el modelo convierte líneas escaneadas en texto indexable, lo que permite búsquedas por nombre, fecha o término en corpus de periódicos fraktur.
- Investigación histórica y lingüística: transcripción de corpus de prensa para análisis de vocabulario, nombres propios y evolución ortográfica, con la advertencia de revisar nombres, números y puntuación contra el escaneo.
- Procesamiento masivo en servidores sin GPU: al ejecutarse en CPU a unos 11,5-12,1 ms por línea con dos hilos, permite transcribir grandes volúmenes en infraestructura convencional.
- Verificación y control de calidad de digitalizaciones existentes: comparación de las predicciones del modelo con transcripciones manuales o con salidas de Tesseract para detectar líneas problemáticas.
- Flujos de archivo con PAGE XML ya generado: uso directo de read_page.py sobre escaneos con coordenadas de línea para producir JSONL con recortes y texto, útil en proyectos de preservación digital.
- Prototipado y docencia: el tamaño reducido (5,2 MB) y la licencia CC BY-SA permiten desplegar el lector en entornos de investigación y formación sin infraestructura especializada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. CER = tasa de error de caracteres (menor es mejor). "Fold ſ" trata ſ y s como equivalentes. Exactos = líneas idénticas tras normalización NFC y de espacios, con ſ y s distintos.

| Lector en CPU | CER Luxemburgo | Fold ſ | Exactos / 2.038 | CER Austria | Fold ſ | Exactos / 813 |
|---|---:|---:|---:|---:|---:|---:|
| Folio Newspaper Fraktur | 0,90 % | 0,90 % | 1.620 | 8,52 % | 8,52 % | 152 |
| Tesseract frak2021, Mannheim | 4,50 % | 1,64 % | 357 | 29,33 % | 27,45 % | 154 |
| Tesseract script/Fraktur, tessdata_fast | 8,89 % | 6,48 % | 117 | 31,73 % | 29,94 % | 71 |
| Folio Fraktur Line, modelo de libro | 22,67 % | 20,09 % | 24 | 36,17 % | 34,31 % | 12 |

El panel de Luxemburgo contiene 110 bloques de texto reservados y 93.230 caracteres de referencia; el modelo cometió 843 ediciones. El panel externo austríaco contiene 33.507 caracteres de referencia en 13 páginas de validación NewsEye / READ con identificadores de página entre 1864 y 1933; el modelo cometió 2.854 ediciones. En cuanto a latencia, con dos hilos de CPU la mediana por línea decodificada fue de 11,5 ms en el panel luxemburgués y 12,1 ms en el austríaco, excluyendo carga del modelo y decodificación de imagen.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia está diseñada para CPU.
- GPU recomendadas: no necesarias. El modelo es un export ONNX de 5,2 MB pensado para ejecutarse en CPU.
- Cabe en cualquier equipo de consumo: el tamaño del repositorio es de 0,0 GB y el runtime requiere Python 3.10 o superior.
- Opciones de despliegue: ONNX Runtime en CPU mediante los scripts incluidos (folio_fraktur.py y read_page.py); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 11,5-12,1 ms por línea con dos hilos de CPU, sin contar carga del modelo ni decodificación de imagen. El modelo debe cargarse una vez y reutilizarse para todas las imágenes.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | CER Luxemburgo | CER Austria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Folio Newspaper Fraktur | 1.294.327 | CRNN-CTC ONNX, solo CPU | 0,90 % | 8,52 % | CC BY-SA 4.0 (pesos), Apache 2.0 (código) | Hugging Face |
| Tesseract frak2021 (Mannheim) | no disponible | Motor OCR clásico LSTM | 4,50 % | 29,33 % | no disponible en la información | Tesseract / tesstrain |
| Tesseract script/Fraktur (tessdata_fast) | no disponible | Motor OCR clásico LSTM | 8,89 % | 31,73 % | no disponible en la información | Tesseract |
| Folio Fraktur Line (modelo de libro) | no disponible | CRNN-CTC, modelo base | 22,67 % | 36,17 % | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El alfabeto sigue la convención luxemburguesa y usa s ordinaria para ambas formas impresas; no reproduce la s larga (ſ) de forma diferenciada. Para trabajos que la requieran, el autor remite al lector de libros.
- La precisión en el panel austríaco es notablemente inferior (8,52 % de CER frente a 0,90 % en Luxemburgo), lo que indica sensibilidad a la variabilidad tipográfica y de escaneo entre fuentes.
- Requiere recortes de línea correctos: una línea horizontal por imagen, con acentos y descendentes incluidos y sin líneas adyacentes. No realiza detección automática de maquetación ni segmentación de líneas.
- No cubre escritura manuscrita; las mediciones se limitan a líneas impresas con coordenadas conocidas.
- Los recortes basados en rectángulos delimitadores de polígonos pueden incluir texto vecino, lo que afecta a la calidad de la transcripción.
- Riesgo de error en nombres propios, números y puntuación; el autor recomienda revisarlos contra el escaneo. También hay que verificar tipografías poco frecuentes.
- En el panel de Luxemburgo se documenta al menos una línea (bloque 0777) cuya referencia contiene solo "ist." mientras se ve una línea impresa completa; esa discrepancia permanece en la puntuación.
- El solapamiento entre las páginas austríacas evaluadas y las fuentes de entrenamiento de Tesseract frak2021 es desconocido, lo que limita la comparación directa.
- La licencia CC BY-SA 4.0 de los pesos impone obligaciones de atribución y de compartir bajo la misma licencia las obras derivadas; conviene revisar su compatibilidad con usos comerciales y con la licencia del código (Apache 2.0).
- La calidad de transcripción por idioma individual quedó fuera de la evaluación.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/foliokestrel/folio-newspaper-fraktur
- Modelo base: https://huggingface.co/foliokestrel/folio-fraktur-line
- Notas de entrenamiento de Tesseract frak2021: https://github.com/tesseract-ocr/tesstrain/wiki/GT4HistOCR#frak2021
- Receta de entrenamiento y particiones: training/README.md (dentro del repositorio)
- Evaluación y baselines: evaluation/README.md (dentro del repositorio)
- Predicciones Luxemburgo: evaluation/test.jsonl (dentro del repositorio)
- Predicciones Austria: evaluation/austria.jsonl (dentro del repositorio)
- Predicciones del especialista en Austria: evaluation/specialist/austria.jsonl (dentro del repositorio)
- Verificación del flujo PAGE: evaluation/page-workflow.json (dentro del repositorio)
- Atribución y licencias de fuentes: NOTICE.md (dentro del repositorio)
- Procedencia del ejemplo: examples/source.json (dentro del repositorio)
