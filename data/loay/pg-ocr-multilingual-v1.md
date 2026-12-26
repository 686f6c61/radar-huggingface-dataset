# loay/pg-ocr-multilingual-v1

## Resumen

PG-OCR Multilingual v1 es un modelo de reconocimiento óptico de caracteres (OCR) desarrollado por el usuario de Hugging Face `loay` dentro de la familia PG-OCR (Pretty Good OCR), orientada a la digitalización y el archivado de documentos. Su propuesta principal es cubrir 17 sistemas de escritura distintos sin necesidad de indicar el idioma de forma explícita, ejecutándose íntegramente en CPU mediante ONNX Runtime, sin PyTorch ni GPU.

El modelo se distribuye en dos variantes cuantizadas (INT8 de 51,47 MB y FP16 de 89,81 MB), lo que lo sitúa en el rango de aproximadamente 47 millones de parámetros con una anchura dinámica de hasta 2048 píxeles. Se complementa con el runtime compartido `loay/pg-ocr-shared-v1` para detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas matemáticas en LaTeX.

Su relevancia radica en un enfoque de despliegue muy ligero (Apache-2.0, formato ONNX, cero dependencias de frameworks pesados) combinado con cobertura multilingüe amplia que incluye escrituras de derecha a izquierda (árabe, persa, urdú, hebreo) y sistemas como devanagari, cirílico, tailandés, bengalí, jemer, tamil, telugu, kannada, malabar, birmano y amárico. Además, incluye un enrutador CPU-a-VLM por página que emite indicadores de calidad en torno a 7 ms por página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de OCR con reconocimiento CTC (según las etiquetas de la model card); detalle de capas no disponible |
| Parametros totales | ~47M (variante INT8, 51,47 MB); variantes adicionales no detalladas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto); anchura de entrada dinámica hasta 2048 px, H=80 |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, recomendada por defecto) y FP16 (`model_fp16.onnx`) |
| Idiomas soportados | 17 sistemas de escritura: árabe, persa, urdú, latino, cirílico, devanagari, hebreo, griego, tailandés, bengalí, jemer, tamil, telugu, kannada, malabar, birmano y amárico (códigos de idioma declarados: ar, fa, ur, en, fr, de, es, nl, tr, vi, ru, uk, bg, hi, mr, sa, he, el, th, bn, km, ta, te, kn, ml, my, am) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8 y FP16); vocabulario en `vocab.json` (1957 clases) y configuración en `config.json` |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema de OCR basado en CTC, con salida de vocabulario de 1957 clases de caracteres y una anchura de entrada dinámica de hasta 2048 píxeles con altura fija de 80 píxeles. El artefacto principal es un grafo ONNX cuantizado a INT8 de 51,47 MB (unos 47 millones de parámetros); existe también una versión FP16 de 89,81 MB para flujos sensibles a la precisión. El objetivo de diseño explícito es funcionar en CPU estándar con `onnxruntime`, sin GPU, CUDA ni PyTorch.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo alguna fase de ajuste con RLHF o DPO, algo esperable en un modelo discriminativo de OCR. Sí se documentan elementos técnicos complementarios: un enrutador de página en CPU (`page_flags`) que emite los indicadores `no_text`, `is_handwritten` y `hard_page_recommend_vlm` en aproximadamente 7 ms por página, y un script de posprocesamiento (`script_postproc.py`) para resolver homoglifos ambiguos en líneas con mezcla de escrituras latina, cirílica, griega y árabe.

El modelo forma parte de un ecosistema más amplio: `loay/pg-ocr-shared-v1` actúa como runtime compartido para detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y conversión de fórmulas matemáticas a LaTeX. En la model card se menciona también una variante hermana, PG-OCR Latin v1, de unos 18 millones de parámetros y 21,6 MB.

## Capacidades

- Reconocimiento de texto impreso en 17 sistemas de escritura sin necesidad de indicar el idioma, incluyendo líneas bilingües con escrituras mezcladas.
- Soporte nativo de escrituras de derecha a izquierda: árabe, persa, urdú y hebreo; en persa se reporta manejo de ZWNJ.
- Reconocimiento de sistemas con signos diacríticos y combinaciones complejas: devanagari, bengalí, jemer, tamil, telugu, kannada, malabar, birmano y amárico.
- Salida estructurada de página completa cuando se combina con el runtime compartido: detección de líneas, segmentación de layout, orden de lectura y extracción de tablas en HTML.
- Reconocimiento de fórmulas matemáticas convertidas a LaTeX (vía el runtime compartido).
- Enrutador de calidad de página en CPU (`page_flags`) para descartar páginas en blanco o derivar páginas manuscritas y complejas a un VLM.
- Posprocesamiento de homoglifos para líneas con mezcla de latino, cirílico, griego y árabe.
- Ejecución pura en CPU con `onnxruntime`, sin PyTorch ni dependencias de GPU.
- No se mencionan capacidades de tool calling, agentes, razonamiento multimodal generativo ni audio; el modelo es de imagen a texto en el dominio del OCR.

## Casos de uso

