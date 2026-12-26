# Dhruv1000/TSRDA-Full-Project

## Resumen

TSRDA (Temporal Self-supervised Representation for Detection and Analysis, segun la nomenclatura del proyecto) es un sistema de mapeo de cultivos a partir de series temporales de imagenes de satelite, publicado por el usuario Dhruv1000 en Hugging Face y distribuido como un proyecto completo de 76,8 GB. El sistema combina una red propia de segmentacion semantica (T-SRDA) con un modelo fundacional congelado denominado TESSERA, cuyas predicciones se mezclan para producir el mapa de cultivos final. El problema que aborda es el etiquetado escaso: las etiquetas de cultivo por pixel son caras de obtener, de modo que el metodo se apoya en preentrenamiento auto-supervisado con muy pocos datos etiquetados.

El proyecto se evalua en cuatro conjuntos de datos publicos de teledeteccion (PASTIS, PASTIS-R, MTLCC y PLANTEUR) con la metrica mIoU de test. Segun la propia model card, el sistema completo alcanza 60,8 en PASTIS, 61,9 en PASTIS-R, 73,3 en MTLCC y 38,7 en PLANTEUR, cifras que sus autores comparan con metodos publicados como STCLN, UTAE o SITS-MoCo. La contribucion tecnica destacada es una funcion objetivo de preentrenamiento que resta la media de la imagen de cada fecha y excluye las nubes de la perdida, en lugar de reconstruir fechas ocultas de forma ingenua.

Es relevante ahora porque el proyecto esta en estado activo y parcial (la comparativa no esta completa: en PASTIS-R solo han terminado 2 de 9 metodos publicados) y porque propone un enfoque con una red pequena de aproximadamente 0,8 millones de pesos que compite con modelos fundacionales mucho mayores. El repositorio se publico el 26 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal (T-SRDA) combinada con el modelo fundacional congelado TESSERA; el documento tambien menciona variantes tipo STCLN, UTAE, 3D U-Net, BCLSTM, BUnetConvLSTM, BAtrousConvLSTM, U-BARN, SITS-Former y SITS-MoCo como metodos comparados |
| Parametros totales | No disponible. La red pequena de nueva propuesta tiene aproximadamente 0,8 millones de pesos; el tamano de T-SRDA y de TESSERA no se detalla |
| Parametros activos | No aplica (no se describe arquitectura MoE) |
| Longitud de contexto | No disponible. Se trabaja sobre series temporales de imagenes de satelite de un ano (decenas de fechas por campo) |
| Tipos de cuantizacion | No disponible; el repositorio incluye artefactos en formato joblib y pesos en PyTorch |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | other (licencia personalizada sin detallar en la informacion disponible) |
| Formato de pesos | PyTorch y joblib (el tag del repositorio incluye joblib y pytorch) |

## Arquitectura y entrenamiento

TSRDA es un sistema de segmentacion semantica sobre series temporales de imagenes de satelite (satellite image time series, SITS). La arquitectura combina dos ramas que leen las mismas imagenes: una red propia denominada T-SRDA y el modelo fundacional TESSERA, que se mantiene congelado. Las predicciones de ambas ramas se mezclan para generar el mapa de cultivos final. El proyecto tambien explora una segunda linea de trabajo consistente en una red unica mas pequena (aproximadamente 0,8 millones de pesos) entrenada sin etiquetas y seguida de un clasificador ajustado con pocas etiquetas.

La innovacion principal reside en el objetivo de preentrenamiento auto-supervisado. La mayoria de los metodos ocultan algunas fechas y piden a la red que las reconstruya; en series de satelite esto es problematico porque buena parte de lo reconstruido es comun a toda la imagen (nubes, neblina) y no aporta informacion sobre el cultivo. TSRDA propone en cambio predecir la diferencia respecto a la media de la imagen de esa fecha y excluir las nubes de la perdida. La model card reporta que esta combinacion eleva la mIoU de validacion en PASTIS de 36,7 (reconstruccion enmascarada) a 60,1, y de 56,3 a 74,4 en MTLCC al eliminar las nubes de la perdida. No se especifica el numero de tokens, la composicion exacta del dataset de entrenamiento ni si se empleo RLHF o DPO (no aplica a un modelo de vision).

## Capacidades

