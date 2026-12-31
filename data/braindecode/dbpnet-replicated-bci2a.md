# braindecode/dbpnet-replicated-bci2a

## Resumen

DBPNet (Replicated on BCI Competition IV-2a) es un checkpoint de replicación supervisada del modelo DBPNet, una red neuronal dual-branch con fusión temporal-frecuencia originalmente propuesta para detección de atención auditiva (AAD) en el paper de IJCAI 2024. Este checkpoint concreto ha sido entrenado con NeuralBench sobre el dataset BCI Competition IV-2a de imaginería motora, como parte del esfuerzo de la comunidad braindecode por reproducir y evaluar arquitecturas de EEG bajo protocolos estandarizados.

El modelo cuenta con 882.724 parámetros totales y se entrenó desde cero (sin pesos preentrenados), con una ventana de 3,0 s a 128 Hz y un split cross-subject. Los resultados obtenidos son modestos: accuracy de test de 0,3976 en la seed subida (media de 0,3776 ± 0,0179 en 3 seeds) y AUROC de 0,7077, lo que refleja la dificultad del escenario cross-subject sin pesos preentrenados.

Su relevancia es principalmente metodológica: sirve como línea base reproducible para comparar arquitecturas de decodificación de EEG en tareas de imaginería motora y como referencia para futuros modelos fundacionales de neuroseñales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DBPNet (dual-branch parallel network con fusión temporal-frecuencia) |
| Parametros totales | 882.724 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ventana de 3,0 s a 128 Hz, inicio en 2,5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 3,59 MB) |

## Arquitectura y entrenamiento

DBPNet es una red de dos ramas paralelas que procesa la señal EEG en dominios temporal y frecuencial, fusionando ambas representaciones para la clasificación. El checkpoint se entrena desde inicialización aleatoria, sin cargar pesos preentrenados upstream. El protocolo de NeuralBench emplea `sfreq=128,0 Hz`, ventana de 3,0 s con inicio en 2,5 s y un split cross-subject (`SklearnSplit` por sujeto, val=0,2, test=0,2).

La optimización se realizó hasta 60 épocas con early stopping de paciencia 15 sobre `val/bal_acc`. La seed subida es la 35, seleccionada como mejor checkpoint de una ejecución de 3 seeds (33, 34, 35) en `wave2-cpu/dbpnet_bci2a`. El entrenamiento se ejecutó con los commits `a70d83f546228b706e474f8d3342e82c2894f63e` (neuralbench/neuraltrain) y `7b062b84f0b71730967f36e7dde620da3a297d75` (braindecode).

## Capacidades

- Clasificación de señales EEG de imaginería motora en 4 clases (dataset BCI Competition IV-2a).
- Procesamiento de ventanas temporales de 3,0 s a 128 Hz de frecuencia de muestreo.
- Extracción de características en dominios temporal y frecuencial mediante ramas paralelas.
- Evaluación bajo protocolo cross-subject estandarizado de NeuralBench.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües: es un clasificador de señales, no un modelo de lenguaje.

## Casos de uso

- Línea base reproducible para investigación en BCI: permite comparar nuevas arquitecturas de decodificación de EEG contra un checkpoint con protocolo y métricas documentadas.
- Validación de pipelines de preprocesado: al fijar `sfreq=128,0 Hz` y ventana de 3,0 s, sirve para verificar que un pipeline de adquisición y segmentación produce entradas compatibles.
- Estudio de generalización cross-subject: los resultados (0,3976 de accuracy) permiten analizar el impacto de la variabilidad inter-sujeto en imaginería motora.
- Punto de partida para fine-tuning: al ser un checkpoint pequeño (882.724 parámetros), puede adaptarse a datasets propios de EEG con coste computacional mínimo.
- Benchmarking de modelos fundacionales de neuroseñales: NeuralBench lo emplea como referencia para medir cuánto mejora un modelo preentrenado frente a uno entrenado desde cero.
- Docencia y formación en decoding de EEG: el tamaño reducido y la licencia MIT facilitan su uso en prácticas de machine learning aplicado a neurociencia.

## Benchmarks y rendimiento

| Metrica | Seed 35 (subida) | Media ± std (3 seeds) |
|---|---:|---:|
| `test/acc` | 0,3976 | 0,3776 ± 0,0179 |
| `test/bal_acc` | 0,3976 | 0,3776 ± 0,0179 |
| `test/f1_score_macro` | 0,3637 | 0,3524 ± 0,0114 |
| `test/f1_score_micro` | 0,3976 | 0,3776 ± 0,0179 |
| `test/auroc` | 0,7077 | 0,6957 ± 0,0108 |
| `test/auprc` | 0,4350 | 0,4124 ± 0,0197 |
| `test/loss` | 1,3021 | 1,3104 ± 0,0107 |
| `val/bal_acc` | 0,4019 | 0,4028 ± 0,0204 |

No se han publicado resultados de benchmarks adicionales (KUL, DTU, MM-AAD del paper original) en la información disponible; la model card los deja en blanco.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 3,59 MB y el modelo tiene 882.724 parámetros.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (incluso integradas) o CPU es suficiente.
- Cabe en cualquier GPU consumer y en CPU; el entrenamiento se realizó en configuración `wave2-cpu`.
- Opciones de despliegue: PyTorch / PyTorch Lightning directamente, o a través del framework braindecode. No hay formato GGUF, Ollama ni vLLM para este modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada, aunque por el tamaño del modelo se espera del orden de milisegundos por ventana en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test/bal_acc) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| DBPNet (este checkpoint) | 882.724 | ventana 3,0 s @ 128 Hz | 0,3776 ± 0,0179 (3 seeds) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables dentro de la información proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Rendimiento cercano al azar (4 clases → ~25%, con 0,3976 de accuracy) bajo el protocolo cross-subject de NeuralBench; el propio autor advierte que modelos entrenados desde cero sin pesos publicados suelen rendir cerca del azar.
- Los resultados no son comparables con los del paper original de DBPNet, que evalúa en configuraciones within-subject y con otras tareas (AAD en KUL, DTU, MM-AAD).
- Sesgos no documentados en la información disponible; al ser un modelo de señales EEG, la generalización depende fuertemente de la población y del equipamiento de adquisición usados en el dataset original.
- No es un modelo de lenguaje: no genera texto, no soporta idiomas, ni tool calling, ni agentes.
- Licencia MIT permite uso comercial sin restricciones, pero la utilidad práctica del checkpoint fuera de investigación es muy limitada.
- Checkpoint único de una seed concreta (seed 35); para resultados fiables conviene evaluar la media de las 3 seeds reportadas.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica baja adopción hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/dbpnet-replicated-bci2a
- Repositorio braindecode: https://github.com/braindecode/braindecode (issue #2165, DBPNet)
- Paper DBPNet (IJCAI 2024): DOI 10.24963/ijcai.2024/345
- Dataset BCI Competition IV-2a (Tangermann2012Review): referenciado en la model card, sin URL en la información proporcionada.
