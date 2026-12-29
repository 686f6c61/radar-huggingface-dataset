# loay/pg-ocr-arabic-v1

## Resumen

PG-OCR Arabic v1 es un modelo de OCR de documentos en arabe desarrollado por el usuario loay como parte de la familia Pretty Good OCR (PG-OCR). A diferencia de los enfoques basados en modelos de lenguaje de vision de gran tamano, esta pensado para ejecutarse integramente en CPU mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch. Su objetivo son libros impresos, escaneos de archivo y documentos estructurados con texto en arabe, incluyendo direccion derecha-izquierda, columnas multiples, notas al pie y tablas HTML.

El modelo tiene aproximadamente 18 millones de parametros y se distribuye en dos precisiones: una variante INT8 de 21,54 MB y una variante FP16 de 34,25 MB, con un vocabulario de 338 clases y entrada de ancho dinamico de hasta 2048 px. Declara un CER mediano relativo del 1,86 % en un conjunto de evaluacion propio de 50 paginas, con un tiempo de inferencia de unos 2,4 a 2,8 segundos por pagina en 4 hilos de CPU.

Su relevancia actual estaria en la digitalizacion de archivo y la recuperacion documental de bajo coste: permite procesar paginas arabes en maquina local sin GPU, y ademas emite indicadores de calidad de pagina para derivar casos dificiles o manuscritos a un VLM mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor solo indica arquitectura ONNX de inferencia con vocabulario de 338 clases; no se especifica si es CNN, transformer o hibrida) |
| Parametros totales | Aproximadamente 18 millones |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (modelo de imagen a texto; entrada de linea con ancho dinamico de hasta 2048 px y H=80) |
| Tipos de cuantizacion | INT8 (recomendada por defecto) y FP16 |
| Idiomas soportados | Arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), mas `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El autor no detalla la arquitectura interna: la model card solo describe un modelo de inferencia pura en ONNX con 338 clases de caracteres, linea de procesamiento CTC, entrada de 80 px de alto y ancho dinamico de hasta 2048 px, y alrededor de 18 millones de parametros. No se especifica si la red es convolucional, transformer o hibrida, ni si existe un modulo de atencion o de memoria recurrente.

Tampoco se documentan el numero de tokens, la composicion del dataset de entrenamiento ni si se aplico RLHF, DPO o algun proceso de alineamiento. La idea tecnica relevante no es una innovacion de arquitectura sino de empaquetado y operacion: la pareja `PG-OCR Arabic v1` mas `pg-ocr-shared-v1` (v2.0.0) cubre deteccion de lineas, segmentacion de layout, reconstruccion de orden de lectura, extraccion de tablas HTML y formulas LaTeX, y tambien emite indicadores de calidad de pagina (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en unos 7 ms por pagina para enrutar paginas complejas a un VLM.

## Capacidades

- OCR de texto impreso en arabe con salida en orden de lectura logico derecha-izquierda.
- Deteccion de lineas y segmentacion de layout mediante `loay/pg-ocr-shared-v1`, con soporte de prosa en columnas multiples, pareados de poesia y notas al pie.
- Extraccion de tablas RTL como HTML y de formulas matematicas en LaTeX al usar el runtime compartido.
- Indicadores ligeros de calidad de pagina (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) para enrutado automatico entre CPU y VLM.
- Inferencia pura en CPU con ONNX Runtime, sin dependencias de CUDA ni PyTorch.
- Salida de caracteres a traves de CTC con vocabulario de 338 clases.
- No se anuncia soporte de tool calling ni de agentes, al no ser un modelo de lenguaje conversacional.

## Casos de uso

- Digitalizacion de fondo de archivo: procesar miles de paginas de libros impresos en arabe en servidores sin GPU, aprovechando el modelo INT8 y la latencia de 2,4 a 2,8 segundos por pagina con 4 hilos de CPU.
- Preseleccion y filtrado de lotes: el enrutador de indicadores permite descartar en unos 7 ms las paginas en blanco (`no_text`) y derivar a un VLM las paginas manuscritas o de layout extremadamente complejo.
- Extraccion de tablas para bases de datos documentales: la combinacion con el runtime compartido ofrece salida HTML de tablas RTL, con TEDS declarado del 43,1 % en Misraj-DocOCR y hasta 64,0 % / 81,2 % en el conjunto de evaluacion propio de 50 paginas.
- Recuperacion documental y busqueda en corpus arabes: convertir escaneos a texto con CER mediano bajo (1,86 % en el conjunto de evaluacion de 50 paginas; 3,73 % en el de 462) para indexar y permitir busqueda full-text.
- Procesamiento en bordes o portatil: al pesor 21,54 MB en INT8, cabe en portatiles modestos y entornos aislados para consultas puntuales sin conexion.
- Digitalizacion editorial de poesia y textos literarios: el soporte de pareados de poesia y notas al pie encaja con la reproduccion editorial de volumenes clasicos.
- Control de calidad en pipelines de digitalizacion: comparar el CER mediano por pagina y revisar manualmente las paginas cuyos indicadores no sean limpios, reduciendo el coste de revision humana.
- Integracion en lineas de documento escaneado con tablas: extraer las tablas como HTML y luego procesarlas con scripts posteriores para imputar registros estructurados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `Misraj/Misraj-DocOCR` (400 paginas, usando el script `nuqta_score.py` sin modificar):

| Metrica | Valor |
|---|---|
| Baseer CER | 15,9 % |
| Plain Exact-Letter CER | 13,5 % |
| Plain Median CER | 5,2 % |
| chrF | 86,18 |
| TEDS (tablas) | 43,1 |
| MARS | 64,64 |
| Token-Multiset F1 | 86,95 % |

Estos valores corresponden al conjunto del modelo con `pg-ocr-shared-v1` v2.0.0 y no estan verificados externamente (marca `verified: false` en el model-index).

El autor ademas publica resultados en dos conjuntos propios:

| Benchmark | Modelo | Mediana Rel CER | CER medio | CER estricto mediano | TEDS / datos |
|---|---|---|---|---|---|
| Arabic Eval50 (n=50) | PG-OCR Arabic v1 (INT8, CPU) | 1,86 % | 11,10 % | 3,84 % | 64,0 % / 81,2 % direction-invariant, 2,75 s/pagina |
| Arabic Eval50 (n=50) | PG-OCR Multilingual v1 (INT8, CPU) | 2,99 % | 10,91 % | 4,46 % | 64,2 % TEDS, 0,0 % de bucles |
| Arabic Eval50 (n=50) | LightOnOCR-3-0.8B (VLM en GPU) | 5,33 % | 20,01 % | 7,98 % | 80,3 % TEDS, 2,0 % de bucles, 19,8 s/pagina |
| Arabic Eval50 (n=50) | kraken-ppocrv6-medium (CPU) | 17,35 % | 27,58 % | No disponible | 48,1 s/pagina en CPU |
| Arabic Eval462 (n=462) | PG-OCR Arabic v1 (INT8, CPU) | 3,73 % | 12,91 % | 5,72 % | 53,5 % / 65,2 % direction-invariant, 2,35 s/pagina |

En escaneos de archivo arabe en `ocr-tests`, el autor declara un CER medio del 2,82 % con 0,0 % de bucles de repeticion. La tabla comparativa publica para Misraj-DocOCR en la model card esta cortada en la informacion proporcionada, por lo que solo se recoge la primera fila visible de ese fragmento (Arabic-OCR-LightOnOCR-3-0.8B, 853 M, en GPU: Baseer CER 11,77 %, chrF 90,93, TEDS 57,04, MARS 73,98, Plain Exact-Letter CER 9,34 %, Plain Median CER 3,27 %, Token-Multiset F1 91,10 %).

## Requisitos de hardware

- VRAM: no requerida; es un modelo de CPU con ONNX Runtime.
- Tamano en disco: 21,54 MB (INT8) o 34,25 MB (FP16), mas los ficheros `vocab.json` y `config.json`.
- CPU: recomendado un procesador con al menos 4 hilos para el rendimiento anunciado de 2,4 a 2,8 segundos por pagina.
- GPU: no necesita; el autor no publica resultados en GPU.
- Despliegue: ONNX Runtime; compatible con entornos locales, contenedores y despliegue en CPU. Para layout, tablas y formulas, hay que instalar ademas `loay/pg-ocr-shared-v1`.
- Latencia y rendimiento: ~2,75 s por pagina en Eval50 y ~2,35 s por pagina en Eval462 con 4 hilos; ~7 ms de enrutado por pagina. El throughput exacto no esta publicado.

## Comparativa con modelos similares

| Modelo | Tipo y hardware | Parametros / tamano | Mediana Rel CER (Eval50) | CER medio (Eval50) | Tasa de bucles | Latencia mediana | Licencia |
|---|---|---|---|---|---|---|---|
| PG-OCR Arabic v1 | ONNX CPU | ~18 M, 21,5 MB INT8 | 1,86 % | 11,10 % | 0,0 % | 2,75 s/pagina | Apache 2.0 |
| PG-OCR Multilingual v1 | ONNX CPU | ~47 M, 51,5 MB | 2,99 % | 10,91 % | 0,0 % | 8,7 s/pagina | No disponible en la informacion proporcionada |
| LightOnOCR-3-0.8B | VLM en GPU | 0,85 B | 5,33 % | 20,01 % | 2,0 % | 19,8 s/pagina | No disponible en la informacion proporcionada |
| kraken-ppocrv6-medium | CPU | 15,9 M | 17,35 % | 27,58 % | 0,0 % | 48,1 s/pagina | No disponible en la informacion proporcionada |
| Arabic-OCR-LightOnOCR-3-0.8B | VLM en GPU | 853 M | No disponible (3,27 % Plain Median CER en Misraj-DocOCR) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo solo cubre arabe; no hay capacidades multilingues declaradas.
- Todos los resultados de evaluacion estan marcados como no verificados externamente (`verified: false`) y fueron reportados por el autor, que tambien es quien publica sus propios conjuntos de evaluacion (Eval50, Eval462, `ocr-tests`).
- El CER medio es bastante superior al mediano (11,10 % frente a 1,86 % en Eval50, y 12,91 % frente a 3,73 % en Eval462), lo que indica paginas con errores concentrados que pueden afectar la fiabilidad en lotes amplios.
- El TEDS de tablas en Misraj-DocOCR es del 43,1 %, bajo; no es un modelo adecuado para extraccion de tablas complejas sin revision.
- En paginas manuscritas o de layout muy dificil el modelo no es la opcion principal: el autor recomienda enrutar esos casos a un VLM.
- Las cifras de superioridad frente a LightOnOCR-3-0.8B en CER se obtienen en CPU y en el conjunto propio, mientras que el VLM obtiene mejor TEDS (80,3 %) y chrF; el modelo no domina todas las metricas.
- No se documentan sesgos en la model card; habria que asumir los sesgos propios de los datos de archivo e impresion usados para entrenar.
- La arquitectura interna no esta publicada, lo que limita la capacidad de auditar o reentrenar el modelo.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar la cobertura de dominios (tipografias, calidad de escaneo, epocas).
- La licencia Apache 2.0 permite uso comercial, pero los datos de evaluacion y los pesos de los modelos comparados en la tabla pueden tener licencias distintas, no detalladas en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-arabic-v1
- Runtime compartido pg-ocr-shared-v1: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue PG-OCR Multilingual v1: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset de evaluacion Misraj/Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Script de evaluacion nuqta-ocr: https://github.com/SalahAlHaismawi/nuqta-ocr/blob/main/benchmarks/score.py
- Arabic-OCR-LightOnOCR-3-0.8B (comparativa): https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B
- Arabic-OCR-Nemotron-3.5-Parse (comparativa): https://huggingface.co/loay/Arabic-OCR-Nemotron-3.5-Parse
