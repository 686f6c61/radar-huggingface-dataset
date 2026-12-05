# brightertiger/pygarble-minilm

## Resumen

pygarble-minilm es un clasificador de texto multilingue disenado especificamente para distinguir texto con significado de texto basura (gibberish): pulsaciones aleatorias de teclado, cadenas de caracteres sin sentido, palabras desordenadas o texto danado hasta resultar ilegible. Lo desarrolla el autor independiente brightertiger y constituye el motor de la estrategia opcional `neural` de la libreria pygarble, ejecutandose en CPU mediante ONNX Runtime sin necesidad de PyTorch.

El modelo parte de `microsoft/Multilingual-MiniLM-L12-H384` y se ha destilado a 6 capas con cuantizacion dinamica int8, manteniendo un rendimiento equivalente al modelo de 12 capas en el conjunto de validacion (F1 0.985 en ambos). Emplea el tokenizador SentencePiece de XLM-R con un vocabulario podado a 214.546 piezas y acepta entradas de hasta 128 piezas, promediando tres ventanas (inicio, medio, final) para textos mas largos.

Su relevancia practica reside en la limpieza de corpus y pipelines de datos: permite filtrar respuestas de encuestas, comentarios, extracciones OCR o inserciones de vandalismo antes de que contaminen un dataset de entrenamiento o un sistema de analitica. Con un coste de 1,6 ms por texto corto en un Apple M2 y unos 108 MB de descarga, es una pieza ligera y desplegable en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM (encoder), 6 capas, hidden size 384, derivado de Multilingual-MiniLM-L12-H384 |
| Parametros totales | no disponible (repo de 0,1 GB; `model.onnx` de 93,8 MB con cuantizacion int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 piezas por ventana; textos mas largos se puntuan en tres ventanas (inicio, medio, final) y se promedian |
| Tipos de cuantizacion | int8 dinamica (unico formato publicado en el repo) |
| Idiomas soportados | 116 idiomas en entrenamiento; 24 idiomas nucleo con cuota significativa (ingles 34 %, y 23 idiomas adicionales entre 1,4 % y 2,4 % cada uno) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), tokenizador en `tokenizer.json`, metadatos en `pygarble_neural.json` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer MiniLM de 6 capas con hidden size 384, obtenido por destilacion en dos etapas desde `microsoft/Multilingual-MiniLM-L12-H384`. La etapa 1 ajusta las 12 capas completas durante 14.000 pasos con batch 256; la etapa 2 entrena solo las 6 primeras capas, inicializadas desde la etapa 1, contra las etiquetas suaves de la etapa 1 mezcladas con las etiquetas duras, durante 8.500 pasos. El resultado se cuantiza dinamicamente a int8 para su despliegue en ONNX Runtime.

Los datos de entrenamiento combinan 4,65 millones de filas de texto limpio procedentes de 83 fuentes publicas en 116 idiomas (licencias CC BY-SA, CC BY, CC0, Apache-2.0, ODC-By y MIT), incluyendo texto informal, enunciados cortos, nombres, codigos de producto, enlaces, codigo y texto romanizado (hinglish, pinyin y otras lenguas romanizadas del sur de Asia). El conjunto de gibberish es un 82 % generado por script e idioma (pulsaciones en teclados nativos, caracteres aleatorios, palabras desordenadas, texto Markov de bajo orden, mojibake severo) y un 18 % real: texto danado por OCR de ICDAR 2019 post-OCR y PleIAs/Post-OCR-Correction, etiquetas de dominio generadas por malware y inserciones basura del corpus PAN-WVC-11 de vandalismo en Wikipedia. La politica de etiquetado considera limpio cualquier texto escrito con intencion significativa (incluidos argot, erratas, alargamientos, risas, nombres, codigos y enlaces) y gibberish el texto sin significado recuperable en la mayor parte de su longitud. La salida es una probabilidad calibrada de gibberish con umbral de decision por defecto en 0,5.

## Capacidades

