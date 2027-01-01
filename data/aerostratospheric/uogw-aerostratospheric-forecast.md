# aerostratospheric/uogw-aerostratospheric-forecast

## Resumen

UOGW Aerostratospheric Forecast (v0.1) es un modelo especifico de emplazamiento (site-specific) para la prediccion de perfiles de capas altas de la atmosfera y baja estratosfera, disenado para la planificacion de vuelos de globos de gran altitud (HAB) de Aerostratospheric en Casey, Illinois (punto de lanzamiento X2Griffon). Lo mantiene Aerostratospheric / Midwest Stratospheric Data Systems y se construye sobre la capa de seleccion de campos del proyecto Unified Open Global Weather (UOGW).

No es un modelo meteorologico fundacional global —no compite con GraphCast, AIFS o Aurora, que requieren ERA5 global y grandes clusters—, sino un predictor compacto y entrenado especificamente para un emplazamiento y unas variables concretas: temperatura, velocidad del viento, componentes u/v y altura geopotencial en niveles de presion de 250, 200, 150, 100, 70 y 50 hPa (entre ~10 y ~20 km, desde la tropopausa hasta la baja estratosfera).

Su relevancia actual reside en que es el primer paquete publico que se apoya en la seleccion por capas de UOGW (upper_air y stratospheric) para un punto de lanzamiento real, con datos NOAA GFS seamless via Open-Meteo. La arquitectura es un MLP de tres capas de unos 30.000 parametros, con licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas (111 → 96 GELU → 96 GELU → 90), dropout 0.1 |
| Parametros totales | ~30.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada fija: perfil actual + lags de 6 h y 24 h; prediccion a +6 h, +24 h, +48 h) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`artifacts/model.pt`) y JSON portable (`artifacts/model.json`) |

## Arquitectura y entrenamiento

El modelo es un perceptron multicapa de tres capas completamente conectadas con activacion GELU, dropout de 0,1 y salida de 90 valores. Recibe 111 entradas correspondientes al perfil actual junto con observaciones rezagadas a 6 h y 24 h en los niveles de presion seleccionados (250, 200, 150, 100, 70 y 50 hPa) y devuelve la prediccion del perfil a +6 h, +24 h y +48 h. La funcion de perdida es Smooth-L1 y el optimizador es AdamW. No es un transformer, ni un MoE ni un modelo hibrido: no emplea mecanismos de atencion ni decodificacion especulativa.

Los datos de entrenamiento provienen de NOAA GFS seamless a traves de la API historica de prevision de Open-Meteo, coherente con la familia que UOGW muestrea en `space-gfs-snapshot.json`. El conjunto consta de 11.403 muestras de entrenamiento y 2.013 de test, con division cronologica sin barajado. No se menciona uso de RLHF ni DPO; el objetivo de prediccion directa de regresion supervisada. Las variables predichas son temperatura (°C), velocidad del viento (km/h), componentes u y v (km/h, meteorologicas) y altura geopotencial (m). No se especifica el numero total de tokens ni el volumen temporal cubierto por el entrenamiento.

## Capacidades

- Prediccion de perfiles verticales de alta atmosfera y baja estratosfera (250 a 50 hPa) a horizontes de +6 h, +24 h y +48 h.
- Regresion simultanea de temperatura, velocidad del viento, componentes u y v, y altura geopotencial.
- Inferencia en directo contra la ultima pasada de GFS seamless via Open-Meteo para el punto de Casey, Illinois (39.2992, -87.9925).
- Uso de contexto de superficie (temperatura, MSLP, viento a 10 m) como variables predictoras.
- No dispone de capacidades de generacion de texto, razonamiento general, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No implementa razonamiento multi-paso ni modo de pensamiento explicito.
- Multilingue no disponible: el modelo no procesa lenguaje natural, solo tensores numericos; la etiqueta de idioma `en` es administrativa.

## Casos de uso

- Planificacion de lanzamiento de globos de gran altitud: consultar el perfil previsto a +6/+24/+48 h en los niveles de flotacion para decidir la ventana de lanzamiento desde X2Griffon, con MAE de temperatura de 1,02-1,50 °C en el rango de prueba.
- Estimacion rapida de cizalladura y viento en altura: usar las componentes u/v y la velocidad de viento previstas para evaluar riesgos de ascenso y deriva del balloon en las primeras horas de vuelo.
- Verificacion de bandas de flotacion en 70 y 50 hPa: comprobar si la altura geopotencial prevista (MAE de 32-43 m) mantiene al globo cerca de los ~115 kft objetivo.
- Investigacion comparativa de metodos: servir como baseline ligero de referencia frente a modelos de prediccion de perfiles entrenados con otros esquemas o sobre UOGW, dado su coste computacional minimo y pesos portables.
- Integracion en el dashboard de datos abiertos de Aerostratospheric (xDataHub) para mostrar previsiones operativas del sitio a investigadores y pilotos.
- Alimentar avisos automatizados de idoneidad de vuelo: ejecutar `src/infer.py --live` de forma periodica y marcar alertas si las condiciones previstas superan umbrales definidos por el operador.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test reservado (inicializaciones de 2026-06-19 a 2026-09-11; 2.013 muestras):

