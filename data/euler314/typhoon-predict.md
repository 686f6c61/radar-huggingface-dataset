# euler314/typhoon-predict

## Resumen

TrackFormer 1.3 es un modelo de prediccion meteorologica global de codigo abierto desarrollado por euler314, orientado especificamente a la prediccion de trayectorias y presion central de tifones en el Pacifico Occidental. A diferencia de los grandes modelos de lenguaje, es un sistema de pronostico numerico basado en aprendizaje profundo que, partiendo unicamente de analisis meteorologicos validos en el momento de emision, genera pronosticos globales cada seis horas hasta +120 h: mapas de presion y viento, viento y temperatura en superficie, y para el Pacifico Occidental, rutas de tifones, presion central, temperatura de alta resolucion y precipitacion.

El modelo se distribuye como un repositorio PyTorch de 4,6 GB con licencia MIT, lo que permite uso comercial y reproduccion de la investigacion. Su propuesta diferencial es la eficiencia: un pronostico completo se ejecuta en aproximadamente 20 segundos sobre la CPU de un portatil convencional, sin necesidad de GPU ni de infraestructura de computo cientifico. El autor reporta errores medios de ruta a cinco dias de 50 km para el tifon Sinlaku (frente a 216 km de NOAA GFS) y errores de presion central de 10,7 hPa.

La version 1.3 es la ultima de una coleccion (TrackFormer 1.1, 1.2, 1.3) y esta pensada para investigadores que necesitan pronosticos reproducibles y ligeros de ciclones tropicales sin depender de ensembles costosos. La model card esta redactada en ingles y chino, y el modelo declara soporte para ambos idiomas en su documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema de prediccion por aprendizaje profundo; el autor no detalla la arquitectura interna de los seis modulos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de series temporales meteorologicas, no de texto); horizonte de pronostico de +120 h en pasos de 6 h |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (documentacion); el modelo procesa datos meteorologicos, no texto |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (repositorio de 4,6 GB); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe el sistema como un conjunto de seis modulos entrenados de forma secuencial: cada modulo se congela antes de entrenar el siguiente sobre su salida, de modo que las partes posteriores nunca modifican las anteriores. Los modulos cubren mapas globales de presion, temperatura y viento (20 campos desde superficie hasta 200 hPa en rejilla de 2,5°), viento a 10 m y temperatura a 2 m en rejilla de 1°, temperatura fina en rejilla de 0,25° para la region 0-60°N y 100-180°E, ruta y presion central de tifones, y precipitacion (cantidad esperada, probabilidades y ocho mapas muestreados en rejilla de 0,5°).

Las entradas son exclusivamente analisis meteorologicos validos en o antes del momento de emision, procedentes de los ficheros GFS de hora cero de NOAA (bucket publico `noaa-gfs-bdp-pds`), disponibles unas 3,5 horas despues de cada ciclo 00/06/12/18 UTC. No se utiliza ningun pronostico de otro modelo como entrada. Para la ruta del tifon se requieren nueve ficheros (hasta T-48 h) con 14 campos, y la posicion de la agencia en `fixes.json` solo sirve para asignar el nombre al minimo detectado mas cercano en un radio de 300 km, sin pasar a ninguna red. La model card no especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque indica que los casos de tifones fuertes mostrados no estaban en los datos de entrenamiento.

## Capacidades

- Pronostico meteorologico global cada seis horas hasta +120 h de presion, temperatura y viento en 20 campos desde superficie hasta 200 hPa.
- Prediccion de viento a 10 m y temperatura a 2 m en rejilla global de 1°.
- Temperatura de alta resolucion (0,25°) para la region 0-60°N, 100-180°E.
- Prediccion de trayectoria y presion central de tifones en el Pacifico Occidental.
- Prediccion de precipitacion: cantidad esperada, probabilidades y ocho mapas muestreados.
- Ejecucion en CPU de portatil en aproximadamente 20 segundos por pronostico completo.
- Capacidad de pronostico determinista de una sola pasada (no ensemble), con muestreo para la precipitacion.
- Soporte de datos de entrada exclusivamente de analisis GFS de hora cero, sin dependencia de pronosticos de terceros.

## Casos de uso

- Investigacion en prediccion de ciclones tropicales: el modelo permite generar pronosticos reproducibles de rutas y presion central para estudios comparativos con modelos operativos como NOAA GFS, con la ventaja de ejecutarse en hardware domestico y con licencia MIT.
- Docencia y formacion en meteorologia numerica: al ejecutarse en un portatil en unos 20 segundos, permite a estudiantes experimentar con pronosticos reales de tifones y analizar la sensibilidad a las condiciones iniciales sin acceso a clusters de computo.
- Evaluacion de riesgos en regiones costeras del Pacifico Occidental: la prediccion de ruta, presion central y precipitacion a cinco dias puede alimentar sistemas de alerta temprana de bajo coste para zonas expuestas a tifones.
- Prototipado de servicios meteorologicos ligeros: desarrolladores pueden integrar el modelo en pipelines que consuman los ficheros GFS de hora cero y generen mapas de pronostico cada seis horas, con coste de infraestructura minimo.
- Analisis de casos historicos: el modelo permite reproducir pronosticos de tifones pasados (por ejemplo, Sinlaku 2026, Ragasa 2025, Guchol 2023) para validar metodologias o estudiar errores de prediccion.
- Generacion de productos de precipitacion probabilistica: los ocho mapas muestreados por pronostico permiten construir estimaciones de incertidumbre en la cantidad de lluvia para la region 0-60°N, 100-180°E.
- Benchmarking de modelos de pronostico: sirve como referencia ligera y reproducible para comparar con modelos operativos o con otras aproximaciones de aprendizaje profundo en tareas de prediccion de ciclones.

