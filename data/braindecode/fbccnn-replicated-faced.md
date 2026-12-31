# braindecode/fbccnn-replicated-faced

## Resumen

FBCCNN (replicated on FACED) es un checkpoint de replicacion supervisada del modelo de clasificacion de senales EEG FBCCNN, entrenado con el framework NeuralBench sobre el conjunto de datos FACED (Chen2023Large) para la tarea de reconocimiento de emociones. Lo publica el proyecto braindecode dentro de su iniciativa NeuralBench, que estandariza protocolos de evaluacion para modelos de decodificacion de senales cerebrales.

El modelo es una red convolucional de 2.183.501 parametros entrenada desde cero (sin pesos preentrenados), con ventanas de 5 segundos a 120 Hz y una division de datos predefinida por el estudio. Su relevancia reside en que sirve como referencia reproducible de un protocolo concreto: el checkpoint adjunto obtiene un accuracy de test de 0,1378 (AUROC 0,5334), lo que situa el rendimiento cerca del azar en un problema de clasificacion multiclase, un resultado relevante para calibrar expectativas sobre modelos entrenados desde cero en este tipo de tareas.

No se trata de un modelo de lenguaje: no genera texto ni soporta tool calling. Es un clasificador de senales EEG cuyo unico proposito es la investigacion en decodificacion neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (FBCCNN, red convolucional para EEG) |
| Parametros totales | 2.183.501 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 5,0 s a 120 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de senales EEG) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 8,76 MB) |

## Arquitectura y entrenamiento

FBCCNN es una red convolucional disenada para clasificacion de senales EEG, implementada en braindecode (PR `braindecode/braindecode#2001`). El checkpoint se entreno desde cero con inicializacion aleatoria, sin cargar pesos preentrenados de ningun modelo upstream.

El entrenamiento se realizo con NeuralBench sobre FACED (Chen2023Large) para la tarea `emotion`, usando la division train/val/test predefinida del estudio, ventanas de 5,0 segundos con `sfreq=120,0 Hz` y `start=0,0 s`. La optimizacion se extendio hasta 60 epocas con early stopping (paciencia 15) monitorizando `val/bal_acc`. El checkpoint subido corresponde a la semilla 35, la mejor de una ejecucion con tres semillas (33, 34, 35) en `wave2a/fbccnn_faced`. El repositorio incluye tambien un `config.yaml` con la configuracion completa de NeuralBench/`exca` y las referencias de commit de `neuralbench`/`neuraltrain` (`a70d83f`) y `braindecode` (`7b062b8`).

El articulo de referencia es "Emotion Recognition Based on EEG Using Generative Adversarial Nets and Convolutional Neural Network" (Computational and Mathematical Methods in Medicine, 2021), que evalua el modelo con generacion adversarial (PSD-GAN) en DEAP y MAHNOB-HCI. La model card advierte explicitamente que los resultados de NeuralBench no son comparables con configuraciones within-subject del articulo, y que los modelos entrenados desde cero sin pesos publicados suelen rendir cerca del azar.

## Capacidades

- Clasificacion de emociones a partir de senales EEG (FACED, tarea `emotion`).
- Procesamiento de ventanas de 5,0 segundos a 120 Hz en el protocolo estandarizado de NeuralBench.
- Implementacion dentro del ecosistema braindecode (compatible con las utilidades de carga y evaluacion del proyecto).
- Reproduccion de un protocolo supervisado con semillas documentadas (33, 34, 35).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion academica en decodificacion EEG: sirve como checkpoint de referencia reproducible para comparar nuevas arquitecturas contra una linea base con protocolo estandarizado de NeuralBench.
- Validacion de pipelines de evaluacion: el modelo permite verificar que el entorno de carga de checkpoints Lightning, el preprocesado a 120 Hz y las ventanas de 5 segundos de FACED funcionan de extremo a extremo antes de entrenar modelos propios.
- Reproduccion y verificacion de resultados: con las semillas y commits documentados se puede replicar localmente la ejecucion y contrastar las metricas publicadas (por ejemplo, `test/acc` de 0,1378 para la semilla 35).
- Estudio de modelos entrenados desde cero: como ejemplo documentado de hasta donde llega una CNN pequena (2,18 M de parametros) en clasificacion de emociones con EEG bajo divisiones cross-subject o predefinidas.
- Analisis de calibracion y metricas: los valores de AUROC (0,5334) y AUPRC (0,1314) resultan utiles para estudiar el comportamiento de metricas en clasificacion desbalanceada y cerca del azar.
- Linea base para seleccion de ventana y muestreo: permite experimentos comparativos cambiando duracion de ventana o frecuencia de muestreo con un modelo de pocos millones de parametros que puede reentrenarse en GPU de consumo.

