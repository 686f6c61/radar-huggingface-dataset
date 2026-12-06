# bursansan/dacha-setfit-rubert-base

## Resumen

Dacha Classifier es un modelo de clasificación de texto binaria, desarrollado por el usuario bursansan, que resuelve un problema de desambiguación léxica en ruso: distinguir entre el uso sustantivo de la palabra «дача» (casa de campo, parcela) y su uso como sustantivo verbal derivado del verbo «дать» (dar), como en «дача показаний» (prestación de declaraciones) o «дача взятки» (entrega de un soborno). El modelo se construye sobre el encoder ruso DeepPavlov/rubert-base-cased mediante la técnica SetFit (fine-tuning de pocos ejemplos con pares de oraciones contrastivas), lo que permite obtener un clasificador de alta precisión con muy pocos datos supervisados.

El modelo cuenta con 177.853.440 parámetros y se distribuye en formato safetensors con licencia MIT. Está entrenado exclusivamente en ruso y se evalúa sobre 703 ocurrencias del subcorpus ruso-inglés del corpus nacional de la lengua rusa (НКРЯ), alcanzando una accuracy de 0,9929 y un F1 macro de 0,9747. Es relevante para tareas de anotación lingüística, procesamiento de corpus y pipelines de desambiguación morfosintáctica donde la polisemia de formas verbales nominalizadas genera ruido.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SetFit sobre encoder transformer BERT (base: DeepPavlov/rubert-base-cased) |
| Parametros totales | 177.853.440 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_seq_length de entrenamiento); ventana de inferencia de ±100 caracteres alrededor de la palabra objetivo |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión original) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma SetFit: en lugar de un clasificador lineal sobre un encoder congelado, se generan embeddings de oraciones con un sentence transformer derivado de DeepPavlov/rubert-base-cased y se entrena una cabeza de clasificación sobre pares contrastivos. Los hiperparámetros declarados son num_epochs=2, num_iterations=16, batch_size=16, max_seq_length=256 y seed=42. La entrada es un fragmento de texto en una ventana de ±100 caracteres alrededor de la palabra objetivo, y la decisión se binariza con un umbral de 0,50.

El conjunto de entrenamiento es totalmente sintético: 452 ejemplos (305 de la clase HOUSE y 147 de la clase OTHER) generados con plantillas que incluyen formas declinadas, fórmulas jurídicas y paráfrasis largas. La validación usa 64 ejemplos sintéticos (44 HOUSE / 20 OTHER) para controlar la saturación y ajustar el umbral. El conjunto de test son 703 ocurrencias reales del corpus НКРЯ (649 HOUSE / 54 OTHER), mantenidas íntegramente fuera del entrenamiento para evitar fugas de datos; el autor indica que se verificaron solapamientos exactos, por subcadena y por Jaccard ≥ 0,7. No se documenta el uso de RLHF ni DPO, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificación binaria de la forma «дача» en contexto: HOUSE (casa de campo) frente a OTHER (sustantivo verbal de «дать»).
- Desambiguación léxica sensible al contexto inmediato gracias al encoder BERT ruso.
- Procesamiento de fragmentos de texto de hasta 256 tokens.
- Funcionamiento con muy pocos datos supervisados reales (el entrenamiento es sintético).
- Integración con la librería setfit y con sentence-transformers.
- Compatibilidad declarada con text-embeddings-inference y endpoints de Hugging Face (tags endpoints_compatible).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador de texto, no un modelo generativo.
- Capacidad multilingüe: no; solo ruso.

## Casos de uso

