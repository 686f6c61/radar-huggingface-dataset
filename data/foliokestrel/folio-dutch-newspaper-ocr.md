# foliokestrel/folio-dutch-newspaper-ocr

## Resumen
`folio-dutch-newspaper-ocr` es un modelo de OCR (image-to-text) desarrollado por el usuario foliokestrel para transcribir lineas y parrafos de periodicos historicos impresos en los Paises Bajos entre los siglos XVII y XIX. Deriva del modelo base `folio-swedish-newspaper-ocr` y se ha entrenado con el dataset `foliokestrel/kb-impact-dutch-newspaper-ocr-lines` para idioma neerlandes (nl).

El modelo resuelve la digitalizacion de colecciones historicas con ortografia antigua, preservando grafia historica, mayusculas y puntuacion, y expandiendo la s larga y ligaduras tipograficas comunes. Se distribuye en formatos ONNX y safetensors, con un peso aproximado de 1,3 millones de parametros y un repositorio de 0,9 GB, lo que permite ejecucion en CPU mediante ONNX Runtime.

Su relevancia reside en la combinacion de precision documentada (5,33 % de tasa de error de caracteres en 200 lineas de cinco titulos no vistos) con un flujo de trabajo completo: deteccion de lineas, lectura de parrafos, alineacion con PAGE XML y exportacion, ademas de utilidades de correccion y entrenamiento local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.315.513 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo. Los metadatos indican que es un modelo derivado (fine-tuning) de `foliokestrel/folio-swedish-newspaper-ocr`, con 1.315.513 parametros totales, orientado a image-to-text y exportado a ONNX para ejecucion con ONNX Runtime.

El entrenamiento se ha realizado sobre el dataset `foliokestrel/kb-impact-dutch-newspaper-ocr-lines`, compuesto por lineas de periodicos historicos neerlandeses. El modelo base originalmente cubria sueco, por lo que esta variante adapta el reconocimiento al neerlandes de los siglos XVII a XIX. No se especifica el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Se menciona la existencia de un modelo de espaciado (`dutch-ocr-spacing`) y de un modelo de lenguaje historico opcional para lectura asistida.

## Capacidades
- Transcripcion de lineas y parrafos de imagenes de periodicos historicos neerlandeses.
- Acepta imagenes en escala de grises y color, incluidos TIFF de 16 bits sin signo y PNG.
- Preserva ortografia historica, mayusculas y puntuacion cuando se reconocen.
- Expande la s larga y ligaduras tipograficas comunes.
- Deteccion de lineas en neerlandes.
- Lectura asistida por modelo de lenguaje historico opcional (comparacion de lectura visual y asistida).
- Exportacion a PAGE XML y soporte de entrada ALTO/PAGE XML con respeto al orden de lectura declarado.
- Flujo de trabajo para correccion manual, comparacion de lecturas y entrenamiento local.
- Busqueda en colecciones de periodicos.
- No se documentan capacidades de razonamiento, codigo, matematicas ni tool calling.

