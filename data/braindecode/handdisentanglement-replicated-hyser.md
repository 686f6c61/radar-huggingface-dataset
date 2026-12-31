# braindecode/handdisentanglement-replicated-hyser

## Resumen
HandDisentanglement (Replicated on Hyser HD-sEMG) es un checkpoint de investigacion publicado por el proyecto Braindecode dentro de su suite NeuralBench. No es un modelo de lenguaje, sino una red de aprendizaje profundo orientada a la decodificacion de gestos de mano a partir de senales de electromiografia de superficie de alta densidad (HD-sEMG) del conjunto de datos Hyser (Jiang2021Hyser). El modelo corresponde a la implementacion de la arquitectura `HandDisentanglement` propuesta en el issue `braindecode/braindecode#2167`, entrenada desde cero en la tarea de clasificacion de gestos con 12.725.026 parametros totales.

Su relevancia es metodologica: forma parte de una replicacion supervisada estandarizada cuyo objetivo es establecer lineas base reproducibles bajo un protocolo comun de NeuralBench (preprocesado fijo, division cross-subject por sujeto y ventana de 1,0 s a 1024 Hz). El checkpoint subido corresponde a la semilla 34, seleccionada como mejor resultado de una ejecucion de tres semillas (33, 34, 35).

Los resultados obtenidos son muy bajos: precision de test de 0,0580 frente a 10 clases de gestos, lo que equivale practicamente a azar. Esto convierte al modelo en una referencia negativa util para la comunidad, no en una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HandDisentanglement (implementacion en Braindecode, PR #2167); tipo concreto de red no disponible |
| Parametros totales | 12.725.026 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 1,0 s a 1024 Hz; no es un transformer de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante de PyTorch Lightning, 50,91 MB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 50,91 MB, SHA256 `43ee7f26079bcd5584cf3e601a09c67b8d97a9dc0dc09aba82250b4374bc8901`) y `config.yaml` con la configuracion completa de NeuralBench / `exca` |

## Arquitectura y entrenamiento
El modelo implementa `HandDisentanglement` segun la propuesta del PR `braindecode/braindecode#2167`, entrenado con la libreria NeuralBench sobre el conjunto Hyser HD-sEMG (Jiang2021Hyser), tarea `gesture`. Se inicializa desde cero con pesos aleatorios, sin cargar ningun checkpoint preentrenado aguas arriba.

El protocolo de entrenamiento es el siguiente: ventana de entrada de 1,0 s con frecuencia de muestreo `sfreq=1024.0 Hz` y `start=0.0 s`; division de datos `SklearnSplit` agrupando por `subject` con `val=0.2` y `test=0.2` (evaluacion cross-subject); hasta 60 epocas con parada temprana de paciencia 15 monitorizando `val/bal_acc`. El checkpoint publicado corresponde a la semilla 34, elegida como mejor de la ejecucion de tres semillas. Commits de referencia: `neuralbench` / `neuraltrain` en `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` en `7b062b84f0b71730967f36e7dde620da3a297d75`.

La model card explica que NeuralBench evalua con preprocesado estandarizado y divisiones cross-subject o predefinidas por el estudio, por lo que los resultados no son directamente comparables con configuraciones within-subject o subject-dependent del articulo original (J. Neuroeng. Rehabil. 2024, DOI 10.1186/s12984-024-01526-3).

## Capacidades
- Clasificacion de gestos de mano (10 gestos dinamicos) a partir de senales HD-sEMG de 1,0 s.
- Inferencia supervisada sobre ventanas de senal en bruto tras el preprocesado de NeuralBench.
- Extraccion de representaciones latentes internas (no se han publicado evaluaciones especificas de esas representaciones en la informacion disponible).
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento simbolico, codigo, matematicas ni conversacion.
- No dispone de tool calling, function calling ni soporte de agentes.
- No tiene capacidades multilingues, de vision, audio ni modo de razonamiento.
- Entrenado y evaluado en un unico conjunto de datos (Hyser HD-sEMG, 20 sujetos), sin validacion fuera de dominio publicada.

## Casos de uso
- Linea base de referencia en investigacion de EMG: sirve para comparar futuras arquitecturas de decodificacion de gestos bajo el mismo protocolo NeuralBench (ventana de 1,0 s, 1024 Hz, split cross-subject).
- Reproducibilidad de experimentos: al publicar checkpoint, configuracion y commit, otro grupo puede reproducir exactamente la ejecucion de la semilla 34 y la media de tres semillas.
- Diagnostico de fugas de datos: sus resultados cercanos a azar permiten verificar que un pipeline de evaluacion no esta filtrando informacion entre sujetos.
- Pruebas de integracion en la suite Braindecode/NeuralBench: el modelo puede usarse en tests automaticos del framework para validar cargas de checkpoints, configuraciones `exca` y calculo de metricas.
- Estudio de arquitecturas de disentanglement en biosenales: el checkpoint permite analizar como una red con 12,7 M de parametros se comporta en clasificacion cross-subject de 10 clases antes de aplicar mejoras de preentrenamiento o aumento de datos.
- Formacion y docencia: ejercicio practico sobre protocolos de evaluacion en neurotecnologia y sobre la diferencia entre resultados within-subject y cross-subject.
- Analisis de metricas en escenarios desbalanceados: sus valores de AUROC (0,5490) y AUPRC (0,0447) permiten practicar la interpretacion de curvas ROC y PR cuando la precision ronda el azar.

## Benchmarks y rendimiento
Resultados publicados en la model card para la semilla subida (34) y la media de tres semillas:

