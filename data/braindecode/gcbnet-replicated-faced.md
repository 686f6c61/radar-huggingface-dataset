# braindecode/gcbnet-replicated-faced

## Resumen

GCBNet (replicated on FACED) es un checkpoint supervisado del modelo GCBNet, una red de convolucion en grafo y red amplia (graph convolutional broad network) disenada para clasificacion de senales EEG, en concreto para reconocimiento de emociones. Lo publica el proyecto braindecode dentro del banco de pruebas NeuralBench, y corresponde a la implementacion de la PR `braindecode/braindecode#1999`. El modelo se ha entrenado desde cero sobre el conjunto de datos FACED (referencia Chen2023Large), tarea `emotion`.

Con apenas 198.010 parametros totales, no es un modelo de lenguaje ni un modelo generativo: es un clasificador de senales EEG de ventana corta (5,0 s a 120 Hz) pensado para replicar resultados de investigacion en condiciones estandarizadas. Su relevancia es metodologica: permite comparar arquitecturas EEG bajo un protocolo comun de preprocesado y divisiones de datos predefinidas, aunque los resultados obtenidos estan cerca del azar, lo que subraya la dificultad del escenario cross-subject sin pesos preentrenados.

El checkpoint subido corresponde a la semilla 35, la mejor de una ejecucion con tres semillas (33, 34 y 35) del experimento `wave2a/gcbnet_faced`. El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face y el archivo `best.ckpt` pesa 0,80 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph convolutional broad network (GCBNet) para clasificacion de EEG |
| Parametros totales | 198.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 5,0 s a 120 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senales, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`best.ckpt`, 0,80 MB) |

## Arquitectura y entrenamiento

GCBNet es una red de convolucion en grafo combinada con una estructura de red amplia (broad network), propuesta originalmente en el articulo "GCB-Net: Graph Convolutional Broad Network and Its Application in Emotion Recognition" (IEEE Transactions on Affective Computing, 13(1), 379-388, 2022). El modelo opera sobre ventanas de senal EEG de 5,0 s con frecuencia de muestreo de 120,0 Hz, comenzando en `start=0.0 s`.

El entrenamiento se ha realizado desde cero, con inicializacion aleatoria y sin cargar pesos preentrenados. La optimizacion se prolongo hasta un maximo de 60 epocas, con parada temprana de paciencia 15 sobre la metrica `val/bal_acc`. Se utiliza la division predefinida train/val/test del estudio FACED (Chen2023Large) para la tarea `emotion`. El checkpoint subido es el mejor de la semilla 35 dentro de una ejecucion de tres semillas (33, 34, 35). El framework de ejecucion es NeuralBench/`excatrain`, con commits de referencia `neuralbench`/`neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`.

## Capacidades

- Clasificacion de emociones a partir de senales EEG multicanal en ventanas de 5,0 s a 120 Hz.
- Extraccion de caracteristicas espacio-temporales mediante convolucion en grafo sobre la topologia de electrodos.
- Inferencia supervisada en un esquema de division predefinida por estudio (no cross-subject adaptativo).
- Integracion con el ecosistema braindecode y con el protocolo de evaluacion NeuralBench.
- No dispone de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni capacidades de agente.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Replicacion de resultados academicos en reconocimiento de emociones con EEG: el checkpoint permite reproducir la metrica reportada sobre FACED (Chen2023Large) con la division predefinida del estudio y comparar frente a otras arquitecturas del banco NeuralBench.
- Linea base en experimentos de comparacion de arquitecturas EEG: al tener 198.010 parametros y entrenamiento desde cero, sirve como referencia de bajo coste computacional para medir si una arquitectura mas compleja mejora la precision en la misma tarea.
- Validacion de pipelines de preprocesado: al fijar `sfreq=120.0 Hz` y ventana de 5,0 s, se puede usar para comprobar que un pipeline propio de filtrado, segmentacion y normalizacion produce entradas compatibles con el modelo.
- Docencia e investigacion en interfaces cerebro-computador: el tamano reducido del checkpoint (0,80 MB) y su licencia MIT facilitan su uso en practicas de laboratorio sobre clasificacion de senales biomedicas.
- Auditoria de protocolos de evaluacion: sus metricas cercanas al azar en el escenario cross-subject permiten ilustrar la diferencia entre evaluacion within-subject y evaluacion estandarizada, y documentar el impacto del desbalanceo de clases en `bal_acc` y AUROC.
- Punto de partida para ajuste fino en nuevos conjuntos de datos EEG: el checkpoint puede inicializar un entrenamiento supervisado en otro corpus de emociones o en una tarea relacionada, aunque el autor advierte de que los modelos entrenados desde cero sin pesos preentrenados rinden cerca del azar.

## Benchmarks y rendimiento

Metricas reportadas por el autor en NeuralBench sobre FACED (Chen2023Large), tarea `emotion`:

| Metrica | Semilla subida (35) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,1400 | 0,1230 ± 0,0151 (n=3) |
| `test/bal_acc` | 0,1400 | 0,1230 ± 0,0151 (n=3) |
| `test/f1_score_macro` | 0,1348 | 0,1188 ± 0,0146 (n=3) |
| `test/f1_score_micro` | 0,1400 | 0,1230 ± 0,0151 (n=3) |
| `test/auroc` | 0,5205 | 0,5203 ± 0,0034 (n=3) |
| `test/auprc` | 0,1237 | 0,1229 ± 0,0034 (n=3) |
| `test/loss` | 2,3590 | 2,3612 ± 0,0109 (n=3) |
| `val/bal_acc` | 0,2989 | 0,2924 ± 0,0084 (n=3) |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en NeuralBench ni datos numericos de los benchmarks del articulo original para SEED o DREAMER: la model card menciona esos conjuntos (SEED con 15 sujetos y 3 clases, 62 canales, caracteristicas DE de 5 bandas y ventanas de 1,0 s; DREAMER con 23 sujetos, 14 canales y caracteristicas DE/PSD precalculadas) pero no incluye cifras.

## Requisitos de hardware

- Inferencia en CPU: viable. Con 198.010 parametros y un checkpoint de 0,80 MB, el modelo cabe holgadamente en memoria RAM y no requiere GPU dedicada.
- VRAM estimada en GPU: inferior a 1 GB, incluyendo activaciones para lotes pequenos de ventanas EEG de 5,0 s.
- GPU recomendadas: no se requieren; cualquier GPU consumer (GTX 10xx en adelante, RTX 20xx/30xx/40xx) es sobrada. En entornos de investigacion, A100 o H100 no aportan ventaja practica por el tamano del modelo.
- Cabe en cualquier GPU consumer, e incluso en dispositivos de borde, por el reducido numero de parametros.
- Opciones de despliegue: el checkpoint es de PyTorch Lightning (`.ckpt`) y se carga con el ecosistema braindecode; no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye resultados de modelos comparables sobre el mismo protocolo NeuralBench. Las referencias del autor se limitan al articulo original de GCBNet, cuyos benchmarks sobre SEED y DREAMER no se incluyen con cifras y que emplean un protocolo distinto (within-subject o dependiente del sujeto), no comparable segun la propia nota del autor.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad | Rendimiento comparable |
|---|---|---|---|---|---|
| GCBNet (replicated on FACED) | 198.010 | Ventana de 5,0 s a 120 Hz | MIT | Hugging Face (`braindecode/gcbnet-replicated-faced`) | `test/bal_acc` 0,1400 (semilla 35) |
| Otras arquitecturas braindecode en NeuralBench | no disponible | no disponible | no disponible | no disponible | no disponible |
| GCBNet original (articulo IEEE TAFFC 2022) | no disponible | Ventanas de 1,0 s en SEED | no disponible | Articulo cientifico | Cifras no incluidas en la informacion disponible |

## Limitaciones y advertencias

- Rendimiento cercano al azar: `test/acc` de 0,1400 y AUROC de 0,5205 en la semilla subida, con `test/loss` de 2,3590, indican una capacidad predictiva muy limitada en el protocolo estandarizado de NeuralBench.
- Evaluacion cross-subject y divisiones predefinidas: el autor advierte explicitamente de que los resultados no son comparables con configuraciones within-subject ni subject-dependent del articulo original.
- Entrenamiento desde cero sin pesos preentrenados: el autor senala que los modelos de fundamento entrenados asi y sin pesos publicados suelen quedar cerca del azar.
- Desbalanceo de clases: la diferencia entre `val/bal_acc` (0,2989) y `test/bal_acc` (0,1400) sugiere un problema de generalizacion y de distribucion de clases entre divisiones.
- Alta varianza entre semillas: la desviacion estandar de `test/acc` es de 0,0151 sobre tres semillas, con una media de 0,1230, lo que limita la fiabilidad de una unica ejecucion.
- Sin soporte multilingue ni de texto: es un clasificador de senales, no un modelo de lenguaje; no debe usarse para tareas de generacion.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. No obstante, el uso en aplicaciones clinicas o de salud reales requeriria validacion adicional, no cubierta por el autor.
- Uso responsable: los resultados de reconocimiento de emociones a partir de EEG son experimentales y no deben emplearse para toma de decisiones sobre personas.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/gcbnet-replicated-faced
- Repositorio braindecode: https://github.com/braindecode/braindecode
- PR de GCBNet en braindecode: https://github.com/braindecode/braindecode/pull/1999
- Articulo de referencia: https://doi.org/10.1109/TAFFC.2019.2937768
- Proyecto NeuralBench: no disponible en la informacion proporcionada
- Demo: no disponible