- Clasificacion binaria de texto: distingue texto con significado de gibberish (pulsaciones de teclado, cadenas aleatorias, palabras desordenadas, mojibake severo).
- Deteccion multilingue en 116 idiomas, con cobertura solida en 24 idiomas nucleo (espanol, frances, aleman, portugues, italiano, neerlandes, ruso, ucraniano, polaco, turco, arabe, persa, hebreo, hindi, bengali, tamil, urdu, chino, japones, coreano, tailandes, vietnamita, indonesio e ingles).
- Manejo de texto romanizado (hinglish, pinyin y otras lenguas romanizadas del sur de Asia).
- Salida de probabilidad calibrada (`predict_proba`) ademas de la decision binaria (`predict`).
- Procesamiento de textos largos mediante ventanas deslizantes con promedio de puntuaciones.
- Ejecucion en CPU con ONNX Runtime, sin dependencia de PyTorch.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Limpieza de corpus de entrenamiento: filtrar filas basura antes de incorporarlas a un dataset de preentrenamiento o fine-tuning, usando `predict_proba` para descartar textos con alta probabilidad de gibberish y evitar que contaminen el modelo final.
- Moderacion de formularios y encuestas: detectar respuestas de texto libre sin sentido (tipo "asdfgh qwerty") en encuestas, formularios de contacto o registros, descartandolas automaticamente antes de procesarlas.
- Control de calidad de OCR: marcar paginas o fragmentos extraidos por OCR que han quedado ilegibles, como demuestra su uso sobre `tssandor/pdf-text-quality-bench` (precision 1,00, recall 0,77 en 287 extractos en 12 idiomas), para activar revision manual.
- Deteccion de vandalismo en wikis y plataformas colaborativas: identificar inserciones de texto sin sentido en articulos editables, con precision 0,86 y tasa de falsos positivos de 0,005 sobre inserciones regulares segun los resultados en PAN-WVC-10.
- Filtrado de comentarios y resenas en produccion: integrar el modelo en un pipeline de ingestion de comentarios de usuarios para separar spam de teclado o texto corrupto del feedback genuino, con latencias de milisegundos por texto.
- Normalizacion de datos tabulares con campos de texto libre: limpiar columnas de nombres, direcciones o notas donde se cuelan cadenas aleatorias, aprovechando que el modelo clasifica como limpios nombres, codigos de producto y enlaces validos.
- Preprocesamiento en pipelines de NLP multilingue: descartar entradas ilegibles antes de pasarlas a un modelo mayor de traduccion, resumen o analisis de sentimiento, reduciendo coste y ruido en la etapa posterior.

## Benchmarks y rendimiento

Resultados del bundle int8 evaluado a traves del paquete pygarble, un texto cada vez, con el umbral de decision por defecto.

| Dataset | Idioma | Precision | Recall | Tasa de falsos positivos |
|---|---|---:|---:|---:|
| Kaggle `johnwdata/gibberish-text-classification` (3.513 respuestas basura, solo positivos) | Ingles | no disponible | 0,939 | no disponible |
| `Sowmya15/gibberish_multilingual` | Ingles | 0,992 | 0,991 | 0,006 |
| `Sowmya15/gibberish_multilingual` | Aleman | 0,996 | 0,994 | 0,003 |
| `Sowmya15/gibberish_multilingual` | Espanol | 0,998 | 0,993 | 0,001 |
| `Sowmya15/gibberish_multilingual` | Frances | 0,983 | 0,994 | 0,014 |
| `Sowmya15/gibberish_multilingual` | Hindi | 1,000 | 0,989 | 0,000 |
| `Sowmya15/gibberish_multilingual` | Chino | 0,990 | 1,000 | 0,008 |
| `Sowmya15/gibberish_multilingual` | Arabe | 0,973 | 0,992 | 0,021 |

Validacion retenida (20.000 filas de la distribucion de entrenamiento): precision 0,988, recall 0,984, tasa de falsos positivos 0,012. Por tipo de texto limpio: informal 0,001; otras lenguas 0,007; prosa 0,012; enunciados cortos 0,013; casos dificiles (nombres, codigos, enlaces, codigo) 0,039. Por idioma nucleo la tasa de falsos positivos se situa entre 0,000 y 0,030.

Conjuntos reales retenidos fuera del entrenamiento:

