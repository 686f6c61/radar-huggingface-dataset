# keremath/ts-detection

## Resumen

`ts-detection` es un sistema de analisis de series temporales univariantes desarrollado por keremath que clasifica el tipo base de una serie (`stationary`, `deterministic_trend`, `stochastic_trend`, `volatility`), detecta eventos (anomalias puntuales y colectivas, cambios de media, de varianza y de tendencia) con su localizacion temporal, y decide si la serie es estacionaria. Resuelve un problema clasico de monitorizacion y control de procesos: describir automaticamente que le ocurre a una senal de entre 50 y 10.000 puntos, en cualquier escala, sin ajuste manual.

El sistema combina una red de segmentacion 1D U-Net de 8 niveles (ensamblado de 5 modelos de 15,6 M de parametros cada uno) para eventos y tipo base, y una compuerta de estacionariedad InceptionTime (ensamblado de 3 clasificadores de 0,4 M de parametros). Adicionalmente incluye un segundo conjunto de seis modelos CNN-BiLSTM ligeros (32.000 a 94.000 parametros cada uno) que pueden sustituir la deteccion de eventos o anadir anomalias contextuales.

Es relevante por su enfoque: pesos en safetensors, licencia no declarada, codigo abierto en GitHub y paquete en PyPI (`tsdetect`), con un pipeline que integra extraccion de estacionalidad, estandarizacion y decision por umbrales configurables. El repositorio ocupa 0,3 GB y las descargas publicadas son 62.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de 5 redes 1D U-Net de 8 niveles (segmentacion de eventos y tipo base) + ensamblado de 3 clasificadores InceptionTime (compuerta de estacionariedad); opcionalmente 6 redes CNN-BiLSTM independientes por tipo de evento |
| Parametros totales | 15,6 M por U-Net (78 M en el ensamblado de 5) + 0,4 M por compuerta InceptionTime; 32.000 a 94.000 parametros por modelo CNN-BiLSTM |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Series univariantes de 50 a 10.000 puntos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada numerica, no texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`unet_0.safetensors` a `unet_4.safetensors`, `gate_0.safetensors` a `gate_2.safetensors`) |

## Arquitectura y entrenamiento

La primera etapa del pipeline extrae periodos estacionales (candidatos 7, 12, 24 y 52 por defecto) y elimina la componente estacional mediante el pipeline BeTiSe de Pinar Cemre Yazici, que no tiene pesos entrenados. Despues, la serie se estandariza con su propia media y desviacion tipica y se rellena con ceros junto a una mascara de validez. El ensamblado de U-Nets devuelve, en cada paso temporal, la probabilidad de cada tipo de evento, y a nivel de serie la probabilidad de cada tipo base. La compuerta InceptionTime devuelve la probabilidad de que la serie sea estacionaria y sin eventos. Si la puntuacion de la compuerta supera su umbral, la respuesta es "estacionaria, sin eventos"; en caso contrario se asigna el tipo base mas probable y se reporta un evento donde su probabilidad supera el umbral especifico de su tipo.

El segundo conjunto (CNN-BiLSTM, obra de Pinar Cemre Yazici) lee la serie tal como se entrega, sin el paso de estacionalidad, y aplica su propio preprocesamiento; devuelve los cinco tipos de evento y `contextual_anomaly`, pero no el tipo base. El entrenamiento del sistema principal se realizo sobre un banco sintetico generado con BeTiSe usando 45 combinaciones de tipo base con como maximo dos tipos de evento; las combinaciones no vistas contienen de tres a cinco tipos de evento. El repositorio incluye `config.json` con etiquetas, niveles de padding, el umbral de cada tipo de evento y los dos umbrales de la compuerta.

## Capacidades

- Clasificacion del tipo base de la serie: `stationary`, `deterministic_trend`, `stochastic_trend` y `volatility`.
- Deteccion de eventos con localizacion: `point_anomaly`, `collective_anomaly`, `mean_shift`, `variance_shift` y `trend_shift`.
- Deteccion opcional de `contextual_anomaly` mediante los modelos CNN-BiLSTM.
- Decision de estacionariedad mediante compuerta InceptionTime, con umbrales ajustables (`"default"` 0,95, `"balanced"` 0,48 o `None` para desactivar la compuerta).
- Extraccion de periodos estacionales con candidatos configurables (7, 12, 24, 52 por defecto).
- Entrada en cualquier escala gracias a la estandarizacion interna y a la mascara de validez.
- Soporte de series de 50 a 10.000 puntos.
- No dispone de tool calling, agentes, vision, audio ni capacidades de texto.

## Casos de uso

