# bvffer/used-car-price-estimator

## Resumen

`bvffer/used-car-price-estimator` es un modelo de regresion tabular basado en LightGBM y publicado por el usuario bvffer en Hugging Face. Su objetivo es estimar el precio de venta de coches de segunda mano en dolares estadounidenses a partir de atributos tabulares (marca, modelo, ano, kilometraje, combustible, etc.). El repositorio contiene dos variantes: un modelo global entrenado con 969.545 coches de 13 paises (`market.joblib`) y un modelo especifico para India entrenado con 4.811 coches (SVR, en el directorio `india/`).

No es un modelo de lenguaje: se trata de un artefacto de machine learning clasico para prediccion de precios, orientado a su uso mediante la libreria LightGBM o mediante la aplicacion Gradio asociada en Hugging Face Spaces. Su relevancia radica en la curacion y normalizacion de 30 datasets de Kaggle (3.814.315 filas originales, 969.545 coches finales tras limpieza y deduplicacion) con conversion de monedas a dolares mediante tipos de cambio anuales del Banco Mundial.

La licencia se declara como `other` con el identificador `see-data-sources`, remitiendo a la licencia del dataset asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosted decision trees) para el modelo de 13 paises; SVR para el modelo de India |
| Parametros totales | no disponible (no se publican hiperparametros ni numero de arboles) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular) |
| Tipos de cuantizacion | no disponible; los artefactos se distribuyen como archivos joblib |
| Idiomas soportados | no disponible (los datos de origen estan en varios idiomas: ingles, polaco, turco, etc.) |
| Licencia | other (`see-data-sources`, ver licencia del dataset enlazado) |
| Formato de pesos | joblib (`market.joblib` y directorio `india/`) |

Tamano del repositorio: 0,1 GB. Pipeline declarado: `tabular-regression`. Metrica declarada en metadatos: `mae`, `r_squared`.

## Arquitectura y entrenamiento

El modelo principal compara siete algoritmos y selecciona LightGBM sobre una representacion que combina "version words" (el texto normalizado de la version del vehiculo) con el resto de caracteristicas tabulares. El modelo de India utiliza SVR. El pipeline de datos parte de 30 datasets de Kaggle (3.814.315 filas) que se normalizan a columnas, unidades y palabras comunes; tras eliminar filas invalidas y duplicados quedan 3.151.660 coches. Los mayores origenes se limitan a 999.987 coches cada uno, 19.968 coches se reservan como test, y el modelo final se entrena con 969.545 coches.

Las tareas de curacion incluyen: conversion de millas a kilometros, litros a cc, parseo de precios en notacion local ("₹2.60 Lakh" → 260.000), unificacion de sinonimos de combustible y marca ("Dizel"/"Diesel", "vw"/"Volkswagen"), extraccion de datos implicitos en el texto de la version ("1.6 TDI 110 PS DSG" aporta cilindrada, combustible, potencia y caja de cambios), conversion de divisas a dolares con el tipo de cambio medio anual del Banco Mundial y deduplicacion entre datasets. Solo se admiten datasets con licencias CC0, CC BY 4.0, MIT o Apache 2.0.

## Capacidades

- Prediccion de precio de coches usados en dolares estadounidenses mediante regresion tabular.
- Modelo global para 13 paises (`market.joblib`), entrenado con 969.545 coches.
- Modelo especifico para India (SVR), entrenado con 4.811 coches.
- Metrica de error tipico: 8,1 % (13 paises) y 7,1 % (India); error medio de 2.404 $ y 1.088 $ respectivamente.
- Proporcion de predicciones dentro del 20 % del precio real: 82 % (13 paises) y 87 % (India).
- Normalizacion de entradas: unidades, sinonimos de marca/combustible y extraccion de especificaciones desde texto libre.
- No soporta generacion de texto, tool calling, vision, audio ni capacidades de agente.

## Casos de uso

- Tasacion rapida en portales de segunda mano: dado un formulario con marca, modelo, ano y kilometraje, el modelo devuelve un precio en dolares con un error tipico del 8,1 %, suficiente para orientar al vendedor.
- Compraventa profesional y peritacion: el error medio de 2.404 $ y el 82 % de predicciones dentro del 20 % permiten filtrar rapidamente anuncios sospechosamente baratos o caros.
- Estudio de mercado automovilistico: al cubrir 13 paises con precios convertidos a dolares mediante tipos anuales del Banco Mundial, sirve para analisis comparativos de depreciacion entre mercados.
- Sistema de recomendacion de inventario: integrar la prediccion como caracteristica en un motor de recomendacion de coches usados, puntuando la relacion precio estimado/precio pedido.
- Deteccion de fraude o anomalias en anuncios: los coches cuyo precio real se aleja mas de un 20 % del estimado concentran los casos a revisar manualmente.
- Aplicacion interactiva en Gradio: la Hugging Face Space asociada permite a usuarios no tecnicos obtener una tasacion inmediata sin infraestructura adicional.
- Analisis de depreciacion por marca o modelo: al variar el ano y el kilometraje manteniendo el resto de caracteristicas fijas se puede estimar la curva de depreciacion.