- Digitalización de archivos históricos: digitalización de libros de los siglos XVIII y XIX con detección de página en blanco y sin pérdida de texto en escrituras mezcladas, como muestra la evaluación en el conjunto BHL (300 páginas estratificadas, CER micro del 3,60%).
- Procesado masivo de PDF escaneados en CPU: despliegue en servidores sin GPU usando `model_int8.onnx` (51,47 MB), adecuado para lotes nocturnos de miles de páginas donde el coste por página es la restricción principal.
- Extracción de datos de facturas y documentos con tablas: combinado con `loay/pg-ocr-shared-v1` para reconstruir tablas en HTML y conservar el layout, con un TEDS reportado del 73,9% en el conjunto latino de 179 páginas.
- Digitalización de fondos en árabe, persa y urdú: reconocimiento de libros persas con CER mediano del 2,78% y árabe con CER mediano del 2,99% en Eval50, sin configurar idioma.
- Archivado de colecciones multilingües mixtas: una única pasada sobre documentos con latino, cirílico, griego y árabe, usando `script_postproc.py` para resolver homoglifos entre escrituras.
- Filtrado previo a OCR de alta calidad: el enrutador `page_flags` descarta páginas vacías y marca páginas manuscritas o difíciles en unos 7 ms por página, evitando gastar tiempo o presupuesto de un VLM en páginas triviales.
- Digitalización de colecciones en lenguas de la India y sudeste asiático: cobertura de devanagari, bengalí, jemer, tamil, telugu, kannada, malabar y birmano; en malabar se reporta un CER mediano del 1,74% en 80 páginas.
- Integración en pipelines de documentos en producción: el formato ONNX y la licencia Apache-2.0 permiten empaquetar el modelo dentro de servicios backend sin ataduras de licencia ni de runtime propietario.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a ejecuciones en CPU con el grafo ONNX y un único modelo, sin comparativas exhaustivas con alternativas en todas las métricas. Se muestran tal y como aparecen en la model card.

| Conjunto | Modelo | CER rel. mediano | CER rel. micro/media | CER estricto | Notas |
|---|---|---|---|---|---|
| BHL Historical Books (`strat300`, n=300) | PG-OCR Multilingual v1 (CPU) | 1,83% | 3,60% | 7,50% dipl. | 95,8% recall / 4,14% OE |
| Dutch PDFs (`cast42`) | PG-OCR Multilingual v1 (CPU) | B3W 0,069 / 0,071 | SK 0,065 / 0,068 | 100% diac. | Símbolo € preservado |
| Arabic (`Eval50`, n=50) | PG-OCR Multilingual v1 (CPU) | 2,99% | 10,91% media | 4,46% med. | 0,0% bucles |
| Latin (n=179 pág.) | PG-OCR Multilingual v1 (CPU) | 9,92% | 15,39% | 18,94% | TEDS 73,9% / WER 24,1% |
| Persian Books (n=80 pág.) | PG-OCR Multilingual v1 (CPU) | 2,78% | 2,92% | 4,62% ZWNJ | Sin indicaciones de idioma |
| Hebrew (n=115 pág.) | PG-OCR Multilingual v1 (CPU) | 8,82% | 18,07% | 19,17% | Frente a 29,27% de OCRia |
| Cyrillic (n=120 pág.) | PG-OCR Multilingual v1 (CPU) | 1,20% | 6,28% | 7,02% | Frente a 10,16% de Tess |
| Malayalam (n=80 pág.) | PG-OCR Multilingual v1 (CPU) | 1,74% | 6,27% | 6,50% | Frente a 17,98% de OCRia |
| Thai (n=110 pág.) | PG-OCR Multilingual v1 (CPU) | 6,28% | 11,86% | 13,18% | Frente a 17,11% de OCRia |

Comparativa parcial en libros históricos (conjunto BHL, `strat300` para PG-OCR y leaderboard completo de 2165 páginas para las líneas base, según la model card):

| Modelo | Tipo / Hardware | Parámetros / Tamaño | CER (All) | CER diplomático | Recall |
|---|---|---:|---:|---:|---:|
| Chandra-OCR-2 | VLM GPU | 5,30B | 0,0213 | 0,0930 | 98,1% |
| PaddleOCR-VL-1.8 | VLM GPU | 0,96B | 0,0236 | 0,1205 | 97,4% |
| LightOnOCR-3-4B | VLM GPU | 4,54B | 0,0307 | 0,0546 | 97,1% |
| kraken PP-OCRv6 | CPU puro | 15,9M | 0,0338 | 0,0405 | 97,6% |
| PG-OCR Multilingual v1 (`strat300`) | CPU ONNX | ~47M (51,5 MB) | 0,0360 | 0,0750 | 95,8% |
| olmOCR-2 | VLM GPU | 8,29B | 0,0370 | 0,0576 | 95,7% |
| PG-OCR Latin v1 (`strat300`) | CPU ONNX | ~18M (21,6 MB) | 0,0382 | 0,0774 | 95,9% |

Caveat metodológico: la propia model card advierte de que las líneas base de VLM provienen del leaderboard completo y no del subconjunto `strat300`, por lo que la comparación no es estrictamente homóloga.

