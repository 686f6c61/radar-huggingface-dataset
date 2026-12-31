# braindecode/sacm-replicated-ern

## Resumen
SACM (replicated on ERP-CORE ERN) es un checkpoint de replicación supervisada del modelo SACM, publicado por el equipo de Braindecode dentro del marco de evaluación NeuralBench. Se trata de un modelo de electroencefalografía (EEG) entrenado específicamente para la tarea ERN (error-related negativity) del conjunto de datos ERP-CORE (Kappenman2021ErpErn), no de un modelo de lenguaje.

El modelo se ha entrenado desde cero (sin pesos preentrenados) sobre ventanas de 1,0 s a 200 Hz, con una división cross-subject (val=0,2, test=0,2) y optimización de hasta 60 épocas con early stopping. Con 6.962.776 parámetros, es un modelo pequeño orientado a clasificación de señales neuronales, no a generación de texto.

Su relevancia es metodológica: forma parte de un esfuerzo de reproducibilidad y comparación estandarizada de arquitecturas EEG bajo el protocolo NeuralBench, y sirve como referencia pública para evaluar la arquitectura SACM en tareas de ERN antes de aplicar técnicas de coincidencia contrastiva SEEG-audio propias del artículo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SACM (modelo de clasificación de señales EEG; no se detalla la arquitectura interna en la información disponible) |
| Parametros totales | 6.962.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 1,0 s a 200 Hz (200 muestras por canal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 27,91 MB) |

## Arquitectura y entrenamiento
El checkpoint corresponde a SACM, arquitectura propuesta en el artículo "SACM: SEEG-Audio Contrastive Matching for Speech Decoding" (IEEE TBME 2026). En este checkpoint concreto, sin embargo, el entrenamiento no utiliza el emparejamiento contrastivo SEEG-audio del artículo: se ha entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) como clasificador supervisado para la tarea ERN del dataset ERP-CORE (Kappenman2021ErpErn).

El protocolo de entrenamiento usa ventanas de 1,0 s a 200 Hz con división cross-subject mediante `SklearnSplit` agrupando por sujeto (val=0,2, test=0,2), hasta 60 épocas con paciencia de early stopping de 15 sobre `val/bal_acc`. La semilla subida es la 33, seleccionada como mejor checkpoint de una ejecución de tres semillas (33, 34, 35) en `wave2b-fix4/sacm_ern`. El repositorio incluye `config.yaml` con la configuración completa de NeuralBench/exca y las referencias de commit de `neuralbench`/`neuraltrain` (`a70d83f5...`) y `braindecode` (`7b062b84...`).

## Capacidades
- Clasificación binaria de eventos ERN a partir de señales EEG en ventanas de 1,0 s a 200 Hz.
- Inferencia sobre señales preprocesadas bajo el pipeline estandarizado de NeuralBench (los detalles exactos de preprocesado no se especifican en la información disponible).
- Evaluación cross-subject: el modelo está pensado para generalizar a sujetos no vistos durante el entrenamiento.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.
- No se documentan capacidades especiales como modo de razonamiento o procesamiento de audio.

## Casos de uso
- Investigación en ERP y ERN: uso como línea base reproducible para comparar arquitecturas EEG en la tarea ERN del dataset ERP-CORE bajo el protocolo NeuralBench.
- Evaluación cross-subject de modelos EEG: el split por sujeto permite medir la capacidad de generalización a participantes no vistos, un escenario habitual en estudios con nuevos sujetos.
- Reproducción de experimentos: el checkpoint y la configuración (`config.yaml`, commits fijados) permiten reproducir exactamente las métricas publicadas (por ejemplo, `test/auroc` de 0,9180 en la semilla 33).
- Desarrollo de pipelines de BCI experimental: como componente de clasificación de errores en sistemas de interfaz cerebro-ordenador en fase de prototipo, siempre que la señal se adquiera y preprocese con el mismo esquema (200 Hz, ventana de 1,0 s).
- Benchmarking de nuevas arquitecturas: referencia para comparar modelos propios frente a SACM en la misma tarea y split.
- Auditoría metodológica: análisis de la diferencia entre evaluaciones within-subject del artículo y evaluaciones cross-subject estandarizadas de NeuralBench, tal y como advierte la propia model card.

## Benchmarks y rendimiento

| Metrica | Semilla subida (33) | Media ± desviación (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,8737 | 0,8662 ± 0,0068 |
| `test/bal_acc` | 0,8507 | 0,8437 ± 0,0068 |
| `test/f1_score_macro` | 0,7627 | 0,7525 ± 0,0089 |
| `test/f1_score_micro` | 0,8737 | 0,8662 ± 0,0068 |
| `test/auroc` | 0,9180 | 0,9113 ± 0,0079 |
| `test/auprc` | 0,8545 | 0,8545 ± 0,0009 |
| `test/loss` | 0,6377 | 0,6374 ± 0,0041 |
| `val/bal_acc` | 0,8889 | 0,8917 ± 0,0049 |

No se han publicado en la información disponible resultados de benchmarks de HUST-MIND para este checkpoint: la model card enumera las tablas del artículo (detección de habla, decodificación de palabras de 48 clases y decodificación inicial de 24 clases) pero sin valores numéricos asociados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 6,96 M de parámetros y un checkpoint de 27,91 MB, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente dada la escala del modelo.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: carga directa como checkpoint de PyTorch Lightning; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone en la información proporcionada de otros checkpoints NeuralBench con los que comparar directamente. Como referencia interna, la propia model card indica que los modelos base entrenados desde cero sin pesos publicados suelen quedar cerca del azar en NeuralBench, mientras que este checkpoint alcanza `test/bal_acc` de 0,8507 y `test/auroc` de 0,9180 en la semilla 33.

| Modelo | Parametros | Contexto/ventana | Rendimiento ERN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SACM replicated ERN (este) | 6.962.776 | 1,0 s a 200 Hz | bal_acc 0,8507 (semilla 33) | MIT | Hugging Face |
| SACM original (artículo IEEE TBME 2026) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos NeuralBench | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de sobreajuste y varianza entre semillas: la desviación estándar de `test/f1_score_macro` es de 0,0089 entre tres semillas, por lo que las métricas deben interpretarse con ese margen.
- Comparabilidad limitada: NeuralBench evalúa con preprocesado estandarizado y splits cross-subject; los resultados no son directamente comparables con configuraciones within-subject o subject-dependent del artículo original.
- Entrenado desde cero sin pesos preentrenados, por lo que no incorpora conocimiento transferido de otros dominios.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no obstante, la información disponible no detalla condiciones adicionales sobre los datos de ERP-CORE subyacentes.
- El modelo está limitado a la tarea ERN y a la ventana y frecuencia de muestreo indicadas (1,0 s, 200 Hz); no es un modelo generalista ni un modelo de lenguaje.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces
- Hugging Face: https://huggingface.co/braindecode/sacm-replicated-ern
- Artículo SACM (IEEE TBME 2026): https://doi.org/10.1109/TBME.2026.3678858
- Repositorio Braindecode (PR #2144): https://github.com/braindecode/braindecode/pull/2144
- Repositorio Braindecode: https://github.com/braindecode/braindecode