## Benchmarks y rendimiento

| Metrica | 13 paises (LightGBM) | India (SVR) |
|---|---|---|
| Error tipico (%) | 8,1 | 7,1 |
| Error medio (USD) | 2.404 | 1.088 |
| Predicciones dentro del 20 % del precio real | 82 % | 87 % |
| Coches de entrenamiento | 969.545 | 4.811 |

Las cifras proceden de un conjunto de test de 19.968 coches que el modelo no vio durante el entrenamiento. No se han publicado valores de MMLU, HumanEval ni GSM8K porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: LightGBM y SVR son modelos tabulares clasicos; no requieren GPU y pueden ejecutarse en CPU convencional con latencias de milisegundos por prediccion.
- VRAM estimada: practicamente nula (no necesita GPU); el repositorio ocupa 0,1 GB en disco.
- Cabe en cualquier equipo consumer, incluido portatil sin GPU dedicada.
- Despliegue: inferencia via Python con librerias `lightgbm`, `joblib` y `scikit-learn` (SVR); la Hugging Face Space usa Gradio.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo se espera del orden de milisegundos por prediccion en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia generica de la categoria `tabular-regression`, alternativas tipicas serian XGBoost, CatBoost u otros modelos LightGBM entrenados sobre los mismos datasets publicos de coches de segunda mano, pero no se han encontrado comparativas publicadas junto a este modelo.

| Modelo | Arquitectura | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bvffer/used-car-price-estimator | LightGBM / SVR | no aplica | error tipico 8,1 % / 7,1 % | other (see-data-sources) | Hugging Face, GitHub, Space |
| XGBoost (no disponible) | GBDT | no aplica | no disponible | Apache 2.0 | libreria |
| CatBoost (no disponible) | GBDT | no aplica | no disponible | Apache 2.0 | libreria |
| scikit-learn SVR (no disponible) | kernel | no aplica | no disponible | BSD-3 | libreria |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no acepta texto libre arbitrario ni intepreta lenguaje natural fuera de la extraccion documentada de la columna `version`.
- Los precios se expresan en dolares convertidos con el tipo de cambio medio anual del Banco Mundial del ano de recoleccion; las listas de 2026 usan el tipo de 2025 al no existir media de 2026.
- Cobertura geografica limitada a los 13 paises de los datasets incluidos (Egipto, Arabia Saudi, Marruecos, Turquia, Polonia, Alemania, Reino Unido, Pakistan, India, Georgia, etc.); para paises fuera de esa lista la prediccion puede degradarse.
- Solo se admiten datasets con licencias CC0, CC BY 4.0, MIT o Apache 2.0; 20 datasets adicionales fueron descartados por licencia.
- Restricciones de licencia para uso comercial: el modelo declara `other` con `see-data-sources`; es necesario revisar la licencia del dataset enlazado antes de un uso comercial.
- Riesgo de alucinacion no aplicable en el sentido de modelos generativos, pero existen riesgos de predicciones fuera de rango para configuraciones atipicas o marcas poco representadas.
- Fiabilidad variada: el modelo de India reporta mejor error (7,1 % frente a 8,1 %) y mayor proporcion dentro del 20 % (87 % frente al 82 %), aunque entrenado con muchos menos coches (4.811 frente a 969.545).
- Se eliminan filas con kilometraje superior a 80.000 km por ano de antiguedad o precios anormalmente bajos en `georgia-2022`; esos casos quedan fuera del dominio de entrenamiento.
- No hay hiperparametros, importancia de variables ni informacion sobre sesgos por marca o pais publicados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bvffer/used-car-price-estimator
- Aplicacion (Hugging Face Space): https://huggingface.co/spaces/bvffer/used-car-price-estimator
- Dataset asociado: https://huggingface.co/datasets/bvffer/used-car-price-estimator
- Codigo fuente (GitHub): https://github.com/bvffer/used-car-price-estimator
- Fichero de configuracion de fuentes: https://github.com/bvffer/used-car-price-estimator/blob/main/market/sources.toml
