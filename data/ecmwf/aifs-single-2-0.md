# ecmwf/aifs-single-2.0

## Resumen

AIFS Single v2 es el sistema de predicción meteorológica determinista basado en aprendizaje automático que el Centro Europeo de Predicciones Meteorológicas a Plazo Medio (ECMWF) ejecuta de forma operativa desde el 12 de mayo de 2026. Sustituye a AIFS Single v1.1 y genera una predicción global a 15 días con resolución temporal de 6 horas, cuatro veces al día (00, 06, 12 y 18 UTC). No es un modelo de lenguaje: es un modelo de predicción numérica del tiempo puramente data-driven.

La arquitectura sigue el esquema codificador-procesador-decodificador: un codificador y un decodificador basados en redes neuronales de grafos (GNN) que operan sobre una malla icosaédrica, y un procesador central de tipo transformer con ventana deslizante. El modelo se entrena sobre reanálisis ERA5 y se distribuye a través del framework Anemoi, co-desarrollado por ECMWF y servicios meteorológicos nacionales europeos.

La versión 2 incorpora componentes nuevos relevantes: una componente de oleaje con 11 variables (primer pronóstico de olas operativo data-driven de ECMWF), una variable adicional de nieve en la componente terrestre, mejores velocidades verticales (W pasa de pronóstica a diagnóstica), representación mejorada de la estratosfera con el nivel de presión de 10 hPa y dos años adicionales de datos de entrenamiento en el ajuste fino. Los pesos de inferencia se publican bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador GNN + procesador transformer de ventana deslizante |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana temporal de pronostico de 15 dias a 6 h) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | CC BY 4.0 (pesos); Apache 2.0 (notebook y scripts) |
| Formato de pesos | checkpoint Anemoi (repositorio de ~0,5 GB); no disponible el detalle exacto de formato |
| Resolucion horizontal | ~31 km (atmosfera) |
| Resolucion vertical | 14 niveles de presion: 10, 50, 100, 150, 200, 250, 300, 400, 500, 600, 700, 850, 925, 1000 hPa |
| Horizonte de pronostico | 15 dias, paso de 6 horas |
| Componentes | Atmosfera, tierra (incluye nieve) y oleaje (11 variables) |
| Framework | Anemoi (anemoi-inference) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tres etapas. El codificador es una red neuronal de grafos que transforma los campos de entrada definidos sobre la malla de observacion en una representacion latente sobre un grafo computacional; el procesador es un transformer con atencion de ventana deslizante que propaga la informacion entre nodos; y el decodificador, tambien GNN, revierte la representacion latente a la malla de salida. El diseno es modular y soporta varios niveles de paralelismo para permitir el entrenamiento con datos de alta resolucion.

El preentrenamiento se realizo sobre reanalisis ERA5 cubriendo 1979-2022 durante 260.000 pasos de entrenamiento, el mismo corpus que la version 1.1. El ajuste fino se actualizo con dos anos adicionales de datos respecto a v1.1. La evaluacion de la habilidad del pronostico se realiza comparando las salidas con analisis de prediccion numerica (NWP) y con datos observacionales directos. No se detalla en la informacion disponible si se emplearon tecnicas de RLHF/DPO (no aplicables a este dominio) ni el numero exacto de tokens o muestras del ajuste fino.

Las innovaciones de la version 2 incluyen la componente de oleaje (11 variables), la variable de nieve, el cambio de W de campo pronostico a diagnostico para mejorar las velocidades verticales y la incorporacion del nivel de 10 hPa para mejorar la estratosfera.

## Capacidades