| Conjunto | Precision | Recall | Tasa de falsos positivos |
|---|---:|---:|---:|
| `tssandor/pdf-text-quality-bench` (287 extractos PDF/OCR en 12 idiomas) | 1,00 | 0,77 | no disponible |
| PAN-WVC-10 (inserciones sin palabra de diccionario) | 0,86 | 0,44 | 0,005 (sobre 2.978 inserciones regulares) |

Coste: 1,6 ms por texto corto en un Apple M2 con un hilo; mediana de 5,9 ms en las filas de validacion en una CPU de servidor con un hilo. Descarga de aproximadamente 108 MB.

## Requisitos de hardware

- Inferencia exclusivamente en CPU mediante ONNX Runtime; no requiere GPU.
- VRAM estimada: no aplica; memoria RAM del orden de unos cientos de MB al cargar el modelo int8 de 93,8 MB.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. Cualquier GPU puede ejecutarlo via ONNX Runtime pero no aporta ventaja significativa.
- Cabe en cualquier equipo consumer, incluidos portatiles modestos y dispositivos de borde, dado su tamano y su coste de 1,6 ms por texto corto en un Apple M2.
- Opciones de despliegue: ONNX Runtime (via el paquete `pygarble` con extra `neural`), o directamente cargando `model.onnx` y `tokenizer.json` con las herramientas ONNX habituales. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Throughput estimado: no disponible de forma agregada; como referencia, 1,6 ms por texto corto en un Apple M2 con un hilo y mediana de 5,9 ms en CPU de servidor.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos directamente comparables en la informacion proporcionada. Como referencia estructural, el modelo base `microsoft/Multilingual-MiniLM-L12-H384` (12 capas, licencia MIT) es el punto de partida del que se destila este clasificador; el autor reporta que la version de 6 capas iguala al de 12 capas en F1 (0,985 en ambos) en el conjunto de validacion.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pygarble-minilm | no disponible (6 capas, hidden 384, int8) | 128 piezas por ventana | Clasificacion gibberish/texto | MIT | Hugging Face, ONNX |
| microsoft/Multilingual-MiniLM-L12-H384 | no disponible (12 capas, hidden 384) | no disponible | Encoder multilingue generico | MIT | Hugging Face |
| Alternativas especificas de deteccion de gibberish | no disponible | no disponible | Clasificacion gibberish | no disponible | no disponible |

## Limitaciones y advertencias

- Tokens muy cortos pueden caer en cualquier lado del umbral: `idk`, `nope` y `soooo` puntuan justo por encima de 0,5, por lo que la decision en cadenas minimas es inestable.
- El gibberish real publico es escaso: no se encontraron muestras reales de basura tecleada en escrituras no latinas, lo que puede reducir la robustez en esos casos.
- En el conjunto de vandalismo PAN-WVC-10 el recall sobre inserciones sin palabra de diccionario es del 44 %, aunque la etiqueta heuristica incluye nombres y argol, por lo que subestima el recall real sobre pulsaciones de teclado genuinas.
- En `tssandor/pdf-text-quality-bench` el recall es de 0,77, de modo que aproximadamente una de cada cuatro extracciones OCR danadas podria pasar el filtro.
- Riesgo de falsos positivos en casos dificiles (nombres, codigos, enlaces, codigo): tasa de 0,039 en validacion, superior a la de prosa o texto informal.
- El modelo solo clasifica; no genera texto ni ofrece explicaciones, por lo que su integracion requiere un pipeline externo que gestione la decision.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las licencias de las fuentes de datos de entrenamiento (CC BY-SA, CC BY, CC0, Apache-2.0, ODC-By y MIT) si se redistribuye el modelo.
- La estrategia `neural` de pygarble esta en la rama `main` y llegara en la primera release posterior a 0.11.0; hasta entonces es necesario instalar desde el codigo fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brightertiger/pygarble-minilm
- Repositorio pygarble: https://github.com/brightertiger/pygarble
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Benchmark PDF/OCR: https://huggingface.co/datasets/tssandor/pdf-text-quality-bench
- Dataset Kaggle de referencia: https://www.kaggle.com/datasets/johnwdata/gibberish-text-classification
- Dataset multilingue de referencia: https://huggingface.co/datasets/Sowmya15/gibberish_multilingual
- Corpus de correccion post-OCR: https://huggingface.co/datasets/PleIAs/Post-OCR-Correction
