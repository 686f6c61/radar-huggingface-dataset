# kabartay/fintfm-regression

## Resumen

FinTFM (synthetic-only) es un modelo fundacional para regresión tabular desarrollado por el usuario kabartay, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un checkpoint de representación congelada pensado para servir como extractor de características en un pipeline de regresión por hojas (per-leaf ridge readout), concretamente en la variante FinTFM-LinProbe con cuatro bolsas de partición. El modelo se entrena exclusivamente con datos sintéticos, sin exposición a datos reales, lo que lo convierte en una pieza de investigación orientada a benchmarking dentro de TabArena.

El checkpoint publicado, denominado `v4-binned48_3-control.pt`, es un modelo pequeño de 888.090 parámetros con una cabeza binned de un máximo de 10 clases, entrenado durante 6.000 pasos con batch 8 sobre 48.000 tareas sintéticas de regresión. Su relevancia radica en que demuestra que una representación aprendida sobre un prior sintético mejora de forma medible el rendimiento de un readout ridge por hoja frente a un control sin representación (689 Elo frente a 537 Elo en TabArena-Lite).

No es un modelo de lenguaje ni un transformer generativo: es un modelo tabular de aprendizaje en contexto (in-context learning) orientado a tareas de regresión. El tamaño del repositorio es de 0,0 GB y el checkpoint pesa 3.595.783 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo tabular de aprendizaje en contexto con cabeza binned (representación congelada para readout ridge por hoja) |
| Parametros totales | 888.090 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), 3.595.783 bytes, SHA-256 `31d5b3ef49e89bbe405fc85ab1d746a9fd6c3a1c5282e1770111902cc4af526c` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia FinTFM (synthetic-only) y se distribuye como un checkpoint congelado que actúa como extractor de representación para un readout ridge por hoja. La cabeza de salida es de tipo binned con `max_classes 10`, es decir, discretiza la variable objetivo en hasta 10 clases. El checkpoint originalmente se concibió como control emparejado de un experimento de cuantiles pinball (sección §148 de la documentación del autor), pero es el que se emplea para la rama de regresión.

El entrenamiento se realizó exclusivamente sobre un prior sintético: el flag `--p-regression 1.0` fuerza que todas las tareas sean de regresión sintética. Se ejecutaron 6.000 pasos con batch 8, lo que suma 48.000 tareas, con semilla 0, sobre GPU de Kaggle y con el paquete `fintfm==0.5.6` instalado desde PyPI. El checkpoint no almacena campo de procedencia (`provenance`), por lo que el registro del entrenamiento queda en el script del kernel y en la versión fijada del paquete. No se utilizaron datos reales en ninguna fase. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Regresión tabular: genera predicciones sobre variables objetivo continuas mediante un readout ridge por hoja sobre la representación congelada.
- Aprendizaje en contexto: el modelo está diseñado para operar en el paradigma de in-context learning sobre conjuntos de datos tabulares.
- Extracción de representación: actúa como backbone congelado del que se derivan características para un modelo de regresión posterior.
- Soporte de particionado en bolsas: la variante evaluada emplea cuatro bolsas de partición (four partition bags) para agregar predicciones.
- Datos exclusivamente sintéticos: no incorpora sesgos derivados de datos reales, lo que simplifica el análisis de procedencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, por no ser un modelo de lenguaje.

## Casos de uso

- Benchmarking de modelos tabulares: el checkpoint sirve como referencia reproducible en TabArena-Lite para comparar variantes de representación frente a controles sin representación, con métricas Elo y RMSE por conjunto de datos.
- Investigación en aprendizaje en contexto tabular: permite estudiar cómo un prior sintético de regresión influye en la calidad de la representación sin contaminación de datos reales.
- Evaluación de readouts ridge por hoja: útil para medir el impacto de sustituir un readout lineal simple por uno con representación congelada, con una mejora documentada del 11,4 % en RMSE mediano.
- Prototipado de pipelines de regresión con particionado en bolsas: el modelo se integra en flujos que agregan predicciones de cuatro particiones para tareas de regresión tabular.
- Estudio de escalado de tareas sintéticas: permite comparar el efecto de 48.000 frente a 480.000 tareas de entrenamiento en el rendimiento final de regresión.
- Análisis de robustez por conjunto de datos: el modelo ofrece métricas desagregadas en 13 conjuntos de TabArena-Lite (airfoil_self_noise, Food_Delivery_Time, QSAR_fish_toxicity, QSAR-TID-11, entre otros) para estudiar dónde la representación aporta más valor.
- Reproducibilidad de experimentos: al fijar la versión del paquete (`fintfm==0.5.6`) y la semilla, facilita la réplica de resultados en entornos de investigación.