## Casos de uso
- Digitalizacion masiva de archivos de prensa historica: el modelo procesa lineas y parrafos de escaneos de los siglos XVII-XIX, manteniendo grafia y ligaduras, lo que permite generar transcripciones buscables de colecciones como las de la KB.
- Integracion en pipelines OCR-D: con soporte de ALTO y PAGE XML, puede insertarse en flujos de digitalizacion estandarizados para transcribir documentos ya segmentados respetando el orden de lectura.
- Correccion asistida en navegador: las herramientas web procesan las imagenes en el dispositivo y permiten revisar espacios, guardar TXT o comparar lecturas, adecuado para investigadores que revisan lotes de hasta 30 lineas recortadas.
- Deteccion y lectura de parrafos en pagina completa: mediante `--box` o regiones PAGE XML se selecciona un parrafo y se obtienen coordenadas y ambas lecturas (visual y asistida), util para reconstruir articulos.
- Entrenamiento local y evaluacion: el kit de CPU de 11,9 MB con lineas corregidas e imagenes asociadas permite afinar el modelo localmente y comprobar que lineas empeoran, util para adaptar a titulos concretos.
- Comparacion de modelos sobre un mismo escaneo: el flujo de comparacion en un parrafo y la comprobacion de otros titulos ayuda a decidir cambios de modelo antes de desplegar en produccion.
- Busqueda y consulta de colecciones de periodicos: la capacidad de buscar nombres o frases en las colecciones transcritas facilita la localizacion de referencias historicas.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de error de caracteres (CER) | 5,33 % | 200 lineas recortadas de cinco titulos no vistos (321 ediciones de caracter) |
| Lineas reproducidas exactamente | 89 de 200 | Misma evaluacion |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. Con 1,3 millones de parametros el requisito de memoria es minimo.
- GPU recomendadas: no disponibles. El modelo esta disenado para CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo dada la escala del modelo, aunque no se documentan pruebas.
- Opciones de despliegue: wheel de Python (`folio_dutch_newspaper_ocr-0.2.6`), ONNX Runtime, herramientas en navegador (procesamiento local), y scripts de linea `folio-dutch-line` y `folio-dutch-body`. Compatibilidad con CPython 3.10 a 3.14 en Linux x86-64.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-dutch-newspaper-ocr | 1.315.513 | no disponible | CER 5,33 % en 200 lineas | CC-BY-SA-4.0 | Hugging Face (ONNX, safetensors) |
| folio-swedish-newspaper-ocr (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| dutch-ocr-spacing | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos OCR de periodicos historicos.

## Limitaciones y advertencias
- Riesgo de errores en nombres, numeros y citas: el propio autor recomienda verificarlos contra el escaneo.
- El modelo de espaciado se construyo para periodicos del siglo XVII y puede sugerir cortes falsos.
- Solo cubre neerlandes (nl); no se documentan otros idiomas.
- Licencia CC-BY-SA-4.0: uso comercial permitido con atribucion y compartir-igual, sujeto a las condiciones de la licencia.
- La arquitectura, el contexto y los detalles de entrenamiento no estan documentados.
- La version 0.2.6 del wheel esta limitada a Linux x86-64 y CPython 3.10-3.14.
- El ejemplo incluido muestra una discrepancia entre la lectura del modelo (`Lenen afd Vecht`) y la transcripcion de archivo (`Loenen a/d Vecht`), lo que ilustra la necesidad de revision humana.

## Enlaces
- Hugging Face: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Lector de lineas (demo): https://foliokestrel-haarlem-newspaper-search.static.hf.space/delpher/compare/read-lines.html
- Lector de una linea impresa: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html
- Lector offline: https://huggingface.co/foliokestrel/dutch-ocr-spacing/resolve/main/locator/browser/read-lines.html?download=true
- Kit de CPU: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/main/training/local/dutch-ocr-cpu.zip?download=true
- Instrucciones de entrenamiento local: training/local/README.md
- Comparacion en un parrafo: training/local/paragraph/README.md
- Comprobacion de otros titulos: training/local/other-titles/README.md
- Modelo de espaciado: https://huggingface.co/foliokestrel/dutch-ocr-spacing
- Instrucciones del navegador: https://huggingface.co/foliokestrel/dutch-ocr-spacing/blob/main/locator/browser/README.md
- Imagen de ejemplo: https://huggingface.co/spaces/foliokestrel/haarlem-newspaper-search/resolve/main/delpher/compare/spacing-source/example.png?download=true
- Comprobacion de texto existente: https://foliokestrel-haarlem-newspaper-search.static.hf.space/delpher/compare/spacing.html
- Instalacion 0.2.2: python/INSTALL-0.2.2.md
- Instalacion 0.2.1: python/INSTALL-0.2.1.md
- Instalacion 0.2.0: python/INSTALL-0.2.0.md
- Instalacion 0.2.4: python/INSTALL-0.2.4.md
- Instalacion 0.2.5: python/INSTALL-0.2.5.md
- Instalacion 0.2.6: python/INSTALL-0.2.6.md
- API de Python: python/README.md
- Notebook en neerlandes: python/krantenalinea.ipynb