## Benchmarks y rendimiento

La model card incluye resultados de errores de ruta y presion central para cuatro tifones, comparados con NOAA GFS. No se reportan metricas estandar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

| Tifon · emision | Presion minima observada | Error de ruta, media 5 dias | Ruta NOAA GFS | Error de presion central |
|---|---:|---:|---:|---:|
| Sinlaku · 11 abr 2026 00 UTC | 896 hPa | 50 km | 216 km | 10,7 hPa |
| Dolphin · 29 jul 2026 00 UTC | 915 hPa | 80 km | 49 km | 8,5 hPa |
| Ragasa · 18 sep 2025 00 UTC | 905 hPa | 117 km | 205 km | 9,9 hPa |
| Guchol · 7 jun 2023 00 UTC | 960 hPa | 37 km | 135 km | 5,5 hPa |

El autor advierte que estos son casos seleccionados favorables y no representativos del promedio sobre todos los tifones; la tabla de resultados completa con el promedio esta en el repositorio. En el caso de Sinlaku, la presion mas profunda pronosticada fue de 921 hPa frente a los 896 hPa observados.

## Requisitos de hardware

- Inferencia en CPU: un pronostico completo (mapas, superficie, temperatura fina, lluvia y tifones) tarda aproximadamente 20 segundos en la CPU de un portatil convencional.
- VRAM estimada para GPU: no disponible; el modelo esta disenado para ejecucion en CPU y no se documentan requisitos de VRAM.
- GPU recomendadas: no disponible; no se menciona soporte o recomendacion de GPU especificas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible; el modelo no requiere GPU segun la documentacion.
- Opciones de despliegue: ejecucion directa con PyTorch mediante el script `predict.py` (con opcion `--maps-only`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 20 segundos por pronostico completo en CPU de portatil; no se reportan cifras de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Desarrollador | Tipo | Resolucion / cobertura | Error de ruta 5 dias (Sinlaku) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TrackFormer 1.3 | euler314 | Pronostico ML en CPU | Global 2,5°/1°/0,25°; tifones Pacifico Occidental | 50 km | MIT | Hugging Face / GitHub |
| NOAA GFS | NOAA | Modelo numerico operativo | Global, rejilla fina | 216 km (Sinlaku) | Publico (datos abiertos) | Operativo |
| Otros modelos de pronostico ML (por ejemplo, GraphCast, Pangu-Weather) | DeepMind, Huawei, etc. | Pronostico ML en GPU | Global | No disponible en la informacion proporcionada | Varía | Varía |

La comparacion con modelos de aprendizaje profundo como GraphCast o Pangu-Weather no puede establecerse con datos de la model card, que solo compara con NOAA GFS. TrackFormer 1.3 se distingue por su ejecucion en CPU y su enfoque especifico en tifones del Pacifico Occidental, frente a modelos globales que requieren GPU de altas prestaciones.

## Limitaciones y advertencias

- Los casos de tifones fuertes mostrados en la model card son seleccionados favorablemente y no representan el rendimiento promedio; el autor lo advierte explicitamente.
- El modelo es determinista y de una sola pasada (no ensemble); la incertidumbre solo se representa mediante los ocho mapas muestreados de precipitacion.
- La cobertura de tifones se limita a la region 0-60°N, 100-180°E (Pacifico Occidental); no se documenta soporte para otras cuencas.
- Requiere como entrada ficheros GFS de hora cero de NOAA y no incluye descargador: el usuario debe construir los arrays de entrada a partir de los ficheros GFS.
- La posicion de la agencia solo se usa para nombrar el minimo detectado; si la deteccion falla, el tifon puede no recibir nombre o asignarse incorrectamente.
- No se documentan sesgos conocidos, tasas de alucinacion (no aplica a este tipo de modelo) ni limitaciones de idioma mas alla de la documentacion en ingles y chino.
- La licencia MIT permite uso comercial, pero el modelo se presenta como herramienta de investigacion; no se garantiza su validez para uso operativo critico.
- No se especifican la arquitectura interna, el numero de parametros ni los datos de entrenamiento, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/euler314/typhoon-predict
- Repositorio GitHub: https://github.com/yu314-coder/typhoon-predict
- Guia del modelo (README de la version 1.3): https://github.com/yu314-coder/typhoon-predict/blob/main/models/trackformer_1_3/README.md
- Descarga de la release 1.3: https://github.com/yu314-coder/typhoon-predict/releases/tag/trackformer-1.3
- Pronosticos en vivo: https://trackformer-weather-lab.euler-yu.workers.dev/live
- TrackFormer 1.2 (release anterior): https://github.com/yu314-coder/typhoon-predict/blob/main/models/trackformer_1_2_field/RELEASE_1_2.md
- TrackFormer 1.2 en Hugging Face: https://huggingface.co/euler314/trackformer-1.2
- TrackFormer 1.1 en Hugging Face: https://huggingface.co/euler314/trackformer-1.1
- Coleccion TrackFormer: https://huggingface.co/collections/euler314/trackformer-6b15798cd5d5a1aeb69dc8c9
- Video Sinlaku (MP4): https://github.com/yu314-coder/typhoon-predict/blob/main/docs/trackformer_1_3_sinlaku.mp4
- Video Dolphin (MP4): https://github.com/yu314-coder/typhoon-predict/blob/main/docs/trackformer_1_3_dolphin.mp4
- Video Ragasa (MP4): https://github.com/yu314-coder/typhoon-predict/blob/main/docs/trackformer_1_3_ragasa.mp4
- Video Guchol (MP4): https://github.com/yu314-coder/typhoon-predict/blob/main/docs/trackformer_1_3_guchol.mp4
