# braindecode/lseqsleepnet-replicated-sleepedf

## Resumen

LSeqSleepNet (Replicated on Sleep-EDF (Kemp2000Analysis)) es un checkpoint de replicación supervisada del modelo de clasificación de sueño L-SeqSleepNet, desarrollado en el marco del proyecto Braindecode y entrenado con NeuralBench sobre el conjunto Sleep-EDF (variante Kemp2000Analysis) para la tarea de segmentación secuencial de fases del sueño (`_sleep_stage_seq2seq`). No es un modelo de lenguaje ni un transformer generativo: es una red neuronal convolucional-recurrente pequeña (646.597 parámetros totales) que recibe señales EEG de 100 Hz en ventanas de 600 segundos (6000 s en la configuración de ciclo completo descrita en la literatura asociada) y predice la secuencia de estadios de sueño.

El modelo complementa el repositorio Braindecode (issue `#1997`) y sirve como referencia reproducible para comparar arquitecturas de etiquetado de sueño bajo un protocolo estandarizado (división cruzada por sujeto, `val=0.2`, `test=0.2`). El checkpoint subido corresponde a la semilla 34, la mejor de una ejecución de 3 semillas (33, 34, 35) dentro de `wave2b-fix/lseqsleepnet_seq2seq`, con una exactitud de test de 0,7110 y una exactitud balanceada de 0,7206.

Es relevante ahora porque NeuralBench busca resultados comparables entre modelos y particiones reproducibles; precisamente por ello advierten que estos resultados no son comparables con configuraciones intra-sujeto de los papers originales. Licencia MIT, formato de pesos PyTorch Lightning (`best.ckpt` de 2,62 MB), sin pesos preentrenados cargados (entrenamiento desde cero).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; LSeqSleepNet (modelo secuencial para estadificación del sueño, CNN-recurrente según la familia LSeqSleepNet) |
| Parametros totales | 646.597 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; ventana de entrada configurada en 600,0 s a 100 Hz (muestreo `sfreq=100.0 Hz`, `start=0.0 s`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo sobre señales EEG, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 2,62 MB) + `config.yaml` |

## Arquitectura y entrenamiento

LSeqSleepNet pertenece a la familia de modelos de etiquetado automático de sueño propuesta en el paper "L-SeqSleepNet: Whole-cycle Long Sequence Modeling for Automatic Sleep Staging" (IEEE JBHI, 2023), que modela secuencias completas de ciclo de sueño con ventanas de 200 épocas (L=200, B=10, K=20; ventana de 6000 s) sobre EEG monocanal a 100 Hz. La model card no detalla las capas internas del checkpoint; indica que se trata de una replicación supervisada entrenada desde cero, sin pesos preentrenados, con inicialización aleatoria.

El entrenamiento empleó hasta 50 épocas con parada temprana basada en `val/bal_acc` (paciencia 10) sobre Sleep-EDF en la variante Kemp2000Analysis, con división cruzada por sujeto (`SklearnSplit` por `subject`, `val=0.2`, `test=0.2`). No se reporta en la información disponible si hubo RLHF/DPO ni refinamiento adicional; se trata exclusivamente de entrenamiento supervisado (secuencia de estadios de sueño). El commit de Braindecode asociado es `7b062b84f0b71730967f36e7dde620da3a297d75`, y el de NeuralBench/NeuralTrain `a70d83f546228b706e474f8d3342e82c2894f63e`.

## Capacidades

- Clasificación secuencial de fases del sueño a partir de EEG monocanal (tarea `_sleep_stage_seq2seq`).
- Procesamiento de ventanas largas configuradas a 600 s y muestreo de 100 Hz.
- Evaluación reproducible bajo NeuralBench (métricas de accuracy, balanced accuracy, F1 macro/micro, AUROC y AUPRC).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se describe soporte de tool calling, agentes ni modo de pensamiento.
- Multilingüismo no aplicable (modelo de señales, sin capacidades de lenguaje).

## Casos de uso

- Investigación reproducible en estadificación del sueño: úsalo como baseline de la familia LSeqSleepNet sobre Sleep-EDF bajo la partición NeuralBench para comparar nuevas arquitecturas con la misma configuración (`val=0.2`, `test=0.2`).
- Validación de pipelines de preprocesado EEG: sirve como punto de control para verificar que el flujo de señales (100 Hz, ventanas de 600 s, `start=0.0 s`) produce métricas coherentes (acc≈0,711, bal_acc≈0,721).
- Reproducción de experimentos académicos: la model card documenta semilla, commit de código y hash SHA256 del checkpoint, lo que permite reconstruir exactamente el resultado reportado.
- Benchmarking de nuevas métricas o funciones de pérdida: al tener métricas por métrica y pérdida (`test/loss = 1,4437`) con tres semillas, facilita estudiar la varianza y la estabilidad de los resultados.
- Higiene de conjuntos de datos: útil para detectar fugas de sujetos o problemas en divisiones cruzadas antes de entrenar modelos mayores, dado que el protocolo es por sujeto.
- Estudio de reproducibilidad en Neurociencia computacional: como ejemplo del caveat de NeuralBench sobre el rendimiento de modelos entrenados desde cero sin pesos preentrenados frente a modelos preentrenados.