| Horizonte | MAE temperatura | MAE velocidad del viento | MAE altura geopotencial |
|---|---:|---:|---:|
| +6 h | 1.02 °C | 12.1 km/h | 32 m |
| +24 h | 1.23 °C | 15.9 km/h | 36 m |
| +48 h | 1.50 °C | 19.4 km/h | 43 m |

No se han publicado resultados de benchmarks comparativos con modelos meteorologicos similares (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no ejecuta tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB de pesos (~30.000 parametros), cabe en cualquier GPU, CPU o incluso en un microcontrolador; el cuello de botella real es la descarga de datos de Open-Meteo.
- GPU recomendadas: no se requiere GPU dedicada. Funciona en CPU sin penalizacion practica.
- Cabe en consumer GPU: si, en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: script `src/infer.py --live` del repositorio (PyTorch); los pesos `model.json` se pueden cargar con una implementacion propia sin dependencias de PyTorch. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Para un MLP de ~30k parametros, la inferencia de un vector es del orden de microsegundos; la latencia dominante sera la peticion HTTP a Open-Meteo.

## Comparativa con modelos similares

No hay modelos directamente comparables publicados con el mismo alcance (prediccion de perfiles de capas altas en un emplazamiento concreto, construidos sobre UOGW). Los modelos meteorologicos mas cercanos en categoria son fundacionales globales, con ordenes de magnitud mas de datos, entrenamiento y computo, y una tarea diferente.

| Modelo | Parametros | Alcance | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UOGW Aerostratospheric Forecast v0.1 | ~30.000 | Perfil 250-50 hPa, un emplazamiento (Casey, IL) | no disponible (lags 6/24 h) | CC BY 4.0 | Hugging Face y GitHub |
| GraphCast | no disponible | Global, ERA5 multianual | no disponible | verificada en la model card del autor | publico |
| AIFS (ECMWF) | no disponible | Global | no disponible | verificada en la model card del autor | publico |
| Aurora | no disponible | Global | no disponible | verificada en la model card del autor | publico |

Para GraphCast, AIFS y Aurora no se dispone de especificaciones detalladas en la informacion proporcionada; la comparativa se limita a senalar la diferencia de alcance y escala.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con GFS de un unico emplazamiento, puede heredar los sesgos sistematicos de GFS en altitudes altas de esa region.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero existe riesgo de extrapolacion en condiciones atmosfericas atipicas fuera del rango del periodo de entrenamiento (hasta 2026-09-11 para las inicializaciones de test).
- Limitacion de dominio: valido unicamente para Casey, Illinois (39.2992, -87.9925) y niveles 250-50 hPa; no debe usarse para otros emplazamientos ni otras alturas sin reentrenamiento.
- Longitud de contexto fija: solo acepta perfil actual y lags de 6 y 24 h; no procesa secuencias arbitrarias.
- La capa `flight` de UOGW esta reservada y no se ha entrenado con perfiles recuperados de vuelos (el vuelo cientifico X2Griffon esta previsto para el 19 de septiembre de 2026), por lo que el modelo no esta validado con observaciones de vuelo real.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es necesario citar la licencia y los autores.
- Aviso explicito del autor: es solo una ayuda de investigacion y planificacion de vuelo, no un producto NWP operativo ni sustituto de un briefing meteorologico de la FAA.
- Metricas de viento: MAE de 12-19 km/h en velocidad, lo que limita precision para decisiones criticas sin corroboracion con fuentes primarias.
- El repositorio es GitHub-canonico; la model card indica que el Hub de Hugging Face no estaba conectado al espacio de trabajo en el momento de la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/aerostratospheric/uogw-aerostratospheric-forecast
- UOGW (Unified Open Global Weather): https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather
- Data paper UOGW (Zenodo): https://doi.org/10.5281/zenodo.21880000
- Dashboard de datos abiertos de Aerostratospheric (xDataHub): https://www.aerostratospheric.com/msds-data-hub.html
- Contacto y agenda: space@aerostratospheric.com · https://calendly.com/aerostratospheric/15min
