# braindecode/stnet-replicated-faced

## Resumen

STNet (Replicated on FACED) es un checkpoint supervisado de la arquitectura STNet, implementada en Braindecode (PR `braindecode/braindecode#2001`), entrenado con el marco NeuralBench sobre el conjunto de datos EEG FACED (Chen2023Large) para la tarea de reconocimiento de emociones. No es un modelo de lenguaje ni un modelo fundacional multimodal: es una red neuronal convolucional para clasificacion de senales EEG de 5 segundos a 120 Hz, con 3.765.913 parametros totales.

El checkpoint se entrena desde cero (inicializacion aleatoria, sin pesos preentrenados) y se sube la mejor semilla (35) de una ejecucion de 3 semillas (33, 34, 35) sobre el split predefinido del estudio. Su relevancia es de tipo metodologico: sirve como referencia reproducible para evaluar STNet bajo el protocolo estandarizado de NeuralBench, con resultados que deben interpretarse frente a evaluacion cross-subject.

Los resultados obtenidos son muy cercanos al azar en el conjunto de test (exactitud 0,1252; AUROC 0,5271), lo que el propio autor senala como tipico de modelos entrenados desde cero sin pesos publicados. Este checkpoint es util como linea base, no como sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | STNet (red neuronal para senales EEG, implementada en Braindecode) |
| Parametros totales | 3.765.913 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; se procesan ventanas de senal EEG de 5,0 s a 120,0 Hz |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | no aplica (clasificacion de senales EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 15,07 MB) y `config.yaml` |

## Arquitectura y entrenamiento

STNet es una red disenada para clasificacion de senales EEG. En esta replica se entrena de forma supervisada con NeuralBench sobre FACED (Chen2023Large), tarea `emotion`. El protocolo de ventana es `sfreq=120,0 Hz`, `start=0,0 s`, `duration=5,0 s`, con el split train/val/test predefinido del estudio. La inicializacion es aleatoria, sin cargar pesos de un modelo previo.

La optimizacion se lleva a cabo hasta 60 epocas con early stopping de paciencia 15 sobre `val/bal_acc`. Se publica la mejor semilla (35) de una ejecucion de tres semillas (33, 34, 35) en `wave2a/stnet_faced`. El checkpoint se genero con los commits `a70d83f546228b706e474f8d3342e82c2894f63e` (neuralbench/neuraltrain) y `7b062b84f0b71730967f36e7dde620da3a297d75` (braindecode). La referencia cientifica asociada es GANSER (IEEE Transactions on Affective Computing, 2022), aunque en esta replica no se aplica el marco de aumento de datos autosupervisado del paper.

## Capacidades

- Clasificacion supervisada de emociones a partir de ventanas de EEG de 5 segundos a 120 Hz.
- Inferencia sobre senales preprocesadas segun el protocolo NeuralBench (`exca`).
- Reproduccion de una linea base de STNet con semilla fija y configuracion completa (`config.yaml`).
- Evaluacion con metricas estandarizadas: exactitud, balanced accuracy, F1 macro/micro, AUROC, AUPRC y loss.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: es un clasificador de senales, no un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Linea base reproducible en investigacion de BCI: sirve para comparar futuras variantes de STNet bajo el mismo protocolo NeuralBench sobre FACED, con semilla y configuracion fijadas.
- Validacion de pipelines de preprocesado EEG: al ejecutar el modelo con `config.yaml` se comprueba que la ventana (120 Hz, 5 s) y el formateo de canales coinciden con el protocolo del estudio.
- Auditoria de protocolos cross-subject: el AUROC cercano a 0,53 evidencia la dificultad del split y ayuda a calibrar expectativas en estudios de emociones con EEG.
- Integracion en frameworks de formacion: el checkpoint PyTorch Lightning puede cargarse en Braindecode/NeuralBench para experimentos de ablation o reentrenamiento con otras semillas.
- Referencia para comparar con modelos preentrenados: permite medir la ganancia real de un modelo fundacional EEG frente a un STNet entrenado desde cero en la misma tarea.
- Educacion y demos internas: ejemplo compacto (15,07 MB) para ilustrar el flujo completo de entrenamiento y evaluacion de Braindecode con NeuralBench.