## Benchmarks y rendimiento

Los resultados medidos proceden de TabArena-Lite en regresión, repetición 0, fold 0, ejecución en CPU sobre 13 conjuntos de datos.

| Configuracion | Elo | Observaciones |
|---|---|---|
| Un solo bag con checkpoint mixto | 578 | RMSE inferior en 8 de 13 conjuntos |
| Un solo bag con este checkpoint | 582 | Primera sustitución del checkpoint mixto (§227) |
| Entry `fintfm_lp_reg_rawpart4_pure_1114` (cuatro bags) | 689 | Mejor que el run de un bag en 12 de 13 conjuntos, p < 0,01 (§235) |
| Control sin representación (`no_rep`) | 537 | Cuatro árboles con ridge por hoja; la representación gana en 12 de 13 conjuntos, p = 0,003, RMSE mediano 11,4 % inferior |

En `airfoil_self_noise` el control sin representación es un 88,6 % peor. En `Food_Delivery_Time`, `QSAR_fish_toxicity` y `QSAR-TID-11` las diferencias entre variantes son inferiores al 1 %. Un checkpoint de 480.000 tareas no mejoró la regresión (§233); el de 48.000 tareas es el que emplea la entry. Los resultados corresponden a una semilla por brazo y un solo fold.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que el checkpoint pesa 3,6 MB y tiene 888.090 parámetros.
- GPU recomendadas: no se especifican; el modelo cabe en cualquier GPU consumer, e incluso la evaluación documentada se ejecutó en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: PyTorch con el paquete `fintfm==0.5.6` desde PyPI; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos fundacionales tabulares con aprendizaje en contexto) en la documentación proporcionada. La comparación interna disponible es la del propio autor frente al control sin representación (`no_rep`, 537 Elo) y frente a la variante de un solo bag con checkpoint mixto (578 Elo), ya recogida en la sección de benchmarks.

| Modelo | Parametros | Contexto | Elo (TabArena-Lite) | Licencia |
|---|---|---|---|---|
| FinTFM regression (este) | 888.090 | No disponible | 689 (cuatro bags) | Apache-2.0 |
| FinTFM control sin representacion | No disponible | No disponible | 537 | No disponible |
| Checkpoint mixto de un bag | No disponible | No disponible | 578 | No disponible |

## Limitaciones y advertencias

- Control raw-only: sin la representación, la entry cae a 537 Elo frente a 689, lo que indica que el valor del modelo depende críticamente del pipeline de readout ridge por hoja.
- Entrenamiento exclusivamente sintético: no ha visto datos reales, por lo que su generalización a distribuciones reales no está validada más allá de los 13 conjuntos de TabArena-Lite.
- Escaso rigor estadístico: una semilla por brazo y un solo fold; los resultados deben interpretarse como preliminares.
- El escalado a 480.000 tareas no aportó mejoras, lo que sugiere un techo de rendimiento con el prior sintético actual.
- No almacena campo de procedencia (`provenance`), lo que dificulta la trazabilidad completa del entrenamiento.
- No es un modelo de lenguaje: no soporta generación de texto, código, matemáticas, visión, tool calling ni agentes; su ámbito es exclusivamente la regresión tabular.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la idoneidad para dominios concretos.
- Riesgo de sobreajuste al benchmark: las métricas se limitan a TabArena-Lite y podrían no transferirse a otros conjuntos tabulares.

## Enlaces

- Hugging Face: https://huggingface.co/kabartay/fintfm-regression
- Repositorio de código: https://github.com/kabartay/fintfm
- Paquete PyPI: `fintfm==0.5.6`