- Prediccion meteorologica global determinista a 15 dias con paso de 6 horas.
- Prediccion de variables atmosfericas en 14 niveles de presion (incluido 10 hPa en estratosfera).
- Prediccion de variables de superficie y componente terrestre, incluida nieve.
- Prediccion de oleaje con 11 variables (novedad de v2).
- Generacion de pronosticos operativos cuatro veces al dia a partir de condiciones iniciales de ECMWF Open Data.
- Inferencia mediante la libreria anemoi-inference, con interfaz de linea de comandos (`anemoi-inference run inference.yaml`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues ni de vision/audio; el etiquetado "en" es administrativo.

## Casos de uso

- Prediccion operativa de medio plazo: el modelo genera un pronostico global deterministico a 15 dias cada 6 horas, adecuado para alimentar sistemas de alerta meteorologica temprana en servicios nacionales.
- Prediccion de oleaje: con las 11 variables de oleaje nuevas en v2, permite estimar altura y direccion de olas para navegacion, puertos e industria offshore sin depender exclusivamente de modelos fisicos.
- Investigacion en ciencias del clima y meteorologia: al ser reproducible con Anemoi y pesos abiertos, permite experimentar con variantes, ajustes finos y comparaciones con NWP clasico.
- Evaluacion comparativa de modelos data-driven: sirve como referencia operativa (ECMWF lo ejecuta en produccion) frente a otros modelos meteorologicos de IA.
- Generacion de condiciones iniciales y downscaling: los pronosticos a ~31 km pueden usarse como entrada para modelos regionales o de impacto.
- Formacion y docencia: el notebook de demostracion permite reproducir un pronostico completo desde la descarga de condiciones iniciales hasta la visualizacion.
- Integracion en pipelines de datos abiertos: los pronosticos se distribuyen gratuitamente por las plataformas de datos abiertos de ECMWF, lo que facilita su consumo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la habilidad se evalua comparando con analisis NWP y observaciones, pero no incluye tablas de metricas (RMSE, ACC, etc.) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio de pesos ocupa aproximadamente 0,5 GB, lo que sugiere un modelo relativamente ligero en memoria.
- GPU recomendadas: no disponible. Dado el tamano del checkpoint, es plausible su ejecucion en GPU de consumo, pero no se confirma en la documentacion.
- Cabida en GPU de consumo: no confirmado; el tamano de pesos (~0,5 GB) lo hace verosimil, pero no hay dato oficial.
- Opciones de despliegue: anemoi-inference (libreria oficial), con interfaz de linea de comandos y soporte de uv.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Desarrollador | Tipo | Resolucion | Horizonte | Licencia | Estado |
|---|---|---|---|---|---|---|
| AIFS Single v2 | ECMWF | GNN + transformer | ~31 km, 14 niveles | 15 dias / 6 h | CC BY 4.0 | Operativo |
| AIFS Single v1.1 | ECMWF | GNN + transformer | ~31 km, sin 10 hPa | 15 dias / 6 h | CC BY 4.0 | Sustituido por v2 |
| AIFS ENS v2 | ECMWF | Ensemble data-driven | no disponible | no disponible | no disponible | Operativo (ver pagina propia) |

No se dispone en la informacion proporcionada de datos de otros modelos comparables (por ejemplo GraphCast, Pangu-Weather o FourCastNet) para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo deterministico: no genera incertidumbre ni ensemble; para probabilidad debe usarse AIFS ENS v2.
- Sesgos y errores sistematicos propios de modelos data-driven entrenados sobre ERA5; la model card remite a una seccion de limitaciones conocidas no incluida en el extracto.
- Riesgo de degradacion del pronostico en horizontes largos y en fenomenos extremos, habitual en modelos de este tipo.
- El etiquetado de idioma "en" no implica capacidades linguisticas; el modelo no procesa ni genera texto.
- Licencia CC BY 4.0 para los pesos: permite uso comercial con atribucion; el notebook y scripts son Apache 2.0.
- Requiere condiciones iniciales de ECMWF Open Data para la inferencia operativa.
- No es un modelo de proposito general: no soporta tool calling, agentes ni tareas fuera del dominio meteorologico.

## Enlaces

- Hugging Face: https://huggingface.co/ecmwf/aifs-single-2.0
- AIFS ENS v2: https://huggingface.co/ecmwf/aifs-ens-2.0
- AIFS Single v1.1: https://huggingface.co/ecmwf/aifs-single-1.1
- Framework Anemoi: https://anemoi.readthedocs.io/
- anemoi-inference (GitHub): https://github.com/ecmwf/anemoi-inference
- Paper AIFS (2024): https://arxiv.org/abs/2406.01465
- Paper actualizacion AIFS (2025): https://arxiv.org/abs/2509.18994
- Paper oceano superficial en AIFS (2026): https://arxiv.org/abs/2604.25559
- Implementacion de AIFS v2 (newsletter ECMWF): https://www.ecmwf.int/en/newsletter/187/news/implementation-aifs-v2
- Pagina de implementacion (Confluence): https://confluence.ecmwf.int/display/FCST/Implementation+of+AIFS+Single+v2
- Datos abiertos ECMWF: https://www.ecmwf.int/en/forecasts/datasets/open-data
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
