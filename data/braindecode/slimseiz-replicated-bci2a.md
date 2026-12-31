# braindecode/slimseiz-replicated-bci2a

## Resumen

SlimSeiz es una red neuronal supervisada para electroencefalografía (EEG) orientada a la predicción de crisis epilépticas y a tareas de imaginación motora. La arquitectura, descrita en el artículo «SlimSeiz: Efficient Channel-Adaptive Seizure Prediction Using a Mamba-Enhanced Network» (IEEE ISCAS 2025, arXiv:2410.09998), combina adaptación de canales con bloques basados en Mamba y está pensada para funcionar con muy pocos parámetros (104.740 en este checkpoint). El modelo lo publica el proyecto `braindecode`, una biblioteca de código abierto para decodificación de señales neurales.

Este repositorio concreto no es el modelo de producción del artículo, sino un checkpoint de replicación supervisada: `SlimSeiz` entrenado desde cero con el marco NeuralBench sobre el conjunto BCI Competition IV-2a (tarea de imaginación motora, referencia Tangermann2012Review). El entrenamiento emplea una partición cruzada entre sujetos (`SklearnSplit` por sujeto, con 20 % de validación y 20 % de test) y una ventana de 3,0 s a partir de 2,5 s, con frecuencia de muestreo de 200 Hz.

Su relevancia es metodológica: sirve como punto de referencia reproducible de un modelo pequeño de EEG bajo un protocolo estandarizado y con división independiente del sujeto. Los resultados son modestos (exactitud de test de 0,3646 para la semilla 34 subida, frente a 0,5 esperado por azar en una tarea de cuatro clases), algo que el propio autor advierte al señalar que los modelos entrenados desde cero sin pesos preentrenados suelen quedar cerca del azar en configuración cross-subject.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SlimSeiz: red neuronal con adaptación de canales y bloques Mamba mejorados (según el artículo de referencia) |
| Parametros totales | 104.740 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 3,0 s con inicio en 2,5 s y muestreo a 200 Hz |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 0,44 MB) más `config.yaml`, safetensors: no disponible |
| Tarea y conjunto | BCI Competition IV-2a (Tangermann2012Review), imaginación motora |
| Partición | Cross-subject (`SklearnSplit` por sujeto), val=0,2, test=0,2 |
| Inicialización | Entrenamiento desde cero, sin pesos preentrenados |
| Optimización | Hasta 30 épocas, early stopping con paciencia 10 sobre `val/bal_acc` |
| Semilla subida | 34 (mejor checkpoint de la ejecución con semillas 33, 34 y 35) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la familia SlimSeiz descrita en arXiv:2410.09998, que propone una red compacta con adaptación de canales y una red aumentada con Mamba para predicción de crisis epilépticas. En esta replicación se aplica la misma clase (`SlimSeiz`, referencia `braindecode/braindecode#2145`) a una tarea distinta, imaginación motora sobre BCI Competition IV-2a, con 104.740 parámetros totales en el checkpoint publicado.

El entrenamiento se realizó íntegramente desde cero con inicialización aleatoria, sin cargar pesos preentrenados de niveles anteriores. El preprocesado y la evaluación los gestiona NeuralBench: ventana de 3,0 s que comienza en 2,5 s sobre señales muestreadas a 200 Hz, división cruzada entre sujetos y métricas de validación y de test almacenadas junto al checkpoint. No consta uso de RLHF, DPO ni ajuste por preferencias, ya que no se trata de un modelo generativo de lenguaje. Los commits de referencia son `a70d83f546228b706e474f8d3342e82c2894f63e` para `neuralbench`/`neuraltrain` y `7b062b84f0b71730967f36e7dde620da3a297d75` para `braindecode`.

## Capacidades

- Clasificación de señales EEG en tareas de imaginación motora sobre BCI Competition IV-2a (cuatro clases) bajo protocolo cross-subject.
- Clasificación/regresión binaria de crisis epilépticas según el diseño SlimSeiz descrito en el artículo (evaluado allí sobre CHB-MIT y SRH-LEI con 8 canales seleccionados y segmentos de 5 s).
- Adaptación de canales dentro de la arquitectura, pensada para variar el número de electrodos sin reentrenar desde cero (ventaja declarada en el artículo de referencia).
- Modelo compacto: 104.740 parámetros en el checkpoint publicado, apto para entornos con memoria muy limitada.
- No dispone de generación de texto, tool calling, agentes, capacidades multimodales ni soporte multilingüe.
- Reproducibilidad de protocolo: incluye `config.yaml` con la configuración completa de NeuralBench/`exca` y la semilla utilizada.

## Casos de uso

- Reproducción de la línea base SlimSeiz en imaginación motora: sirve para comprobar que la implementación del modelo y del pipeline NeuralBench produce resultados coherentes con los publicados antes de introducir cambios en el preprocesado o la ventana temporal.
- Investigación en decodificación EEG cross-subject: con una partición por sujeto, permite estudiar la caída de rendimiento al generalizar a sujetos no vistos, un punto crítico en interfaces cerebro-computadora.
- Selección de electrodos y canales: la adaptación de canales de la arquitectura permite evaluar configuraciones reducidas de sensores, algo relevante para cascos EEG de bajo coste.
- Punto de partida para ajuste fino: al ser un checkpoint pequeño y con licencia MIT, se pueden cargar sus pesos en un entrenamiento por sujeto o con más épocas sobre BCI IV-2a como inicialización.
- Detección de crisis en dispositivos con recursos restringidos, en la línea del artículo original, si se reentrena o valida con datos de EEG clínicos como CHB-MIT o SRH-LEI.
- Docencia y benchmarking de modelos ligeros para señales fisiológicas: la brevedad del archivo (0,44 MB) y la configuración explícita lo hacen adecuado para comparar arquitecturas pequeñas bajo el mismo esquema de evaluación.
- Integración en pipelines de neuroingeniería con `braindecode` y PyTorch Lightning: el checkpoint y el YAML se cargan directamente en el ecosistema del autor.

