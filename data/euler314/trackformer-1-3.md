# euler314/trackformer-1.3

## Resumen

TrackFormer 1.3 es un modelo de prediccion meteorologica de codigo abierto desarrollado por el autor independiente euler314, orientado especificamente a la prediccion global del tiempo y al seguimiento de tifones en el Pacifico Occidental. A partir exclusivamente del analisis del estado actual de la atmosfera (ficheros de analisis del NOAA GFS en la hora cero), el modelo genera una prediccion completa cada seis horas hasta +120 h, incluyendo mapas de presion y viento, temperatura y viento a 2 y 10 m, temperatura de alta resolucion, precipitacion y trayectoria y presion central de ciclones tropicales.

La relevancia del modelo reside en su eficiencia: una prediccion completa se ejecuta en aproximadamente 20 segundos sobre la CPU de un ordenador portatil, sin necesidad de GPU ni de infraestructura de calculo cientifico. Frente a los sistemas operativos numericos tradicionales como el GFS del NOAA, que requieren clusters de calculo, TrackFormer 1.3 ofrece una alternativa basada en aprendizaje profundo con una huella de recursos minima (repositorio de 0,2 GB).

El modelo se distribuye bajo licencia MIT, con soporte de idiomas ingles y chino, y forma parte de una coleccion de versiones previas (1.1 y 1.2). Esta implementado en PyTorch y se presenta como una herramienta de investigacion reproducible, no como un sistema operativo de prediccion. No se dispone de informacion publica sobre el numero de parametros, la arquitectura interna detallada ni el volumen de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de aprendizaje profundo para prediccion meteorologica; estructura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ventana temporal de prediccion de +120 h en pasos de 6 h) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio PyTorch; pesos descargables desde GitHub Releases) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, capas, dimensiones ocultas ni mecanismos de atencion). Lo que si se describe es la organizacion funcional: el sistema se compone de seis partes entrenadas de forma secuencial, donde cada parte se congela antes de entrenar la siguiente sobre su salida. Las partes cubren mapas globales de presion, temperatura y viento (20 campos desde la superficie hasta 200 hPa en rejilla de 2,5°), viento a 10 m y temperatura a 2 m en rejilla de 1°, temperatura de alta resolucion en 0,25°, trayectoria y presion central de tifones, y precipitacion (cantidad esperada, probabilidades y ocho mapas muestreados en 0,5°).

Las entradas son exclusivamente analisis meteorologicos validos en o antes de la hora de emision (ficheros GFS de hora cero), mas la presion central analizada por la agencia para una tormenta con nombre en el momento de emision. No se utiliza ninguna prediccion de otro modelo como entrada. La model card menciona que las tormentas usadas en los ejemplos de validacion (Sinlaku, Dolphin, Ragasa, Guchol) no estaban en los datos de entrenamiento, lo que sugiere una particion temporal del dataset. No se especifica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion meteorologica global cada 6 horas hasta +120 h: 20 campos de presion, temperatura y viento desde la superficie hasta 200 hPa en rejilla de 2,5°.
- Prediccion de viento a 10 m y temperatura a 2 m en rejilla de 1°.
- Prediccion de temperatura de alta resolucion (0,25°) para la region 0-60°N, 100-180°E.
- Prediccion de trayectoria y presion central de tifones en el Pacifico Occidental (0-60°N, 100-180°E).
- Prediccion de precipitacion: cantidad esperada, probabilidades y ocho mapas muestreados en rejilla de 0,5°.
- Deteccion propia de bajas presiones: el modelo identifica sus propios minimos y asigna el nombre de la tormenta al mas cercano en un radio de 300 km respecto a la posicion de la agencia.
- Ejecucion en CPU de portatil: una prediccion completa en aproximadamente 20 segundos.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto. Los idiomas en y zh se refieren a la documentacion.

## Casos de uso

- Investigacion meteorologica reproducible: el modelo permite reproducir experimentos de prediccion a 5 dias en un portatil, sin depender de clusters de calculo, lo que facilita la validacion de hipotesis y la comparacion con sistemas operativos.
- Seguimiento de tifones en el Pacifico Occidental: con una prediccion de trayectoria y presion central cada 6 horas hasta +120 h, adecuado para analisis de riesgo y estudios de caso de ciclones intensos (por ejemplo, Sinlaku con 896 hPa y error de trayectoria medio de 50 km frente a 216 km del GFS).
- Docencia y formacion en meteorologia numerica: la ejecucion en CPU y el bajo coste computacional permiten usar el modelo en aulas para ilustrar tecnicas de prediccion por aprendizaje profundo y comparar con metodos tradicionales.
- Generacion de productos de precipitacion probabilistica: los ocho mapas muestreados de una sola prediccion ofrecen una estimacion de incertidumbre en la cantidad de lluvia para la region 0-60°N, 100-180°E.
- Analisis de alta resolucion de temperatura: la salida a 0,25° sobre el Pacifico Occidental permite estudios locales de temperatura superficial y su relacion con la intensificacion de ciclones.
- Prototipado de servicios de alerta temprana: al ejecutarse en 20 segundos en CPU, el modelo puede integrarse en pipelines ligeros que generen mapas de presion y viento cada 6 horas a partir de los ficheros GFS de hora cero, sin infraestructura GPU.
- Comparacion de sistemas de prediccion: el modelo sirve como referencia de bajo coste para evaluar la calidad de predicciones de trayectoria y presion central frente a sistemas como el GFS del NOAA.

## Benchmarks y rendimiento

