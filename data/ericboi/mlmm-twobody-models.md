# EricBoi/mlmm-twobody-models

## Resumen

El repositorio `EricBoi/mlmm-twobody-models`, publicado por EricBoi, no contiene un modelo de lenguaje sino un conjunto de potenciales interatomicos de tipo machine-learned (ML/MM) entrenados para simular disolventes organicos, concretamente diclorometano (DCM) y acetona. Los modelos se basan en la arquitectura PhysNet implementada con las librerias JAX, e3x y el framework propio `karml`/`mmml`, y se distribuyen como checkpoints portables en JSON y en formato Orbax, ademas de pesos DCMnet en msgpack. El objetivo es sustituir o complementar los campos de fuerza clasicos en simulaciones de dinamica molecular con potenciales de dos cuerpos derivados de calculos RI-MP2, manteniendo costes computacionales tratables.

La relevancia del repositorio es acotada pero tecnica: se trata de un artefacto de investigacion que acompana un manuscrito (version 1, con fecha de diciembre de 2026) sobre potenciales ML/MM de dos cuerpos para liquidos polares. Incluye los modelos finales desplegados para DCM y acetona, un estudio de escalado de datos y tamano de red, y modelos anteriores de una version previa del manuscrito entrenados con etiquetas PET-OMol-L. No hay informacion sobre idiomas, pipeline de Hugging Face ni benchmarks de lenguaje, porque no es un modelo linguistico.

