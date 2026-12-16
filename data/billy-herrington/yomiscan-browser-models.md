# Billy-Herrington/yomiscan-browser-models

## Resumen

YomiScan browser models es un paquete de artefactos ONNX que reúne el motor de inferencia en navegador de la extensión de Chrome YomiScan. No es un modelo único, sino una colección de cinco componentes: un detector de texto y bocadillos de cómic, dos variantes cuantizadas de un OCR para japonés (manga-ocr-base), un traductor japonés-inglés (OPUS-MT) y recursos léxicos (tokenizador UniDic vía lindera-wasm y diccionario JMdict en SQLite). El objetivo es detectar texto en páginas de manga, leerlo, segmentarlo y traducirlo del japonés al inglés íntegramente dentro del navegador, sin servidor ni cuenta de usuario.

El paquete lo publica el autor Billy-Herrington (repositorio YomiScan en GitHub) con la versión yomiscan-browser-2026.11.1. La extensión descarga los archivos solo tras pulsar «Download» y verifica tamaño y SHA-256 contra valores compilados en la propia extensión, de modo que los artefactos no pueden sustituirse. El repositorio ocupa 1,3 GB y se distribuye bajo licencias mixtas: cada componente conserva su licencia original (Apache-2.0, MIT, BSD-3-Clause y CC BY-SA 4.0), y el conjunto no queda cubierto por la licencia MIT de YomiScan.