La model card presenta resultados de error de trayectoria y presion central para casos de tifones seleccionados (no en entrenamiento), comparados con el GFS del NOAA. No se trata de una evaluacion sobre el conjunto completo de tormentas, sino de casos elegidos por su buen rendimiento.

| Tormenta · emision | Presion observada minima | Error de trayectoria (media 5 dias) | Trayectoria GFS | Error de presion central |
|---|---:|---:|---:|---:|
| Sinlaku · 11 abr 2026 00 UTC | 896 hPa | 50 km | 216 km | 10,7 hPa |
| Dolphin · 29 jul 2026 00 UTC | 915 hPa | 80 km | 49 km | 8,5 hPa |
| Ragasa · 18 sep 2025 00 UTC | 905 hPa | 117 km | 205 km | 9,9 hPa |
| Guchol · 7 jun 2023 00 UTC | 960 hPa | 37 km | 135 km | 5,5 hPa |

La model card indica que estos son casos buenos seleccionados y que el promedio sobre todas las tormentas aparece en la tabla de resultados del repositorio, pero esa tabla no se incluye en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia en CPU: una prediccion completa (mapas, superficie, temperatura fina, lluvia y tormentas) tarda aproximadamente 20 segundos en la CPU de un portatil.
- No se requiere GPU para el uso descrito; el modelo esta pensado para ejecutarse en un ordenador domestico.
- VRAM estimada: no disponible (no se especifica uso de GPU).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no se dispone de datos, aunque el diseno orientado a CPU sugiere que no es necesario.
- Opciones de despliegue: scripts de PyTorch del repositorio (por ejemplo, `predict.py --maps-only` para solo mapas globales). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: aproximadamente 20 segundos por prediccion completa en CPU de portatil; no se especifica throughput en GPU.
- El repositorio no incluye descargador de datos: el usuario debe construir los arrays de entrada a partir de los ficheros GFS del NOAA (bucket publico `noaa-gfs-bdp-pds`), disponibles unas 3,5 horas despues de cada ciclo 00/06/12/18 UTC.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion / cobertura | Error de trayectoria (5 dias, casos citados) | Licencia | Ejecucion |
|---|---|---|---|---|---|
| TrackFormer 1.3 | Aprendizaje profundo, prediccion global + tifones | 2,5° global; 0,25° regional | 37-117 km (casos seleccionados) | MIT | CPU de portatil, ~20 s |
| NOAA GFS | Modelo numerico operativo | 0,25° global | 49-216 km (mismos casos) | Publico (NOAA) | Cluster de calculo |
| TrackFormer 1.2 | Version anterior del mismo modelo | no disponible | no disponible | MIT | CPU de portatil |
| TrackFormer 1.1 | Version anterior del mismo modelo | no disponible | no disponible | MIT | CPU de portatil |

No se dispone de informacion sobre otros modelos de prediccion meteorologica por aprendizaje profundo en la informacion proporcionada, por lo que la comparativa se limita al GFS y a las versiones previas de TrackFormer. Los datos de error del GFS corresponden a los mismos cuatro casos de la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: la model card lo describe explicitamente como modelo de investigacion meteorologica; no debe usarse como sustituto de sistemas operativos de alerta.
- Ejecucion unica, no ensemble: cada prediccion es una sola pasada; los ocho mapas de lluvia son muestras de una misma prediccion, no un ensemble independiente.
- Cobertura regional limitada: la temperatura fina, la lluvia y los tifones solo cubren 0-60°N, 100-180°E; el resto del globo solo dispone de mapas a 2,5° y 1°.
- Dependencia de datos externos: requiere construir las entradas a partir de ficheros GFS del NOAA; el repositorio no incluye descargador, lo que anade complejidad de integracion.
- Seleccion de casos favorable: los resultados de tifones presentados son casos elegidos por su buen rendimiento, no el promedio sobre todas las tormentas; la model card lo advierte explicitamente.
- Sin datos de sesgo ni alucinacion en el sentido de LLM: al no ser un modelo generativo de texto, los riesgos son de error de prediccion (deriva, intensidad mal estimada), no de alucinacion linguistica.
- Idiomas: la documentacion esta en en y zh; no se menciona soporte de castellano.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte; la responsabilidad del uso operativo recae en el usuario.
- Ausencia de datos clave: no se publican numero de parametros, arquitectura interna, volumen de entrenamiento ni composicion del dataset, lo que limita la evaluacion tecnica independiente.
- Fecha de creacion futura en Hugging Face (2026-12-06): conviene verificar la vigencia y el estado real del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/euler314/trackformer-1.3
- Version anterior 1.2: https://huggingface.co/euler314/trackformer-1.2
- Version anterior 1.1: https://huggingface.co/euler314/trackformer-1.1
- Coleccion TrackFormer: https://huggingface.co/collections/euler314/trackformer-6b15798cd5d5a1aeb69dc8c9
- Repositorio GitHub: https://github.com/yu314-coder/typhoon-predict
- Guia del modelo: models/trackformer_1_3/README.md (dentro del repositorio GitHub)
- Descarga de la release 1.3: https://github.com/yu314-coder/typhoon-predict/releases/tag/trackformer-1.3
- Predicciones en vivo: https://trackformer-weather-lab.euler-yu.workers.dev/live
- Release 1.2: https://github.com/yu314-coder/typhoon-predict/blob/main/models/trackformer_1_2_field/RELEASE_1_2.md
- Datos GFS del NOAA: bucket publico `noaa-gfs-bdp-pds` (ficheros `gfs.tHHz.pgrb2.0p25.f000`)
