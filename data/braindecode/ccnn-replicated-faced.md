# braindecode/ccnn-replicated-faced

## Resumen

CCNN (Replicated on FACED) es un checkpoint de replicacion supervisada del modelo CCNN (Continuous Convolutional Neural Network) entrenado con NeuralBench sobre el conjunto de datos FACED (Chen2023Large), dentro de la tarea de reconocimiento de emociones a partir de senales EEG. Lo publica la organizacion braindecode en Hugging Face y forma parte de un esfuerzo de estandarizacion de protocolos de evaluacion para modelos de decodificacion neuronal.

El modelo resuelve un problema de clasificacion supervisada: predecir la etiqueta de emocion a partir de ventanas de 5 segundos de EEG muestreadas a 120 Hz. Se entrena desde cero (inicializacion aleatoria, sin pesos preentrenados) con hasta 60 epocas y parada temprana por `val/bal_acc`. Su relevancia es metodologica: sirve como referencia reproducible del rendimiento de una arquitectura convolucional clasica bajo el protocolo estandarizado de NeuralBench, no como un modelo listo para produccion.

Cuenta con 6.851.081 parametros totales, licencia MIT y se distribuye como checkpoint de PyTorch Lightning (`best.ckpt`, 27,41 MB) junto con la configuracion completa de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional continua (CCNN) para EEG con entrada 3D |
| Parametros totales | 6.851.081 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 5,0 s a 120 Hz (`sfreq=120.0 Hz`, `start=0.0 s`, `duration=5.0 s`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senal EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`) |

## Arquitectura y entrenamiento

CCNN es una red convolucional disenada especificamente para EEG, originalmente propuesta en el articulo "Continuous Convolutional Neural Network with 3D Input for EEG-Based Emotion Recognition" (ICONIP 2018). Procesa la senal EEG con una representacion de entrada tridimensional que preserva la estructura espacial de los canales junto con la dimension temporal, en lugar de aplanar los electrodos en un vector. El checkpoint subido tiene 6.851.081 parametros.

El entrenamiento se realizo con NeuralBench sobre FACED (Chen2023Large) en la tarea `emotion`, usando la particion predefinida de entrenamiento/validacion/test del estudio. Se entreno desde cero hasta un maximo de 60 epocas con parada temprana (paciencia 15) monitorizando `val/bal_acc`. El checkpoint subido corresponde a la semilla 34, la mejor de una ejecucion de tres semillas (33, 34, 35) en `wave2a/ccnn_faced`. El repositorio fija las versiones de `neuralbench`/`neuraltrain` (commit `a70d83f546228b706e474f8d3342e82c2894f63e`) y de `braindecode` (commit `7b062b84f0b71730967f36e7dde620da3a297d75`).

## Capacidades

- Clasificacion supervisada de emociones a partir de ventanas de EEG de 5 segundos a 120 Hz.
- Extraccion de caracteristicas espacio-temporales mediante convoluciones sobre entrada EEG 3D.
- Evaluacion reproducible bajo el protocolo estandarizado de NeuralBench (preprocesado comun y particiones cross-subject o predefinidas por el estudio).
- Inferencia sobre checkpoints de PyTorch Lightning.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: es un modelo discriminativo de senal.

## Casos de uso

- Linea base reproducible en investigacion de decodificacion EEG: sirve para comparar nuevas arquitecturas frente a una CNN clasica bajo el mismo protocolo NeuralBench y el mismo split de FACED.
- Validacion de pipelines de evaluacion: al incluir la configuracion completa y los commits de referencia, permite reproducir exactamente las metricas reportadas y auditar el pipeline de preprocesado.
- Estudio de brechas de rendimiento en EEG: con `test/bal_acc` de 0,1133 frente a `val/bal_acc` de 0,2665, es util para analizar sobreajuste y generalizacion cross-subject.
- Docencia y formacion en decodificacion neuronal: ejemplo compacto (6,85 M de parametros, 27,41 MB) para explicar el diseno de CNNs para EEG y la evaluacion con metricas balanceadas.
- Punto de partida para reentrenamiento: al entrenarse desde cero y con licencia MIT, puede usarse como base para experimentos de ajuste en otros conjuntos EEG.
- Referencia de ablacion: permite comparar el efecto de tecnicas de aumento de datos o regularizacion frente a una configuracion fija de 60 epocas y paciencia 15.

## Benchmarks y rendimiento

Metricas reportadas en la model card para el checkpoint subido (semilla 34) y la media de 3 semillas:

| Metrica | Semilla 34 | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,1133 | 0,1096 ± 0,0058 |
| `test/bal_acc` | 0,1133 | 0,1096 ± 0,0058 |
| `test/f1_score_macro` | 0,1110 | 0,1081 ± 0,0048 |
| `test/f1_score_micro` | 0,1133 | 0,1096 ± 0,0058 |
| `test/auroc` | 0,5168 | 0,5152 ± 0,0065 |
| `test/auprc` | 0,1194 | 0,1199 ± 0,0031 |
| `test/loss` | 3,0191 | 2,8992 ± 0,1701 |
| `val/bal_acc` | 0,2665 | 0,2731 ± 0,0089 |

No se han publicado en la informacion disponible resultados de benchmarks del articulo original (DEAP y DREAMER) con cifras concretas; la model card solo enumera los conjuntos y configuraciones evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado un modelo de 6,85 M de parametros (checkpoint de 27,41 MB en precision de entrenamiento).
- GPU recomendadas: cualquier GPU consumer o integrada es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (GTX 10xx en adelante) y tambien en CPU para inferencia por lotes.
- Opciones de despliegue: carga directa de checkpoints de PyTorch Lightning mediante braindecode; no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de senal).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio / tarea | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| CCNN (esta replicacion, FACED) | 6.851.081 | EEG, emocion | Ventana de 5 s a 120 Hz | MIT | Checkpoint abierto en Hugging Face |
| CCNN original | no disponible | EEG, emocion (DEAP, DREAMER) | Ventana de 1,0 s a 128 Hz | no disponible | Articulo ICONIP 2018 |
| Otros modelos NeuralBench sobre FACED | no disponible | EEG, emocion | Ventana de 5 s a 120 Hz | no disponible | Repositorio NeuralBench |

No se dispone de cifras de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento cercano al azar en test: `test/acc` de 0,1133 y `auroc` de 0,5168 indican que el modelo no generaliza a sujetos no vistos; la propia model card advierte de que los modelos entrenados desde cero sin pesos preentrenados suelen quedar cerca del azar.
- Fuerte brecha entre validacion y test (`val/bal_acc` 0,2665 frente a `test/bal_acc` 0,1133), indicativa de sobreajuste y de diferencias de distribucion entre particiones.
- Los resultados no son comparables con configuraciones within-subject o subject-dependent de articulos anteriores, ni con las cifras publicadas en DEAP o DREAMER, porque NeuralBench aplica preprocesado estandarizado y particiones cross-subject o predefinidas.
- No es un modelo de uso general: no genera texto, no soporta tool calling ni agentes, y no debe emplearse fuera de tareas de clasificacion EEG.
- Al tratarse de un estudio de replicacion con una unica configuracion de semilla subida, la incertidumbre estadistica es alta (desviaciones estandar de hasta 0,17 en `test/loss`).
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo carece de garantias de idoneidad clinica o de produccion; cualquier uso en contextos medicos requeriria validacion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/ccnn-replicated-faced
- Pull request de CCNN en braindecode: https://github.com/braindecode/braindecode/pull/2001
- Repositorio braindecode: https://github.com/braindecode/braindecode
- Articulo original (ICONIP 2018): https://doi.org/10.1007/978-3-030-04239-4_39
