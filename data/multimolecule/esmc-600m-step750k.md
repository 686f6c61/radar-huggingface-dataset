# multimolecule/esmc-600m-step750k

## Resumen

ESMC-600M-step750k es un checkpoint intermedio (750.000 pasos de entrenamiento) del estudio de escalado de ESM Cambrian (ESMC), un modelo de lenguaje de proteinas de tipo encoder-only desarrollado originalmente por Biohub. La version publicada en Hugging Face bajo el identificador `multimolecule/esmc-600m-step750k` es una implementacion no oficial mantenida por el equipo de MultiMolecule, que ha verificado que las representaciones intermedias coinciden con la implementacion original.

El modelo aprende representaciones de proteinas mediante modelado de lenguaje enmascarado (MLM): predice aminoacidos ocultos a partir del contexto de la secuencia. Con 574.974.757 parametros y pesos en safetensors, esta pensado para tareas de biologia computacional como prediccion de estructura, anotacion funcional y analisis de variantes, ademas de servir como base para ajuste fino en tareas especificas.

Su relevancia actual radica en que forma parte de la familia ESMC (300M, 600M y 6B), que aspira a actuar como un modelo del mundo de la biologia de proteinas, y en que este checkpoint concreto permite estudiar la dinamica de escalado durante el entrenamiento. No obstante, es un checkpoint de investigacion intermedio, no el modelo final recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ESM Cambrian) para modelado de lenguaje enmascarado de proteinas |
| Parametros totales | 574.974.757 |
| Parametros activos | no aplica (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision completa; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible en el sentido de lenguas naturales; el modelo opera sobre secuencias de aminoacidos |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch); tamano del repositorio 4,6 GB |

## Arquitectura y entrenamiento

ESMC es un modelo de lenguaje de proteinas encoder-only entrenado de forma auto-supervisada sobre miles de millones de secuencias de proteinas. El objetivo de entrenamiento es MLM: el modelo recibe secuencias con posiciones enmascaradas (token `<mask>`) y aprende a predecir los aminoacidos ocultos a partir del contexto. Este checkpoint corresponde al estudio de escalado de ESMC en 600M de parametros tras 750.000 pasos de entrenamiento.

Los datasets de entrenamiento declarados en la model card son `multimolecule/uniref`, `multimolecule/mgnify` y `multimolecule/jgi`. No se detalla en la informacion disponible el numero exacto de tokens, la composicion porcentual del dataset ni si se aplicaron etapas de RLHF o DPO (poco habituales en modelos MLM de proteinas). La implementacion reside en la libreria `multimolecule`, y el pipeline asociado es `fill-mask`. MultiMolecule afirma haber confirmado que las representaciones intermedias coinciden con la implementacion original de Biohub.

## Capacidades

- Rellenado de posiciones enmascaradas en secuencias de proteinas (pipeline `fill-mask`).
- Generacion de representaciones contextuales de aminoacidos y de secuencia completa, utilizables como embeddings para tareas downstream.
- Prediccion de distribuciones sobre el vocabulario de aminoacidos en cada posicion, con ejemplos documentados en la model card para proteinas como la proteina prion, interleucina 10, Zaire ebolavirus, SARS coronavirus, insulina, CDKN2A y la proteina E6 del VPH-16.
- Ajuste fino supervisado para tareas de biologia computacional (clasificacion, regression, prediccion de propiedades).
- Manejo de vocabulario expandido que incluye tokens especiales y caracteres ambiguos; los ejemplos muestran predicciones con etiquetas como `?`, `<null>` y `*`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio; el modelo no es un modelo de proposito general.

## Casos de uso

