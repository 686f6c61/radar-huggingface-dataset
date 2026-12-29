# Dhruv1000/TSRDA-Full-Project

## Resumen
TSRDA (Temporal Self-supervised Remote sensing Data Analysis) es un sistema de mapeo de cultivos a partir de series temporales de imagenes satelitales, desarrollado por el usuario Dhruv1000 y publicado en Hugging Face. El proyecto combina una red propia (T-SRDA) con el modelo fundacional congelado TESSERA para asignar una clase de cultivo a cada pixel de una parcelacion agricola, aprendiendo a partir de un numero muy reducido de etiquetas.

La propuesta es relevante porque las etiquetas de uso del suelo son caras de obtener: el sistema emplea preentrenamiento autosupervisado sobre las series completas de imagenes y luego un clasificador entrenado con pocas anotaciones. El repositorio no contiene pesos de un modelo de lenguaje generativo, sino artefactos serializados con `joblib` y codigo PyTorch orientado a segmentacion semantica multitemporal.

El sistema reporta en su model card un mIoU de test del 60,8 % en PASTIS, 61,9 % en PASTIS-R, 73,3 % en MTLCC y 38,7 % en PLANTEUR, con una ventaja declarada de hasta +13,9 puntos frente al mejor metodo publicado en PASTIS. El repositorio ocupa 101,9 GB y tiene licencia "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional recurrente/encoder de segmentacion temporal (T-SRDA) combinada con el modelo fundacional congelado TESSERA; detalles exactos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable; trabaja con series temporales de imagenes satelitales de un ano (decenas de fechas por parcela) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision por satelite); no disponible |
| Licencia | other |
| Formato de pesos | no disponible explicitamente; el repositorio declara tags `joblib` y `pytorch` |

## Arquitectura y entrenamiento
El sistema se compone de dos ramas que leen las mismas imagenes: una red propia denominada T-SRDA y el modelo fundacional congelado TESSERA. Sus predicciones se mezclan (blend) para producir el mapa final de cultivos. El preentrenamiento es autosupervisado sobre series de imagenes satelitales (SITS) y el clasificador posterior se entrena con muy pocas etiquetas.

La contribucion tecnica destacada es el diseno del objetivo de preentrenamiento: en lugar de reconstruir fechas ocultas, que en series satelitales captura mayoritariamente nubes y neblina compartidas por toda la imagen, el objetivo resta primero la media de la imagen para esa fecha (dejando solo la variacion local) y excluye las nubes de la funcion de perdida. La model card reporta en validacion que este objetivo combinado eleva el mIoU frente a la reconstruccion enmascarada clasica (por ejemplo, de 36,7 a 59,1 en PASTIS con red pequena congelada, y de 34,8 a 74,8 en MTLCC). No se especifican en la informacion disponible el numero de tokens, el volumen del dataset ni si hubo RLHF o DPO (procedimientos, por otra parte, propios de modelos de lenguaje).

## Capacidades
- Segmentacion semantica de cultivos por pixel a partir de series temporales de imagenes satelitales (Sentinel-2 y, en PASTIS-R, datos radar).
- Aprendizaje con pocas etiquetas (few-shot / few labels): la model card muestra resultados con el 2 % de las etiquetas en PLANTEUR.
- Preentrenamiento autosupervisado con objetivo de reconstruccion corregido por la media de la imagen y filtrado de nubes.
- Fusion de dos predictores (T-SRDA y TESSERA congelado) mediante blending.
- Evaluacion multi-dataset: PASTIS, PASTIS-R, MTLCC y PLANTEUR.
- Soporte multi-semilla y seleccion de hiperparametros y checkpoint en validacion.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matemáticas, tool calling ni agentes: es un modelo de vision pura.

## Casos de uso
- Cartografia agricola anual: generar mapas de tipo de cultivo por parcela combinando las predicciones de T-SRDA y TESSERA; es el caso central del sistema y esta validado con mIoU de test de 60,8 % en PASTIS.
- Monitorizacion de superficies con etiquetas escasas: entornos en los que solo se dispone de un 2 % de parcelas anotadas, gracias al preentrenamiento autosupervisado y a los resultados reportados en PLANTEUR con ese porcentaje.
- Deteccion de cambios de uso del suelo: comparar mapas producidos en anos consecutivos sobre las mismas parcelas para localizar rotaciones o abandonos, aprovechando que el modelo consume series anuales completas.
- Integracion con datos radar: en PASTIS-R el sistema (TESSERA solo, segun la model card) alcanza 61,9 % de mIoU combinando series opticas y radar, util en zonas con alta nubosidad.
- Investigacion reproducible en segmentacion temporal: el repositorio incluye una matriz con todos los metodos ejecutados (3D U-Net, BCLSTM, UTAE, U-BARN, SITS-Former, SITS-MoCo, STCLN_wp y variantes), util como banco de pruebas para nuevas arquitecturas.
- Planificacion de campanas y seguros agrarios: a partir de un mapa de cultivos con precision por pixel, estimar superficies sembradas por tipo y apoyar decisiones de cobertura o asignacion de recursos.
- Desarrollo de objetivos de preentrenamiento propios: el hallazgo sobre restar la media de la imagen y excluir nubes puede trasladarse a otros pipelines de SITS con datos propios.

