# braindecode/ndt-replicated-bci2a

## Resumen

`braindecode/ndt-replicated-bci2a` es un checkpoint de replicación supervisada del modelo NDT (Neural Data Transformer), implementado en Braindecode (issue #1972) y entrenado con el framework NeuralBench sobre el conjunto de datos BCI Competition IV-2a (Tangermann2012Review), una tarea de imaginería motora con señales EEG. Lo publica la organización Braindecode y su propósito es servir como referencia reproducible de entrenamiento supervisado desde cero, no como un modelo listo para producción.

El modelo parte de la línea de trabajo de Neural Data Transformers (paper arXiv:2108.01210), que aplica una arquitectura transformer a series temporales neuronales. En esta réplica concreta, el checkpoint tiene únicamente 55.420 parámetros totales y se ha entrenado con inicialización aleatoria, sin pesos preentrenados, sobre una ventana de 3,0 s a 120 Hz en un split cross-subject con validación y test del 20 %.

Su relevancia ahora es metodológica: NeuralBench estandariza el preprocesado y los splits, de modo que el resultado (accuracy de test 0,3915 para la semilla publicada y 0,3628 ± 0,0296 en la media de 3 semillas) documenta cuánto rinde un transformer pequeño entrenado desde cero en un benchmark real de BCI. Es un dato útil para calibrar expectativas sobre modelos fundacionales sin pesos publicados, no una solución desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Neural Data Transformer, NDT) |
| Parámetros totales | 55.420 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 3,0 s a 120 Hz) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo sobre señales EEG, no textual) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 0,25 MB) |

## Arquitectura y entrenamiento

NDT es un transformer aplicado a ventanas de actividad neural. En esta réplica, la entrada consiste en segmentos de EEG con `sfreq=120.0 Hz`, `start=2.5 s` y `duration=3.0 s`, y la tarea es la clasificación de imaginería motora del dataset BCI Competition IV-2a. El checkpoint se entrenó desde cero, sin cargar pesos preentrenados de ningún modelo previo, con hasta 50 épocas y parada temprana con paciencia 10 sobre la métrica `val/bal_acc`.

El entorno de entrenamiento es NeuralBench / `exca`, con split cross-subject (`SklearnSplit` por `subject`, validación y test del 20 % cada uno). La semilla publicada es la 35, seleccionada como mejor checkpoint de una ejecución de 3 semillas (33, 34 y 35) en `wave2b/ndt_bci2a`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de señales EEG de imaginería motora en el dataset BCI Competition IV-2a.
- Extracción de representaciones temporales sobre ventanas de 3,0 s a 120 Hz mediante atención.
- Entrenamiento supervisado reproducible con NeuralBench y Braindecode.
- Evaluación con métricas estandarizadas: accuracy, balanced accuracy, F1 macro y micro, AUROC, AUPRC y loss.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.
- No soporta etiquetas think ni modos especiales de razonamiento.

## Casos de uso

- Reproducción de resultados en investigación BCI: el checkpoint permite verificar la cifra de accuracy de 0,3915 documentada para la semilla 35 en un protocolo NeuralBench concreto, útil como línea base en experimentos de comparación.
- Calibración de expectativas en benchmarks de EEG: sirve para cuantificar el rendimiento de un transformer de 55.420 parámetros entrenado desde cero en un split cross-subject, frente a modelos con pesos preentrenados.
- Estudio de brecha entre protocolos: al comparar este resultado con las cifras de within-subject del paper original (no disponibles en la información proporcionada), permite analizar cuánto peso tiene el diseño del split en la métrica final.
- Docencia y experimentación con Braindecode: el checkpoint y su `config.yaml` asociado son un ejemplo completo de configuración de entrenamiento (épocas, early stopping, splits, métricas) para formar a nuevos investigadores.
- Integración en pipelines de validación de NeuralBench: puede incorporarse como referencia de sanity check al evaluar nuevas variantes del modelo o del preprocesado bajo las mismas condiciones.
- Análisis de reproducibilidad: junto con el commit de `neuralbench`/`neuraltrain` (`a70d83f546228b706e474f8d3342e82c2894f63e`) y el de `braindecode` (`7b062b84f0b71730967f36e7dde620da3a297d75`), permite reconstruir el entorno exacto de entrenamiento.

