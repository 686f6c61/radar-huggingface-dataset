# Kai9987kai/Neural-digital-twin

## Resumen

Neural Digital Twin es un checkpoint de regresion tabular publicado por el usuario Kai9987kai (repositorio de origen en GitHub bajo el mismo alias) para predecir la resistencia de entrada (input resistance, medida en MΩ) de neuronas del cortex motor primario de raton a partir de datos de Patch-seq. No es un modelo de lenguaje ni una red neuronal profunda de gran escala: el artefacto del Hub es un fichero JSON que contiene un conjunto de especialistas ridge, dos esquemas de fusion (equiponderada y ponderada por validacion), un ridge conjunto, un perceptron multicapa pequeno con activacion tanh y una linea base de media de entrenamiento, junto con el orden de las features, los escaladores, los coeficientes y los anchos de intervalo residual por mascara.

El modelo se entrena y evalua sobre particiones separadas por donante de 512 celulas pareadas procedentes de 211 ratones del conjunto de datos de Scala et al. (Nature, 2020). En la particion principal de validacion, el ridge conjunto obtiene un MAE de 54,92 MΩ, la fusion ponderada 58,24 MΩ y la fusion equiponderada 59,06 MΩ. La ponderacion incremento el error bajo ruido de expresion artificial.

Su relevancia es acotada y de nicho: sirve como referencia reproducible y ligera (ejecutable en CPU) para tareas de regresion en neurociencia computacional, no como modelo generativo. La licencia es MIT y el autor advierte explicitamente que el uso en cohortes externas y en contextos clinicos no esta validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de regresores ridge (especialistas, fusion equiponderada y ponderada, ridge conjunto) mas MLP pequeno con tanh y linea base de media |
| Parametros totales | no disponible (checkpoint en JSON con coeficientes; el MLP es de tamano reducido, sin recuento publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (regresion tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (coeficientes en coma flotante dentro del JSON) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | JSON (coeficientes, escaladores y metadatos; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto no es un transformer ni un modelo secuencial: es un conjunto de modelos lineales regularizados (ridge) entrenados sobre features tabulares derivadas de datos Patch-seq, combinados mediante dos estrategias de fusion (media equiponderada y media ponderada por validacion), acompanados de un ridge conjunto sobre el vector completo de features y de un MLP pequeno con activacion tanh. Se incluye ademas una linea base trivial (media de entrenamiento) como referencia de comparacion. El JSON documenta el orden exacto de las features, los escaladores aplicados, los coeficientes de cada especialista y los anchos de los intervalos residuales por mascara, lo que permite reproducir la inferencia sin dependencias de frameworks de deep learning.

El entrenamiento y la evaluacion usan particiones separadas por donante de 512 celulas pareadas de 211 ratones del dataset de Scala et al. (2020). La separacion por donante evita fuga de informacion entre entrenamiento y validacion. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset ni el uso de RLHF o DPO (no procede en una tarea de regresion supervisada). El autor senala que la ponderacion de la fusion incremento el error bajo ruido de expresion artificial, lo que sugiere que el esquema equiponderado puede ser mas robusto en condiciones ruidosas.

## Capacidades

- Prediccion de resistencia de entrada (MΩ) en neuronas de cortex motor primario de raton a partir de features de Patch-seq.
- Regresion tabular con multiples variantes de modelo seleccionables (especialistas ridge, fusion equiponderada, fusion ponderada, ridge conjunto, MLP tanh, linea base).
- Proporciona intervalos residuales por mascara para cuantificar la incertidumbre de la prediccion.
- Ejecucion en CPU sin GPU, con inferencia via `python -m biomorph predict --cell <id> --model weighted` o mediante el estudio offline incluido.
- Reproducibilidad completa: el checkpoint del Hub es identico al del release de origen.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Analisis de electrofisiologia asistido por transcriptomica: dado un perfil Patch-seq de una celula, estimar su resistencia de entrada para priorizar celulas en experimentos de seguimiento sin registrar todas ellas.
- Control de calidad en pipelines de Patch-seq: usar el MAE esperado (54,92 MΩ en la particion principal) como umbral para detectar mediciones anomalas o mal etiquetadas.
- Reproduccion de resultados cientificos: el JSON con coeficientes y escaladores permite replicar las predicciones del paper de origen sin reentrenar, util para revision por pares.
- Docencia y experimentacion metodologica: comparar en CPU un ridge conjunto frente a un MLP pequeno y frente a una linea base de media para ilustrar el sesgo-varianza en datos biologicos ruidosos.
- Seleccion de celulas para patch-clamp dirigido: priorizar celulas con resistencia de entrada predicha dentro de un rango operativo antes de invertir tiempo de registro.
- Integracion en pipelines de neurociencia computacional: el formato JSON y la CLI permiten invocarlo como paso de un flujo de analisis mayor sin dependencias de PyTorch.
- Estudio de robustez frente a ruido: reproducir el hallazgo del autor de que la fusion ponderada empeora bajo ruido de expresion artificial y evaluar estrategias alternativas de fusion.

## Benchmarks y rendimiento

| Modelo | MAE en particion principal de validacion (MΩ) |
|---|---|
| Ridge conjunto | 54,92 |
| Fusion ponderada | 58,24 |
| Fusion equiponderada | 59,06 |
| MLP tanh | no disponible |
| Linea base (media de entrenamiento) | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que la tarea no es generativa. El autor indica ademas que la ponderacion incremento el error bajo ruido de expresion artificial, sin cifras concretas en la model card.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna; no se requiere acelerador.
- Cabe en cualquier equipo consumer: el checkpoint es un JSON de coeficientes y un MLP pequeno, con huella de memoria minima (no cuantificada en la informacion disponible).
- Opciones de despliegue: CLI `python -m biomorph predict` del repositorio de origen y estudio offline incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular).
- Latencia y throughput: no disponibles; por la naturaleza del modelo (productos matriciales de baja dimension en CPU) se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | MAE (MΩ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neural Digital Twin (Kai9987kai) | Ensemble ridge + MLP tabular | no disponible | no aplica | 54,92 (ridge conjunto) | MIT | Hugging Face + GitHub |
| Linea base de media de entrenamiento (incluida en el propio checkpoint) | Baseline trivial | no disponible | no aplica | no disponible | MIT | Incluida en el artefacto |
| Otros modelos Patch-seq de resistencia de entrada | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- El autor advierte que el uso en cohortes externas y en contextos clinicos no esta validado; no debe emplearse para decision clinica.
- El modelo esta entrenado exclusivamente en cortex motor primario de raton (Scala et al., 2020); la generalizacion a otras regiones cerebrales, especies o protocolos de Patch-seq es incierta.
- La fusion ponderada empeora bajo ruido de expresion artificial, por lo que la seleccion de variante debe hacerse segun la calidad de los datos de entrada.
- El MAE de referencia (54,92 MΩ) es elevado en terminos relativos para una magnitud electrofisiologica; las predicciones deben tratarse como estimaciones gruesas, no como mediciones.
- Riesgo de alucinacion: no aplica (no es un modelo generativo), pero si existe riesgo de extrapolacion incorrecta fuera del dominio de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; la particion separada por donante mitiga parte del sesgo de fuga, pero no se detallan analisis de subgrupos.
- Restricciones de licencia: MIT permite uso comercial y modificacion con atribucion; aun asi, la falta de validacion externa desaconseja su uso en produccion clinica o comercial sin evaluacion propia.
- El artefacto es un JSON con coeficientes, no un modelo de deep learning estandar; no es compatible con herramientas de serving generico.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/Neural-digital-twin
- Repositorio de origen (GitHub): https://github.com/kai9987kai/Neural-digital-twin/tree/6418e966cbc0a08ed75882cb320c680ba1041269
- Dataset de referencia (Scala et al., 2020): https://doi.org/10.1038/s41586-020-2907-3
