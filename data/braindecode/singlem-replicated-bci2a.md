# braindecode/singlem-replicated-bci2a

## Resumen

SingLEM (checkpoint de replicación supervisada) es un modelo de aprendizaje profundo para interfaces cerebro-computador (BCI) basadas en electroencefalografía (EEG), desarrollado en el ecosistema Braindecode y entrenado con el framework NeuralBench. Concretamente, esta ficha corresponde al checkpoint de replicación de SingLEM sobre el conjunto de datos BCI Competition IV-2a (Tangermann2012Review), una tarea de imaginería motora de cuatro clases. El modelo parte de un checkpoint preentrenado permisivo (`singlem_downstream_excluded.pt`) y se ajusta de forma supervisada con una partición cruzada por sujeto (cross-subject).

El modelo resuelve la tarea de clasificación de señales EEG de imaginería motora en un escenario cross-subject, donde el modelo debe generalizar a sujetos no vistos durante el entrenamiento. Es relevante ahora porque forma parte de NeuralBench, una iniciativa de evaluación estandarizada de modelos fundacionales para neurociencia, y porque la replicación pública de checkpoints permite reproducir y auditar resultados que, de otro modo, no serían verificables.

El checkpoint tiene 3.271.797 parámetros totales y una ventana de entrada de 3,0 segundos a 200 Hz (con inicio a los 2,5 segundos). Los resultados obtenidos son modestos: la exactitud de prueba del seed subido (33) es 0,3047, y la media de 3 seeds es 0,2682 ± 0,0316, lo que refleja la dificultad del escenario cross-subject en BCI Competition IV-2a.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SingLEM (modelo de Braindecode para EEG; detalles de arquitectura interna no disponibles en la model card) |
| Parametros totales | 3.271.797 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplicable (modelo de clasificación de ventanas de 3,0 s a 200 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (señales EEG) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 13,16 MB) |

## Arquitectura y entrenamiento

SingLEM es un modelo perteneciente a la familia Braindecode para procesamiento de señales EEG, publicado en IEEE Journal of Biomedical and Health Informatics (JBHI, 2026). La model card no detalla la arquitectura interna (capas, mecanismos de atención, etc.), pero sí indica que el checkpoint se ha obtenido por ajuste fino (fine-tuning) del checkpoint preentrenado `singlem_downstream_excluded.pt` (conversor `singlem`, licencia MIT).

El entrenamiento se realizó con NeuralBench sobre BCI Competition IV-2a (Tangermann2012Review), tarea `motor_imagery`, con una partición cross-subject (`SklearnSplit` por `subject`, val=0,2, test=0,2). La ventana de entrada es de 3,0 segundos a `sfreq=200.0 Hz` con inicio en `start=2.5 s`. La optimización se llevó a cabo durante hasta 60 épocas con early stopping de paciencia 15 sobre `val/bal_acc`. El checkpoint subido corresponde al seed 33, el mejor de una ejecución de 3 seeds (33, 34, 35) en `wave2a/singlem_bci2a`. Los commits de referencia son `exca`/`neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`.

## Capacidades

- Clasificación de señales EEG de imaginería motora en 4 clases (BCI Competition IV-2a).
- Evaluación cross-subject (generalización a sujetos no vistos).
- Inferencia sobre ventanas de 3,0 s a 200 Hz.
- Integración con el ecosistema Braindecode y NeuralBench para entrenamiento y evaluación reproducibles.
- No es un modelo de propósito general: no soporta generación de texto, código, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking ni capacidades de visión o audio.

## Casos de uso

- Reproducción de resultados de investigación en BCI: el checkpoint permite replicar exactamente las métricas publicadas en NeuralBench para BCI Competition IV-2a bajo partición cross-subject, sirviendo como línea base auditables.
- Evaluación comparativa de modelos fundacionales para EEG: se puede usar como referencia contra la que medir otros modelos (por ejemplo, variantes de SingLEM o modelos preentrenados propios) en el mismo protocolo de NeuralBench.
- Desarrollo de pipelines de decodificación de imaginería motora: integrar el modelo en pipelines de Braindecode para clasificar epochas EEG en tareas de rehabilitación o neurofeedback, partiendo de un checkpoint ya entrenado.
- Estudio de generalización cross-subject: usar los resultados por seed (media 0,2682 ± 0,0316 de exactitud) para analizar la variabilidad entre ejecuciones y la dificultad de transferir entre sujetos.
- Benchmarking interno de hardware y frameworks: comparar el rendimiento de inferencia de un modelo pequeño (3,27 M de parámetros) en distintos backends (PyTorch Lightning, ONNX, etc.) para validar entornos de despliegue.
- Docencia y formación en neurociencia computacional: emplear el checkpoint como ejemplo reproducible de ajuste fino de un modelo EEG con partición cross-subject y métricas estandarizadas.
- Auditoría de licencias y reproducibilidad: gracias a la licencia MIT y a la trazabilidad de commits y SHA256, se puede integrar en entornos académicos y comerciales con requisitos de reproducibilidad.

