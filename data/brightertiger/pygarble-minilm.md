# brightertiger/pygarble-minilm

## Resumen
pygarble-minilm es un clasificador binario multilingüe de texto basado en `microsoft/Multilingual-MiniLM-L12-H384` (MIT) que distingue texto con significado de "gibberish": pulsaciones aleatorias de teclado, cadenas de caracteres sin sentido, palabras desordenadas o texto dañado de forma irreconocible. Lo publica el autor `brightertiger` y forma parte de la librería `pygarble` (estrategia `neural`, disponible desde la versión 0.12.0 en Python 3.10-3.14), donde actúa como filtro previo para datos y entradas de usuario.

El modelo se distribuye en formato ONNX con cuantización dinámica int8 (93,8 MB) y ejecuta en CPU con ONNX Runtime sin depender de PyTorch. Usa el tokenizador SentencePiece de XLM-R con vocabulario podado a 214.546 piezas, procesa hasta 128 tokens por ventana y, en textos más largos, puntúa tres ventanas (inicio, centro y final) y promedia las probabilidades. La salida es una probabilidad calibrada de gibberish con umbral por defecto de 0,5.

Su relevancia práctica es acotada pero clara: es un filtro ligero y multilingüe (116 idiomas en entrenamiento) para pipelines de datos y validación de entradas antes de llegar a un LLM, con métricas publicadas sobre conjuntos externos no vistos durante el desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MiniLM de 6 capas, hidden size 384 (derivada de `microsoft/Multilingual-MiniLM-L12-H384` de 12 capas mediante destilación por soft labels) |
| Parametros totales | No disponible (el repo ocupa 0,1 GB; el archivo `model.onnx` pesa 93,8 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens por ventana; textos más largos se puntúan en 3 ventanas (inicio, centro, final) y se promedian |
| Tipos de cuantizacion | int8 dinámica (ONGX Runtime) |
| Idiomas soportados | 116 idiomas en el corpus de entrenamiento; 24 idiomas "core" con cobertura equilibrada (inglés 34 %, y 23 idiomas entre 1,4 % y 2,4 % cada uno: español, francés, alemán, portugués, italiano, neerlandés, ruso, ucraniano, polaco, turco, árabe, persa, hebreo, hindi, bengalí, tamil, urdu, chino, japonés, coreano, tailandés, vietnamita, indonesio) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), más `tokenizer.json` y `pygarble_neural.json` (etiquetas, ids de tokens especiales, temperatura de calibración y registro de entrenamiento) |

## Arquitectura y entrenamiento
El modelo parte de `microsoft/Multilingual-MiniLM-L12-H384` (MIT) y se entrena en dos fases: la fase 1 ajusta las 12 capas completas durante 14.000 pasos con batch 256; la fase 2 entrena las 6 primeras capas, inicializadas desde la fase 1, contra las soft labels de la fase 1 mezcladas con las etiquetas duras, durante 8.500 pasos. En validación, el modelo de 6 capas iguala al de 12 (F1 0,985 en ambos). La salida se calibra con una temperatura almacenada en `pygarble_neural.json`.

El conjunto de texto limpio tiene 4,65 millones de filas de 83 fuentes públicas en 116 idiomas, con texto informal, enunciados cortos, nombres, códigos de producto, enlaces, código y texto romanizado (Hinglish, pinyin y otras lenguas romanizadas del sur de Asia). Las licencias de las fuentes son CC BY-SA, CC BY, CC0, Apache-2.0, ODC-By y MIT. El gibberish es un 82 % generado por escritura e idioma (pulsaciones en teclados nativos, caracteres aleatorios, palabras desordenadas, texto Markov de bajo orden y mojibake intenso) y un 18 % real: texto dañado por OCR de ICDAR 2019 post-OCR (solo subcorpus CC BY y CC BY-SA), PleIAs/Post-OCR-Correction (CC0), etiquetas de dominio generadas por malware (CC BY 2.0) e inserciones basura de PAN-WVC-11 (CC BY 4.0). La política de etiquetado considera limpio todo texto escrito con intención de significar algo (jerga, erratas, alargamientos, risas, nombres, códigos, enlaces, texto legible con algo de basura o mojibake), incluidos UUID, hashes hexadecimales o blobs base64 aislados; solo es gibberish el texto sin significado recuperable en la mayor parte de su longitud.

