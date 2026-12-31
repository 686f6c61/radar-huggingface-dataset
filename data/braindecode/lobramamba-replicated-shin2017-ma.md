# braindecode/lobramamba-replicated-shin2017-ma

## Resumen

LoBrAMamba es una arquitectura de clasificación de señales de neuroimagen desarrollada en el marco de Braindecode, la librería open source de decodificación de señales cerebrales basada en PyTorch. Este checkpoint concreto es una réplica supervisada entrenada desde cero con NeuralBench sobre el conjunto de datos Shin 2017 de espectroscopía funcional de infrarrojo cercano (fNIRS) para la tarea de aritmética mental (Shin2017OpenFnirs).

El modelo resuelve una tarea de clasificación binaria: distinguir entre estado de aritmética mental y estado de reposo a partir de ventanas de 10 segundos de señal fNIRS muestreada a 10 Hz. Con apenas 42.706 parámetros, es un modelo deliberadamente compacto orientado a la investigación en interfaces cerebro-computador (BCI) y a la evaluación reproducible de arquitecturas en neuroimagen.

Su relevancia radica en su papel como referencia reproducible dentro del PR de Braindecode #2155 y del benchmark NeuralBench: publica métricas bajo un protocolo estandarizado de división por sujeto (cross-subject) y permite a investigadores comparar arquitecturas modernas (tipo Mamba) frente a líneas base clásicas en decodificación de fNIRS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoBrAMamba (arquitectura de tipo Mamba, familia de modelos de espacio de estados, implementada en Braindecode) |
| Parametros totales | 42.706 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; ventana de entrada de 10,0 s de señal fNIRS a 10 Hz |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch Lightning en precisión de entrenamiento) |
| Idiomas soportados | No disponible (modelo para señales de neuroimagen, no para texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch Lightning (`best.ckpt`, 0,19 MB) y `config.yaml` |
| Tarea | Clasificación binaria de aritmética mental frente a reposo |
| Frecuencia de muestreo | 10,0 Hz |
| Ventana de analisis | start 0,0 s, duration 10,0 s |
| Protocolo de division | Cross-subject (SklearnSplit por sujeto, val=0,2, test=0,2) |
| Semilla subida | 35 (mejor checkpoint de 3 semillas: 33, 34, 35) |

## Arquitectura y entrenamiento

LoBrAMamba es una arquitectura de clasificación de señales de neuroimagen de la familia de los modelos de espacio de estados (SSM) tipo Mamba, integrada en Braindecode (PR #2155). El modelo opera sobre ventanas de 10 segundos de señal fNIRS a 10 Hz, lo que corresponde a aproximadamente 100 muestras por canal y ventana, y está orientado a discriminación binaria entre tareas cognitivas y reposo.

El entrenamiento se realizó desde cero (inicialización aleatoria, sin pesos preentrenados de modelos superiores) con NeuralBench/exca, hasta un máximo de 30 épocas con parada temprana con paciencia de 15 sobre `val/bal_acc`. La división de datos es cross-subject, separando sujetos entre entrenamiento, validación y test (val=0,2, test=0,2). El checkpoint subido corresponde a la semilla 35, seleccionada como el mejor de una ejecución con tres semillas (33, 34, 35). El modelo no emplea RLHF ni DPO, ya que no es un modelo de lenguaje sino un clasificador supervisado de señales.

## Capacidades

- Clasificación binaria de señales fNIRS para la tarea de aritmética mental frente a línea base en el dataset Shin2017OpenFnirs.
- Procesamiento de ventanas de señal de 10,0 s a 10,0 Hz.
- Evaluación reproducible bajo el protocolo estandarizado de NeuralBench con división cross-subject.
- Integración con Braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`) y NeuralBench/neuraltrain (commit `a70d83f546228b706e474f8d3342e82c2894f63e`).
- No dispone de soporte de texto, tool calling, agentes, visión ni capacidades multilingües.

## Casos de uso

- Investigación en interfaces cerebro-computador (BCI): el modelo sirve como línea base reproducible para evaluar arquitecturas tipo Mamba en tareas de aritmética mental con fNIRS, comparándola frente a otros clasificadores bajo el mismo protocolo cross-subject de NeuralBench.
- Reproducción de resultados de benchmark: al venir con `config.yaml`, checkpoints y métricas de 3 semillas, permite replicar exactamente la evaluación de NeuralBench en el dataset Shin2017OpenFnirs para validar pipelines de investigación.
- Comparación de arquitecturas en neuroimagen: con solo 42.706 parámetros, es adecuado para estudios comparativos de eficiencia parámetro-precisión frente a CNN, transformers o modelos SSM alternativos en decodificación de fNIRS.
- Validación de pipelines de preprocesado: permite comprobar el impacto de cambios en el preprocesado estandarizado de fNIRS (filtrado, segmentado en ventanas de 10 s a 10 Hz) midiendo su efecto en `test/bal_acc`.
- Docencia y prototipado en decodificación cerebral: su pequeño tamaño y licencia MIT lo hacen apropiado para prácticas de aprendizaje profundo aplicado a señales biomédicas sin requerir grandes recursos de cómputo.
- Evaluación de generalización entre sujetos: el protocolo cross-subject permite estudiar hasta qué punto el modelo generaliza a sujetos no vistos, relevante para el diseño de sistemas BCI portables.

## Benchmarks y rendimiento

| Metrica | Semilla subida (35) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,7194 | 0,6972 ± 0,0210 (n=3) |
| `test/bal_acc` | 0,7194 | 0,6972 ± 0,0210 (n=3) |
| `test/f1_score_macro` | 0,7190 | 0,6968 ± 0,0211 (n=3) |
| `test/f1_score_micro` | 0,7194 | 0,6972 ± 0,0210 (n=3) |
| `test/auroc` | 0,7819 | 0,7604 ± 0,0189 (n=3) |
| `test/auprc` | 0,7798 | 0,7546 ± 0,0257 (n=3) |
| `test/loss` | 0,6127 | 0,6145 ± 0,0019 (n=3) |
| `val/bal_acc` | 0,7111 | 0,7343 ± 0,0289 (n=3) |

La model card indica que los benchmarks del paper de referencia (IEEE Trans. Ind. Inform. 2026, DOI 10.1109/TII.2025.3632147) para MA y WG en configuraciones subject-specific y subject-independent no se incluyeron con valores numéricos. Se advierte que los resultados de NeuralBench no son directamente comparables con evaluaciones within-subject del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, del orden de decenas a pocos cientos de MB, dado que el modelo tiene 42.706 parámetros y el checkpoint pesa 0,19 MB. La memoria dominante vendrá de la carga de los datos fNIRS.
- GPU recomendadas: cualquier GPU moderna es suficiente; también puede ejecutarse en CPU sin problema. No se requiere A100, H100 ni siquiera una RTX 4090.
- Cabe en GPU consumer con amplio margen, incluidas GPU integradas, e incluso en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: nativo con PyTorch/PyTorch Lightning dentro del ecosistema Braindecode y NeuralBench. No se han publicado integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente cita benchmarks del paper (MA subject-specific, MA subject-independent, WG subject-specific) sin valores numéricos y sin especificar modelos de referencia.

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| LoBrAMamba (este checkpoint) | 42.706 | 10 s a 10 Hz | MIT | Hugging Face (braindecode) | test/bal_acc 0,7194 (semilla 35) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado desde cero: la model card advierte explícitamente que los modelos entrenados desde cero sin pesos preentrenados publicados a menudo rinden cerca del azar en benchmarks estandarizados, lo que limita su utilidad como modelo base.
- Específico de un único dataset y tarea (Shin2017OpenFnirs, mental arithmetic): no generaliza a otras tareas de neuroimagen sin reentrenamiento.
- Protocolo cross-subject frente a within-subject: los resultados no son directamente comparables con evaluaciones subject-specific del paper de referencia.
- Variabilidad entre semillas: el rendimiento oscila entre 0,6972 ± 0,0210 de media en tres semillas, por lo que conviene reportar la media, no solo la mejor semilla.
- Sin información sobre sesgos: no se proporcionan análisis de sesgo demográfico, de sujeto o de instrumentación.
- Licencia MIT: permisiva para uso comercial, sin restricciones conocidas, pero el modelo no está pensado para uso clínico ni diagnóstico.
- No es un modelo de lenguaje: no dispone de capacidades de generación de texto, código, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/lobramamba-replicated-shin2017-ma
- PR de Braindecode: https://github.com/braindecode/braindecode/pull/2155
- Paper de referencia: A Unified fNIRS Classification Framework Informed by Local Brain Activation Patterns, IEEE Transactions on Industrial Informatics, 2026, DOI 10.1109/TII.2025.3632147
- Braindecode (repositorio): https://github.com/braindecode/braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`)
- NeuralBench / neuraltrain: commit `a70d83f546228b706e474f8d3342e82c2894f63e`