Su relevancia radica en el enfoque de despliegue: inferencia local en WebGPU/CPU mediante onnxruntime-web, con cuantización q4 e int8 para reducir la huella a decenas de megabytes por componente y sin envío de datos a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos: detector RT-DETR-v2, OCR (manga-ocr-base, transformer encoder-decoder), traducción Marian (OPUS-MT) |
| Parametros totales | No disponible (no se publican recuentos por componente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp32, q4, int8 (según componente) |
| Idiomas soportados | Japonés (ja) y inglés (en) |
| Licencia | Mixta: Apache-2.0 (detector, OCR, traducción), MIT (lindera), BSD-3-Clause (UniDic), CC BY-SA 4.0 (JMdict) |
| Formato de pesos | ONNX (onnxruntime-web) y SQLite (diccionario) |

Detalle de componentes del paquete de navegador:

| Componente | Archivos | Tamano | Precision | Licencia | Origen |
|---|---:|---:|---|---|---|
| detector | 1 | 82,3 MiB | fp16 | Apache-2.0 | ogkalu/comic-text-and-bubble-detector (RT-DETR-v2) |
| ocr-q4 | 4 | 88,2 MiB | q4 | Apache-2.0 | kha-white/manga-ocr-base |
| ocr-int8 | 4 | 111,1 MiB | int8 | Apache-2.0 | kha-white/manga-ocr-base |
| tokenizer | 1 | 51,6 MiB | — | MIT + BSD-3-Clause | lindera-wasm-unidic 2.1.0 (UniDic 2.1.2) |
| dictionary | 1 | 119,3 MiB | — | CC BY-SA 4.0 | JMdict (EDRDG) en SQLite |
| translation-opus-ja-en | 6 | 210,4 MiB | fp16 | Apache-2.0 | Xenova/opus-mt-ja-en (Helsinki-NLP OPUS-MT) |

El motor local opcional para Windows (yomiscan-local-2026.11.1) añade `detector-fp32` (163,7 MiB, 1 archivo) y `translation-opus-ja-en-fp32` (411,4 MiB, 7 archivos, con vocabularios SentencePiece de Marian), además de `ocr-int8` y `dictionary`.

## Arquitectura y entrenamiento

El paquete combina modelos preentrenados de terceros reexportados a ONNX; no se ha entrenado ningún modelo nuevo para este repositorio. El detector es un RT-DETR-v2 de ogkalu/comic-text-and-bubble-detector, exportado a fp16 (navegador) y fp32 (motor local) sin modificar los pesos. El OCR procede de kha-white/manga-ocr-base, un modelo transformer encoder-decoder para reconocimiento de texto japonés en viñetas, exportado en dos cuantizaciones: q4 (destinada a WebGPU) e int8 (destinada a CPU); el dispositivo descarga una u otra, nunca ambas. La traducción usa el export ONNX de Xenova/opus-mt-ja-en, basado en la arquitectura Marian de Helsinki-NLP (proyecto OPUS-MT), con variantes fp16 y fp32 y vocabularios SentencePiece.

El procesamiento lingüístico japonés se apoya en lindera-wasm-unidic 2.1.0, compilación WebAssembly de lindera que embebe el diccionario UniDic 2.1.2 para segmentación morfológica, y en una base SQLite derivada de JMdict (esquema 2) con glosas en inglés, metadatos léxicos e índices normalizados de búsqueda. La conversión de JMdict XML a SQLite la realiza el script `scripts/import_jmdict.py` del repositorio de YomiScan, y la tabla `metadata` registra el fichero de origen, su hash y la conversión. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Detección de regiones de texto y bocadillos en páginas de manga mediante RT-DETR-v2.
- OCR de texto japonés en viñetas con manga-ocr-base, en dos variantes cuantizadas (q4 para WebGPU, int8 para CPU).
- Segmentación morfológica del japonés con UniDic a través de lindera-wasm.
- Búsqueda de palabras en diccionario japonés-inglés con JMdict en SQLite (glosas en inglés e índices normalizados).
- Traducción automática japonés-inglés con OPUS-MT (Marian), en fp16 y fp32.
- Ejecución íntegra en el navegador con onnxruntime-web (WebGPU o CPU), sin servidor ni cuenta.
- Verificación de integridad de los artefactos descargados mediante tamaño y SHA-256 compilados en la extensión.
- Motor local opcional para Windows con ONNX Runtime fuera de Chrome.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de manga en el navegador: la extensión detecta bocadillos, ejecuta OCR sobre el japonés, segmenta con UniDic, consulta JMdict y traduce con OPUS-MT, todo en local; es adecuado porque el pipeline completo cabe en decenas de megabytes por componente y evita enviar páginas a un servidor.
- Lectura asistida con glosario: el diccionario JMdict permite mostrar glosas en inglés de cada palabra segmentada, útil para estudiantes que quieren ver el término original junto a la traducción.
- Privacidad en material con derechos: al no subirse nada a la nube, el usuario puede procesar páginas de manga sin exponer contenido a terceros; la extensión declara que no se sube nada de vuelta.
- Despliegue en equipos sin GPU dedicada: la variante ocr-int8 (111,1 MiB) está pensada para CPU, de modo que el OCR funciona en portátiles modestos sin WebGPU.
- Aceleración por WebGPU: la variante ocr-q4 (88,2 MiB) reduce el peso y aprovecha WebGPU en navegadores compatibles para acelerar la inferencia.
- Motor local en Windows: yomiscan-local-2026.11.1 ejecuta los mismos modelos con ONNX Runtime fuera de Chrome, con detector y traducción en fp32 (163,7 MiB y 411,4 MiB), útil para procesar lotes de páginas con mayor precisión numérica.
- Integración en pipelines de investigación sobre OCR de manga: los artefactos ONNX exportados de manga-ocr-base y del detector pueden reutilizarse fuera de la extensión para evaluar detección y reconocimiento en corpus propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete está diseñado para ejecutarse en navegador (WebGPU o CPU) y en ONNX Runtime local; los tamaños por componente van de 51,6 MiB (tokenizador) a 210,4 MiB (traducción fp16) en el paquete de navegador, y hasta 411,4 MiB (traducción fp32) en el motor local.
- GPU recomendadas: no se especifican modelos concretos; el paquete usa WebGPU cuando está disponible y CPU en caso contrario.
- Cabe en GPU de consumo: sí, por el tamaño de los componentes (el mayor es de 411,4 MiB en fp32), aunque no se detallan requisitos mínimos de memoria.
- Opciones de despliegue: onnxruntime-web (WebGPU o CPU) dentro de Chrome; ONNX Runtime en el motor local de Windows; los artefactos ONNX también son reutilizables en otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YomiScan browser models | Paquete ONNX (detector + OCR + traducción + léxico) | No disponible | No disponible | ja, en | Mixta (Apache-2.0, MIT, BSD-3-Clause, CC BY-SA 4.0) | Hugging Face, 1,3 GB |
| kha-white/manga-ocr-base | OCR japonés (componente de este paquete) | No disponible | No disponible | ja | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ja-en | Traducción ja-en (componente de este paquete) | No disponible | No disponible | ja, en | Apache-2.0 | Hugging Face |
| ogkalu/comic-text-and-bubble-detector | Detector de texto y bocadillos (componente de este paquete) | No disponible | No disponible | — | Apache-2.0 | Hugging Face |

Los tres modelos comparables son precisamente los componentes upstream que este repositorio reexporta a ONNX; la diferencia es el formato (ONNX con cuantizaciones q4/int8/fp16/fp32), el empaquetado con tokenizador y diccionario, y la verificación de integridad para uso en navegador.

## Limitaciones y advertencias

- Licencia mixta: los archivos no están cubiertos por la licencia MIT de YomiScan; cada componente mantiene sus términos (Apache-2.0, MIT, BSD-3-Clause, CC BY-SA 4.0) y deben respetarse por separado en uso comercial o redistribución.
- El diccionario derivado de JMdict se comparte bajo CC BY-SA 4.0 y exige atribución a EDRDG; cualquier obra derivada debe mantenerse en la misma licencia.
- Solo cubre japonés e inglés; no hay soporte documentado para otros idiomas.
- No se publican benchmarks, recuentos de parámetros ni métricas de precisión del pipeline, por lo que el rendimiento real en OCR y traducción no puede evaluarse con datos del repositorio.
- El OCR procede de manga-ocr-base, orientado a texto de viñetas japonés; su comportamiento fuera de ese dominio (texto impreso general, manuscrito, otras tipografías) no está documentado.
- La traducción OPUS-MT ja-en es un modelo estadístico neuronal de tamaño moderado; no se documentan evaluaciones de calidad ni de alucinación en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso ni de validación por terceros.
- Los artefactos están pensados para consumirse desde la extensión YomiScan con verificación de SHA-256; su uso fuera de ese contexto no está soportado oficialmente.
- No se documentan sesgos conocidos ni limitaciones de contexto más allá de las inherentes a los modelos upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Billy-Herrington/yomiscan-browser-models
- Repositorio YomiScan en GitHub: https://github.com/GabrielTeixeira88/yomiscan
- Detector upstream: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- OCR upstream: https://huggingface.co/kha-white/manga-ocr-base
- Export ONNX de traducción: https://huggingface.co/Xenova/opus-mt-ja-en
- Traducción upstream: https://huggingface.co/Helsinki-NLP/opus-mt-ja-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- lindera: https://github.com/lindera/lindera
- JMdict / EDRDG: https://www.edrdg.org/wiki/JMdict-EDICT_Dictionary_Project.html
- Licencia EDRDG: https://www.edrdg.org/edrdg/licence.html
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