- Segmentacion semantica por pixel de mapas de cultivos a partir de series temporales de imagenes de satelite.
- Aprendizaje auto-supervisado con muy pocas etiquetas (el proyecto evalua escenarios con el 2 % de las etiquetas en PLANTEUR).
- Fusión de predicciones entre una red propia (T-SRDA) y un modelo fundacional congelado (TESSERA).
- Red pequena alternativa de aproximadamente 0,8 millones de pesos entrenada sin etiquetas, con ajuste fino ligero opcional.
- Evaluacion multiclase en cuatro conjuntos de datos: PASTIS, PASTIS-R (con radar), MTLCC y PLANTEUR (media sobre ocho clases).
- Capacidad de descartar nubes y neblina del objetivo de aprendizaje.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, soporte de agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Monitorizacion agricola regional: el sistema clasifica el tipo de cultivo en cada pixel a partir de un ano de imagenes de satelite, lo que permite construir mapas de cultivos actualizados sin depender de encuestas de campo.
- Seguimiento de superficies sembradas con etiquetas minimas: gracias al preentrenamiento auto-supervisado y a la evaluacion con el 2 % de las etiquetas en PLANTEUR, es adecuado para organismos con presupuesto limitado de trabajo de campo que solo pueden anotar unas pocas parcelas.
- Combinacion de opticо y radar en zonas con nubosidad persistente: la variante PASTIS-R incorpora radar, lo que resulta util en regiones donde la cobertura nubosa impide obtener series opticas limpias.
- Analisis multitemporal de dinamica de cultivos: al modelar la serie temporal completa (crecimiento y maduracion), permite distinguir cultivos con firmas espectrales parecidas pero calendarios distintos.
- Investigacion en teledeteccion: el repositorio incluye un informe completo, matriz de ejecuciones y documentacion de traspaso, por lo que sirve como base reproducible para comparar metodos de preentrenamiento en series temporales.
- Prototipado con modelos fundacionales congelados: la arquitectura de mezcla con TESSERA permite evaluar el beneficio de un modelo fundacional sin reentrenarlo, util para equipos con pocos recursos de computo.
- Validacion de pipelines de segmentacion semantica: los cuatro conjuntos de datos y las metricas mIoU por clase facilitan la comparacion de nuevas propuestas frente a STCLN, UTAE o SITS-Former.

## Benchmarks y rendimiento

Los resultados publicados en la model card (mIoU de test en %) son los siguientes:

| Metodo | PASTIS | PASTIS-R | MTLCC | PLANTEUR |
|---|---:|---:|---:|---:|
| 3D U-Net | 33,8 | pendiente | 47,3 | 32,8 |
| BCLSTM | 34,8 | pendiente | 42,4 | 31,5 |
| UTAE | 37,5 | 37,2 | 56,5 | 31,4 |
| BUnetConvLSTM | 20,8 | 18,6 | 28,9 | 30,5 |
| BAtrousConvLSTM | 35,4 | pendiente | 52,1 | 34,2 |
| U-BARN | 38,9 | pendiente | pendiente | pendiente |
| SITS-Former | 43,0 | pendiente | pendiente | pendiente |
| SITS-MoCo | 45,4 | pendiente | pendiente | pendiente |
| STCLN_wp | 46,9 | pendiente | 68,1 | pendiente |
| STCLN sin preentrenamiento | 45,0 | no ejecutado | 62,5 | 36,0 |
| T-SRDA sola | 47,5 | 47,5 (sin radar) | 68,7 | 37,4 |
| TESSERA sola (modelo fundacional) | 60,4 | 61,9 | 69,4 | 34,8 |
| TSRDA completo | 60,8 | 61,9 | 73,3 | 38,7 |

Resultados de validacion del preentrenamiento (mIoU en %, red pequena congelada; entre parentesis, numero de semillas):

| Objetivo de preentrenamiento | PASTIS | MTLCC | PLANTEUR (2 % etiquetas) |
|---|---:|---:|---:|
| Reconstruir fechas ocultas | 36,7 (3) | 32,7 (1) | 22,9 (1) |
| Reconstruir la otra mitad de fechas, incluidas nubes | 44,5 (3) | 44,0 (1) | 23,5 (2) |
| Igual, sin nubes en la perdida | 56,3 (3) | 74,4 (1) | 26,3 (2) |
| Diferencia respecto a la media del dia, sin regla de nubes | 54,9 (1) | 74,9 (1) | no ejecutado |
| Diferencia respecto a la media y sin nubes en la perdida | 60,1 (1) | no ejecutado | no ejecutado |
| Concordancia entre mitades de fechas (red actual de la linea 2) | 56,8 (3) | 74,2 (2) | 27,4 (2) |

Resultados de la red unica sin TESSERA (validacion, mIoU en %):

