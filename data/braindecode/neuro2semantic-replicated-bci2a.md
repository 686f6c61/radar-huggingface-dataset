# braindecode/neuro2semantic-replicated-bci2a

## Resumen

Neuro2Semantic (replicated on BCI Competition IV-2a) es un checkpoint supervisado del modelo Neuro2Semantic, desarrollado en el marco del proyecto Braindecode y entrenado con el framework NeuralBench sobre el conjunto de datos BCI Competition IV-2a, una tarea de imaginería motora con señales EEG. El modelo se publica como replicación reproducible de la arquitectura definida en la pull request `braindecode/braindecode#2150`, con pesos entrenados desde cero (sin inicialización con pesos preentrenados) y un protocolo de evaluación estandarizado de tipo cross-subject.

El checkpoint tiene 36.923.908 parámetros totales (aproximadamente 36,9 M) y se distribuye como un fichero `best.ckpt` de PyTorch Lightning de 147,72 MB junto con la configuración completa de NeuralBench. La relevancia de esta publicación es metodológica: documenta una replicación supervisada con métricas de validación y test publicadas bajo un protocolo fijo (`sfreq=120.0 Hz`, ventana de 3,0 s iniciada en 2,5 s, split por sujeto con val=0,2 y test=0,2), lo que permite comparar de forma controlada el rendimiento de la arquitectura Neuro2Semantic en decodificación de imaginería motora.

