# foliokestrel/folio-fraktur-line

## Resumen

Folio Fraktur Line es un modelo OCR especializado en la transcripción de líneas de texto impreso en alemán histórico con tipografía fraktur. Lo desarrolla el autor independiente foliokestrel y se distribuye bajo licencia CC BY-SA 4.0. El modelo resuelve un problema concreto: transcribir recortes de una sola línea horizontal de documentos históricos (impresos entre los siglos XVIII y XIX) preservando caracteres diacríticos y variantes tipográficas como la s larga (ſ), algo que los motores OCR genéricos suelen perder o normalizar incorrectamente.

Técnicamente es un modelo pequeño de 1.298.500 parámetros con arquitectura CTC (Connectionist Temporal Classification) para image-to-text, exportado a ONNX (5,20 MB) y acompañado de pesos en Safetensors para entrenamiento o inspección. Está entrenado desde cero sobre 74.248 líneas del Deutsches Textarchiv (DTA), un corpus publicado en 2018, y está pensado para ejecutarse en CPU sin GPU ni servicios externos.

Su relevancia actual radica en el rendimiento reportado: sobre 1.344 líneas DTA de siete autores no vistos en entrenamiento, logra un CER del 0,74% frente al 6,49% del modelo Fraktur de Tesseract. No obstante, el propio autor advierte que en escaneos suizos fuera de dominio el orden se invierte (27,18% frente a 5,93%), por lo que la herramienta debe validarse contra muestras de cada colección antes de procesarla en bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) para image-to-text |
| Parametros totales | 1.298.500 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea, entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible (exportación ONNX de 5,20 MB; pesos Safetensors en el repo) |
| Idiomas soportados | de (alemán histórico, tipografía fraktur) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (model.onnx) y Safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de reconocimiento de texto basada en CTC, que permite alinear secuencias de imagen con secuencias de caracteres sin necesidad de segmentación explícita a nivel de carácter. La entrada es una imagen de una sola línea horizontal de texto impreso, recortada cerca del texto, con tinta oscura sobre fondo claro. La salida es texto Unicode que preserva caracteres como la s larga (ſ). El repositorio incluye además los pesos PyTorch en Safetensors para entrenamiento o inspección.

El entrenamiento se realizó desde cero sobre 74.248 líneas de 24 autores del Deutsches Textarchiv (DTA), con cinco autores adicionales aportando 960 líneas de validación. Se ejecutaron seis épocas en una H100, seleccionando la quinta por menor error de validación. La misma partición de validación se usó para elegir el modelo Fraktur de Tesseract frente a `deu` (3,94% frente a 10,69%). Los pesos, la línea base y las reglas de evaluación se congelaron antes de puntuar a los siete autores restantes, lo que aporta rigor metodológico al conjunto de test. El corpus DTA se publicó en 2018 y se desconoce el solapamiento con los datos de entrenamiento de Tesseract.

## Capacidades

- Transcripción de líneas de texto impreso en alemán histórico con tipografía fraktur a texto Unicode.
- Preservación de caracteres especiales como la s larga (ſ), con posibilidad de derivar una cadena de búsqueda mediante `text.replace("ſ", "s")`.
- Ejecución en CPU sin GPU, sin servicio externo ni clave de API, con inferencia local.
- Procesamiento por lotes de múltiples imágenes mediante CLI o clase `FrakturReader` en Python.
- Exportación ONNX para despliegue ligero e interoperable.
- Pesos Safetensors disponibles para entrenamiento o inspección.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del alemán.
- No cubre escritura manuscrita, texto vertical ni otros alfabetos.

## Casos de uso

- Digitalización de corpus históricos alemanes: procesar lotes de líneas recortadas del DTA o de colecciones con tipografía fraktur similar, generando transcripciones diplomáticas para índices de búsqueda académica.
- Creación de índices de búsqueda con normalización de s larga: almacenar la salida diplomática y derivar una cadena de búsqueda con `text.replace("ſ", "s")` para que ambas formas de s se traten igual.
- Corrección asistida de páginas ordenadas: usar la hoja de corrección incluida para inspeccionar cada línea contra el escaneo, corregir el texto y descargar las lecturas, integrable en flujos de revisión humana.
- Procesamiento offline en entornos sin conectividad: al ejecutarse en CPU con dependencias descargadas una sola vez, es adecuado para archivos o instituciones que no pueden enviar imágenes a servicios en la nube.
- Prototipado rápido de pipelines OCR: con 5,20 MB y latencia mediana de 10,2 ms por línea en CPU de dos hilos, permite iterar sobre detección de líneas y maquetación sin coste de GPU.
- Comparación de motores OCR en nuevas colecciones: el propio autor recomienda comparar este lector y Tesseract sobre una muestra pequeña antes de procesar una colección completa, dado el riesgo de degradación fuera de dominio.
- Extracción de texto para investigación filológica: la preservación de grafías históricas permite estudios sobre ortografía y tipografía del siglo XVIII y XIX.

## Benchmarks y rendimiento