## Capacidades
- Clasificación binaria de texto: texto limpio frente a gibberish, con probabilidad calibrada (`predict_proba`) y umbral configurable (por defecto 0,5).
- Detección de pulsaciones de teclado, cadenas aleatorias, palabras desordenadas, texto Markov de bajo orden y mojibake intenso.
- Detección de errores de codificación y mojibake en datos raspados.
- Soporte multilingüe en 116 idiomas, con buen rendimiento declarado en los 24 idiomas core (incluidos scripts no latinos: hindi, chino, árabe, entre otros).
- Procesamiento de textos largos mediante ventanas solapadas (inicio, centro, final) con promedio de puntuaciones.
- Ejecución en CPU con ONNX Runtime sin PyTorch; descarga y caché automática desde la librería `pygarble`.
- No dispone de generación de texto, razonamiento, tool calling, agentes, visión ni audio: es un clasificador, no un modelo generativo.

## Casos de uso
- Limpieza de datasets tabulares: eliminar filas con respuestas basura en DataFrames de pandas antes de entrenar o analizar; el tutorial oficial cubre exactamente este flujo y el modelo puntúa cada celda con probabilidad calibrada.
- Validación de entrada de usuario antes de un LLM: rechazar entradas sin sentido en un endpoint de chat o formulario para ahorrar tokens y evitar respuestas degradadas, con umbral ajustable según la tasa de falsos positivos tolerada.
- Detección de mojibake y errores de codificación en datos raspados: identificar cadenas corruptas por problemas de codificación antes de indexarlas o almacenarlas.
- Moderación de formularios y encuestas: filtrar respuestas de texto libre generadas por bots o relleno aleatorio en encuestas multilingües.
- Enriquecimiento de pipelines de datos web: marcar automáticamente registros sospechosos en corpus scrapeados multilingües y derivarlos a revisión humana.
- Preprocesado de corpus para entrenamiento: aplicar el filtro como paso de calidad en la construcción de datasets en 116 idiomas, con coste de CPU bajo y sin GPU.
- Clasificación por lotes en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU, es viable en contenedores pequeños, funciones serverless o máquinas de desarrollo.

## Benchmarks y rendimiento
Resultados declarados por el autor para este bundle int8 evaluado a través del paquete `pygarble`, un texto cada vez y con el umbral por defecto. Los dos conjuntos públicos no se usaron en entrenamiento, selección, calibración ni umbrales; se eliminaron 477 filas de fuentes reales que coincidían con filas de los benchmarks. No se filtró el gibberish generado en esta ejecución: en 3 millones de sorteos de los generadores, 182 de las 3.513 filas del conjunto de Kaggle (mediana de 6 caracteres, como `asfg`) coinciden por azar; sin esas 182 filas, la captura en Kaggle es 0,942 (0,885 en las 182).

| Dataset | Idioma | Precision | Recall | Tasa de falsos positivos |
|---|---|---:|---:|---:|
| Kaggle `johnwdata/gibberish-text-classification` (3.513 respuestas basura de encuesta, solo positivos) | Inglés | no disponible | 0,939 | no disponible |
| `Sowmya15/gibberish_multilingual` (cadenas aleatorias frente a tuits) | Inglés | 0,992 | 0,991 | 0,006 |
| | Alemán | 0,996 | 0,994 | 0,003 |
| | Español | 0,998 | 0,993 | 0,001 |
| | Francés | 0,983 | 0,994 | 0,014 |
| | Hindi | 1,000 | 0,989 | 0,000 |
| | Chino | 0,990 | 1,000 | 0,008 |
| | Árabe | 0,973 | 0,992 | 0,021 |

