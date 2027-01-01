# CodeGeekBrian/msimu-models

## Resumen

MSIMU Models es un repositorio de artefactos de machine learning y datos agrícolas preparados que da soporte a MSIMU, una plataforma de ayuda a la decisión agrícola centrada en Kenia. Lo mantiene el desarrollador CodeGeekBrian y se publica en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de modelos de forecasting entrenados con scikit-learn y serializados con joblib, acompañados de tablas de datos de suelo, climatología, requisitos de cultivo y precios de mercado.

El componente principal es un modelo de predicción de precios mayoristas agrícolas que genera previsiones mensuales de uno a ocho meses vista, con rangos inferior y superior, validación temporal independiente y comparación frente a métodos de referencia más simples. La implementación actual se centra en el condado de Meru. El repositorio ocupa aproximadamente 0,6 GB e incluye también archivos que consume directamente la aplicación MSIMU.

Su relevancia radica en el enfoque: en lugar de un modelo generativo, ofrece infraestructura de datos y predicción tabular para agricultura de precisión en un contexto de recursos limitados, con fuentes trazables (iSDAsoil, HDX CHIRPS, FAO ECOCROP, FEWS NET, NDMA) y métricas de evaluación registradas junto a los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de machine learning tabular sobre scikit-learn (serializados con joblib); no es un transformer ni una red neuronal profunda |
| Parametros totales | No disponible (no se publican recuentos de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (artefactos joblib de scikit-learn) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card y en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | Joblib (scikit-learn); tablas de datos en formatos tabulares del repositorio |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de red neuronal. El pipeline de forecasting de precios de mercado se entrena con scikit-learn sobre series históricas de precios mayoristas agrícolas y produce previsiones mensuales de uno a ocho meses, con intervalos inferior y superior. El proceso incluye validación independiente y pruebas basadas en tiempo, además de metadatos de evaluación que registran si el modelo entrenado supera a los métodos de referencia simples. La selección del modelo se basa en esa comparación frente a baselines.

No se especifican en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni el uso de técnicas como RLHF o DPO, que no aplican a este tipo de modelo. Tampoco se detalla el algoritmo concreto seleccionado dentro de scikit-learn. El repositorio se organiza en tres directorios: `market/` (modelo de precios, metadatos, métricas y previsiones), `app/` (precios actuales, históricos y previsiones consumidos por la aplicación) y `tables/` (tablas agrícolas preparadas, mosaicos de mapas de suelo, información de lluvia, requisitos de cultivo y datos de mercado).

## Capacidades

- Predicción de precios mayoristas agrícolas con horizonte de uno a ocho meses.
- Generación de rangos de previsión con estimaciones inferior y superior.
- Suministro de información histórica de precios y comparaciones simples de forecasting.
- Evaluación registrada con validación independiente y pruebas temporales.
- Datos de suelo derivados de iSDAsoil: pH, arena, arcilla y carbono orgánico.
- Información climatológica de lluvia a largo plazo procedente de HDX CHIRPS.
- Requisitos de cultivo procedentes de FAO ECOCROP.
- Precios minoristas a nivel de condado de fuentes FEWS NET y NDMA.
- Registros estacionales de maíz e indicadores agrícolas de apoyo.
- Integración con la aplicación MSIMU para comparaciones de mercado, mapas de suelo y guía estacional.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agentes.

## Casos de uso

- Planificación de ventas para agricultores: consultar la previsión de precio a uno a ocho meses para decidir el momento de comercializar la cosecha, usando el rango inferior y superior como escenario de riesgo.
- Comparación de mercados: contrastar precios históricos y actuales entre mercados para elegir destino de venta, aprovechando los archivos de `app/` y `tables/`.
- Recomendación de cultivos: cruzar los requisitos de FAO ECOCROP con las estimaciones de suelo (pH, arena, arcilla, carbono orgánico) para filtrar cultivos viables en una parcela.
- Planificación de siembra estacional: usar los registros estacionales de maíz y la lluvia a largo plazo de CHIRPS para situar ventanas de siembra.
- Análisis de márgenes minoristas: combinar precios mayoristas con precios de tienda a nivel de condado de FEWS NET y NDMA para estimar diferenciales.
- Integración en cuadros de mando agrícolas: la aplicación MSIMU consume directamente los archivos generados del repositorio, de modo que un desarrollador puede replicar ese consumo para construir visores de precios y suelo.
- Evaluación de modelos de forecasting: reutilizar los metadatos y métricas de evaluación como referencia para comparar implementaciones propias de predicción de precios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que existe una evaluación con validación independiente y pruebas basadas en tiempo, y que los metadatos registran si el modelo supera a métodos de forecasting más simples, pero no se incluyen cifras concretas (MAE, RMSE, MAPE u otras) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica; los modelos de scikit-learn en joblib se ejecutan en CPU y no requieren GPU.
- GPU recomendadas: no se requiere GPU para la inferencia de estos artefactos.
- Compatibilidad con GPU de consumo: irrelevante; el cuello de botella es la memoria RAM y el almacenamiento (repositorio de aproximadamente 0,6 GB).
- Opciones de despliegue: carga directa con `joblib.load` en Python con scikit-learn; servicio mediante FastAPI, Flask o similares; no aplican vLLM, llama.cpp, Ollama ni TGI, que son runtimes de modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; en modelos tabulares de scikit-learn suelen ser del orden de milisegundos por predicción, pero no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de forecasting de precios agrícolas ni referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- Cobertura geográfica limitada: el forecasting de precios y las comparaciones de mercado se centran actualmente en el condado de Meru.
- Los valores de los mapas de suelo son estimaciones y no sustituyen a un análisis de laboratorio del suelo.
- La información de lluvia a largo plazo no es un sustituto de pronósticos meteorológicos en tiempo real.
- La precisión de las previsiones depende de la cobertura de datos históricos y de cambios en las condiciones de mercado.
- Las predicciones y recomendaciones agrícolas son información de apoyo a la decisión, no resultados garantizados.
- No se documentan sesgos específicos en la información disponible; al entrenarse con datos de una región concreta de Kenia, la extrapolación a otras zonas no está validada.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; conviene revisar las licencias de las fuentes de datos subyacentes (iSDAsoil, CHIRPS, FAO ECOCROP, FEWS NET, NDMA) antes de redistribuir las tablas.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción fuera de la propia aplicación MSIMU.
- No se especifican versiones de scikit-learn ni de Python necesarias para cargar los artefactos joblib, lo que puede provocar incompatibilidades de deserialización.

## Enlaces

- Hugging Face: https://huggingface.co/CodeGeekBrian/msimu-models
- Repositorio fuente en GitHub: https://github.com/codegeekbrian/msimu
- iSDAsoil (fuente de datos de suelo): no disponible en la información proporcionada
- HDX CHIRPS (fuente de datos de lluvia): no disponible en la información proporcionada
- FAO ECOCROP (fuente de requisitos de cultivo): no disponible en la información proporcionada
- FEWS NET y NDMA (fuentes de precios minoristas): no disponible en la información proporcionada