Resultados sobre 1.344 líneas DTA de siete autores retenidos (CER por carácter, tras normalización NFC y de espacios):

| Autor retenido | Líneas | Folio CER | Tesseract Fraktur CER |
|---|---:|---:|---:|
| boerne | 192 | 0,43% | 4,36% |
| clauren | 192 | 0,38% | 4,87% |
| lenau | 192 | 0,52% | 7,44% |
| menzel | 192 | 0,57% | 5,53% |
| paul | 192 | 0,75% | 8,16% |
| storm | 192 | 1,70% | 7,68% |
| wackenroder | 192 | 1,16% | 8,81% |
| **Todos (agrupado)** | **1.344** | **0,74%** | **6,49%** |

Líneas transcritas exactamente: 1.129 (Folio) frente a 204 (Tesseract). Con ponderación equitativa por autor: 0,79% frente a 6,69% CER.

Transferencia a escaneos suizos fuera de dominio (24 líneas, normalización orientada a búsqueda con ſ→s):

| Recortes originales | Líneas | Folio CER | Tesseract Fraktur CER |
|---|---:|---:|---:|
| Junod, 1840 | 12 | 12,44% | 1,58% |
| Wolf, 1873 | 12 | 45,23% | 11,25% |
| **Combinado** | **24** | **27,18%** | **5,93%** |

Folio no reprodujo exactamente ninguna línea suiza completa; Tesseract Fraktur reprodujo seis. Restringiendo a las 23 referencias claras: 27,81% frente a 6,12%.

Rendimiento en CPU x86-64 con dos hilos (ONNX): mediana de 10,2 ms y percentil 95 de 12,1 ms por línea retenida, incluyendo preprocesado y decodificación con la imagen ya en memoria. Ambas variantes CPU produjeron transcripciones idénticas en las 1.344 líneas DTA y las 24 suizas; la inferencia CPU de imagen única difirió de la salida GPU por lotes en una de 960 líneas, añadiendo una edición de un carácter.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no necesarias para inferencia. El entrenamiento se realizó en una H100 (seis épocas).
- Cabe en cualquier CPU consumer x86-64; el runtime ONNX ocupa 5,20 MB.
- Despliegue: ONNX Runtime en local, CLI `folio_fraktur.py` o clase `FrakturReader` de Python. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo OCR de este tipo).
- Latencia: mediana de 10,2 ms y p95 de 12,1 ms por línea en CPU de dos hilos, con la imagen en memoria.
- Throughput: no disponible de forma agregada; se puede estimar a partir de la latencia por línea.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | CER DTA (retenido) | CER suizo (fuera de dominio) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Folio Fraktur Line | CTC image-to-text (ONNX) | 1.298.500 | de | 0,74% | 27,18% | CC BY-SA 4.0 | Hugging Face |
| Tesseract `script/Fraktur` | OCR clásico | no disponible | de (fraktur) | 6,49% | 5,93% | Apache 2.0 (Tesseract) | Motor OCR ampliamente distribuido |
| Tesseract `deu` | OCR clásico | no disponible | de | 10,69% (validación) | no disponible | Apache 2.0 (Tesseract) | Motor OCR ampliamente distribuido |

## Limitaciones y advertencias

- Degradación severa fuera de dominio: en escaneos suizos de 1840 y 1873 el CER sube al 27,18% (45,23% en el caso Wolf), muy por encima de Tesseract. El autor recomienda validar sobre una muestra pequeña de cada colección antes de procesarla.
- Solo cubre una línea horizontal recortada cerca del texto; la detección de líneas y la maquetación de página deben resolverse aguas arriba.
- No soporta escritura manuscrita, texto vertical ni otros alfabetos.
- Solo alemán histórico con tipografía fraktur; no es multilingüe.
- Riesgo de errores de puntuación: en la línea 03641 de Wackenroder transcribió todas las palabras correctamente pero cambió el punto final por un signo de interrogación.
- Se desconoce el solapamiento entre el corpus DTA (2018) y los datos de entrenamiento de Tesseract, lo que puede sesgar la comparación.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución y compartir obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- El panel de transferencia suizo es muy pequeño (24 líneas) y una lectura contiene un glifo incierto, por lo que las cifras fuera de dominio tienen alta incertidumbre.
- Sin datos publicados sobre sesgos sociales; al ser un modelo OCR, el riesgo principal es de exactitud, no de alucinación generativa, aunque puede producir lecturas incorrectas plausibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-fraktur-line
- Lector en navegador (línea): https://foliokestrel-folio-fraktur-reader.static.hf.space/index.html
- Hoja de corrección de página: https://foliokestrel-folio-fraktur-reader.static.hf.space/page-order.html
- Ejemplo de lectura de página en CPU: early-print/page-sample/choose-reading/from-scan/README.md (ruta dentro del repositorio)
- Resultados completos y predicciones por línea: evaluation (ruta dentro del repositorio)
- Medidas de runtime: evaluation/runtime.json (ruta dentro del repositorio)