## Requisitos de hardware

- Inferencia pura en CPU: `model_int8.onnx` ocupa 51,47 MB en disco y unos ~47M de parámetros; el pico de memoria en ejecución está dominado por el mapa de activaciones de la página (anchura hasta 2048 px, altura 80 px) y las copias de trabajo de `onnxruntime`, no por los pesos. No se publica una cifra medida de RAM pico.
- No requiere GPU, CUDA ni PyTorch; `model_fp16.onnx` (89,81 MB) está destinado a flujos sensibles a la precisión, presumiblemente con mayor coste de memoria y cómputo en CPU.
- Opciones de despliegue: `onnxruntime` (biblioteca declarada), con el runtime auxiliar `loay/pg-ocr-shared-v1` para layout, líneas, tablas y LaTeX. No se mencionan exportaciones a GGUF, vLLM, TGI ni Ollama.
- Latencia: el enrutador de página (`page_flags`) se documenta en ~7 ms por página; no se publica latencia ni throughput global del reconocedor por página.
- Uso de memoria: al ser un modelo de decenas de megabytes, cabe en cualquier máquina de desarrollo y en entornos de contenedor de bajo perfil.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / tamaño | Contexto / alcance | Rendimiento en BHL (CER All) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PG-OCR Multilingual v1 | CPU ONNX, CTC | ~47M (51,5 MB) | 17 escrituras, anchura hasta 2048 px | 0,0360 (`strat300`) | Apache-2.0 | Hugging Face (`loay/pg-ocr-multilingual-v1`) |
| kraken PP-OCRv6 | CPU puro | 15,9M | no disponible | 0,0338 | no disponible | no disponible |
| olmOCR-2 | VLM GPU | 8,29B | no disponible | 0,0370 | no disponible | no disponible |
| PaddleOCR-VL-1.8 | VLM GPU | 0,96B | no disponible | 0,0236 | no disponible | no disponible |
| Chandra-OCR-2 | VLM GPU | 5,30B | no disponible | 0,0213 | no disponible | no disponible |
| LightOnOCR-3-4B | VLM GPU | 4,54B | no disponible | 0,0307 | no disponible | no disponible |
| PG-OCR Latin v1 | CPU ONNX | ~18M (21,6 MB) | Latin, anchura hasta 2048 px | 0,0382 (`strat300`) | Apache-2.0 | Hugging Face |

En términos de huella, PG-OCR Multilingual v1 es entre 50 y 200 veces más pequeño que los VLM de la comparativa (según la propia model card) y no necesita GPU. Solo kraken PP-OCRv6 compite en el nicho de CPU puro, pero la model card no documenta su cobertura de escrituras. La licencia Apache-2.0 de PG-OCR es un diferenciador frente a los VLM de código abierto habituales basados en pesos de modelos con licencias de uso restringido.

## Limitaciones y advertencias

- Contexto y alcance limitado a OCR de texto impreso: las propias etiquetas del modelo (`is_handwritten`) sugieren que la escritura manuscrita no es su dominio objetivo; el autor recomienda derivarla a un VLM.
- Riesgo de alucinación y bucles: el modelo reporta 0,0% de bucles de repetición en árabe, pero es una métrica declarada por el autor sin verificación independiente publicada.
- Sobremodelado de la comparación: los benchmarks publicados emplean subconjuntos pequeños (Eval50 n=50, Persian n=80 páginas, Hebrew n=115, Cyrillic n=120, Thai n=110) y las líneas base de BHL uso el leaderboard completo de 2165 páginas frente a 300 páginas estratificadas, lo que favorece potencialmente a las líneas base en coverage y no permite extrapolar resultados.
- Desconocimiento del dataset de entrenamiento: no se documenta composición, número de muestras ni proceso de evaluación independiente, por lo que el riesgo de contaminación de benchmarks no puede descartarse.
- Sesgos conocidos: no se publica análisis de sesgo por región, escritura o tipo de documento.
- Rendimiento desigual entre escrituras: CER micro del 18,07% en hebreo y 15,39% en latino, frente a 1,20-2,92% en cirílico y persa; en latino el WER es del 24,1%, lo que puede degradar búsqueda por palabra clave.
- Calidad dependiente de la resolución: la anchura máxima de 2048 px puede degradar documentos de gran formato o con texto muy pequeño; no se documenta comportamiento por debajo de cierta resolución.
- Dependencia del runtime compartido: funcionalidades como tablas HTML, layout, orden de lectura o fórmulas LaTeX no están en el artefacto principal y requieren desplegar adicionalmente `loay/pg-ocr-shared-v1`.
- Documentación escasa: repo de 0,1 GB recién creado, con 0 descargas y 0 me gusta en el momento de redactar la ficha; no hay paper técnico ni repositorio de código fuente enlazado.
- Licencia Apache-2.0: permite uso comercial y modificación, pero no exonera de responsabilidades; no se documenta aviso de patentes ni cláusulas adicionales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Colección completa de modelos OCR: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
- Paper técnico: no disponible
- Repositorio de código: no disponible en la información proporcionada
- Demos: no disponible
