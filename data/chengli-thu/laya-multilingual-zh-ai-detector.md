# chengli-thu/laya-multilingual-zh-ai-detector

## Resumen

Laya Multilingual Chinese/English AI-text detector es un modelo de clasificación de tokens (*token-classification*) desarrollado por chengli-thu y afinado a partir del modelo base `convaiinnovations/laya-multilingual`. Su función es estimar si un texto en chino o en inglés ha sido generado por una IA, devolviendo tres salidas complementarias: una probabilidad global de texto IA con su decisión binaria, una máscara binaria por token con probabilidades individuales y una estimación de la proporción de contenido IA.

El modelo emplea una arquitectura de tres cabezas sobre el codificador Laya Multilingual y cuenta con 309.154.948 parámetros según los metadatos del Hub, con un tamaño de repositorio de 2,5 GB. Está pensado para analizar documentos de hasta 16 ventanas de 2.048 tokens cada una (32.768 tokens en total), gestionando tanto texto puro como texto mixto con segmentos humanos e IA intercalados.

Su relevancia práctica reside en que cubre un caso de uso creciente (detección de contenido sintético en entornos educativos, editoriales y de moderación) con soporte bilingüe chino-inglés y offsets de caracteres en Unicode y UTF-16 para integración en interfaces de navegador. El modelo se distribuye bajo licencia Apache 2.0 y la versión publicada corresponde al checkpoint de la época 1 de un entrenamiento de tres épocas, seleccionado por recall global de IA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encodificador transformer de tres cabezas (documento, token y proporción) derivado de `convaiinnovations/laya-multilingual` |
| Parámetros totales | 309.154.948 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por ventana, hasta 16 ventanas (32.768 tokens procesados) |
| Tipos de cuantización | No se han publicado checkpoints cuantizados; se exploraron localmente INT8 dinámico (−26,7 % de tamaño) e INT4 bloque 128 (−86,0 %), sin publicarse |
| Idiomas soportados | Chino (zh) e inglés (en); la etiqueta de idioma oficial del Hub indica solo zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 2,5 GB); exportación ONNX FP32 experimental no incluida |

## Arquitectura y entrenamiento

El detector se construye como un modelo de tres cabezas sobre un codificador multiligüe preentrenado. Las tres salidas son: probabilidad global de texto IA (con decisión binaria), probabilidad por token con máscara binaria (valores 1 IA, 0 humano, nulo fuera de ventana) y proporción estimada de contenido IA. El entrenamiento se realizó durante tres épocas y el checkpoint publicado corresponde a la época 1, seleccionado por criterio de recall global de IA, exactitud y menor tasa de falsos positivos sobre texto humano.

Los datos de entrenamiento preparados suman 999.061 registros etiquetados (341.346.152 tokens supervisados), con 174.083 registros en chino y 824.978 en inglés. Por fuente: Zhihu 39.624, OpenReview 12.270, C-HAT-240K 117.306, GPABench2 794.493 y artículos académicos 35.368 (18.215 en inglés y 17.153 en chino). La partición de validación contiene 63.281 registros (16.468 en chino y 46.813 en inglés). Los umbrales guardados son 0,05 para la decisión a nivel de documento y 0,45 para la decisión a nivel de token.

Se exploró también una exportación ONNX FP32 con dimensiones dinámicas de lote y secuencia (1.237.322.539 bytes, SHA-256 `268449612630849213a39bb113cd69c819565473831bbcfd32e862b21d64b206`), validada frente a PyTorch con tolerancias `atol=1e-4` y `rtol=1e-4`, pero el archivo no está incluido en el repositorio del Hub.

## Capacidades

- Detección binaria de texto generado por IA a nivel de documento, con una probabilidad global y una decisión.
- Detección a nivel de token: probabilidad y máscara binaria por token, con offsets de caracteres Unicode y offsets UTF-16 paralelos para interfaces web.
- Estimación de la proporción de contenido IA en textos mixtos.
- Soporte bilingüe chino e inglés en la misma inferencia.
- Procesamiento de entradas largas mediante ventana deslizante de hasta 16 ventanas de 2.048 tokens, con metadatos de cobertura que señalan los tramos no procesados.
- Integración como biblioteca Python (`ThreeHeadDetector.from_pretrained`) y como script de línea de comandos (`predict.py`).
- No se han documentado capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento.

## Casos de uso

- Moderación de contenido en plataformas editoriales: clasificar artículos enviados por usuarios en chino o inglés y marcar automáticamente los que superen un umbral de probabilidad IA antes de revisión humana.
- Verificación de trabajos académicos: analizar secciones de artículos sometidos a revisión (el entrenamiento incluye OpenReview y artículos académicos) y señalar fragmentos concretos por token como sospechosos de generación automática.
- Integración en editores web: los offsets UTF-16 devueltos por el modelo permiten resaltar en el DOM los spans marcados como IA dentro de un editor colaborativo o una herramienta de corrección de estilo.
- Análisis de mezcla humana/IA en redacciones y equipos de contenido: la salida de proporción IA y máscara por token permite auditar si un texto combina secciones humanas y secciones sintéticas.
- Forense de texto en comunicación pública o análisis de procedencia: los campos `probability_ai`, `ai_mask` y `token_offsets` permiten montar flujos de auditoría sobre corpus históricos en chino y en inglés.
- Detección de contenido generado en foros de larga conversación (el dataset se apoya en Zhihu): clasificar respuestas largas recorriendo hasta 16 ventanas de 2.048 tokens con cobertura verificable.
- Análisis de texto de longitud media en pipelines de CI de contenido o QA editorial: invocar `predict.py` en un step de integración continua para bloquear publicaciones que superen un umbral definido por el equipo.

## Benchmarks y rendimiento

