# braindecode/convdip-replicated-ern

## Resumen

ConvDip (Replicated on ERP-CORE ERN) es un checkpoint supervisado de replicacion del modelo ConvDip, una red neuronal convolucional disenada originalmente para EEG source imaging (localizacion de fuentes neuronales a partir de senales EEG). Lo desarrolla el proyecto braindecode dentro del marco de evaluacion NeuralBench, y esta publicado en Hugging Face bajo el identificador `braindecode/convdip-replicated-ern`.

El checkpoint ha sido entrenado desde cero (sin pesos preentrenados) sobre la tarea ERN del dataset ERP-CORE (Kappenman2021ErpErn), con una ventana de 1 segundo a 100 Hz y un split cross-subject. El modelo es muy pequeno: 358.170 parametros totales, lo que lo hace apto para experimentacion reproducible en EEG y para servir como referencia de baseline en la comparativa NeuralBench.

Su relevancia ahora es metodologica: forma parte de un esfuerzo por estandarizar protocolos de evaluacion de modelos de EEG bajo preprocesamiento comun y splits por sujeto, y documenta explicitamente las metricas medias de tres semillas (33, 34 y 35), con la semilla 34 como checkpoint subido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (ConvDip) para EEG |
| Parametros totales | 358.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada: 1,0 s a 100 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (senales EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`) |

## Arquitectura y entrenamiento

ConvDip es una red neuronal convolucional propuesta en el articulo "ConvDip: A Convolutional Neural Network for Better EEG Source Imaging" (Frontiers in Neuroscience, 2021). En esta replicacion, el modelo se instancia dentro de braindecode (PR `braindecode/braindecode#2140`) y se entrena con NeuralBench sobre la tarea ERN (`ern`) del dataset ERP-CORE (Kappenman2021ErpErn). La inicializacion es aleatoria (from scratch), sin cargar pesos preentrenados.

El protocolo de entrenamiento usa un split cross-subject implementado con `SklearnSplit` por `subject` (validacion 0,2, test 0,2), senales remuestreadas a `sfreq=100.0 Hz` y ventanas de `start=0.0 s` con `duration=1.0 s`. La optimizacion se prolonga hasta 50 epocas con early stopping de paciencia 10 monitorizando `val/bal_acc`. El checkpoint publicado corresponde a la semilla 34, seleccionada como mejor de una ejecucion de tres semillas (33, 34 y 35) en `wave2b/convdip_ern`. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, lo cual es coherente con una tarea de clasificacion de senales EEG.

## Capacidades

- Clasificacion de epocas EEG en la tarea ERN (error-related negativity) del dataset ERP-CORE.
- Procesamiento de senales EEG de un solo canal temporal: entrada de 1 segundo a 100 Hz.
- Evaluacion estandarizada bajo NeuralBench con preprocesamiento comun.
- Inferencia reproducible a partir de checkpoint PyTorch Lightning y `config.yaml`.
- No dispone de generacion de texto, codigo, tool calling, agentes ni capacidades multilingues: es un modelo discriminativo de senales, no un modelo de lenguaje.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion reproducible en EEG: usar el checkpoint como baseline de comparacion en estudios de ERN bajo el protocolo NeuralBench, con metricas reportadas (exactitud, balanced accuracy, F1, AUROC, AUPRC) y varianza entre semillas.
- Validacion de pipelines de braindecode: integrar `best.ckpt` y `config.yaml` en flujos de entrenamiento/evaluacion para verificar que el pipeline reproduce los numeros publicados antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo compacto (358.170 parametros) para ilustrar un flujo completo de entrenamiento supervisado en EEG con split cross-subject y early stopping.
- Desarrollo de nuevos modelos de EEG: servir como punto de partida o referencia de coste computacional al comparar arquitecturas CNN frente a modelos fundacionales en tareas de ERP.
- Pruebas de infraestructura: validar integraciones de PyTorch Lightning y NeuralBench con un modelo ligero (1,44 MB) antes de desplegar experimentos mas pesados.
- Analisis metodologico de generalizacion inter-sujeto: estudiar el comportamiento de una CNN pequena entrenada desde cero en un split por sujeto, como contraste frente a modelos preentrenados.
- Auditoria de reproducibilidad: verificar hashes (SHA256 del checkpoint) y commits de `neuralbench`, `neuraltrain` y `braindecode` para reproducir exactamente la ejecucion.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre el split de test de NeuralBench (semilla 34 subida y media de 3 semillas):

| Metrica | Semilla 34 | Media ± std (n=3) |
|---|---:|---:|
| `test/acc` | 0,3568 | 0,3513 ± 0,0058 |
| `test/bal_acc` | 0,5702 | 0,5542 ± 0,0146 |
| `test/f1_score_macro` | 0,3397 | 0,3338 ± 0,0055 |
| `test/f1_score_micro` | 0,3568 | 0,3513 ± 0,0058 |
| `test/auroc` | 0,5881 | 0,5743 ± 0,0119 |
| `test/auprc` | 0,5294 | 0,5251 ± 0,0037 |
| `test/loss` | 0,8068 | 0,8059 ± 0,0008 |
| `val/bal_acc` | 0,5549 | 0,5578 ± 0,0026 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible. La model card advierte de que los resultados de NeuralBench no son directamente comparables con configuraciones within-subject o subject-dependent del articulo original, y que los modelos entrenados desde cero sin pesos publicados suelen rendir cerca del azar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 1,44 MB y el modelo tiene 358.170 parametros, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) o CPU moderna es suficiente.
- Cabe en consumer GPU: si, en todas las gamas actuales y tambien en CPU.
- Opciones de despliegue: PyTorch / PyTorch Lightning (formato nativo del checkpoint). No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo CNN de senales.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. Como referencia interna, el propio autor reporta el rendimiento medio de tres semillas del mismo modelo (33, 34 y 35), resumido en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConvDip (replicated ERN, semilla 34) | 358.170 | 1,0 s a 100 Hz | MIT | Hugging Face (`braindecode/convdip-replicated-ern`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: la exactitud de test es 0,3568 y el AUROC 0,5881 (semilla 34), valores proximos al azar en un problema de clasificacion; el propio autor advierte de que los modelos entrenados desde cero sin pesos publicados suelen rendir cerca del azar.
- Protocolo no comparable con el articulo original: los resultados de NeuralBench usan preprocesamiento estandarizado y split cross-subject, por lo que no deben compararse con configuraciones within-subject o subject-dependent del paper.
- Checkpoint de una sola semilla: solo se publica la semilla 34; la variabilidad entre semillas (std de balanced accuracy de 0,0146) debe tenerse en cuenta al interpretar resultados.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al tratarse de senales EEG, la generalizacion entre sujetos y condiciones experimentales es una fuente conocida de variabilidad, reflejada en el bajo rendimiento cross-subject.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de interpretar erroneamente las salidas de clasificacion como diagnosticos o conclusiones clinicas.
- Licencia: MIT, permisiva para uso comercial y modificacion, con la obligacion habitual de conservar el aviso de copyright y la licencia.
- Caveat de produccion: es un checkpoint de replicacion para investigacion y evaluacion comparativa, no un modelo listo para despliegue clinico ni para toma de decisiones autonomo.
- Dependencias de version: la reproducibilidad depende de commits concretos (`neuralbench`/`neuraltrain` `a70d83f...`, `braindecode` `7b062b8...`), por lo que cambios posteriores en esas librerias pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/convdip-replicated-ern
- Paper ConvDip: https://doi.org/10.3389/fnins.2021.569918
- PR de braindecode: `braindecode/braindecode#2140` (no se proporciona URL directa)
- Commit de braindecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de neuralbench/neuraltrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
- Dataset referenciado: ERP-CORE ERN (Kappenman2021ErpErn), sin URL directa en la informacion disponible