## Benchmarks y rendimiento

| Metrica | Semilla 34 (subida) | Media ± desviación (3 semillas: 33, 34, 35) |
|---|---:|---:|
| test/acc | 0,3646 | 0,3313 ± 0,0294 |
| test/bal_acc | 0,3646 | 0,3313 ± 0,0294 |
| test/f1_score_macro | 0,3539 | 0,3179 ± 0,0313 |
| test/f1_score_micro | 0,3646 | 0,3313 ± 0,0294 |
| test/auroc | 0,6570 | 0,6355 ± 0,0233 |
| test/auprc | 0,3867 | 0,3661 ± 0,0247 |
| test/loss | 1,3358 | 1,3521 ± 0,0184 |
| val/bal_acc | 0,3576 | 0,3391 ± 0,0191 |

El artículo de referencia incluye resultados en CHB-MIT (8 canales seleccionados, segmentos de 5 s, 21,2K parámetros según la tabla II) y SRH-LEI (tabla III), pero las cifras concretas no figuran en la información proporcionada, por lo que no se reproducen aquí. El autor advierte que los resultados de NeuralBench no son comparables a configuraciones within-subject o dependientes del sujeto del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, en el orden de decenas de megabytes, dado un checkpoint de 0,44 MB y 104.740 parámetros; no se han publicado medidas de pico de memoria.
- GPU recomendadas: cualquier GPU disponible; el autor menciona entrenamientos en HPU (ejecución `wave2-hpu-fastback/slimseiz_bci2a`), pero el modelo cabe igualmente en una CPU.
- GPU de consumo: cabe en cualquier GPU de consumo, incluso integradas, y puede ejecutarse solo con CPU.
- Opciones de despliegue: PyTorch Lightning (`torch.load` del `best.ckpt`), `braindecode` para la carga de datos y `neuralbench`/`neuraltrain` para la reproducción del protocolo. No se documentan exportaciones a GGUF, ONNX ni despliegue en vLLM/Ollama/TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no constan mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlimSeiz replicado en BCI2A (este) | 104.740 | Ventana de 3,0 s a 200 Hz | test/acc 0,3646 (seed 34); AUROC 0,6570 | MIT | Hugging Face `braindecode/slimseiz-replicated-bci2a` |
| SlimSeiz en CHB-MIT (tabla II del paper) | 21,2K | Segmentos de 5 s, 8 canales | no disponible en la información proporcionada | MIT (a nivel del repositorio) | No se indica checkpoint público en la información |
| SlimSeiz en SRH-LEI (tabla III del paper) | no disponible | Segmentos de 5 s, 8 canales | no disponible en la información proporcionada | no disponible | No se indica checkpoint público en la información |
| Modelos de referencia de `braindecode` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de cifras de otros modelos comparables en la información proporcionada, por lo que la tabla se limita a los datos del propio artículo y del repositorio.

## Limitaciones y advertencias

- Rendimiento cercano al azar: en una tarea de cuatro clases, la exactitud de test de 0,3646 está solo modestamente por encima de 0,25, y el AUROC de 0,6570 indica discriminación débil. No debe usarse como sistema de diagnóstico.
- Configuración cross-subject: los resultados no son comparables con evaluaciones within-subject ni dependientes del sujeto; el autor lo advierte explícitamente.
- Entrenado desde cero: no carga pesos preentrenados, lo que limita por defecto su rendimiento frente a modelos de base ajustados.
- Licencia MIT: permite uso comercial, modificación y redistribución con conservación del aviso de copyright y del texto de licencia; no obstante, la licencia no cubre los datos de EEG de terceros empleados en el entrenamiento (BCI Competition IV-2a), cuyas condiciones de uso son independientes.
- Ámbito restringido: solo operación sobre señales EEG con las características del conjunto (200 Hz, ventana concreta, montaje concreto); cualquier cambio de muestreo, duración o canales exige reentrenamiento o preprocesado específico.
- Sesgos y generalización: no hay información sobre la composición demográfica de los sujetos de BCI IV-2a en esta ficha, y un modelo con estos parámetros y este protocolo no garantiza generalización clínica.
- Riesgo de sobreajuste: con 30 épocas y 104.740 parámetros, la variabilidad entre semillas (±0,0294 en exactitud) es apreciable; conviene reportar media y desviación de varias semillas.
- Documentación incompleta: no se publican idiomas, cuantizaciones, latencia ni datos de despliegue, y el modelo no tiene ni descargas ni «likes» registrados, por lo que su validación por terceros es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/slimseiz-replicated-bci2a
- Artículo: https://arxiv.org/abs/2410.09998
- Repositorio de referencia del modelo: https://github.com/braindecode/braindecode (issue/PR `braindecode/braindecode#2145`)
- Ejecución de entrenamiento: `wave2-hpu-fastback/slimseiz_bci2a` (semillas 33, 34, 35)
- Conjunto de datos: BCI Competition IV-2a (Tangermann2012Review)