## Benchmarks y rendimiento

Metricas reportadas por el autor para el checkpoint subido (semilla 35) y la media de 3 semillas (33, 34, 35):

| Metrica | Semilla 35 | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,1252 | 0,1205 ± 0,0045 |
| `test/bal_acc` | 0,1252 | 0,1205 ± 0,0045 |
| `test/f1_score_macro` | 0,1242 | 0,1196 ± 0,0044 |
| `test/f1_score_micro` | 0,1252 | 0,1205 ± 0,0045 |
| `test/auroc` | 0,5271 | 0,5261 ± 0,0037 |
| `test/auprc` | 0,1270 | 0,1245 ± 0,0025 |
| `test/loss` | 3,3462 | 3,4846 ± 0,2072 |
| `val/bal_acc` | 0,2798 | 0,2800 ± 0,0032 |

El paper de referencia (GANSER) reporta protocolos sobre DEAP (32 sujetos, 32 canales mapeados a rejilla 9x9, 128 Hz, ventanas de 1,0 s) y DREAMER (23 sujetos, 14 canales, 128 Hz, ventanas de 1,0 s), pero la model card no incluye cifras numericas de esos experimentos, por lo que no se puede establecer comparacion directa.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 15,07 MB y el modelo tiene 3,77 M de parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en CPU con latencias bajas para ventanas individuales.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 3060, etc.) e incluso en portatiles sin GPU dedicada.
- Opciones de despliegue: carga directa con PyTorch Lightning / Braindecode; exportacion a ONNX o TorchScript no documentada en la ficha. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STNet (esta replica, FACED) | 3,77 M | ventana EEG de 5,0 s a 120 Hz | Clasificacion de emociones | MIT | Checkpoint en HF |
| STNet con GANSER (paper) | no disponible | DEAP 1,0 s / DREAMER 1,0 s a 128 Hz | Clasificacion de emociones | No disponible | Solo articulo |
| Modelos fundacionales EEG de NeuralBench | no disponible | no disponible | Diversas tareas EEG | no disponible | no disponible |

La informacion disponible no incluye resultados numericos de los modelos comparables, por lo que no es posible presentar una comparativa cuantitativa fiable. La unica comparacion pertinente es cualitativa: esta replica emplea un protocolo estandarizado cross-subject y un modelo entrenado desde cero, mientras que el paper de GANSER emplea esquemas y ventanas distintos.

## Limitaciones y advertencias

- El rendimiento en test es practicamente de azar (acc 0,1252; AUROC 0,5271). No es adecuado para uso en produccion ni para aplicaciones reales de deteccion de emociones.
- La comparacion con los resultados del paper de GANSER no es valida: difieren el protocolo de preprocesado, las ventanas (5,0 s a 120 Hz frente a 1,0 s a 128 Hz) y el esquema de evaluacion (cross-subject frente a within-subject).
- El modelo no carga pesos preentrenados; la reproducibilidad depende de las semillas y del entorno exacto de entrenamiento (commits fijados).
- No se documentan sesgos especificos, pero la baja exactitud implica un comportamiento no fiable por clase.
- No se ofrecen metricas desagregadas por sujeto o por clase, ni analisis de calibracion.
- Riesgo de alucinacion: no aplica al no generar texto.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo en su estado actual carece de valor funcional fuera de la investigacion metodologica.
- No hay informacion sobre cuantizacion ni formatos alternativos de pesos; el unico artefacto es el checkpoint PyTorch Lightning.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/stnet-replicated-faced
- PR de Braindecode con STNet: `braindecode/braindecode#2001`
- Paper de referencia (GANSER): https://doi.org/10.1109/TAFFC.2022.3170369
- Repositorio Braindecode: no disponible en la informacion proporcionada
- Repositorio NeuralBench: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible
