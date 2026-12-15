# hugging-science/weathernext2-mini-waves

## Resumen

WeatherNext 2 Mini + waves es un ajuste fino mediante LoRA del modelo meteorológico WeatherNext 2 Mini (resolución de 1°) desarrollado por el equipo de hugging-science. Su propósito es añadir la predicción de la altura significativa del oleaje, una variable que el modelo base no contempla, manteniendo el resto de capacidades intactas: predicciones globales por conjuntos (ensemble) con pasos temporales de 6 horas.

El modelo resuelve un problema concreto: extender un modelo meteorológico atmosférico ya existente para que también pronostique variables oceánicas, sin necesidad de reentrenar desde cero. Para ello se añade la altura de ola como canal de entrada y salida adicional, se ensanchan las dos capas afectadas con pesos inicializados a cero (de modo que el entrenamiento parte del modelo base más persistencia para el oleaje) y se aplica LoRA de rango 16 sobre el transformer de malla, el decodificador y la cabeza de salida.

Es relevante porque demuestra un flujo de trabajo reproducible de ajuste fino paramétricamente eficiente sobre modelos meteorológicos open source, con un coste computacional muy bajo (6.000 pasos, aproximadamente 1 hora en una H100) y una mejora sustancial en la predicción del oleaje frente a la persistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de malla (mesh transformer) con decodificador y cabeza de salida; ajuste fino con LoRA (rango 16) sobre el modelo base WeatherNext 2 Mini |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; tamano del repo: 0,3 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (pasos de pronostico de 6 horas; el ejemplo usa 12 pasos = 72 horas) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; adaptador LoRA/PEFT) |
| Idiomas soportados | No disponible (modelo de datos meteorologicos, no linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de WeatherNext 2 Mini, un transformer de malla que opera sobre una rejilla global de 1° (181 × 360, latitud de −90 a 90). El ajuste fino añade la altura significativa del oleaje como un canal adicional tanto de entrada como de salida. Las dos capas afectadas se ensancharon con los nuevos pesos inicializados a cero, de forma que el entrenamiento arranca desde el comportamiento del modelo base más persistencia para el oleaje. Sobre esa base se aplica LoRA de rango 16 en el transformer de malla, el decodificador y la cabeza de salida, entrenando con la función de pérdida CRPS propia del modelo sobre todas las variables.

Los datos de entrenamiento provienen de ERA5 para el periodo 2019–2020, con frecuencia de 6 horas. La parte atmosférica se obtiene de WeatherBench 2 y la altura de ola de ARCO-ERA5, promediada sobre la rejilla de 1° en los puntos de océano. El entrenamiento comprende 6.000 pasos, aproximadamente 1 hora en una GPU H100.

## Capacidades

- Pronostico meteorologico global por conjuntos (ensemble) con pasos de 6 horas.
- Prediccion de altura significativa del oleaje (en metros) como variable adicional, con valores NaN sobre tierra y hielo marino.
- Generacion de pronosticos multi-paso (por ejemplo, 12 pasos = 72 horas) y multi-miembro (por ejemplo, 8 miembros).
- Salida de todas las variables del modelo base (temperatura a 2 m, viento a 10 m, geopotencial a 500 hPa, etc.) junto con el oleaje.
- No es un modelo linguistico: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Pronostico marino experimental: el modelo genera pronosticos de altura de ola a 72 horas con 8 miembros sobre la rejilla global de 1°, util como linea base para investigacion en prediccion oceanica.
- Investigacion en modelos meteorologicos: sirve como ejemplo reproducible de ajuste fino con LoRA sobre un modelo meteorologico open source, documentado con notebook de entrenamiento y blog.
- Evaluacion comparativa de tecnicas PEFT: permite estudiar como el ajuste fino de un modelo atmosferico afecta a variables nuevas y a las ya existentes (se observan cambios en temperatura, viento y geopotencial).
- Prototipado de sistemas de alerta costera a gran escala: aunque la resolucion de 1° suaviza fenomenos costeros, puede emplearse para detectar tendencias de oleaje en mar abierto.
- Integracion en pipelines de investigacion con Transformers: el modelo se carga con `WeatherNext2FeatureExtractor` y `WeatherNext2ForWeatherForecasting`, facilitando su uso en cuadernos y scripts de analisis.
- Generacion de datos sinteticos de oleaje para experimentos: los pronosticos por conjuntos pueden alimentar estudios de incertidumbre o entrenamiento de modelos posteriores.

## Benchmarks y rendimiento

Evaluacion sobre 152 pronosticos de marzo a diciembre de 2021, a 72 horas, con 4 miembros, frente a ERA5:

| Lead time | Error de oleaje (media del ensemble) | Oleaje sin cambios (persistencia) |
|---|---|---|
| 6 h | 0,08 m | 0,30 m |
| 72 h | 0,33 m | 1,02 m |

El error de oleaje es aproximadamente un 70 % inferior a la persistencia en todos los plazos, y la dispersion del ensemble sigue al error. En las variables atmosfericas, frente a Mini, los errores de temperatura a 2 m y viento a 10 m contra ERA5 son un 15–30 % menores, mientras que el geopotencial a 500 hPa empeora un 5–9 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repo es de 0,3 GB (adaptador LoRA), pero requiere cargar el modelo base WeatherNext 2 Mini.
- GPU recomendadas: el entrenamiento se realizo en una H100 (aproximadamente 1 hora para 6.000 pasos); para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: biblioteca Transformers (`WeatherNext2FeatureExtractor`, `WeatherNext2ForWeatherForecasting`), con `use_kernels=False` en el ejemplo; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext 2 Mini + waves | No disponible | Rejilla 1° (181 × 360), pasos de 6 h | Error de oleaje 0,08 m a 6 h y 0,33 m a 72 h; mejora 15–30 % en T2m y viento frente a Mini | CC BY 4.0 | Hugging Face (hugging-science/weathernext2-mini-waves) |
| WeatherNext 2 Mini (base) | No disponible | Rejilla 1°, pasos de 6 h | No predice oleaje; referencia para las comparaciones atmosfericas | CC BY 4.0 | Hugging Face (weathernext-community/weathernext2-mini) |
| Otros modelos meteorologicos open source (p. ej. familia WeatherBench) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Es una demo de ajuste fino, no un pronostico operativo de oleaje.
- A resolucion de 1° (aproximadamente 110 km), los fenomenos costeros y de pequena escala se suavizan.
- Entrenado y evaluado unicamente contra ERA5; el rendimiento fuera de ese dominio de referencia no esta caracterizado.
- El ajuste fino altera tambien las salidas atmosfericas: mejora temperatura y viento pero empeora el geopotencial a 500 hPa un 5–9 % respecto a Mini.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero no se ofrecen garantias de idoneidad operativa.
- No es un modelo linguistico; no aplican capacidades de texto, codigo ni agentes.
- Riesgo de alucinacion no aplica en el sentido habitual, pero los pronosticos tienen incertidumbre inherente reflejada en la dispersion del ensemble.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugging-science/weathernext2-mini-waves
- Modelo base: https://huggingface.co/weathernext-community/weathernext2-mini
- Blog post: https://huggingface.co/blog/huggingface/forecasting-weather-with-transformers
- Demo (Space): https://huggingface.co/spaces/EmmaScharfmann/weathernext2-waves
- Notebook de entrenamiento (Colab): https://colab.research.google.com/drive/1Gw_e0Bq77oJv-TQLZ38uvhiRSowKOkUu
- WeatherBench 2: https://sites.research.google/gr/weatherbench/
- ARCO-ERA5: https://github.com/google-research/arco-era5
- Repositorio WeatherNext: https://github.com/google-deepmind/weathernext
