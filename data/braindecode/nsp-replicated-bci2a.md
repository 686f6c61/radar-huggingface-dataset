# braindecode/nsp-replicated-bci2a

## Resumen

NSP Replicated on BCI Competition IV-2a es un punto de control supervisado del modelo NSP (Neural State Prediction), publicado por el proyecto braindecode como parte del estudio titulado "Neural State Prediction: Obstructing Shortcut Learning in EEG Foundation Models" (arXiv:2609.31167, 2026). No es un modelo de lenguaje: es un modelo de redes neuronales aplicado a señales EEG para la tarea de imaginería motora, entrenado sobre el conjunto BCI Competition IV-2a mediante el framework NeuralBench.

El punto de control está entrenado unicamente desde inicialización aleatoria, sin cargar pesos preentrenados, y se ha replicado con fines de evaluación bajo un protocolo estandarizado de partición cross-subject (validación 20 %, test 20 %). El modelo tiene 42.045.828 parámetros totales y ocupa 0,2 GB en el repositorio, con un checkpoint `best.ckpt` de 168,23 MB.

Su relevancia ahora es metodológica: el propio autor del estudio advierte que, en tareas de clasificación EEG evaluadas cross-subject, los modelos entrenados desde cero sin pesos preentrenados suelen quedar cerca del azar. Los resultados publicados aquí (exactitud en test de 0,2960) sirven como referencia para comparar frente a modelos de base EEG con pesos liberados y para entender el problema de "shortcut learning" que motiva la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo EEG en PyTorch/Lightning; no se especifica si es transformer, red convolucional u otra) |
| Parametros totales | 42.045.828 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica al ser un modelo de señales EEG; ventana de 3,0 s con inicio a 2,5 s y frecuencia de muestreo de 200,0 Hz |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 168,23 MB) |
| Datos de la tarea | BCI Competition IV-2a (Tangermann2012Review), tarea `motor_imagery` |
| Particion | Cross-subject (`SklearnSplit` por `subject`, val=0,2, test=0,2) |
| Entrenamiento | Hasta 60 epocas, early stopping con paciencia 15 sobre `val/bal_acc` |
| Semilla publicada | 35 (mejor checkpoint de la ejecucion con semillas 33, 34 y 35) |
| Referencias de codigo | braindecode commit `7b062b84f0b71730967f36e7dde620da3a297d75`; neuralbench/neuraltrain commit `a70d83f546228b706e474f8d3342e82c2894f63e` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de NSP; solo identifica el modelo mediante la referencia `braindecode/braindecode#2045` y el total de 42.045.828 parámetros. El entrenamiento se realizó desde cero (inicialización aleatoria, sin pesos preentrenados de modelos anteriores) sobre la tarea de imaginería motora de BCI Competition IV-2a, a 200,0 Hz, con ventanas de 3,0 segundos que comienzan en el segundo 2,5.

La optimización se extendió hasta 60 épocas con early stopping basado en paciencia de 15 y selección sobre la métrica `val/bal_acc`. Se ejecutaron tres semillas (33, 34 y 35) y se publicó el mejor checkpoint, correspondiente a la semilla 35. El protocolo de NeuralBench aplica preprocesado estandarizado y particiones cross-subject; según la propia model card, estos resultados no son directamente comparables con configuraciones intra-sujeto o dependientes del sujeto. El nombre del modelo ("Neural State Prediction") remite a la innovación técnica central del estudio: obstruir el aprendizaje de atajos (shortcut learning) en modelos de base EEG.

## Capacidades

- Clasificación de EEG en la tarea de imaginería motora de BCI Competition IV-2a (evaluación supervisada).
- Evaluación estandarizada bajo el framework NeuralBench con métricas de exactitud, balanced accuracy, F1 macro y micro, AUROC y AUPRC.
- Reproducción de experimentos con configuraciones y commits de código fijados (replicabilidad).
- No es un modelo generativo ni de lenguaje: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- Idiomas: no disponible (no aplica).
- Capacidades especiales: no se documentan vision, audio, modo de pensamiento ni otras capacidades adicionales.

## Casos de uso