El tamano del repositorio es de aproximadamente 0,5 GB, con licencia MIT para el codigo y los pesos, aunque los ficheros de terceros (profesor PET-OMol-L, CGenFF/CHARMM) no se incluyen por restricciones de licencia. La informacion disponible permite describir la estructura de checkpoints y el proceso de carga, pero no ofrece datos de rendimiento numerico ni especificaciones de arquitectura mas alla de los identificadores de configuracion (`f32l1t2`, `f32l2t2`) y el numero de pasos de entrenamiento (600k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhysNet (red neuronal de potenciales interatomicos) con e3x; DCMnet para cargas multipolares |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en float32, etiquetados `f32`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | JSON portable PhysNet, Orbax (`epoch-N/`), flax msgpack (`best_params.msgpack`) |

## Arquitectura y entrenamiento

Los modelos son potenciales interatomicos de dos cuerpos basados en PhysNet, una red neuronal que predice energias y fuerzas a partir de entornos atomicos, implementada sobre JAX con la libreria e3x para operaciones equivariantes. El repositorio distingue dos familias: los modelos PhysNet para DCM y acetona (configuraciones `f32l1t2` y `f32l2t2`, que sugieren dos tamanos de red con distinto numero de capas o features) y los modelos DCMnet, orientados a cargas multipolares y dipolos, afinados desde checkpoints QM9 (`qm9_esp_dipole/ndcm{3,4}`). Los modelos finales se entrenaron durante 600k pasos con tres semillas aleatorias (s0, s1, s2) por liquido, usando pesos EMA (decay 0.999) para el checkpoint desplegado.

El entrenamiento se realizo con etiquetas RI-MP2 para los modelos finales, mientras que los modelos anteriores (manuscrito v0) se entrenaron con etiquetas del profesor PET-OMol-L v1.0.0 (arXiv:2601.16195, OMol25 arXiv:2505.08762). El muestreo de configuraciones uso PET-MAD-xs v1.5.0. No se especifica el numero total de tokens ni la composicion exacta del dataset en la informacion disponible. La innovacion tecnica principal es la portabilidad de los checkpoints: el JSON contiene los pesos EMA y se carga directamente en motores de MD (CHARMM/MLpot, JAX-MD), y se documenta un parche para Orbax >= 0.12 que restaura en CPU con sharding de dispositivo unico.

## Capacidades

- Prediccion de energias y fuerzas interatomicas para diclorometano y acetona en fase liquida.
- Modelado de potenciales de dos cuerpos ML/MM para simulaciones de dinamica molecular.
- Prediccion de cargas multipolares y dipolos (modelos DCMnet).
- Estimacion de incertidumbre mediante miembros de ensemble (tres semillas por liquido).
- Carga en motores de MD externos (CHARMM/MLpot, JAX-MD) a traves de JSON portable.
- Compatibilidad con el ecosistema `karml`/`mmml` para carga de checkpoints.
- No soporta tool calling, agentes, vision, audio ni generacion de texto.

## Casos de uso

- Simulacion de disolventes organicos: usar los modelos de DCM y acetona como potencial en JAX-MD para estudiar propiedades estructurales y dinamicas del liquido, sustituyendo campos de fuerza clasicos por un potencial derivado de RI-MP2.
- Calculo de energias de interaccion en fase condensada: integrar el JSON portable en CHARMM/MLpot para evaluar energias ML/MM en sistemas solvatados con precision cercana a MP2.
- Estudio de incertidumbre del potencial: emplear las tres semillas (s0, s1, s2) como ensemble para estimar la variabilidad de las predicciones en regiones de configuracion poco muestreadas.
- Analisis de escalado de datos y red: reutilizar los runs de `mp2_scaling_2026-12-04/` para reproducir el estudio de tamano de dataset y arquitectura (`f32l1t2` frente a `f32l2t2`).
- Prediccion de dipolos y cargas multipolares: usar los modelos DCMnet afinados desde QM9 para calcular propiedades electrostaticas en DCM.
- Reproducibilidad de resultados: cargar los checkpoints Orbax con el snippet documentado para verificar los pesos EMA y reproducir las figuras del manuscrito desde `mlmm-twobody-figures`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,5 GB y los pesos son float32, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible en la informacion; JAX permite ejecucion en CPU y GPU.
- Cabe en GPU de consumo: si, por el tamano del repositorio (0,5 GB), aunque no se detallan requisitos minimos.
- Opciones de despliegue: JAX-MD, CHARMM/MLpot, el paquete `karml`/`mmml` y carga directa de JSON u Orbax.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlmm-twobody-models (este) | Potencial ML/MM PhysNet/DCMnet | no disponible | no aplica | MIT | Hugging Face |
| PET-OMol-L v1.0.0 | Potencial ML (profesor) | no disponible | no aplica | no incluida (terceros) | Referenciado, no distribuido |
| PET-MAD-xs v1.5.0 | Potencial ML (muestreo) | no disponible | no aplica | no incluida (terceros) | Referenciado, no distribuido |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts.
- Solo cubre diclorometano y acetona; no generaliza a otros disolventes sin reentrenamiento.
- Los modelos finales dependen de etiquetas RI-MP2 y de configuraciones muestreadas con PET-MAD-xs; su validez fuera de ese dominio no esta documentada.
- Los ficheros de terceros (PET-OMol-L, PET-MAD-xs, CGenFF/CHARMM) no se incluyen por licencia, lo que limita la reproducibilidad completa.
- El cargador Orbax estandar de `mmml` falla con orbax >= 0.12; es necesario aplicar el parche documentado.
- No se han publicado benchmarks ni metricas de error en la informacion disponible; el rendimiento real no puede evaluarse a partir de la model card.
- Riesgo de sesgo y alucinacion no aplica en el sentido linguistico, pero si existe riesgo de extrapolacion incorrecta fuera de las condiciones de entrenamiento.
- La licencia MIT cubre los pesos y el codigo, pero no los datos de entrenamiento ni los ficheros de parametros de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/EricBoi/mlmm-twobody-models
- Codigo `karml`/`mmml`: https://github.com/EricBoittier/karml
- Figuras y datos del manuscrito: https://github.com/EricBoittier/mlmm-twobody-figures
- DCMnet: https://github.com/EricBoittier/dcmnet
- Referencia PET-OMol-L: arXiv:2601.16195 (doi 10.48550/arXiv.2601.16195)
- Referencia OMol25: arXiv:2505.08762
- Referencia DCMnet: arXiv:2602.07234
