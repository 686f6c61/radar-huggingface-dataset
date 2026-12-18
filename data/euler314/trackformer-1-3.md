# euler314/trackformer-1.3

## Resumen

TrackFormer 1.3 es un modelo de predicción meteorológica de código abierto desarrollado por el usuario euler314, orientado a la predicción global del tiempo y al seguimiento de tifones en el Pacífico Occidental. A partir únicamente de análisis meteorológicos válidos en el momento de emisión (archivos GFS de la NOAA en su hora cero), genera pronósticos globales cada seis horas hasta +120 h: mapas de presión y viento, viento a 10 m, temperatura a 2 m, temperatura fina, lluvia y trayectoria y presión central de tifones.

El modelo está diseñado para ejecutarse en un ordenador doméstico: un pronóstico completo tarda aproximadamente 20 segundos en la CPU de un portátil. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT, con soporte declarado para inglés y chino. Su relevancia radica en que ofrece predicción meteorológica global y de ciclones tropicales reproducible y ejecutable localmente, sin depender de pronósticos de otros modelos como entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de predicción meteorológica basado en redes neuronales; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de series temporales y campos geoespaciales, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (según metadatos del repositorio) |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (librería `pytorch`); tamaño del repositorio 0,2 GB |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (tipo de red, número de capas, parámetros o mecanismo de atención). Sí describe que el sistema está compuesto por seis partes entrenadas de forma secuencial: cada parte se congela antes de entrenar la siguiente sobre su salida, de modo que las partes posteriores no modifican a las anteriores. El modelo opera sobre campos geoespaciales y series temporales de variables atmosféricas (presión, temperatura, viento, humedad del suelo, nieve, temperatura del mar y viento en caja, entre otros).

Las entradas son exclusivamente análisis meteorológicos válidos en o antes del instante de emisión `T`, obtenidos de archivos GFS de la NOAA en hora cero (`gfs.tHHz.pgrb2.0p25.f000` del bucket público `noaa-gfs-bdp-pds`), más la presión central analizada por la agencia para una tormenta con nombre en el instante de emisión. No se utiliza ningún pronóstico de otro modelo como entrada. La posición de la agencia en `fixes.json` solo decide a cuál de las bajas detectadas por el propio modelo se le asigna el nombre de la tormenta (la más cercana en un radio de 300 km) y no se pasa a ninguna red. La release no incluye descargador: el usuario debe construir los arrays a partir de los archivos GFS. No se dispone de datos sobre volumen de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Predicción global de mapas de presión, temperatura y viento: 20 campos desde la superficie hasta 200 hPa en rejilla de 2,5°.
- Predicción de viento a 10 m y temperatura a 2 m en rejilla global de 1°.
- Predicción de temperatura a 2 m de alta resolución (0,25°) para la región 0–60°N, 100–180°E.
- Predicción de trayectoria y presión central de tifones en el Pacífico Occidental (0–60°N, 100–180°E).
- Predicción de lluvia en rejilla de 0,5°: cantidad esperada, probabilidades y ocho mapas muestreados de un mismo pronóstico.
- Horizonte de predicción de hasta +120 h con pasos de seis horas.
- Detección propia de bajas presión atmosférica para asignar nombres de tormenta.
- Ejecución en CPU de portátil (aproximadamente 20 segundos por pronóstico completo).
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.

## Casos de uso

- Investigación meteorológica reproducible: el modelo permite reproducir pronósticos globales y de tifones localmente con datos públicos de la NOAA, lo que facilita la validación de experimentos y la comparación con modelos operativos como GFS.
- Seguimiento de tifones en el Pacífico Occidental: dado un análisis en el instante de emisión, el modelo predice trayectoria y presión central hasta +120 h, útil para estudiar tormentas intensas y evaluar errores de trayectoria frente a referencias como NOAA GFS.
- Predicción de lluvia regional: los mapas de lluvia a 0,5° (cantidad esperada, probabilidades y ocho muestras) permiten estimar escenarios de precipitación en la región 0–60°N, 100–180°E con incertidumbre muestreada.
- Educación y divulgación: al ejecutarse en un portátil en unos 20 segundos, es adecuado para demostraciones en aula o talleres sobre predicción numérica del tiempo y aprendizaje automático aplicado a ciencias de la Tierra.
- Desarrollo de productos meteorológicos locales: los campos de viento a 10 m y temperatura a 2 m en rejilla de 1° y la temperatura fina a 0,25° pueden alimentar visores o alertas personalizadas sin depender de servicios en la nube.
- Evaluación de modelos de predicción: la arquitectura por partes congeladas y la ausencia de pronósticos de otros modelos como entrada permiten usar TrackFormer 1.3 como referencia limpia en estudios comparativos de predicción a medio plazo.
- Análisis de casos históricos: la model card muestra pronósticos de tifones que no estaban en los datos de entrenamiento (Sinlaku 2026, Dolphin 2026, Ragasa 2025, Guchol 2023), lo que permite estudiar el comportamiento del modelo en eventos fuera de muestra.