## Benchmarks y rendimiento

| Metrica | Seed subido (33) | Media de 3 seeds ± std (n=3) |
|---|---:|---:|
| `test/acc` | 0,3047 | 0,2682 ± 0,0316 |
| `test/bal_acc` | 0,3047 | 0,2682 ± 0,0316 |
| `test/f1_score_macro` | 0,3022 | 0,1674 ± 0,1167 |
| `test/f1_score_micro` | 0,3047 | 0,2682 ± 0,0316 |
| `test/auroc` | 0,5865 | 0,5302 ± 0,0519 |
| `test/auprc` | 0,3216 | 0,2763 ± 0,0403 |
| `test/loss` | 1,3668 | 1,3802 ± 0,0116 |
| `val/bal_acc` | 0,3333 | 0,2778 ± 0,0481 |

No se han publicado resultados de benchmarks adicionales (Dreyer-MI-2C, WBCIC-MI-3C, WBCIC-MI-2C) en la información disponible; la model card menciona dichos conjuntos y protocolos del paper, pero los valores numéricos no aparecen.

Nota del autor: NeuralBench evalúa bajo preprocesado estandarizado y particiones cross-subject (o predefinidas por el estudio), por lo que los resultados no son directamente comparables con configuraciones within-subject o subject-dependent del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 13,16 MB, por lo que la inferencia cabe en prácticamente cualquier GPU consumer (incluso <1 GB de VRAM) y también en CPU.
- GPU recomendadas: no se requieren GPU de gama alta; cualquier GPU con soporte PyTorch (RTX 2000 en adelante, A100, H100) es más que suficiente. Para entrenamiento con lotes grandes podría aprovecharse una GPU de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en hardware integrado.
- Opciones de despliegue: PyTorch Lightning (formato nativo del checkpoint), exportación a ONNX o TorchScript (no documentada en la model card). vLLM, llama.cpp, Ollama y TGI no son aplicables al no ser un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Resultado cross-subject | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingLEM replicated BCI2A (este) | 3,27 M | Motor imagery 4 clases (BCI IV-2a) | test/acc 0,3047 (seed 33); 0,2682 ± 0,0316 (3 seeds) | MIT | Hugging Face |
| SingLEM pretrained (`singlem-pretrained`) | No disponible | Base preentrenada para EEG | No disponible | MIT | Hugging Face |
| Otros modelos de NeuralBench en BCI IV-2a | No disponible | Motor imagery 4 clases | No disponible | No disponible | No disponible |

No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Exactitud predicha close to chance: la exactitud de prueba (0,2682 de media en 3 seeds; 0,3047 en el seed subido) sobre 4 clases es ligeramente superior al azar (0,25), lo que indica capacidad predictiva limitada en régimen cross-subject.
- Alta varianza entre seeds: el F1 macro tiene una desviación estándar de 0,1167 sobre una media de 0,1674, lo que refleja inestabilidad entre ejecuciones.
- No comparable con resultados del paper: los protocolos within-subject o subject-dependent del paper no son directamente comparables con la evaluación cross-subject de NeuralBench.
- Arquitectura interna no documentada: la model card no describe capas, mecanismos de atención ni detalles del preentrenamiento, lo que dificulta la interpretación técnica.
- Idoneidad limitada fuera de BCI: no es un modelo de texto, visión ni audio; no debe esperarse rendimiento en tareas ajenas al EEG de imaginería motora.
- Licencia MIT: permite uso comercial con atribución y sin garantías; se recomienda revisar el aviso de responsabilidad en aplicaciones clínicas o de salud.
- Dependencias de versiones: hace falta respetar los commits de `braindecode` y `neuralbench`/`neuraltrain` indicados para reproducir exactamente las métricas.
- Riesgo de sobreajuste al seed 33: se ha subido el mejor checkpoint de 3 seeds, lo que puede presentar un rendimiento superior al esperado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/singlem-replicated-bci2a
- Checkpoint preentrenado base: https://huggingface.co/braindecode/singlem-pretrained
- Paper SingLEM (JBHI 2026): https://doi.org/10.1109/JBHI.2026.3732223
- Issue/PR de Braindecode: https://github.com/braindecode/braindecode/issues/1998
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Commit Braindecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit NeuralBench/Neuraltrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
