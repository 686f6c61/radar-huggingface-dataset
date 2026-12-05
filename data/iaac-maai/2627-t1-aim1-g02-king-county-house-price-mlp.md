# iaac-maai/2627-t1-aim1-g02-king-county-house-price-mlp

## Resumen

El modelo `2627-t1-aim1-g02-king-county-house-price-mlp` es un perceptrón multicapa (MLP) de muy pequeno tamano publicado por el colectivo `iaac-maai` en Hugging Face, orientado a regresion tabular. Estima el precio de venta de una vivienda en el condado de King (Washington, EE. UU., incluida Seattle) a partir de 13 variables del edificio y su ubicacion: superficie habitable, numero de habitaciones y banos, plantas, calificacion, estado, antiguedad, reformas, latitud/longitud y codigo postal. La salida es `log10(price)`, de modo que el precio en dolares se recupera como `10 ** salida`.

La arquitectura es un MLP de tres capas (82 entradas → 64 → 32 → 1, activacion ReLU, sin dropout) con 7.425 parametros entrenables, entrenado desde cero con PyTorch sobre ventas de mayo de 2014 a mayo de 2015. Las 12 variables numericas se estandarizan con un `StandardScaler` y el codigo postal se codifica one-hot en 70 categorias, dando lugar a las 82 entradas. El preprocesador ajustado se distribuye como `scaler.joblib`.