| Red unica | PASTIS | MTLCC | PLANTEUR (todas las etiquetas) |
|---|---:|---:|---:|
| STCLN con preentrenamiento | 51,8 ± 1,2 (3) | 74,2 (1) | 33,7 (1), sin preentrenamiento |
| T-SRDA sola, version aprobada | 49,4 (1) | 73,2 ± 0,1 (3) | 33,2 (1) |
| Red pequena nueva (0,8 M pesos), congelada | 56,8 ± 1,1 (3) | 74,2 ± 0,5 (2) | 30,3 (1) |
| Red pequena nueva tras ajuste fino ligero | 58,3 ± 1,4 (3) | 75,0 (1), no adoptada | pendiente |
| Red pequena nueva congelada con decoder pequeno | pendiente | pendiente | 35,3 (1) |
| Sin red, curvas anuales sin nubes | 51,2 | 65,0 | no disponible |

Nota de los autores: la mayor parte de la ventaja sobre los metodos publicados procede de TESSERA, el modelo fundacional congelado. STCLN con la misma fusión de TESSERA casi iguala al sistema completo en PASTIS y MTLCC, segun la pagina de estado del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 76,8 GB, pero no se indica la huella de memoria en inferencia ni el tamano de los pesos del modelo.
- GPU recomendadas: no disponibles. El proyecto usa PyTorch, por lo que cabe esperar compatibilidad con GPU NVIDIA de cualquier gama, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el autor publica artefactos en formato joblib y pesos PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / metodo | Tipo | Parametros | Contexto / serie temporal | PASTIS (mIoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TSRDA completo | Segmentacion sobre SITS | No disponible (red pequena de 0,8 M en la linea alternativa) | Series de un ano, decenas de fechas | 60,8 | other | Hugging Face, proyecto de 76,8 GB |
| TESSERA | Modelo fundacional congelado | No disponible | Series temporales de satelite | 60,4 | No disponible | Incluido en el proyecto |
| STCLN_wp | Segmentacion sobre SITS | No disponible | Series temporales de satelite | 46,9 | No disponible | Metodo publicado comparado |
| UTAE | Segmentacion sobre SITS | No disponible | Series temporales de satelite | 37,5 | No disponible | Metodo publicado comparado |
| SITS-MoCo | Preentrenamiento auto-supervisado | No disponible | Series temporales de satelite | 45,4 | No disponible | Metodo publicado comparado |

La comparativa no esta completa: en PASTIS-R solo 2 de 9 metodos publicados se han ejecutado, y en MTLCC y PLANTEUR, 6 y 5 de 9 respectivamente. Los autores advierten de que la ventaja en PASTIS-R probablemente se reduzca cuando se complete la comparacion.

## Limitaciones y advertencias

- La comparacion con el estado del arte esta incompleta: faltan por ejecutar la mayoria de metodos en PASTIS-R, MTLCC y PLANTEUR, por lo que las cifras de superioridad son provisionales.
- La mayor parte de la mejora frente a la literatura procede de TESSERA, un modelo fundacional congelado; el propio autor senala que STCLN con la misma fusión casi alcanza al sistema completo.
- El modelo esta orientado exclusivamente a teledeteccion y segmentacion de cultivos: no sirve para tareas de procesamiento de lenguaje natural.
- Licencia "other" sin texto detallado en la informacion disponible: hay que revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Algunos resultados son de una sola semilla (la mayoria de celdas de la tabla comparativa), lo que reduce la significancia estadistica; solo las celdas de T-SRDA y del sistema completo en MTLCC son media de tres semillas.
- Varios experimentos de la red unica aparecen como pendientes, incluido el ajuste fino en PLANTEUR y el decoder pequeno en PASTIS y MTLCC.
- El proyecto no registra descargas ni likes y se publico el mismo dia de la consulta: no hay evidencia externa de validacion independiente.
- Riesgo de generalizacion limitado a los cuatro conjuntos de datos evaluados: no consta evaluacion en regiones o sensores distintos.
- La model card no detalla sesgos, distribucion de datos ni riesgos de uso fuera de la agricultura; el uso en decisiones de politicas agrarias exigiria validacion local.

## Enlaces

- Repositorio y model card en Hugging Face: https://huggingface.co/Dhruv1000/TSRDA-Full-Project
- Informe completo del proyecto (REPORT.md): https://huggingface.co/Dhruv1000/TSRDA-Full-Project/blob/main/REPORT.md
- Estado del proyecto (STATUS.md): https://huggingface.co/Dhruv1000/TSRDA-Full-Project/blob/main/STATUS.md
- Matriz de todas las ejecuciones (TSRDA_HF/BASELINES/MATRIX.md): https://huggingface.co/Dhruv1000/TSRDA-Full-Project/blob/main/TSRDA_HF/BASELINES/MATRIX.md
- Documentacion de traspaso (HANDOFF.md): https://huggingface.co/Dhruv1000/TSRDA-Full-Project/blob/main/HANDOFF.md