Los datos siguientes provienen de re-evaluaciones de desarrollo sobre la partición congelada Zhihu split 0 (19.797 ejemplos: 9.997 documentos de texto puro y 9.800 documentos mixtos A/B). El autor advierte explícitamente de que **no es un test ciego**: se empleó en desarrollos previos y en la selección del checkpoint, por lo que los valores no son garantías de generalización ni scores comparables a benchmarks públicos.

| Medida | Resultado |
|---|---|
| Recall IA en documento puro, umbral guardado 0,05 | 99,74 % |
| Tasa de falsos positivos en documento humano, umbral 0,05 | 8,08 % |
| Macro-F1 en documento puro, umbral 0,05 | 0,9582 |
| Recall IA / FPR humano con umbral común 0,5 | 99,38 % / 2,70 % |
| Macro-F1 por token, puro / mixto | 0,9677 / 0,8358 |
| Macro-F1 por segmento fuente en mixto | 0,6732 |
| IoU de tokens IA en mixto / F1 de frontera (±1 token) | 0,8271 / 0,1107 |

No se han publicado resultados en benchmarks públicos estándar como MMLU, HumanEval o GSM8K, ni comparaciones directas con otros detectores en la información disponible.

## Requisitos de hardware

- En FP32 y con 309 millones de parámetros, la huella en pesos ronda 1,2 GB; para inferencia en una sola secuencia de 2.048 tokens hay que añadir activaciones y memoria del tokenizador. Se han ejecutado comprobaciones en CPU con ONNX Runtime 1.20.1 sobre secuencias de hasta 2.048 tokens.
- Cabe en GPU de consumo como RTX 4090 (24 GB) con margen amplio en FP32 y FP16; en tarjetas de 8-12 GB (RTX 3060, RTX 4070) la ejecución es viable en FP32 para lotes pequeños y puede serlo para mayores con FP16 (no se han publicado medidas).
- En GPU de centro de datos (A100, H100) el modelo no representa carga alguna; el uso es razonable en CPU o en GPU de entrada.
- El ejemplo del repositorio está pensado para ejecutarse en CPU (`python predict.py --file example.txt --device cpu`), por lo que un despliegue en CPU es una opción práctica para volúmenes moderados.
- En cuanto a cuantización, el autor probó localmente INT8 dinámico (−26,7 % de tamaño) e INT4 bloque 128 (−86,0 %), pero no se publicaron checkpoints cuantizados; en el experimento en CPU el grafo INT4 fue más lento que FP32 para longitudes 512, 1.024 y 2.048.
- Frameworks de despliegue compatibles: la librería `transformers` y el `predict.py` empaquetado; exportación ONNX (probada para ONNX Runtime CPU y ONNX Runtime Web/WASM en un demo local no verificado en navegador). No se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput no están medidos ni publicados en el repositorio.

## Comparativa con modelos similares

No se han incluido en la información disponible resultados comparativos con otros detectores de texto IA. Los únicos antecedentes relacionados citados son el modelo base `convaiinnovations/laya-multilingual` (codificador de partida) y datasets de detección usados en el entrenamiento (C-HAT-240K y GPABench2). No se dispone de tablas de parámetros, contexto o rendimiento frente a alternativas públicas como roberta-base-openai-detector, detrás de librerías de detección comerciales o clasificadores específicos para chino, por lo que la comparativa cuantitativa se declara no disponible.

## Limitaciones y advertencias

- La evaluación publicada se hizo sobre la partición Zhihu split 0, que participó en desarrollos previos y en la selección del checkpoint; los valores son historia de desarrollo, no garantías de generalización.
- El modelo no ha sido evaluado de forma independiente en texto naturalmente mixto ni en otros dominios distintos de los del entrenamiento (Zhihu, OpenReview, C-HAT-240K, GPABench2, artículos).
- En el umbral guardado de 0,05 la tasa de falsos positivos sobre texto humano es material (8,08 % en split 0); el autor recomienda calibrar umbrales y costes de error sobre un conjunto independiente y representativo antes de usar en producción.
- La detección por segmento fuente en documentos mixtos tiene un macro-F1 de 0,6732, y la localización de fronteras por token es baja (F1 ±1 token de 0,1107): no conviene usar la máscara por token como prueba fina de autoría.
- La salida es una estimación, no una prueba de autoría; el propio autor lo señala explícitamente.
- El idioma oficial declarado en el Hub es solo chino (zh), aunque la model card lo presenta como detector chino/inglés; puede haber comportamiento menos fiable en inglés de otras variantes o mezclas con terceros idiomas.
- El límite de 16 ventanas de 2.048 tokens implica que entradas muy largas quedan parcialmente analizadas; los tokens fuera de cobertura devuelven `null` en la máscara y hay que consultar los metadatos de cobertura.
- La entrada vacía produce `ValueError`.
- Los datos de entrenamiento no se redistribuyen en el repositorio.
- Las rutas de ONNX y del demo en navegador son experimentales y no se publican en este Hub: el único camino soportado es el paquete Python.
- La licencia Apache 2.0 permite uso comercial sin restricción significativa, pero no existe aval de indemnización; conviene revisar los términos antes de integrarlo en productos sujetos a escrutinio regulatorio.
- Los sesgos por fuente (predominancia de Zhihu y GPABench2 en el conjunto de entrenamiento) pueden trasladarse a los resultados en dominios distintos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chengli-thu/laya-multilingual-zh-ai-detector
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Revisión fijada citada en la model card: `b465c1b1c349919a2030eaa34aede1746c31981b`
- Revisión upstream del modelo base: `e4e9ddf21a7b1903b7acffd8814ad4307bf63a67`
- Otros papers, blogs, repos y demos: no disponibles en la información proporcionada.