El modelo base Neuro2Semantic se describe en un artículo de Interspeech 2025 sobre reconstrucción semántica de lenguaje continuo a partir de EEG intracraneal, pero esta réplica concreta se evalúa sobre EEG no invasivo de BCI Competition IV-2a, una tarea de clasificación de 4 clases. Los resultados obtenidos (exactitud de test de 0,4861 en la semilla publicada, con una media de 3 semillas de 0,4210 ± 0,0858) deben interpretarse con cautela, ya que el propio autor advierte que los modelos entrenados desde cero sin pesos liberados suelen quedar cerca del azar en este tipo de protocolos cross-subject.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro2Semantic (definida en `braindecode/braindecode#2150`); detalles internos no disponibles |
| Parametros totales | 36.923.908 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de entrada fija de 3,0 s a 120 Hz (inicio en 2,5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 147,72 MB), mas `config.yaml` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Neuro2Semantic, implementada en Braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`) y entrenada con NeuralBench / neuraltrain (commit `a70d83f546228b706e474f8d3342e82c2894f63e`). No se cargaron pesos preentrenados: el modelo se inicializa de forma aleatoria y se entrena desde cero. La información disponible no detalla la composición interna de capas, mecanismos de atención ni funciones de pérdida más allá de lo indicado en la configuración de NeuralBench.

El protocolo de entrenamiento usa el conjunto BCI Competition IV-2a (Tangermann2012Review) en la tarea `motor_imagery`, con un split cross-subject (`SklearnSplit` por `subject`, val=0,2 y test=0,2). Las señales se muestrean a `sfreq=120.0 Hz` y se recortan con `start=2.5 s` y `duration=3.0 s`. La optimización se realizó hasta 12 épocas con early stopping y paciencia de 4 sobre `val/bal_acc`. El checkpoint publicado corresponde a la semilla 33, seleccionada como mejor resultado de una ejecución con tres semillas (33, 34 y 35) en el experimento `wave2-fasttrack8/neuro2semantic_bci2a_fast`.

## Capacidades

- Clasificación de señales EEG de imaginería motora en el conjunto BCI Competition IV-2a (4 clases) mediante un pipeline supervisado de NeuralBench.
- Evaluación estandarizada con métricas de exactitud, balanced accuracy, F1 macro y micro, AUROC, AUPRC y pérdida.
- Reproducibilidad: se publican configuración completa (`config.yaml`), commits de las dependencias y hash SHA256 del checkpoint.
- Replicación de un experimento concreto (3 semillas) para análisis de variabilidad entre semillas.
- No es un modelo generativo de lenguaje: no dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades multilingües ni visión.
- No se documentan capacidades de adaptación a nuevo sujeto ni de inferencia en tiempo real en la información disponible.

## Casos de uso

- Replicación de experimentos de decodificación de imaginería motora: sirve como referencia reproducible para validar implementaciones de Neuro2Semantic en Braindecode, ya que incluye configuración, commits y métricas por semilla.
- Análisis de variabilidad entre semillas en entrenamiento desde cero: los resultados publicados (media de 0,4210 ± 0,0858 en `test/acc`) permiten estudiar la sensibilidad del entrenamiento a la inicialización aleatoria en tareas EEG cross-subject.
- Línea base (baseline) para modelos de EEG en BCI Competition IV-2a: al estar evaluado con un split y preprocesado fijos, se puede usar como punto de comparación en estudios de decodificación de imaginería motora.
- Validación de pipelines de NeuralBench: el checkpoint y su `config.yaml` permiten comprobar que una instalación de NeuralBench reproduce las métricas publicadas antes de lanzar experimentos propios.
- Investigación en interfaces cerebro-computadora no invasivas: el modelo puede integrarse en prototipos de clasificación de intención motora a partir de EEG, siempre que se asuma su rendimiento limitado en cross-subject.
- Auditoría de artefactos de investigación: el hash SHA256 y los commits permiten verificar la procedencia del checkpoint en flujos de revisión reproducible de publicaciones científicas.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card, evaluadas con NeuralBench sobre BCI Competition IV-2a:

| Metrica | Semilla publicada (33) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,4861 | 0,4210 ± 0,0858 (n=3) |
| `test/bal_acc` | 0,4861 | 0,4210 ± 0,0858 (n=3) |
| `test/f1_score_macro` | 0,4834 | 0,4105 ± 0,0975 (n=3) |
| `test/f1_score_micro` | 0,4861 | 0,4210 ± 0,0858 (n=3) |
| `test/auroc` | 0,7432 | 0,6708 ± 0,0947 (n=3) |
| `test/auprc` | 0,4985 | 0,4180 ± 0,1008 (n=3) |
| `test/loss` | 1,2380 | 1,2967 ± 0,0700 (n=3) |
| `val/bal_acc` | 0,4462 | 0,3929 ± 0,0841 (n=3) |

La model card menciona el artículo de referencia (Interspeech 2025, DOI 10.21437/interspeech.2025-1010) y sus benchmarks sobre NSUH/Columbia Podcast Listening sEEG (3 sujetos, ~30 min de habla), pero los valores numéricos de la tabla citada no aparecen en la información proporcionada, por lo que no se reproducen aquí. Tampoco se facilitan resultados de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 147,72 MB, por lo que en precisión completa cabría en GPUs de consumo con varios GB de VRAM (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por tamaño del checkpoint (36,9 M de parámetros), aunque no hay requisitos publicados de memoria de activaciones ni de tamaño de lote.
- Opciones de despliegue: carga mediante PyTorch Lightning y NeuralBench (commits indicados); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni resultados frente a otras arquitecturas de decodificación de imaginería motora en BCI Competition IV-2a.

## Limitaciones y advertencias

- Rendimiento próximo al azar: con 4 clases, el azar teórico es 0,25; la exactitud media de 3 semillas es 0,4210 con una desviación estándar de 0,0858, y la propia model card advierte que los modelos entrenados desde cero sin pesos liberados suelen quedar cerca del azar.
- Protocolo cross-subject estricto: los resultados no son comparables con configuraciones within-subject o subject-dependent del artículo original, por lo que no deben contrastarse directamente con las cifras publicadas en Interspeech 2025.
- Entrenado desde cero: no se cargaron pesos preentrenados, lo que limita las capacidades de generalización observadas.
- Sesgos conocidos: no disponibles; al tratarse de EEG, caben sesgos por sujeto, calidad de señal y características del conjunto BCI Competition IV-2a.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo de lenguaje), aunque sí existe el riesgo de sobreinterpretar predicciones con una exactitud cercana al azar.
- Idioma y contexto: el modelo no procesa texto; no se documenta el número exacto de clases ni el orden de las mismas en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero no se documenta ningún tipo de garantía ni soporte; el uso en producción sanitaria o de BCI requeriría validación clínica adicional no cubierta por el autor.
- Checkpoint único: solo se publica la semilla 33 (la mejor de tres); no se liberan las semillas 34 y 35, lo que dificulta auditar la variabilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/neuro2semantic-replicated-bci2a
- Pull request de Braindecode con la arquitectura Neuro2Semantic: `braindecode/braindecode#2150` (https://github.com/braindecode/braindecode/pull/2150)
- Repositorio Braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`): https://github.com/braindecode/braindecode
- NeuralBench / neuraltrain (commit `a70d83f546228b706e474f8d3342e82c2894f63e`): repositorio referenciado por el autor, URL no disponible en la información proporcionada
- Articulo de referencia (Interspeech 2025): Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG, DOI 10.21437/interspeech.2025-1010 (https://doi.org/10.21437/interspeech.2025-1010)
- Conjunto BCI Competition IV-2a (Tangermann2012Review): referencia citada en la model card, URL no disponible en la información proporcionada
