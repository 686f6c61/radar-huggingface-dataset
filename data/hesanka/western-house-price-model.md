# Hesanka/western-house-price-model

## Resumen

Hesanka/western-house-price-model es un modelo de regresion tabular basado en CatBoost, desarrollado por el usuario Hesanka, que estima precios de venta solicitados (asking prices) de viviendas en la provincia occidental de Sri Lanka (Colombo, Gampaha y Kalutara) a partir de anuncios de ikman.lk. No es un modelo de lenguaje ni una red neuronal profunda: es un ensamblado de arboles de decision con boosting por gradiente, publicado en Hugging Face con el pipeline `tabular-regression`.

El modelo aborda un problema de prediccion de precios inmobiliarios en un mercado con alta inflacion, para lo cual transforma el objetivo a log(price) deflactado mediante el Residential Land Valuation Indicator del Banco Central de Sri Lanka (CBSL), de forma que las predicciones se re-inflan al indice mas reciente en el momento del servicio. Cada prediccion se explica con valores TreeSHAP exactos.

Su relevancia es limitada fuera de su nicho: se trata de un modelo de uso muy especifico, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin idiomas especificados. Resulta util como ejemplo de pipeline de regresion tabular con explicabilidad integrada y manejo de deriva temporal mediante deflactacion, pero no es un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CatBoost (gradient boosted decision trees) para regresion tabular |
| Parametros totales | no disponible (numero de arboles y profundidad no declarados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.cbm` (formato nativo de CatBoost) |

## Arquitectura y entrenamiento

El modelo es un `CatBoostRegressor` entrenado sobre datos tabulares extraidos de anuncios inmobiliarios de ikman.lk para las zonas de Colombo, Gampaha y Kalutara. La variable objetivo no es el precio bruto, sino el logaritmo del precio deflactado con el Residential Land Valuation Indicator del CBSL; en inferencia, las predicciones se re-inflan al valor mas reciente del indice por distrito, que se almacena en `location_lookup.json` junto con las coordenadas de sub-localizaciones.

No se dispone de informacion sobre el numero de muestras de entrenamiento, la composicion del dataset, la profundidad de los arboles, el numero de iteraciones ni si se aplico validacion cruzada o ajuste de hiperparametros. Si se documenta que el modelo se evalua tanto en hold-out aleatorio como out-of-time, y que cada release se etiqueta con el commit de git del codigo que lo produjo (release `d40b0e0fe3d63f2aaf372483c382cd41de9804ed`). La explicabilidad se resuelve con TreeSHAP exacto, lo que es coherente con un ensamblado de arboles de profundidad moderada.

## Capacidades

- Regresion tabular de precios de vivienda a partir de caracteristicas del inmueble y de la localizacion.
- Manejo de variables categoricas nativas de CatBoost (sub-localizacion, distrito).
- Deflactacion y re-inflacion temporal del objetivo mediante el indice LVI del CBSL, lo que permite ajustar predicciones a la coyuntura inflacionaria.
- Explicabilidad por prediccion mediante TreeSHAP exacto.
- Banda de error del 80% almacenada en `serving_meta.json`.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso.
- No es multilingue: no procesa lenguaje natural como tarea principal.

## Casos de uso

- Valoracion rapida de anuncios inmobiliarios: dado un inmueble con distrito, sub-localizacion y atributos, el modelo devuelve un precio estimado con banda de error del 80%, util para portales que quieran marcar anuncios fuera de mercado.
- Deteccion de sobrevaloracion en publicaciones: comparar el asking price de un anuncio de ikman.lk con la prediccion del modelo y senalar desviaciones superiores al intervalo de confianza.
- Analisis de mercado por distrito: agregar predicciones sobre un conjunto de inmuebles para estimar niveles de precio de referencia en Colombo, Gampaha y Kalutara.
- Priorizacion de cartera para agentes inmobiliarios: ordenar listados por diferencia entre precio pedido y precio estimado para focalizar negociacion.
- Monitorizacion de deriva temporal: al re-inflar con el LVI mas reciente, el modelo puede seguir produciendo estimaciones actualizadas sin reentrenar, lo que permite comparar predicciones entre periodos.
- Explicabilidad para tasaciones: usar los valores TreeSHAP para justificar ante un cliente que variables (ubicacion, superficie, habitaciones) empujan el precio al alza o a la baja.
- Filtro de calidad en pipelines de scraping: descartar anuncios con precios anomalos antes de alimentar una base de datos de mercado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAPE, hold-out aleatorio (2022-23) | 26,7% |
| Median APE, hold-out | 17,7% |
| R² (log price), hold-out | 0,837 |
| MAPE, out-of-time nov 2025 - ene 2026 | 34,2% |
| MAPE, out-of-time oct - dic 2026 | 32,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no aplican a un modelo de regresion tabular. Las metricas anteriores son las unicas disponibles en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB, por lo que el modelo cabe holgadamente en CPU.
- GPU recomendadas: no aplica; CatBoost en inferencia sobre datos tabulares funciona en CPU sin necesidad de GPU.
- Cabe en cualquier equipo consumer: si, en CPU, sin requisitos de GPU.
- Opciones de despliegue: carga directa con `CatBoostRegressor().load_model("model.cbm")` desde Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hesanka/western-house-price-model | CatBoost tabular | no disponible | no aplica | MAPE 26,7% hold-out; R² 0,837 | no disponible | Hugging Face (0 descargas) |
| XGBoost / LightGBM (referencia generica) | GBDT tabular | no disponible | no aplica | depende del dataset | Apache 2.0 / MIT (librerias) | Amplia |
| Modelos de valoracion inmobiliaria comerciales (p. ej. Zillow Zestimate) | Propietarios | no disponible | no aplica | no disponible | propietaria | API comercial |

No se conocen modelos comparables publicados en abierto para el mismo mercado (provincia occidental de Sri Lanka) con los que hacer una comparativa directa. La comparacion con XGBoost o LightGBM es generica: son alternativas tecnicas equivalentes para regresion tabular, pero no existen resultados publicados en el mismo dataset.

## Limitaciones y advertencias

- Sesgo geografico: el modelo solo cubre Colombo, Gampaha y Kalutara; no es valido para otras provincias de Sri Lanka ni para otros paises.
- Deriva temporal: el MAPE out-of-time (32-34%) es notablemente peor que el del hold-out (26,7%), lo que indica degradacion con el tiempo y dependencia del indice LVI para re-inflar.
- Error elevado: un MAPE del 26,7% en hold-out y del 32-34% fuera de tiempo implica predicciones con incertidumbre considerable; la banda del 80% debe mostrarse siempre junto a la estimacion.
- Dependencia de la fuente: entrenado con anuncios de ikman.lk, por lo que refleja precios pedidos, no precios de transaccion cerrada.
- Licencia no declarada: no se especifica licencia, por lo que no se puede asumir uso comercial sin consultar al autor.
- Sin idiomas ni documentacion de sesgos: no hay informacion sobre sesgos por barrio, tipo de vivienda o antiguedad.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de extrapolacion fuera del rango de caracteristicas visto en entrenamiento.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM ni usarse para tareas de texto, codigo o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Hesanka/western-house-price-model
- Documentacion de CatBoost: https://catboost.ai/docs/
- Paper de TreeSHAP (Lundberg et al.): https://arxiv.org/abs/1802.03888
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos del autor.