- Reproducción de experimentos en poder de una referencia pública de resultados: el checkpoint permite repetir las métricas del estudio con el mismo protocolo (ventana de 3 s, 200 Hz, cross-subject), lo que es util para validar la reproducibilidad de NeuralBench.
- Línea base en investigacion de imaginería motora: como modelo entrenado desde cero sin preentrenamiento, sirve de punto de comparación para medir cuánto aportan los modelos de base EEG con pesos preentrenados bajo particiones cross-subject.
- Estudio del aprendizaje de atajos: el modelo tiene sentido dentro del estudio de shortcut learning; se usa para inspeccionar empíricamente que ese fallo aparece en modelos entrenados sin preentrenamiento, dado su rendimiento cercano al azar.
- Evaluación de protocolos de evaluación: util para comparar particiones (val=0,2, test=0,2) y métricas por clase en tareas cerebrales de 4 clases.
- Integracion en pipeline de procesado de señales EEG: al ser un checkpoint de PyTorch Lightning, se puede cargar con braindecode y aplicarse sobre ventanas de 3 segundos a 200 Hz en entornos de validacion internos.
- Auditoria metodológica de frameworks: sirve como ejemplo verificable de que el framework NeuralBench produce resultados reproducibles (las metricas publicadas incluyen media y desviacion estandar de 3 semillas).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre BCI Competition IV-2a (partición cross-subject, semilla 35 y media de 3 semillas):

| Metrica | Semilla publicada (35) | Media ± Std (n=3) |
|---|---:|---:|
| `test/acc` | 0,2960 | 0,2925 ± 0,0040 |
| `test/bal_acc` | 0,2960 | 0,2925 ± 0,0040 |
| `test/f1_score_macro` | 0,2750 | 0,2778 ± 0,0035 |
| `test/f1_score_micro` | 0,2960 | 0,2925 ± 0,0040 |
| `test/auroc` | 0,5528 | 0,5527 ± 0,0030 |
| `test/auprc` | 0,2895 | 0,2911 ± 0,0052 |
| `test/loss` | 1,3812 | 1,3994 ± 0,0339 |
| `val/bal_acc` | 0,3012 | 0,3102 ± 0,0079 |

La model card enumera además referencias del articulo a NeuralBench-EEG-Core (14 tareas), EEG-FM-Bench (14 conjuntos a 200 Hz) y Mumtaz2018 (fine-tuning con 3 semillas), pero no incluye los resultados numericos de dichos benchmark. No hay resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 42.045.828 parámetros en punto flotante (168,23 MB de checkpoint), la inferencia por ventana de 3 s a 200 Hz es ligera y cabe en cualquier GPU de consumo; con cuantizacion no documentada no se publican estimaciones.
- GPU recomendadas: no se recomienda hardware concreto en la model card. Por tamaño, una GPU de consumo actual (por ejemplo, RTX 3060 o superior) es suficiente para inferencia de una sola ventana.
- Entrenamiento: no hay requisitos publicados. El protocolo (60 epocas, 3 semillas) sugiere entrenamientos cortos, pero no se especifica hardware.
- Despliegue: nominate solo como checkpoint de PyTorch Lightning; no se documentan exportaciones a GGUF, ONNX, vLLM, TGI, Ollama ni llama.cpp. La carga natural es con braindecode en Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni en la model card ni en los metadatos). Por tanto, la comparativa de parámetros, contexto, rendimiento y licencia frente a otras alternativas de imaginería motora EEG queda como "no disponible".

## Limitaciones y advertencias

- Rendimiento bajo: exactitud en test de 0,2960 frente a 0,25 teórico en clasificación de 4 clases, es decir, muy cerca del azar. No es un modelo utilizable en producción para clasificación en tiempo real.
- Advertido por el autor: los modelos entrenados desde cero sin pesos preentrenados liberados suelen quedarse cerca del azar en evaluaciones cross-subject.
- Comparabilidad limitada: NeuralBench usa preprocesado estandarizado y particiones cross-subject; los resultados no son comparables con configuraciones intra-sujeto o dependientes del sujeto del articulo.
- Datos de entrenamiento limitados a BCI Competition IV-2a (tarea de imaginería motora); no hay evidencia de generalización a otras tareas, datasets o poblaciones.
- Sesgos: no documentados. Es de esperar sesgo por sujeto y centro de grabacion al ser una partición cross-subject, pero no hay análisis publicado.
- Riesgo de alucinacion: no aplica en el sentido habitual al no ser generativo; existe riesgo de sobreinterpretar predicciones con AUROC de 0,5528, cerca de 0,5.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; se debe conservar el aviso de copyright. No se imponen restricciones adicionales.
- Checkpoint publicado sin documentación de arquitectura, cuantización ni código de despliegue listo para producción: cualquier uso exigiría validación interna.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; comunidad de uso prácticamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/nsp-replicated-bci2a
- Paper: https://arxiv.org/abs/2609.31167 (Neural State Prediction: Obstructing Shortcut Learning in EEG Foundation Models, 2026)
- Issue de braindecode referenciada: `braindecode/braindecode#2045` (PR/Clase NSP)
- Commit de braindecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de neuralbench/neuraltrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
- Dataset: BCI Competition IV-2a (Tangermann2012Review)
- Repositorio de código: no disponible como URL directa en la informacion; referencias a braindecode y neuralbench/neuraltrain.