- Anotacion de variantes en proteinas: dado un residuo mutado, el modelo puede puntuar la probabilidad del aminoacido observado frente al de referencia, lo que permite priorizar variantes potencialmente deletereas en estudios geneticos.
- Prediccion de estructura como paso previo: los embeddings contextuales del encoder se usan como entrada para cabezas de prediccion de estructura secundaria o contacto, acelerando pipelines de plegado.
- Ingenieria de proteinas: enmascarar posiciones concretas y muestrear aminoacidos alternativos para proponer variantes con mayor probabilidad bajo el modelo de lenguaje.
- Clasificacion funcional de secuencias: ajuste fino sobre las representaciones del encoder para asignar familias enzimaticas o funciones GO a proteinas no anotadas.
- Deteccion de regiones conservadas y motivos: comparar las distribuciones de probabilidad por posicion entre secuencias homologas para identificar residuos restringidos evolutivamente.
- Filtrado de secuencias en bases de datos metagenomicas: usar la puntuacion de verosimilitud del modelo para descartar fragmentos mal traducidos o no codificantes.
- Investigacion sobre escalado: este checkpoint concreto (750k pasos) es util para estudiar curvas de aprendizaje y comparar el efecto del numero de pasos frente a los checkpoints de 250k y 500k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion (por ejemplo, perplejidad en conjuntos de test, rendimiento en tareas de contacto o estructura) para este checkpoint intermedio.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,3 GB solo para pesos; con activaciones y overhead, en torno a 3-4 GB para secuencias cortas.
- En fp16/bf16: unos 1,15 GB de pesos; es viable en GPUs consumer de 8 GB o incluso 4 GB para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precision reducida; A100, H100 o RTX 4090 para ajuste fino y procesamiento de lotes grandes.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4070 y superiores; tambien en GPUs integradas con cuantizacion si se dispone de ella, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el modelo se carga mediante la libreria `multimolecule` (PyTorch). No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI en la informacion disponible; al ser un encoder MLM y no un modelo generativo autoregresivo, estas herramientas no son el camino natural.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-600m-step750k | 574.974.757 | no disponible | MLM de proteinas | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-600m | 600M (aprox.) | no disponible | MLM de proteinas | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-300m | 300M (aprox.) | no disponible | MLM de proteinas | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-6b | 6B (aprox.) | no disponible | MLM de proteinas | AGPL-3.0 | Hugging Face |

La diferencia principal entre este checkpoint y `multimolecule/esmc-600m` es el numero de pasos de entrenamiento: segun la model card, los checkpoints de 300M y 600M a 1.500.000 pasos tienen pesos distintos de los modelos finales listados. La model card indica que Biohub publico 14 checkpoints del estudio de escalado, incluyendo ESMC-6B en 250k, 500k y 750k pasos.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (750.000 pasos), no el modelo final; su rendimiento sera inferior al de los checkpoints de 1.500.000 pasos.
- Es una implementacion no oficial: aunque MultiMolecule ha verificado la equivalencia de representaciones intermedias, no es el repositorio original de Biohub.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial en productos o servicios en red puede requerir liberar el codigo fuente derivado. Revisar con asesoria legal antes de desplegar en produccion.
- Riesgo de alucinacion en el sentido de predicciones plausibles pero incorrectas de aminoacidos; los ejemplos de la model card muestran distribuciones dispersas con tokens ambiguos (`?`, `<null>`, `*`) entre las primeras posiciones, lo que indica incertidumbre en algunas posiciones.
- Sesgos derivados de la composicion de los datasets de entrenamiento (UniRef, MGnify, JGI), que sobrerrepresentan organismos modelo y secuencias bien estudiadas.
- Longitud de contexto no documentada en la informacion disponible; las proteinas largas pueden requerir truncado o estrategias de ventana.
- No es un modelo de proposito general: no genera texto en lenguaje natural ni soporta instrucciones, tool calling o agentes.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en entornos con poca memoria sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-600m-step750k
- Modelo base original: https://huggingface.co/biohub/ESMC-600M-step750k
- Repositorio oficial de ESMC: https://github.com/Biohub/esm
- Paper: https://doi.org/10.64898/2026.06.03.729735
- Variante 600M final: https://huggingface.co/multimolecule/esmc-600m
- Variante 300M: https://huggingface.co/multimolecule/esmc-300m
- Variante 6B: https://huggingface.co/multimolecule/esmc-6b
- Checkpoint 6B a 250k pasos: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint 6B a 500k pasos: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint 6B a 750k pasos: https://huggingface.co/multimolecule/esmc-6b-step750k