## Benchmarks y rendimiento

Métricas obtenidas en NeuralBench para la tarea BCI Competition IV-2a (motor imagery):

| Métrica | Semilla 35 (publicada) | Media ± desviación de 3 semillas (n=3) |
|---|---:|---:|
| `test/acc` | 0,3915 | 0,3628 ± 0,0296 |
| `test/bal_acc` | 0,3915 | 0,3628 ± 0,0296 |
| `test/f1_score_macro` | 0,3393 | 0,3302 ± 0,0115 |
| `test/f1_score_micro` | 0,3915 | 0,3628 ± 0,0296 |
| `test/auroc` | 0,6379 | 0,6240 ± 0,0155 |
| `test/auprc` | 0,3623 | 0,3482 ± 0,0148 |
| `test/loss` | 1,3497 | 1,3584 ± 0,0088 |
| `val/bal_acc` | 0,3924 | 0,3660 ± 0,0349 |

Se han publicado resultados de benchmarks para los conjuntos Synthetic Lorenz System, Synthetic Chaotic RNN y Monkey J Maze en el paper de referencia, pero sus valores no figuran en la información proporcionada.

## Requisitos de hardware

- El checkpoint ocupa 0,25 MB y contiene 55.420 parámetros, por lo que la inferencia en CPU es inmediata y no requiere GPU.
- En caso de usar GPU, cualquier tarjeta, incluidas RTX 3060, RTX 4090, A100 o H100, resulta ampliamente suficiente; el cuello de botella será la carga de datos EEG, no el modelo.
- Cabe en cualquier GPU consumer sin cuantización; los tipos de cuantización soportados no están documentados.
- Despliegue: el artefacto es un checkpoint de PyTorch Lightning pensado para cargarse con Braindecode y NeuralBench. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay en la información proporcionada resultados de modelos comparables medidos bajo el mismo protocolo NeuralBench, por lo que la comparación cuantitativa queda como no disponible. El propio autor advierte que los resultados de NeuralBench no son directamente comparables con configuraciones del paper original dentro del mismo sujeto (within-subject) o dependientes del sujeto.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NDT replicado (`braindecode/ndt-replicated-bci2a`) | 55.420 | no disponible (ventana de 3,0 s a 120 Hz) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento es bajo en términos absolutos: accuracy de 0,3915 en test frente a una mejora sobre el azar moderada; el autor señala que los modelos fundacionales entrenados desde cero sin pesos publicados suelen quedar cerca del azar en este protocolo.
- La evaluación es cross-subject; los resultados no son comparables con configuraciones within-subject o subject-dependent del paper original.
- Solo existe una tarea y un dataset: BCI Competition IV-2a en modalidad de imaginería motora. No hay validación en otros datasets ni tareas.
- El modelo no genera texto ni otros modos; no debe considerarse un modelo de lenguaje pese a la arquitectura transformer.
- Riesgo de alucinación no aplicable al ser un clasificador, pero sí existe riesgo de sobreinterpretar sus salidas como predicciones fiables fuera del dominio de EEG de imaginería motora.
- No se documentan sesgos conocidos ni cobertura de idiomas, al no ser un modelo textual.
- La licencia MIT permite uso comercial, pero el valor práctico del checkpoint es de referencia y reproducción, no de producción; cualquier uso clínico o comercial en BCI requeriría validación adicional no incluida en esta ficha.
- El repo tiene 0 descargas y 0 likes, señal de que el artefacto es reciente y sin auditoría pública.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/ndt-replicated-bci2a
- Paper de referencia (Representation learning for neural population activity with Neural Data Transformers): https://arxiv.org/abs/2108.01210
- Braindecode, issue #1972 (NDT): https://github.com/braindecode/braindecode/issues/1972
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Dataset BCI Competition IV-2a (Tangermann2012Review): no disponible en la información proporcionada (referencia citada en la model card)
- Commit de `neuralbench` / `neuraltrain`: `a70d83f546228b706e474f8d3342e82c2894f63e`
- Commit de `braindecode`: `7b062b84f0b71730967f36e7dde620da3a297d75`
- SHA256 de `best.ckpt`: `d7b7873fad66a1b00409e8aa4e63b91875f3957cb53d6ea0b83757a09dc7b459`