## Benchmarks y rendimiento

Resultados de mIoU de test (%) publicados en la model card (estado de 29 de diciembre de 2026):

| Metodo | PASTIS | PASTIS-R | MTLCC | PLANTEUR |
|---|---:|---:|---:|---:|
| 3D U-Net | 33,8 | 37,8 | 47,3 | 32,8 |
| BCLSTM | 34,8 | 39,4 | 42,4 | 31,5 |
| UTAE | 37,5 | 37,2 | 56,5 | 31,4 |
| BUnetConvLSTM | 20,8 | 18,6 | 28,9 | 30,5 |
| BAtrousConvLSTM | 33,9 | 34,1 | 52,1 | 34,2 |
| U-BARN | 38,9 | 45,8 | sin ejecutar | 33,2 |
| SITS-Former | 43,0 | 48,2 | 63,2 | 32,1 |
| SITS-MoCo | 44,5 | 46,8 | 65,4 | 25,9 |
| STCLN_wp | 46,9 | 50,8 | 69,1 | 36,7 |
| STCLN sin preentrenamiento | 45,0 | – | 62,5 | 36,0 |
| T-SRDA solo | 47,5 | 47,5 | 68,7 | 37,4 |
| TESSERA solo (fundacional) | 60,4 | 61,9 | 69,4 | 34,8 |
| **TSRDA completo** | **60,8** | **61,9** | **73,3** | **38,7** |

La model card advierte de que la comparacion no esta completa (U-BARN pendiente en MTLCC) y de que gran parte de la ventaja procede de TESSERA congelado: STCLN_wp con la misma fusion TESSERA queda casi a la par en PASTIS, MTLCC y PLANTEUR (en PLANTEUR la diferencia es de +0,5 puntos con intervalo de confianza al 95 % de -0,4 a +1,3, con una semilla cada uno).

## Requisitos de hardware
- No se publican requisitos de VRAM concretos en la informacion disponible.
- El repositorio ocupa 101,9 GB, por lo que el almacenamiento necesario es de al menos ese tamano.
- Recomendaciones especificas de GPU (A100, H100, RTX 4090, etc.): no disponibles.
- Cabeza de compatibilidad con GPU de consumo: no disponible, aunque se trata de una red convolucional pequena combinada con un modelo fundacional congelado, sin pesos de lenguaje.
- Opciones de despliegue: el proyecto es un repositorio PyTorch con artefactos `joblib`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | PASTIS | MTLCC | PLANTEUR | Licencia | Estado |
|---|---|---:|---:|---:|---|---|
| TSRDA completo | Fusion T-SRDA + TESSERA congelado | 60,8 | 73,3 | 38,7 | other | publicado |
| TESSERA solo | Modelo fundacional congelado | 60,4 | 69,4 | 34,8 | no disponible | componente del sistema |
| T-SRDA solo | Red propia, sin fuerza combinada | 47,5 | 68,7 | 37,4 | other | componente del sistema |
| STCLN_wp | SOTA publicado previo | 46,9 | 69,1 | 36,7 | no disponible | referencia externa |
| SITS-MoCo | Autosupervisado (MoCo) | 44,5 | 65,4 | 25,9 | no disponible | referencia externa |
| SITS-Former | Transformer temporal | 43,0 | 63,2 | 32,1 | no disponible | referencia externa |

La tabla se apoya exclusivamente en los numeros de la model card; no hay datos de parametros ni de longitud de contexto para estos metodos.

## Limitaciones y advertencias
- La comparacion no esta completa: U-BARN no se ha ejecutado en MTLCC y su valor en PLANTEUR es provisional; la model card senala que la ventaja puede reducirse.
- Gran parte del rendimiento del sistema completo proviene de TESSERA congelado, no de la red propia: en PASTIS-R el sistema completo es igual a TESSERA solo (61,9) y en PLANTEUR front/back la diferencia frente a STCLN_wp con la misma fusion no es significativa (+0,5 puntos, intervalo que incluye el cero).
- No esta confirmado si la licencia "other" permite uso comercial; hay que revisar los terminos del repositorio antes de desplegarlo en produccion.
- El modelo esta especializado en imagenes satelitales de cultivos: no cubre texto, codigo, vision natural ni generacion.
- No se publican sesgos, tasas de alucinacion ni evaluaciones fuera de los cuatro datasets citados; el rendimiento puede degradarse con sensores, regiones o fechas distintas de los datos de entrenamiento.
- El repositorio ocupa 101,9 GB, lo que puede complicar la distribucion y el despliegue en entornos restringidos.

## Enlaces
- Hugging Face: https://huggingface.co/Dhruv1000/TSRDA-Full-Project
- Informe completo: REPORT.md (referenciado en la model card dentro del repositorio)
- Estado de la comparacion: STATUS.md (referenciado en la model card dentro del repositorio)
- Matriz de ejecuciones: TSRDA_HF/BASELINES/MATRIX.md (referenciado en la model card dentro del repositorio)
- Notas de continuacion: HANDOFF.md (referenciado en la model card dentro del repositorio)
- No se han encontrado en la informacion disponible papers externos, blogs ni demos adicionales.
