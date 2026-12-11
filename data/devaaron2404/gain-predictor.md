# DevAaron2404/gain-predictor

## Resumen

Gain predictor es un modelo auxiliar de enrutamiento desarrollado por DevAaron2404 que predice, a partir únicamente del texto fuente, cuánto mejora un LLM pesado (Qwen3-4B) la cobertura de contenido clave de un resumen frente a un LLM ligero (Qwen3-0.6B). No genera resúmenes: su función es estimar la ganancia esperada antes de ejecutar ninguno de los dos modelos, de modo que un router pueda decidir si merece la pena el coste energético y computacional del modelo grande.

Técnicamente es un grafo ONNX que envuelve el encoder sentence-transformers/all-MiniLM-L6-v2 (un transformer de 6 capas y unos 22 millones de parámetros) seguido de dos regresiones ridge: una para estimar la ganancia y otra para estimar la magnitud de su error. Sobre esas salidas se aplica predicción conformal normalizada para producir intervalos al 90 % y una probabilidad de que la ganancia supere el umbral de ruido.

Es relevante en el contexto de la optimización de costes en pipelines de sumarización: permite un enrutamiento selectivo entre modelos ligeros y pesados. Su alcance es limitado: solo inglés, textos de hasta 1.717 palabras, licencia no comercial y una capacidad predictiva cuyo valor principal procede del tipo de texto más que del contenido concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (MiniLM-L6) + regresión ridge doble + predicción conformal normalizada, exportado a ONNX |
| Parametros totales | Aproximadamente 22 millones (MiniLM-L6-v2) más los coeficientes de las regresiones ridge |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada (truncado); límite de 1.717 palabras en el texto fuente |
| Tipos de cuantizacion | No disponible (se distribuye como grafo ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés |
| Licencia | CC BY-NC-SA 4.0 (solo uso no comercial) |
| Formato de pesos | ONNX (model.onnx) + tokenizer.json |
| Tamaño del repositorio | 0,5 GB |
| Salidas | gain, gain_low, gain_high, real_gain_probability, familiarity |
| Umbral de ruido | 0,52 puntos (escala 1-5) |
| Umbral de familiaridad | 0,33 (similitud coseno) |
| Cobertura del intervalo | 90 % nominal |

## Arquitectura y entrenamiento

El modelo es un pipeline en un único grafo ONNX. La entrada son los tokens de un texto (truncados a 256) procesados por MiniLM-L6-v2, que produce una representación vectorial. Sobre ella actúa una regresión ridge que estima la ganancia esperada en puntos de cobertura del juez (escala 1-5) y una segunda regresión ridge que modela la desviación típica del error. Con ambas se construye un intervalo conformal normalizado al 90 % y una probabilidad de que la ganancia real supere el umbral de ruido de 0,52. Adicionalmente se calcula la similitud coseno al texto de entrenamiento más cercano como medida de familiaridad.

Las etiquetas se generaron con un juez local (Gemma 4 26B-A4B) que puntúa la cobertura del contenido clave de 16 resúmenes muestreados por texto, y la etiqueta final es la diferencia de cobertura media entre Qwen3-4B y Qwen3-0.6B. El conjunto de entrenamiento contiene 1.681 textos en inglés de nueve dominios: 500 noticias de CNN/DailyMail y 150 de cada uno de XSum, DialogSum, BillSum, TL;DR de Reddit, MeetingBank, BIGPATENT y notas clínicas aumentadas, más 131 capítulos de BookSum. La evaluación se realizó con validación cruzada de 5 folds repetida 10 veces y un conjunto de test retenido de 360 textos (40 por dominio). No se documenta entrenamiento con RLHF ni DPO; el ajuste es puramente supervisado sobre las etiquetas del juez.

## Capacidades

- Predicción de ganancia esperada de un LLM pesado frente a uno ligero en cobertura de resumen, en puntos de la escala 1-5.
- Estimación de intervalo de confianza al 90 % para la ganancia real (gain_low, gain_high).
- Cálculo de la probabilidad de que la ganancia supere el umbral de ruido (real_gain_probability), pensado como señal de enrutamiento.
- Medida de familiaridad del texto respecto al conjunto de entrenamiento (similitud coseno).
- Enrutamiento condicional: umbralizar real_gain_probability permite decidir si enviar el texto al modelo pesado o al ligero.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni generación de texto.
- Monolingüe en inglés.

## Casos de uso

- Enrutamiento de costes en pipelines de sumarización: dado un texto, consultar real_gain_probability y derivar al modelo pesado solo cuando supere un cutoff (por ejemplo 0,7, que en el conjunto de test mantiene el 79 % de la ganancia enviando el 65 % de los textos al modelo grande). Reduce el consumo energético sin renunciar a la mayor parte de la calidad.
- Gestión de presupuesto de inferencia en producción: con un cutoff de 0,8 se envía solo el 52 % de los textos al modelo pesado conservando el 66 % de la ganancia, útil cuando el coste por token del modelo grande es el factor limitante.
- Triaje de documentos largos en flujos editoriales: para noticias y actas de reunión, donde el modelo muestra mayor habilidad, priorizar la revisión humana o el modelo pesado en los textos con mayor ganancia esperada.
- Filtrado previo en sistemas de resumen por lotes: descartar el enrutamiento al modelo grande en textos con familiaridad baja (por debajo de 0,33) o con más de 1.717 palabras, evitando predicciones poco fiables.
- Investigación sobre enrutamiento de LLM: servir como componente reproducible para estudiar políticas de enrutamiento basadas en señales del texto fuente, con métricas de skill y cobertura de intervalo documentadas.
- Monitorización de deriva de dominio: usar la salida familiarity para detectar textos alejados de la distribución de entrenamiento y activar revisión manual o un modelo alternativo.

## Benchmarks y rendimiento

Resultados de validación cruzada (5 folds repetidos 10 veces) y del conjunto de test retenido de 360 textos:

| Modelo | RMSE | Spearman | AUROC (ganancia real) | Skill [IC 95 %] |
|---|---:|---:|---:|---:|
| Siempre la ganancia media | 0,740 | — | 0,50 | 0 |
| Ganancia media por tipo de texto | 0,632 | 0,47 | 0,76 | 0,270 [0,224; 0,317] |
| Este modelo (validación cruzada) | 0,616 | 0,54 | 0,77 | 0,307 [0,269; 0,345] |

| Métrica | Validación cruzada | Test |
|---|---:|---:|
| Skill sobre la media | 0,31 | 0,19 [0,09; 0,29] |
| Skill sobre la media por tipo | 0,048 | 0,035 [-0,045; 0,114] |
| Spearman / AUROC | 0,54 / 0,77 | 0,50 / 0,77 |
| Cobertura del intervalo al 90 % | 0,90 | 0,86 |

Resultados de enrutamiento sobre los textos de test:

| Cutoff | 0,5 | 0,6 | 0,7 | 0,8 |
|---|---:|---:|---:|---:|
| Proporción enviada al modelo pesado | 89 % | 81 % | 65 % | 52 % |
| Ganancia conservada | 95 % | 91 % | 79 % | 66 % |

## Requisitos de hardware

- Inferencia muy ligera: el grafo ONNX contiene MiniLM-L6-v2 (unos 22 millones de parámetros) más coeficientes ridge, por lo que ocupa del orden de decenas de megabytes en memoria en precisión completa.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090) y también en CPU; no requiere GPU dedicada.
- Despliegue mediante ONNX Runtime, con soporte de ejecución en CPU, CUDA o TensorRT según el entorno.
- No se documentan cifras de latencia ni throughput en la información disponible; por el tamaño del encoder, la latencia esperada es de milisegundos por texto en CPU.
- El repositorio completo ocupa 0,5 GB, pero el artefacto de inferencia es model.onnx junto con tokenizer.json.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento o predicción de ganancia en la documentación proporcionada. Como referencia interna, el propio autor compara el modelo con dos baselines triviales:

| Enfoque | RMSE | Spearman | Skill (validación cruzada) | Licencia |
|---|---:|---:|---:|---|
| Ganancia media constante | 0,740 | — | 0 | — |
| Ganancia media por tipo de texto | 0,632 | 0,47 | 0,270 | — |
| Gain predictor | 0,616 | 0,54 | 0,307 | CC BY-NC-SA 4.0 |

La versión anterior del propio modelo (BERTScore gain, 1.100 textos, etiqueta `bertscore-v1`) se menciona en la model card, pero no se aportan métricas comparativas en la información disponible.

## Limitaciones y advertencias

- La mayor parte de la habilidad predictiva proviene del tipo de texto: dentro de un mismo tipo, el modelo solo reduce el error entre un 3,5 % (test) y un 4,8 % (validación cruzada) respecto a la media por tipo, y en test esa ventaja no es estadísticamente significativa (IC de skill sobre la media por tipo: [-0,045; 0,114]).
- En tipos de texto no vistos durante el entrenamiento, el skill varía entre -0,55 (facturas legislativas) y 0,32 (reuniones). La comprobación de familiaridad no detecta de forma fiable estos casos: solo marca el 13 % de las facturas cuando se excluyen del entrenamiento.
- En los textos de test fue peor en Reddit (skill -0,31, cobertura de intervalo del 70 %) e invirtió el orden en capítulos de libros (Spearman -0,21).
- Los intervalos son ligeramente estrechos en textos nuevos: cobertura del 86 % frente al 90 % nominal.
- Las etiquetas dependen de Qwen3 en bfloat16 con muestreo y un prompt que nombra el tipo de texto; un router con otros pesos, decodificación greedy u otro prompt puede observar ganancias distintas.
- Solo inglés, máximo 1.717 palabras, y MiniLM solo lee los primeros 256 tokens del texto, por lo que la predicción ignora el resto del documento.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial, derivados bajo la misma licencia, motivado por las condiciones de los datos de DialogSum y MeetingBank.
- No debe confiarse en la ganancia cuando familiarity sea inferior a 0,33 o cuando el texto supere max_words (1.717).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevAaron2404/gain-predictor
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset CNN/DailyMail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Dataset DialogSum: https://huggingface.co/datasets/knkarthick/dialogsum
- Dataset BillSum: https://huggingface.co/datasets/FiscalNote/billsum
- Dataset TL;DR: https://huggingface.co/datasets/trl-lib/tldr
- Dataset MeetingBank: https://huggingface.co/datasets/huuuyeah/meetingbank
- Dataset BIGPATENT: https://huggingface.co/datasets/NortheasternUniversity/big_patent
- Dataset BookSum: https://huggingface.co/datasets/kmfoda/booksum
- Dataset Augmented Clinical Notes: https://huggingface.co/datasets/AGBonnet/augmented-clinical-notes
