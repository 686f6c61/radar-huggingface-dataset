# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s44

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s44` es un modelo de reconocimiento de texto manuscrito (OCR de líneas, HTR) desarrollado por el usuario de Hugging Face `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con cabeza CTC para la lectura de líneas completas, construida con 5 bloques convolucionales y un BiLSTM de 3 capas al estilo de PyLaia. El modelo cuenta con 5.329.926 parámetros y está distribuido en formato `safetensors`.

El checkpoint pertenece a un experimento de curva de aprendizaje (`lc_wgsaug_n500_fixed70_s44`) sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Se entrenó con 500 líneas de entrenamiento correspondientes a 29 escritores y un calendario fijo de 70 épocas, con aumento de datos activado en tiempo de entrenamiento (Pinkas).

Su relevancia radica en que documenta el rendimiento de un lector CRNN CTC con un presupuesto de datos muy reducido: alcanza un CER de 0,1014 y un WER de 0,4218 sobre un conjunto de test de 955 líneas, lo que sirve como referencia reproducible para estudiar el efecto del tamaño del conjunto de entrenamiento en HTR manuscrito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen de línea, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN de reconocimiento de líneas: 5 bloques convolucionales para extraer características de la imagen de la línea de texto y un BiLSTM de 3 capas sobre la secuencia resultante, seguido de decodificación CTC. La nomenclatura y el diseño siguen el estilo de PyLaia. El checkpoint no incluye un módulo de lenguaje: la decodificación descrita en la model card es greedy.

El entrenamiento parte del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ejecuta sobre el split `cyttic/hhd-optionb-split` (HHD Option-B) con el run `lc_wgsaug_n500_fixed70_s44` y semilla 44. La curva de aprendizaje usa 500 líneas de entrenamiento procedentes de 29 escritores, seleccionados mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`). El calendario es fijo de 70 épocas y se toma el modelo final; los escritores de desarrollo no se emplean. El aumento de datos está activado (`exp42_pinkas/pinkas_augment.py`). No se informa del número de tokens ni de la composición detallada del dataset, ni de fases de RLHF o DPO (no aplicables a un modelo CTC supervisado).

## Capacidades

- Reconocimiento de texto manuscrito en líneas completas mediante decodificación CTC.
- Decodificación greedy sobre la salida del BiLSTM.
- Procesamiento de imágenes de entrada con contraste estirado (contrast-stretched input), tal como se indica para la evaluación.
- Aumento de datos durante el entrenamiento orientado a robustez de la línea.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades generativas de texto libre.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo de visión general, audio ni thinking mode.

## Casos de uso

- Lectura de manuscritos históricos digitalizados: el modelo puede transcribir líneas de documentos escaneados a texto plano, ámbito natural de un CRNN CTC con 5 bloques convolucionales y BiLSTM de 3 capas.
- Banco de pruebas de curvas de aprendizaje en HTR: con 500 líneas de 29 escritores y calendario fijo de 70 épocas, sirve para evaluar cómo escala el CER al aumentar el número de escritores en un corpus manuscrito.
- Baseline de referencia en proyectos de transcripción: sus métricas publicadas (CER 0,1014 y WER 0,4218 sobre 955 líneas) permiten comparar experimentos propios con una referencia reproducible y de licencia MIT.
- Integración en pipelines de preprocesado documental: al ser una CRNN pequeña (5,3 M de parámetros) en `safetensors`, puede incorporarse como fase de lectura de líneas en un flujo de digitalización que previamente haya segmentado las líneas.
- Investigación sobre aumento de datos: el checkpoint usa aumento Pinkas en entrenamiento y entrada con contraste estirado en test, por lo que es útil para estudiar el impacto del aumento geométrico en datos manuscritos limitados.
- Evaluación de robustez con pocos escritores: al derivar de un subconjunto de 29 escritores, sirve para medir generalización a escritores no vistos desde un checkpoint diminuto, antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de 955 líneas (decodificación greedy, entrada con contraste estirado):

| Conjunto | Métrica | Valor |
|---|---|---|
| Test HHD Option-B (955 líneas) | CER | 0,1014 |
| Test HHD Option-B (955 líneas) | WER | 0,4218 |

No se han publicado resultados adicionales de benchmarks (por ejemplo, comparativas con otros modelos o splits) en la información disponible.

## Requisitos de hardware

- El modelo tiene 5.329.926 parámetros; en `float32` ocupa aproximadamente 21 MB de pesos, por lo que la VRAM de inferencia está dominada por las activaciones de los mapas convolucionales y el batch, no por los pesos.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU de consumo con suficiente memoria para el batch de imágenes de línea debería ser apta.
- Cabe en GPU de consumo (por ejemplo, series RTX y similares): sí, por el tamaño reducido de pesos; no se especifica una VRAM mínima concreta.
- Opciones de despliegue: no se indican en la información proporcionada; los artefactos son `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`optionb-crnn-lc-...-n500-fixed70-s44`) | 5.329.926 | no disponible (imagen de línea) | CER 0,1014 / WER 0,4218 en 955 líneas | MIT | Hugging Face, 0 descargas |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (preentrenado del que deriva) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR de la categoría CRNN CTC / PyLaia | no disponible | no disponible | no disponible | no disponible | no disponible |

En la información disponible no se han encontrado resultados comparativos con alternativas de la misma categoría; los dos checkpoints del autor comparten linaje y no se dispone de métricas del modelo preentrenado.

## Limitaciones y advertencias

- Entrenado con solo 500 líneas de 29 escritores: la generalización a escritores y dominios no vistos es limitada y debe validarse en el caso de uso real.
- El WER (0,4218) es notablemente alto en relación con el CER (0,1014), lo que indica errores a nivel de palabra que pueden afectar a tareas con requisitos de exactitud léxica.
- Sesgos conocidos: no disponibles en la información proporcionada; al depender de un corpus manuscrito concreto, puede heredar sesgos de escritura y estilo del HHD Option-B.
- Riesgo de alucinación: no procede en sentido generativo, pero un decoder CTC puede producir transcripciones incorrectas en líneas de baja calidad o con contraste deficiente, por lo que se recomienda revisión humana.
- Limitaciones de idioma: no se especifican idiomas soportados, aunque la tarea es transcripción de manuscritos; debe confirmarse el alfabeto y la lengua del corpus HHD.
- Licencia MIT: permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de licencia.
- El modelo se distribuye como checkpoint de curva de aprendizaje con calendario fijo de 70 épocas; no es un modelo de producción ajustado, y la model card indica que los escritores de desarrollo no se usaron.
- Repo de 0,0 GB y 0 descargas: los artefactos pueden estar parcialmente accesibles o ser experimentales; verificar la integridad de los ficheros antes de integrarlos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s44
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