- Monitorizacion de infraestructura: una serie de latencia o uso de CPU de 50 a 10.000 puntos se pasa al `Detector` para obtener tipo base y eventos localizados; el cambio de media o de varianza se reporta como `mean_shift` o `variance_shift` con su intervalo, lo que permite disparar alertas sobre cambios estructurales y no solo sobre picos.
- Deteccion de fraude en series transaccionales: las anomalias colectivas (`collective_anomaly`) y contextuales se localizan como regiones con inicio y fin, utiles para marcar ventanas temporales sospechosas en lugar de instantes aislados.
- Control de calidad industrial: con sensores de entre 50 y 10.000 muestras, la clasificacion de tipo base distingue deriva determinista de tendencia estocastica o volatilidad, lo que ayuda a decidir si el proceso requiere recalibracion o simplemente vigilancia estadistica.
- Analisis de series financieras: la compuerta de estacionariedad con umbral `"balanced"` (F1 0,971) sirve como filtro previo antes de aplicar modelos econometricos que asumen estacionariedad.
- Analisis de trafico web o de aplicaciones: el detector identifica `seasonal_periods` (por ejemplo 24 horas) y separa la estacionalidad antes de buscar cambios de media o de tendencia en metricas de uso.
- Investigacion en deteccion de anomalias: el paquete `tsdetect` y los scripts de entrenamiento permiten reproducir el banco sintetico BeTiSe y comparar el ensamblado U-Net con los modelos CNN-BiLSTM incluidos.
- Integracion en pipelines de datos: `StationarityClassifier` descarga solo 5 MB y ofrece la respuesta de estacionariedad como paso ligero de validacion previa en un pipeline de preprocesamiento.

## Benchmarks y rendimiento

| Conjunto de prueba | Series | Exact match | Precision de tipo base |
|---|---|---|---|
| Combinaciones vistas | 22.500 | 0,790 | 0,941 |
| Combinaciones no vistas | 5.394 | 0,730 | 0,969 |
| Combinaciones vistas, frescas | 22.500 | no disponible (dato truncado en la model card) | no disponible (dato truncado en la model card) |

Rendimiento segun umbral de la compuerta:

| `gate_threshold` | Uso | Exact match, combinaciones vistas | F1 de estacionariedad, conjunto balanceado |
|---|---|---|---|
| `"default"` (0,95) | Describir la serie | 0,790 | 0,921 |
| `"balanced"` (0,48) | Solo respuesta de estacionariedad | 0,781 | 0,971 |
| `None` | Sin compuerta | 0,790 | 0,876 |

La compuerta por si sola alcanza F1 0,970 con umbral 0,48. Los resultados de los modelos CNN-BiLSTM se reportan en `betise_event_models/README.md` y no son comparables con los anteriores porque proceden de otro conjunto de prueba y otras medidas. No se han publicado resultados sobre benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el ensamblado completo ocupa 320 MB en pesos, por lo que la inferencia cabe con holgura en cualquier GPU con al menos 1-2 GB de VRAM libre; la compuerta sola ocupa 5 MB.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo RTX 3060 o superior) es suficiente. Los modelos CNN-BiLSTM (1,9 MB en total) pueden ejecutarse en CPU sin problema.
- Cabe en GPU consumer: si, incluidos portatiles con GPU integrada o dedicada de gama baja, y en CPU.
- Opciones de despliegue: paquete Python `tsdetect` con `Detector.from_pretrained("keremath/ts-detection")` y `StationarityClassifier.from_pretrained(...)`; los pesos en safetensors pueden cargarse con PyTorch directamente. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables de la misma categoria y tamano. Se indican a continuacion los dos componentes internos como referencia:

| Componente | Parametros | Funcion | Licencia |
|---|---|---|---|
| Ensamblado U-Net (5 modelos) | 15,6 M por modelo | Eventos y tipo base | no disponible |
| Ensamblado InceptionTime (3 modelos) | 0,4 M por modelo | Estacionariedad | no disponible |
| CNN-BiLSTM (6 modelos) | 32.000 a 94.000 por modelo | Eventos y anomalias contextuales | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite el uso comercial; debe contactarse con el autor antes de desplegarlo en produccion.
- Los resultados proceden de un banco sintetico generado con BeTiSe; el rendimiento sobre series reales no esta documentado.
- El exact match baja a 0,730 en combinaciones no vistas con tres a cinco tipos de evento, frente a 0,790 en combinaciones vistas.
- El sistema principal asume estacionalidad con candidatos 7, 12, 24 y 52 por defecto; periodos distintos deben indicarse manualmente.
- La compuerta con umbral `"default"` reduce el F1 de estacionariedad balanceado a 0,921 frente a 0,971 con `"balanced"`; elegir el umbral implica un compromiso entre descripcion completa de la serie y precision de la respuesta de estacionariedad.
- Los dos conjuntos de modelos proceden de conjuntos de prueba y medidas distintos y no son comparables entre si.
- Solo admite series univariantes; no hay soporte multivariante documentado.
- Riesgo de falsos positivos y negativos en la localizacion de eventos: los umbrales por tipo de evento estan en `config.json` y pueden requerir ajuste en dominios concretos.
- No se han publicado sesgos conocidos ni evaluaciones de robustez frente a ruido, valores atipicos de entrada o series con longitudes en los extremos del rango (50 o 10.000 puntos).

## Enlaces

- Hugging Face: https://huggingface.co/keremath/ts-detection
- Codigo, scripts de entrenamiento y tests: https://github.com/KereMath/ts-detection
- Paquete Python: https://pypi.org/project/tsdetect/
- Demo en el navegador: https://www.ts-detect.com
- Archivo Zenodo de los modelos de eventos CNN-BiLSTM: https://doi.org/10.5281/zenodo.25627752