Su relevancia es acotada y de caracter didactico: fue construido como tarea del curso AI Methods I (IAAC MaAI 2026/27) y sirve como referencia de un flujo completo de regresion tabular con PyTorch. En el conjunto de test (4.147 viviendas) obtiene un R² de 0,877 sobre `log10(price)` y un error tipico del 12,6%, ligeramente por detras del modelo de gradient boosting del mismo equipo (R² 0,886, error 12,2%). No es un modelo de lenguaje ni un modelo fundacional: no procesa texto ni imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP: 82 entradas → Linear 64 → ReLU → Linear 32 → ReLU → Linear 1 (sin dropout) |
| Parametros totales | 7.425 (todos entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (regresion tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, 32 KB; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch); preprocesador en `scaler.joblib` (scikit-learn `ColumnTransformer`) |
| Tarea | Regresion tabular: `log10(price)` de una venta de vivienda en USD |
| Entradas | 13 columnas en orden fijo: `bedrooms, bathrooms, sqft_living, sqft_lot, floors, condition, grade, sqft_basement, yr_built, yr_renovated, lat, long, zipcode` |
| Preprocesado | 12 numericas estandarizadas + `zipcode` one-hot (70 codigos) = 82 entradas |
| Salida | Un escalar; precio en USD = `10 ** salida` |
| Modelo base | Ninguno, entrenado desde cero |
| Version de librerias | Python 3.14.7, torch 2.14.1, scikit-learn 1.9.1, joblib 1.6.0, pandas 3.0.6, numpy 2.5.3 |
| Tamano del repo | 0,0 GB (pesos de 32 KB y preprocesador de 3 KB) |

## Arquitectura y entrenamiento

La red es un perceptron multicapa completamente conectado de tres capas lineales con activaciones ReLU entre ellas y sin regularizacion explicita como dropout. Recibe 82 caracteristicas: las 12 columnas numericas estandarizadas mediante `StandardScaler` y el codigo postal expandido en 70 columnas one-hot. La capa de salida produce un unico valor que representa `log10(price)`, una transformacion que estabiliza la distribucion fuertemente asimetrica de los precios inmobiliarios y hace que el error se mida en terminos relativos.

El entrenamiento se realizo desde cero con PyTorch sobre ventas del condado de King entre mayo de 2014 y mayo de 2015. La model card no detalla el numero de tokens ni la composicion exacta del dataset, el optimizador, la tasa de aprendizaje, el numero de epocas ni si se aplico validacion cruzada; esa informacion no esta disponible en la documentacion proporcionada. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de ajuste fino, algo esperable en un modelo de regresion tabular de este tipo. La innovacion tecnica es minima: se trata de un flujo canonico de preprocesado con scikit-learn serializado junto al `state_dict` de PyTorch para garantizar la coherencia entre entrenamiento e inferencia.

## Capacidades

- Regresion tabular supervisada: estima el precio de venta de una vivienda en dolares a partir de 13 variables estructuradas.
- Transformacion logaritmica de la salida: predice `log10(price)` y permite recuperar el precio con `10 ** salida`.
- Manejo de variables categoricas de alta cardinalidad mediante one-hot encoding del codigo postal (70 categorias).
- Integracion con el ecosistema PyTorch y scikit-learn: pesos en `state_dict` y preprocesador en `joblib`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- No genera texto, codigo ni matematicas: su unica salida es un escalar numerico.

## Casos de uso

- Estimacion preliminar en estudios de viabilidad: un arquitecto o promotor introduce los datos de una parcela y obtiene un orden de magnitud del valor de venta antes de encargar una tasacion profesional, con una incertidumbre tipica de ±12,6%.
- Comparacion de opciones de diseno sobre una misma parcela: la model card documenta el ejemplo de un codigo postal 98117 donde se compara conservar una casa de 1952 de 1.500 sqft (unos 504.000 USD) frente a sustituirla por una nueva de 2.800 sqft (unos 825.000 USD); el modelo permite ordenar las alternativas de forma rapida.
- Analisis exploratorio de sensibilidad: variar una sola variable (por ejemplo, `grade` o `sqft_living`) manteniendo el resto constante para entender como afecta cada factor al precio estimado en el condado de King.
- Herramienta docente de regresion tabular: sirve como ejemplo completo de pipeline con PyTorch y scikit-learn para cursos de metodos de IA, incluyendo serializacion de preprocesador y pesos.
- Filtro inicial en catalogos de inmuebles: priorizar que propiedades de una cartera merecen una valoracion detallada, descartando las que se alejan mucho de las expectativas de precio.
- Generacion de datos sinteticos de referencia: usar las predicciones como linea base para comparar contra modelos mas complejos (gradient boosting, random forest) en tareas de regresion inmobiliaria.
- Prototipado de APIs de valoracion: al ser un modelo de 32 KB con preprocesador de 3 KB, puede desplegarse en un endpoint ligero para demos o pruebas de concepto internas.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 4.147 viviendas, segun la model card:

| Modelo (test, 4.147 viviendas) | R² sobre log10(price) | Error tipico | Error medio (USD) |
|---|---|---|---|
| Baseline dummy (siempre el precio medio) | 0,000 | 47,0% | 196.281 |
| Baseline gradient boosting (Day 2) | 0,886 | 12,2% | 60.201 |
| Este modelo (MLP) | 0,877 | 12,6% | 62.797 |

El error tipico se define como `10^MAE(log10) − 1`, es decir, la desviacion porcentual habitual de una prediccion respecto al precio real. Aproximadamente el 80% de las viviendas caen dentro de la banda de ±20%, y los mayores errores se concentran en viviendas caras subestimadas y algunas viviendas baratas sobreestimadas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, algo logico dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; los pesos ocupan 32 KB y el preprocesador 3 KB, por lo que cabe en cualquier dispositivo con Python.
- GPU recomendadas: no se requiere GPU; la inferencia puede ejecutarse en CPU sin penalizacion perceptible.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en entornos sin GPU (Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: PyTorch nativo (`torch.load` del `state_dict`), FastAPI o Flask para exponer un endpoint, integracion directa en scripts de scikit-learn; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia por prediccion en CPU es del orden de microsegundos a milisegundos, aunque no se documenta una medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R² (log10 price) | Error tipico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este MLP (King County) | 7.425 | no aplica | 0,877 | 12,6% | MIT | Hugging Face |
| Gradient boosting Day 2 (mismo equipo) | no disponible | no aplica | 0,886 | 12,2% | no disponible | Referenciado en la model card |
| Baseline dummy (precio medio) | 0 | no aplica | 0,000 | 47,0% | no aplica | Referenciado en la model card |

No se dispone de informacion sobre otros modelos publicos comparables de regresion de precios de vivienda en el condado de King en la documentacion proporcionada; esa comparativa adicional no esta disponible.

## Limitaciones y advertencias

- Ambito geografico y temporal restringido: solo conoce ventas del condado de King entre mayo de 2014 y mayo de 2015; no dice nada sobre otras regiones ni sobre el mercado actual, que ha cambiado sustancialmente desde entonces.
- Prohibido para decisiones sobre propiedades o personas concretas: fijar precios de venta u ofertas, concesion de hipotecas, seguros, evaluacion de impuestos o cualquier tasacion oficial requiere una valoracion profesional con datos de mercado actuales.
- Tipos de inmueble no soportados: apartamentos, edificios comerciales o de uso mixto, operaciones de suelo, edificios sin terminar, ventas forzadas y propiedades con vistas o frente al agua quedan fuera del alcance.
- Riesgo de extrapolacion: fuera de los rangos vistos en entrenamiento (por ejemplo, mas de 4.970 sqft habitables, mas de 6 habitaciones o parcelas rurales muy grandes) las predicciones no son fiables.
- Error inherente elevado: el error tipico es del 12,6% y una de cada cinco viviendas se desvia mas de un 20%; los errores mayores se concentran en el extremo alto de precios (subestimacion) y en algunas viviendas baratas (sobreestimacion).
- No evalua la calidad del diseno: no ve el interior, los materiales ni el comportamiento energetico, por lo que no puede decir que diseno es mejor, solo aproximadamente por cuanto se vendieron casas con esas caracteristicas.
- Sesgos potenciales: al entrenarse con un unico condado y periodo, puede heredar sesgos del mercado local de 2014-2015; la model card no documenta un analisis de sesgos por grupo demografico o socioeconomico.
- Riesgo de alucinacion: no aplica en el sentido habitual (no genera texto), pero si existe riesgo de predicciones erroneas presentadas con apariencia de precision si se ignoran las bandas de incertidumbre.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; aun asi, el uso comercial en produccion para valoraciones reales queda desaconsejado por las limitaciones tecnicas descritas.
- Dependencia de versiones concretas: guardado con Python 3.14.7, torch 2.14.1 y scikit-learn 1.9.1; cargarlo con versiones muy distintas puede requerir ajustes de compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g02-king-county-house-price-mlp
- Repositorio GitHub del pipeline completo: https://github.com/iaac-maai/2-day4-assignment
- Imagen de prediccion frente a valor real: https://huggingface.co/iaac-maai/day4-group2-house-price-mlp/resolve/main/07_test_predicted_vs_actual.png
- Imagen de ejemplo de comparacion de opciones de diseno: https://huggingface.co/iaac-maai/day4-group2-house-price-mlp/resolve/main/09_application_design_options.png