| Metrica | Semilla 34 | Media de 3 semillas ± desv. tip. |
|---|---:|---:|
| `test/acc` | 0,0580 | 0,0520 ± 0,0052 (n=3) |
| `test/bal_acc` | 0,0579 | 0,0519 ± 0,0051 (n=3) |
| `test/f1_score_macro` | 0,0553 | 0,0488 ± 0,0060 (n=3) |
| `test/f1_score_micro` | 0,0580 | 0,0520 ± 0,0052 (n=3) |
| `test/auroc` | 0,5490 | 0,5449 ± 0,0042 (n=3) |
| `test/auprc` | 0,0447 | 0,0439 ± 0,0007 (n=3) |
| `test/loss` | 4,4149 | 4,6766 ± 0,3281 (n=3) |
| `val/bal_acc` | 0,0580 | 0,0544 ± 0,0032 (n=3) |

La model card no incluye cifras numericas de los benchmarks del articulo original: las entradas de la tabla del paper (Hyser HD-sEMG, 20 sujetos, 10 gestos dinamicos; entrada en forma de onda bruta en la Tabla 2 con KNN/SVM/RF sobre el latente de patron, envolvente RMS de sEMG / STFT / todas las caracteristicas en dominio temporal en la Tabla 2, y concatenacion STFT + dominio temporal en el clasificador en la Tabla 3) aparecen sin valores en la informacion disponible. Ademas, la propia model card advierte de que los modelos entrenados desde cero sin pesos liberados suelen quedar cerca del azar bajo el protocolo NeuralBench.

## Requisitos de hardware
- VRAM estimada para inferencia: del orden de decenas de megas para los pesos (25,45 MB de parametros en float32 para 12,7 M parametros; el checkpoint ocupa 50,91 MB) mas las activaciones asociadas a lotes de senales de 1,0 s a 1024 Hz, cuyo tamano depende del numero de canales HD-sEMG (no detallado en la model card).
- GPU recomendada: cualquiera con al menos 1 GB de VRAM; un portatil con GPU integrada o incluso CPU es suficiente para inferencia por lotes pequenos.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3090, RTX 3060, GTX 1650 y similares; tambien en Apple Silicon y en CPU.
- Opciones de despliegue: carga directa con PyTorch y PyTorch Lightning; exportacion a TorchScript u ONNX inferida pero no documentada. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones; a juzgar por el tamano, la inferencia es trivial en terminos de computo comparada con modelos generativos.
- Para reproducir el entrenamiento (60 epocas, 12,7 M de parametros) una GPU de consumo es suficiente segun el tamano del modelo, aunque no se documentan tiempos reales.

## Comparativa con modelos similares
No se han publicado modelos comparables en la informacion disponible. Dentro del mismo ecosistema NeuralBench existirian otros checkpoints de Braindecode entrenados bajo el mismo protocolo, pero no se dispone de sus cifras ni de enlaces que permitan una comparativa cuantitativa. A modo de referencia cualitativa frente al articulo original del que se deriva el metodo:

| Aspecto | Este checkpoint | Configuracion del articulo (J. Neuroeng. Rehabil. 2024) |
|---|---|---|
| Datos | Hyser HD-sEMG, 20 sujetos, 10 gestos | Hyser HD-sEMG, 20 sujetos, 10 gestos |
| Division | Cross-subject por sujeto (val=0,2, test=0,2) | Within-subject / subject-dependent |
| Entrada | Ventana de 1,0 s a 1024 Hz, senal en bruto | Onda bruta, envolvente RMS, STFT, dominio temporal, concatenaciones |
| Inicializacion | Aleatoria, desde cero | No disponible |
| Licencia | MIT | No disponible |
| Resultados | Precision de test 0,0580; AUROC 0,5490 | Valores no disponibles en la informacion proporcionada |

## Limitaciones y advertencias
- Rendimiento practicamente aleatorio en la tarea objetivo (acc 0,0580 con 10 clases), por lo que no es apto para uso productivo en control de protesis ni en interfaces cerebro-maquina.
- No se han liberado pesos preentrenados: el modelo se entrena desde cero y la propia model card advierte de que este tipo de checkpoints suele quedar cerca del azar bajo el protocolo NeuralBench.
- Evaluacion exclusivamente cross-subject en un unico conjunto (Hyser HD-sEMG); no hay validacion fuera de dominio ni en otros conjuntos de EMG.
- Los resultados no son comparables con los del articulo original, que emplea configuraciones within-subject o subject-dependent.
- Riesgo elevado de sobreajuste al conjunto de evaluacion y de interpretaciones erroneas si se comparan metricas sin atender a la diferencia de protocolo.
- Licencia MIT, permisiva para uso comercial y modificacion; sin embargo, las condiciones de uso de los datos Hyser subyacentes no se detallan en la model card y deben verificarse en la fuente original.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal. Los habituales riesgos de alucinacion o sesgos linguisticos no aplican, pero si existe el riesgo de sesgos derivados de los 20 sujetos del conjunto y de la instrumentacion HD-sEMG empleada.
- La ausencia de pipeline declarado en Hugging Face y de documentacion de preprocesado fuera de `config.yaml` complica la reutilizacion directa sin la libreria NeuralBench.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/braindecode/handdisentanglement-replicated-hyser
- Repositorio Braindecode (issue / PR de referencia `#2167`): https://github.com/braindecode/braindecode/issues/2167
- Articulo asociado: Exploring pattern-specific components associated with hand gestures through different sEMG measures, Journal of NeuroEngineering and Rehabilitation (2024): https://doi.org/10.1186/s12984-024-01526-3
- Otros enlaces (NeuralBench, NeuralTrain, demo o documentacion adicional): no disponibles en la informacion proporcionada.