## Benchmarks y rendimiento

| Metrica | Semilla subida (35) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,1378 | 0,1202 ± 0,0162 (n=3) |
| `test/bal_acc` | 0,1378 | 0,1202 ± 0,0162 (n=3) |
| `test/f1_score_macro` | 0,1295 | 0,1122 ± 0,0193 (n=3) |
| `test/f1_score_micro` | 0,1378 | 0,1202 ± 0,0162 (n=3) |
| `test/auroc` | 0,5334 | 0,5213 ± 0,0105 (n=3) |
| `test/auprc` | 0,1314 | 0,1248 ± 0,0057 (n=3) |
| `test/loss` | 2,3654 | 2,4072 ± 0,1304 (n=3) |
| `val/bal_acc` | 0,2070 | 0,2050 ± 0,0060 (n=3) |

Los benchmarks del articulo original (DEAP y MAHNOB-HCI, casos con y sin PSD-GAN) no incluyen cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 8,76 MB en disco y el modelo tiene 2.183.501 parametros, por lo que cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU de datacenter; funciona en CPU y en GPU de consumo (cualquier RTX o incluso iGPU). A100, H100 o RTX 4090 son innecesarias salvo para barridos masivos de experimentos.
- Cabe en GPU de consumo: si, con margen amplio, en cualquier modelo.
- Opciones de despliegue: entorno Python con PyTorch y braindecode; el formato es un checkpoint de PyTorch Lightning (`best.ckpt`). No hay conversion a GGUF, ONNX ni soporte documentado en vLLM, llama.cpp, Ollama o TGI (son herramientas de modelos de lenguaje y no aplican).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano y la entrada (ventanas de 5 s a 120 Hz) se espera una inferencia de milisegundos en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FBCCNN replicado en FACED (este modelo) | 2.183.501 | Ventana de 5,0 s a 120 Hz | `test/acc` 0,1378 (AUROC 0,5334) | MIT | Hugging Face (braindecode) |
| FBCCNN original (articulo, entrenado con PSD-GAN en DEAP y MAHNOB-HCI) | no disponible | DEAP: 32 canales, 128 Hz, mapas espacio-frecuencia de 4 bandas | Cifras concretas no disponibles en la informacion proporcionada | no disponible | No disponible como checkpoint publico |
| Otras replicaciones de NeuralBench en FACED | no disponible | Protocolo NeuralBench (sfreq 120 Hz, 5,0 s) | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de otras arquitecturas comparables bajo el mismo protocolo NeuralBench.

## Limitaciones y advertencias

- Rendimiento cerca del azar: el `test/acc` de 0,1378 y el AUROC de 0,5334 indican que el modelo casi no aprende de forma util bajo el protocolo de NeuralBench; no debe usarse en aplicaciones reales de reconocimiento de emociones.
- Entrenado desde cero sin pesos preentrenados, lo que, segun la propia model card, suele producir modelos proximos al azar en este tipo de tareas.
- Protocolo distinto al del articulo: los resultados no son comparables con configuraciones within-subject o dependientes del sujeto del articulo original.
- Generalizacion limitada: evaluado sobre una unica tarea (`emotion`) y un unico dataset (FACED, Chen2023Large) con division predefinida; no hay evidencia de comportamiento en otros datasets o tareas EEG.
- Riesgo de sesgo heredado de los datos: FACED procede de un experimento con sujetos concretos; los sesgos de la poblacion de origen no estan analizados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero al tratarse de un modelo de investigacion con rendimiento cercano al azar, el uso en produccion no esta justificado.
- Repositorio sin senales de comunidad: 0 descargas y 0 likes en el momento de la consulta; no hay soporte documentado ni ejemplos de uso.
- No contiene informacion sobre idiomas ni datos de sesgo porque no son aplicables a un clasificador de senales EEG.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/fbccnn-replicated-faced
- Pull request de FBCCNN en braindecode: https://github.com/braindecode/braindecode/pull/2001
- Articulo de referencia: https://doi.org/10.1155/2021/2520394
