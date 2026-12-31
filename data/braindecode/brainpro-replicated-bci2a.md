# braindecode/brainpro-replicated-bci2a

## Resumen

BrainPro (Replicated on BCI Competition IV-2a) es un checkpoint supervisado de replicacion del modelo BrainPro, publicado por el equipo de braindecode dentro del ecosistema NeuralBench. No es un modelo de lenguaje, sino un modelo de clasificacion de senales EEG para la tarea de imagenes motoras (motor imagery) del dataset BCI Competition IV-2a, evaluado con particion cruzada entre sujetos (cross-subject). El problema que aborda es el clasificado de 4 clases de imagenes motoras a partir de 22 canales EEG, un clasico benchmark de interfaces cerebro-computador.

El modelo tiene 8.445.280 parametros totales y se entrena desde cero (inicializacion aleatoria, sin pesos preentrenados del modelo original). Se entrena con ventanas de 3,0 s a partir de t=2,5 s con frecuencia de muestreo de 200 Hz, hasta 50 epocas con early stopping de paciencia 15 sobre la metrica de validacion `val/bal_acc`. El checkpoint subido corresponde a la semilla 34 de una ejecucion de 3 semillas (33, 34, 35).

Es relevante ahora porque forma parte de la iniciativa NeuralBench para estandarizar la evaluación de modelos EEG de gran escala. Los resultados obtenidos (accuracy de 0,2839 en test y AUROC de 0,5318) son cercanos al azar en un problema de 4 clases (random = 0,25), lo que documenta explicitamente la dificultad de replicar modelos fundacionales de EEG sin los pesos preentrenados originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo de clasificacion EEG de gran escala segun el paper BrainPro) |
| Parametros totales | 8.445.280 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de senal de 3,0 s a 200 Hz, inicio t=2,5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplicable (entrada es senal EEG) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 33,84 MB, SHA256 46138eca61756816ba52f1d3a08158ab6a4ec61aa64f9dafb91b805afdee7166) |

## Arquitectura y entrenamiento

BrainPro es un modelo de clasificacion de EEG presentado en el paper "BrainPro: Process-conditioned Pretraining with Topographic Retrieval for Large EEG Models" (NeurIPS 2026, arXiv:2509.22050). Este checkpoint concreto es una replicacion supervisada entrenada desde cero con NeuralBench, sin cargar los pesos preentrenados de BrainPro-V1. Los detalles exactos de la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion o retrieval topografico) no se especifican en la model card.

El entrenamiento se realizo sobre BCI Competition IV-2a (Tangermann2012Review) en la tarea `motor_imagery`, con particion `SklearnSplit` por sujeto (validacion 0,2, test 0,2), senales a `sfreq=200.0 Hz`, ventana `start=2.5 s`, `duration=3.0 s`, hasta 50 epocas, early stopping con paciencia 15 sobre `val/bal_acc`, y ejecucion de 3 semillas (33, 34, 35). El checkpoint publicado es el mejor de la semilla 34.

## Capacidades

- Clasificacion de senales EEG de imagenes motoras en 4 clases sobre el dataset BCI Competition IV-2a.
- Entrada en ventanas de 3,0 s a 200 Hz con desplazamiento de inicio a t=2,5 s.
- Inferencia reproducible con configuracion completa (`config.yaml`) y checkpoint PyTorch Lightning.
- Evaluación estandarizada dentro del framework NeuralBench (single-split cross-subject).
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes ni multimodalidad; es un modelo de clasificacion especifico de EEG.

## Casos de uso

- Benchmark de modelos EEG: el checkpoint sirve como linea base reproducible en NeuralBench para comparar futuros modelos de imagenes motoras bajo la misma particion cross-subject y el mismo preprocesado.
- Investigacion en BCI de 4 clases: permite estudiar la viabilidad de clasificar imagenes motoras sin pesos preentrenados, midiendo la brecha respecto al modelo BrainPro completo.
- Comparacion de protocoles: contrastar resultados cross-subject de NeuralBench con los valores within-subject publicados en el paper BrainPro para documentar la diferencia de rendimiento entre protocolos.
- Reproduccion cientifica: el SHA256 del checkpoint y los commits de `braindecode`, `neuralbench` y `neuraltrain` permiten verificar experimentalmente los resultados reportados.
- Estudio de semillas: dispone de una ejecucion de 3 semillas (33, 34, 35) documentada para analizar la varianza entre inicializaciones del entrenamiento.
- Analisis de fallo en clasificacion EEG: con accuracy cercana al azar, el checkpoint es util para estudiar donde fallan los modelos de EEG sin preentrenamiento y sobre que sujetos concentrate el error.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de evaluacion NeuralBench (cross-subject) sobre BCI Competition IV-2a:

| Metrica | Seed 34 (subido) | Media 3 semillas ± std |
|---|---:|---:|
| `test/acc` | 0,2839 | 0,2737 ± 0,0093 |
| `test/bal_acc` | 0,2839 | 0,2737 ± 0,0093 |
| `test/f1_score_macro` | 0,2832 | 0,2694 ± 0,0120 |
| `test/f1_score_micro` | 0,2839 | 0,2737 ± 0,0093 |
| `test/auroc` | 0,5318 | 0,5277 ± 0,0089 |
| `test/auprc` | 0,2775 | 0,2706 ± 0,0067 |
| `test/loss` | 3,2764 | 2,3989 ± 0,8097 |
| `val/bal_acc` | 0,2934 | 0,2934 ± 0,0078 |

No se ha publicado comparacion directa con otros modelos de BCI en la informacion disponible. Para referencia, en un problema de 4 clases el azar equilibrado es 0,25.

## Requisitos de hardware

- Inferencia en CPU sin GPU es viable: el checkpoint ocupa 33,84 MB y tiene 8,4 M de parametros.
- VRAM estimada para inferencia en precision completa (fp32): alrededor de 34 MB de pesos mas activaciones de la ventana de 3,0 s a 200 Hz; cabe en cualquier GPU consumer (GTX, RTX) y en GPUs profesionales (A100, H100, L40) sin restriccion.
- Despliegue: el modelo usa el formato PyTorch Lightning checkpoint, integrable via `braindecode`/`neuralbench`/`neuraltrain`. No se proporcionan pesos GGUF, safetensors ni soporte para vLLM, llama.cpp, Ollama o TGI (no son aplicables a un modelo de clasificacion EEG).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy BCI-IV-2a | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| BrainPro replicado (este checkpoint) | 8.445.280 | Motor imagery 4 clases, cross-subject NeuralBench | 0,2839 (test/acc) | MIT | Hugging Face |
| BrainPro-V1 (original, dycs/BrainPro-V1) | no disponible en la informacion proporcionada | Preentrenamiento EEG; benchmarks del paper con fine-tuning end-to-end | No disponible el valor numerico concreto; el paper reporta resultados en Table 1 (S+M branches) | CBCR License 1.0 (no comercial) | Hugging Face |
| Otros modelos de NeuralBench en BCI-IV-2a | no disponible | Motor imagery 4 clases | no disponible | no disponible | no disponible |

Nota: el checkpoint replicado se entrena desde cero, mientras que BrainPro-V1 es el modelo preentrenado original; la comparacion directa no es valida porque los protocolos (cross-subject NeuralBench frente a fine-tuning end-to-end del paper) difieren segun la propia model card.

## Limitaciones y advertencias

- Rendimiento cercano al azar (accuracy 0,2839 frente a 0,25 esperado por azar para 4 clases); AUROC 0,5318. No es apto para aplicaciones BCI reales en su estado publicado.
- Entrenado desde cero sin pesos preentrenados del BrainPro original; la propia model card advierte que estos modelos tienden a rendir cerca del azar.
- Particion cross-subject de NeuralBench no comparable con configuraciones within-subject del paper BrainPro.
- No se especifican mecanismos de cuantizacion ni formatos alternativos de pesos.
- Licencia MIT en el checkpoint subido, pero el modelo original BrainPro-V1 usa CBCR License 1.0 (restriccion no comercial), lo que puede afectar a la redistribucion derivada.
- `test/loss` presenta varianza alta entre semillas (2,3989 ± 0,8097), lo que indica inestabilidad del entrenamiento.
- No dispone de utilidades para otras tareas EEG distintas de motor imagery 4 clases.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/brainpro-replicated-bci2a
- Paper: https://arxiv.org/abs/2509.22050
- Pesos originales BrainPro-V1: https://huggingface.co/dycs/BrainPro-V1
- Repositorio braindecode (issue/PR 2131): https://github.com/braindecode/braindecode/pull/2131
- Commits de referencia:
  - `neuralbench`/`neuraltrain`: `a70d83f546228b706e474f8d3342e82c2894f63e`
  - `braindecode`: `7b062b84f0b71730967f36e7dde620da3a297d75`