## Benchmarks y rendimiento

Resultados obtenidos por NeuralBench para la semilla 34 (checkpoint subido) y la media ± desviación estándar de 3 semillas (33, 34, 35):

| Metrica | Semilla 34 | Media ± Std (n=3) |
|---|---:|---:|
| `test/acc` | 0,7110 | 0,7158 ± 0,0063 |
| `test/bal_acc` | 0,7206 | 0,7155 ± 0,0045 |
| `test/f1_score_macro` | 0,6647 | 0,6566 ± 0,0079 |
| `test/f1_score_micro` | 0,7110 | 0,7158 ± 0,0063 |
| `test/auroc` | 0,8887 | 0,8884 ± 0,0046 |
| `test/auprc` | 0,7249 | 0,7212 ± 0,0033 |
| `test/loss` | 1,4437 | 1,4429 ± 0,0138 |
| `val/bal_acc` | 0,7739 | 0,7686 ± 0,0050 |

La model card menciona benchmarks del paper original en SHHS (5.463 sujetos), SleepEDF-20 (20 sujetos) y ear-EEG (20 sujetos), pero los valores numéricos no aparecen en la información proporcionada, por lo que no se presentan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 646.597 parámetros y checkpoint de 2,62 MB, la inferencia es extremadamente ligera y cabe en CPU o en GPU consumer sin problemas de memoria.
- GPU recomendadas: cualquier GPU moderna es sobrada; también puede ejecutarse en CPU. No se indican modelos concretos (A100, H100, RTX 4090) porque el tamaño lo hace innecesario.
- Cabe en GPU consumer: sí, en cualquiera; sus requisitos son menores que los de un modelo de lenguaje pequeño.
- Opciones de despliegue: no se documentan específicamente; al ser un checkpoint de PyTorch Lightning, debe cargarse con Braindecode / PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de señales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (reportado) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LSeqSleepNet replicación (este modelo) | 646.597 | 600 s a 100 Hz; configuración de ciclo completo 6000 s en el paper | acc 0,7110 / bal_acc 0,7206 (semilla 34) | MIT | Checkpoint en Hugging Face (`braindecode/lseqsleepnet-replicated-sleepedf`) |
| L-SeqSleepNet original (paper JBHI 2023) | no disponible | L=200 épocas, ventana de 6000 s | Valores numéricos no disponibles en la información proporcionada | no disponible | Paper y DOI referenciados |
| Otras replicaciones de NeuralBench | no disponible | Configuración NeuralBench estandarizada | no disponible | no disponible | no disponible |

La comparación directa con el modelo del paper no es válida: la propia model card advierte que NeuralBench usa preprocesado y particiones cruzadas por sujeto, mientras que el paper original puede emplear configuraciones intra-sujeto o dependientes del sujeto. Además, no hay pesos preentrenados de SHHS en este checkpoint.

## Limitaciones y advertencias

- Resultados no comparables con los del paper: NeuralBench evalúa con preprocesado estandarizado y divisiones cruzadas por sujeto; los resultados del paper pueden usar configuraciones intra-sujeto o dependientes del sujeto.
- Entrenado desde cero, sin pesos preentrenados, por lo que el rendimiento puede ser inferior al de modelos preentrenados en datasets como SHHS.
- Semilla única subida (34); además se reporta la variabilidad de 3 semillas (std≈0,0063 en accuracy), lo que implica incertidumbre experimental.
- Métricas limitadas a tareas de clasificación de sueño; no apto para fines clínicos sin validación adicional.
- Idiomas: no aplicable; no es un modelo de lenguaje. No hay capacidades generativas.
- Licencia MIT (permite uso comercial), pero el uso médico o diagnóstico no está avalado por la model card.
- La documentación no describe sesgos, alucinación ni restricciones de contexto específicas; la limitación principal es la calidad y variabilidad del conjunto Sleep-EDF y el protocolo por sujeto.
- No se ha publicado información sobre latencia, throughput ni cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/lseqsleepnet-replicated-sleepedf
- Paper: https://doi.org/10.1109/JBHI.2023.3303197 (L-SeqSleepNet: Whole-cycle Long Sequence Modeling for Automatic Sleep Staging, IEEE JBHI, 2023)
- Repositorio Braindecode (issue/PR `#1997`): no disponible como enlace directo en la información proporcionada; referenciado en la model card.
- Commit de Braindecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de NeuralBench/NeuralTrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
- Checkpoint: `best.ckpt` (SHA256 `5233a26d5dc26cc937ad13c2c2d878e9bdd0c6999de1484a04eebf16aa3f8e0c`)