- Anotación lingüística de corpus: el modelo permite etiquetar automáticamente las ocurrencias de «дача» en corpus rusos de prosa literaria, reduciendo el trabajo manual de anotadores en proyectos de lexicografía y estudios de polisemia.
- Desambiguación en pipelines de PNL: se puede insertar como etapa previa a un analizador morfosintáctico para separar los usos nominales de los verbales antes de aplicar reglas gramaticales dependientes de la categoría.
- Extracción de información jurídica: en documentos donde aparecen fórmulas como «дача показаний» o «дача взятки», el modelo ayuda a distinguir estos usos del sustantivo «casa de campo», aunque el autor advierte que el registro jurídico puede degradar la precisión.
- Investigación en lingüística de corpus: permite cuantificar la distribución de usos de «дача» en subcorpus diacrónicos o de autor, con validación humana recomendada sobre las predicciones.
- Filtrado y limpieza de datasets: en la construcción de corpus rusos, el modelo puede descartar o marcar ocurrencias ambiguas antes de usarlas en tareas posteriores de entrenamiento o evaluación.
- Prototipado rápido de clasificadores léxicos: al estar basado en SetFit y entrenado con datos sintéticos, sirve como plantilla reproducible para desambiguar otras formas polisémicas del ruso con un coste de anotación mínimo.
- Servicio de inferencia ligero: con 177 millones de parámetros y formato safetensors, se puede desplegar en endpoints de Hugging Face o en un servidor propio para clasificación por lotes de fragmentos de texto.

## Benchmarks y rendimiento

Evaluación sobre 703 ocurrencias del corpus НКРЯ no vistas en entrenamiento ni en el ajuste del umbral:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9929 (698/703) |
| F1 clase OTHER | 0,9533 |
| F1 macro | 0,9747 |
| Falsos positivos (FP) | 2 |
| Falsos negativos (FN) | 3 |

El autor detalla los 5 errores: 3 falsos negativos en contextos jurídicos largos de «дача (свидетельских) показаний» donde la ventana no captura el objeto de la fórmula, y 2 falsos positivos en un titular en mayúsculas («НОВАЯ ДАЧА») y en una negación («на дачу к вам больше ездить не стану»). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7 GB en fp32 para los 177,8 millones de parámetros, más el overhead del tokenizador y del runtime; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es suficiente. Para lotes grandes, una A100 o H100 aporta margen pero no es necesaria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante con 4 GB o más), y también en CPU para volúmenes moderados.
- Opciones de despliegue: setfit y sentence-transformers en Python, text-embeddings-inference, endpoints de Hugging Face (tag endpoints_compatible); no se documenta soporte nativo de vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU para clasificación por lotes.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros clasificadores de desambiguación léxica del ruso en la información proporcionada. Como referencia estructural, se puede comparar con el encoder base y con clasificadores genéricos rusos:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bursansan/dacha-setfit-rubert-base | 177,8 M | 256 tokens | Clasificación binaria de «дача» | MIT | Hugging Face |
| DeepPavlov/rubert-base-cased | ~178 M | 512 tokens (BERT base) | Encoder general ruso | Apache 2.0 (según el modelo base) | Hugging Face |
| Clasificador BERT ruso fine-tuned genérico | ~178 M | 512 tokens | Clasificación de texto general | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas en la misma tarea, por lo que la comparación cuantitativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo está optimizado para prosa literaria (la base del corpus son Dostoievski, Sokolov, Dreiser, Ulítskaya y Alexiévich); el registro periodístico o jurídico puede producir más errores.
- La ventana de ±100 caracteres alrededor de la palabra objetivo puede no capturar el objeto de la fórmula («показаний», «взятки»), lo que provoca falsos negativos en contextos largos.
- Se han observado falsos positivos en titulares en mayúsculas y en construcciones negativas.
- El entrenamiento es sintético y el conjunto de test es pequeño (703 ocurrencias, solo 54 de la clase OTHER), lo que limita la robustez estadística de las métricas de la clase minoritaria.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de etiquetado incorrecto en dominios distintos al de entrenamiento.
- Solo soporta ruso; no es multilingüe.
- La licencia MIT permite uso comercial, pero el autor recomienda validación humana selectiva antes de usar las etiquetas en conclusiones lingüísticas.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/bursansan/dacha-setfit-rubert-base
- GitHub del proyecto: https://github.com/bursansan/dacha-langclassifier
- Notebook de Colab: https://colab.research.google.com/github/bursansan/dacha-langclassifier/blob/main/notebooks/dacha-classification.ipynb
- Modelo base: https://huggingface.co/DeepPavlov/rubert-base-cased