Conjunto de validación retenido (20.000 filas de la distribución de entrenamiento): precisión 0,988, recall 0,984, tasa de falsos positivos 0,012. Por tipo de texto limpio, la tasa de falsos positivos es: informal 0,001; otros idiomas 0,007; prosa 0,012; enunciados cortos 0,013; casos difíciles (nombres, códigos, enlaces, código) 0,039. La model card menciona además un desglose por idioma core que queda truncado en la información disponible.

## Requisitos de hardware
- VRAM: no requiere GPU; el archivo ONNX int8 ocupa 93,8 MB y la inferencia se ejecuta en CPU con ONNX Runtime (la RAM necesaria no está especificada, pero el bundle completo del repo es de 0,1 GB).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU es opcional.
- Cabe en cualquier equipo: portátiles, contenedores, funciones serverless y máquinas de desarrollo sin acelerador.
- Opciones de despliegue: ONNX Runtime (vía `pip install "pygarble[neural]"`), integración en pipelines Python; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador ONNX de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de comparativas publicadas con modelos alternativos de detección de gibberish en la información proporcionada. Como referencia estructural, el modelo base `microsoft/Multilingual-MiniLM-L12-H384` es un encoder multilingüe de 12 capas y hidden size 384 con licencia MIT, del que este modelo deriva una versión de 6 capas cuantizada a int8; no se han encontrado datos de rendimiento de otros clasificadores comparables en la información disponible.

## Limitaciones y advertencias
- El gibberish real de entrenamiento es escaso: no se encontró basura tecleada real en scripts no latinos, por lo que la detección en esos casos depende principalmente de gibberish generado sintéticamente.
- Riesgo de falsos positivos en casos difíciles: nombres, códigos, enlaces y código fuente tienen una tasa de falsos positivos del 3,9 % en validación, muy superior a la de prosa (1,2 %) o texto informal (0,1 %).
- Los textos largos se evalúan en solo tres ventanas (inicio, centro, final); el contenido intermedio entre ventanas no se puntúa.
- La política de etiquetado trata como limpios los UUID, hashes hexadecimales y blobs base64 aislados; si el caso de uso necesita marcarlos como basura, el modelo no lo hará por defecto.
- En el conjunto de Kaggle, 182 filas cortas generadas coinciden por azar con los generadores de entrenamiento; la captura reportada sin esas filas es 0,942 frente a 0,939 con ellas.
- El desglose de falsos positivos por idioma core está truncado en la información disponible.
- Licencia MIT: permite uso comercial con atribución; las licencias de los datos de entrenamiento (CC BY-SA, CC BY, CC0, Apache-2.0, ODC-By, MIT) deben revisarse si se redistribuyen derivados.
- Es un clasificador de una sola tarea: no genera texto ni razona; no debe usarse como filtro único de seguridad en producción sin validación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/brightertiger/pygarble-minilm
- Repositorio pygarble: https://github.com/brightertiger/pygarble
- Tutorial: eliminar filas de gibberish en pandas: https://brightertiger.github.io/pygarble/remove-gibberish-rows-pandas.html
- Notebook del tutorial anterior: https://colab.research.google.com/github/brightertiger/pygarble/blob/main/examples/notebooks/remove-gibberish-rows-pandas.ipynb
- Tutorial: rechazar entrada de usuario antes de un LLM: https://brightertiger.github.io/pygarble/validate-user-input-before-llm-gibberish.html
- Notebook del tutorial anterior: https://colab.research.google.com/github/brightertiger/pygarble/blob/main/examples/notebooks/validate-user-input-before-llm-gibberish.ipynb
- Tutorial: encontrar mojibake y errores de codificación: https://brightertiger.github.io/pygarble/find-mojibake-encoding-errors-python.html
- Notebook del tutorial anterior: https://colab.research.google.com/github/brightertiger/pygarble/blob/main/examples/notebooks/find-mojibake-encoding-errors-python.ipynb
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Dataset de evaluación: https://huggingface.co/datasets/johnwdata/gibberish-text-classification
- Dataset de evaluación: https://huggingface.co/datasets/Sowmya15/gibberish_multilingual