## Benchmarks y rendimiento

La model card presenta errores de trayectoria y presión central para cuatro tifones seleccionados (casos favorables, no representativos de la media; la media de todas las tormentas se indica que está en la tabla de resultados, no incluida en la información disponible). Los datos disponibles son:

| Tifón · emisión | Presión mínima observada | Error de trayectoria (media 5 días) | Trayectoria NOAA GFS | Error de presión central |
|---|---:|---:|---:|---:|
| Sinlaku · 11 abr 2026 00 UTC | 896 hPa | 50 km | 216 km | 10,7 hPa |
| Dolphin · 29 jul 2026 00 UTC | 915 hPa | 80 km | 49 km | 8,5 hPa |
| Ragasa · 18 sep 2025 00 UTC | 905 hPa | 117 km | 205 km | 9,9 hPa |
| Guchol · 7 jun 2023 00 UTC | 960 hPa | 37 km | 135 km | 5,5 hPa |

Para Sinlaku, el pronóstico más profundo fue de 921 hPa frente a los 896 hPa observados. En Dolphin, el modelo empeora claramente frente a GFS en trayectoria (80 km frente a 49 km). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,2 GB y la model card indica ejecución en CPU de portátil, por lo que el modelo cabe holgadamente en memoria de sistemas convencionales.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU de portátil.
- Cabe en GPU de consumo: sí, por el tamaño del repositorio (0,2 GB), aunque no se detallan requisitos concretos.
- Opciones de despliegue: ejecución con PyTorch mediante el script `predict.py` incluido en el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: aproximadamente 20 segundos por pronóstico completo (mapas, superficie, temperatura fina, lluvia y tormentas) en la CPU de un portátil, en una sola pasada y sin ensemble.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| TrackFormer 1.3 | Predicción meteorológica global y de tifones | Global 2,5° y 1°; región 0,25° y 0,5°; hasta +120 h | MIT | Hugging Face y GitHub |
| NOAA GFS | Modelo numérico operativo de referencia | Global; usado como referencia de trayectoria en la model card | Público (datos NOAA) | Servicio operativo |
| TrackFormer 1.2 | Versión anterior del mismo modelo | No disponible en detalle | MIT | Hugging Face y GitHub |
| TrackFormer 1.1 | Versión anterior del mismo modelo | No disponible en detalle | MIT | Hugging Face y GitHub |

No se dispone de información sobre otros modelos de predicción meteorológica de código abierto comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Los casos de tifones mostrados son casos favorables seleccionados, no la media; la propia model card advierte que el promedio sobre todas las tormentas está en la tabla de resultados, no incluida aquí.
- En el caso Dolphin, el error de trayectoria del modelo (80 km) es peor que el de NOAA GFS (49 km), lo que indica que el rendimiento frente a referencias operativas no es uniforme.
- Es una ejecución única, no un ensemble; los ocho mapas de lluvia son muestras de un mismo pronóstico, no miembros independientes.
- No incluye descargador de datos: el usuario debe construir los arrays de entrada a partir de los archivos GFS de la NOAA, lo que añade complejidad de integración.
- Depende de la disponibilidad y latencia de los archivos GFS en hora cero (aproximadamente 3,5 horas tras cada ciclo de 00/06/12/18 UTC).
- La asignación del nombre de tormenta depende de la posición de la agencia en `fixes.json` (la baja detectada más cercana en 300 km), lo que puede fallar si el modelo no detecta una baja próxima.
- No se detallan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma más allá de los metadatos (en, zh); al no ser un modelo de lenguaje, estos conceptos no aplican de forma directa.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/euler314/trackformer-1.3
- TrackFormer 1.2: https://huggingface.co/euler314/trackformer-1.2
- TrackFormer 1.1: https://huggingface.co/euler314/trackformer-1.1
- Colección TrackFormer: https://huggingface.co/collections/euler314/trackformer-6b15798cd5d5a1aeb69dc8c9
- GitHub (código e historial): https://github.com/yu314-coder/typhoon-predict
- Guía del modelo (entradas, salidas, ejecución): models/trackformer_1_3/README.md (en el repositorio de GitHub)
- Release 1.3: https://github.com/yu314-coder/typhoon-predict/releases/tag/trackformer-1.3
- Pronósticos en vivo: https://trackformer-weather-lab.euler-yu.workers.dev/live
- Notas de la release 1.2: https://github.com/yu314-coder/typhoon-predict/blob/main/models/trackformer_1_2_field/RELEASE_1_2.md
