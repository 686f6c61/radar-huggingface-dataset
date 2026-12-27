# euler314/typhoon-predict

## Resumen

TrackFormer 1.3 (publicado en el repositorio `euler314/typhoon-predict`) es un modelo de predicción meteorológica global y de trayectoria de tifones desarrollado por el autor independiente euler314, orientado a investigación reproducible y ejecutable en un ordenador doméstico. A partir exclusivamente de análisis meteorológicos válidos en el instante de emisión (archivos de hora cero de NOAA GFS) y de la presión central analizada por una agencia para tormentas nombradas, genera pronósticos globales cada seis horas hasta +120 h: mapas de presión y viento (20 campos, de superficie a 200 hPa a 2,5°), viento a 10 m y temperatura a 2 m (1°), temperatura fina (0,25° en 0–60°N, 100–180°E), ruta y presión central de tifones, y precipitación (cantidad esperada, probabilidades y 8 mapas muestreados a 0,5°).

El modelo se distribuye como un conjunto de seis partes entrenadas secuencialmente (cada parte terminada se congela antes de entrenar la siguiente), con pesos en formato PyTorch y un tamaño de repositorio de 4,6 GB. Su relevancia radica en que ofrece pronósticos de ciclones tropicales del Pacífico Occidental con errores de ruta competitivos frente a NOAA GFS en casos seleccionados, sin requerir GPU: una ejecución completa tarda aproximadamente 20 segundos en la CPU de un portátil.

La ficha se basa en la información pública disponible del repositorio; el autor no detalla en la model card el número de parámetros, la arquitectura interna ni los datos de entrenamiento más allá de la descripción del flujo de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de seis partes entrenadas secuencialmente; no se especifica si es transformer, CNN u otra) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de series temporales geoespaciales; horizonte de pronóstico de +120 h en pasos de 6 h) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; no se documentan cuantizaciones GGUF u otras) |
| Idiomas soportados | No disponible (etiquetas de idioma `en` y `zh` en metadatos; no se describe soporte lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (tamaño del repositorio: 4,6 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como un conjunto de seis partes entrenadas una tras otra, congelando cada parte al terminar antes de pasar a la siguiente. No se detalla la arquitectura interna (tipo de red, número de capas, parámetros) ni el volumen o composición de los datos de entrenamiento. El pipeline declarado en Hugging Face es `time-series-forecasting`, con etiquetas de pronóstico meteorológico, ciclones tropicales, presión atmosférica, geoespacial y series temporales.

Las entradas son análisis meteorológicos válidos en o antes del instante de emisión T (en uso real, archivos de hora cero de NOAA GFS del bucket público `noaa-gfs-bdp-pds`, disponibles unas 3,5 horas después de cada ciclo 00/06/12/18 UTC). Según el producto solicitado se requieren entre tres archivos (solo mapas globales, con datos a T, T−6 h y T−12 h) y nueve archivos (ruta de tifón, hasta T−48 h con 14 campos). Para la presión central se añade la presión central analizada por la agencia en T (y T−12 h si se conoce); la posición de agencia en `fixes.json` solo sirve para asignar el nombre a la baja detectada más cercana en un radio de 300 km y no se introduce en ninguna red. Ningún pronóstico de otro modelo se usa como entrada. El lanzamiento no incluye descargador: el usuario construye los arrays a partir de los archivos GFS.

## Capacidades

- Pronóstico global de presión, temperatura y viento: 20 campos desde superficie hasta 200 hPa en rejilla de 2,5°, cada 6 h hasta +120 h.
- Pronóstico de viento a 10 m y temperatura a 2 m en rejilla global de 1°.
- Temperatura fina en rejilla de 0,25° para la región 0–60°N, 100–180°E.
- Predicción de ruta y presión central de tifones en el Pacífico Occidental (0–60°N, 100–180°E).
- Predicción de precipitación: cantidad esperada, probabilidades y 8 mapas muestreados a 0,5° en la misma región.
- Detección propia de bajas presión asignables a tormentas nombradas mediante la posición de agencia.
- Ejecución completa en CPU de portátil (unos 20 segundos), sin necesidad de GPU.
- Ejecución parcial mediante `predict.py --maps-only` para obtener solo los mapas globales con menos datos de entrada.

## Casos de uso

- Investigación meteorológica reproducible: el modelo, su licencia MIT y el código en GitHub permiten reproducir pronósticos de tifones históricos y comparar errores de ruta y presión con reanálisis y con NOAA GFS.
- Seguimiento operativo de tifones del Pacífico Occidental: a partir de los archivos GFS de hora cero, se obtiene ruta, presión central y precipitación estimada cada 6 h hasta 5 días, útil para prototipos de alerta temprana en regiones sin acceso a infraestructura de supercomputación.
- Docencia y formación: el coste computacional (20 segundos en CPU) y la disponibilidad de datos públicos de GFS permiten que estudiantes ejecuten un pipeline completo de pronóstico numérico con aprendizaje automático.
- Validación de métodos de asimilación o de entrada: al exigir solo análisis en o antes de T, el modelo sirve como banco de pruebas para estudiar la sensibilidad del pronóstico a la ventana de datos de entrada (de 3 a 9 archivos según el producto).
- Generación de productos de precipitación probabilística: los 8 mapas muestreados por pronóstico permiten estimar incertidumbre de lluvia en la región 0–60°N, 100–180°E para planificación agrícola o hidrológica.
- Integración en paneles o servicios web: el pronóstico se puede ejecutar periódicamente tras cada ciclo GFS (00/06/12/18 UTC) y publicar mapas y rutas, como demuestra la página de pronósticos en vivo del autor.
- Análisis de casos extremos: el modelo permite reproducir tormentas intensas concretas (por ejemplo, Sinlaku 2026, Ragasa 2025 o Guchol 2023) y estudiar su profundización y trayectoria.

## Benchmarks y rendimiento

La model card incluye resultados de error para casos seleccionados de tifones intensos (todos fuera del conjunto de entrenamiento según el autor; se advierte de que son casos elegidos, no la media de todas las tormentas):

| Tifón · emisión | Mínimo observado | Error de ruta, media 5 días | Ruta NOAA GFS | Error de presión central | Vídeo |
|---|---:|---:|---:|---:|---|
| Sinlaku · 11 abr 2026 00 UTC | 896 hPa | 50 km | 216 km | 10,7 hPa | MP4 |
| Dolphin · 29 jul 2026 00 UTC | 915 hPa | 80 km | 49 km | 8,5 hPa | MP4 |
| Ragasa · 18 sep 2025 00 UTC | 905 hPa | 117 km | 205 km | 9,9 hPa | MP4 |
| Guchol · 7 jun 2023 00 UTC (tormenta más débil; mejor ruta de 422 pronósticos) | 960 hPa | 37 km | 135 km | 5,5 hPa | MP4 |

En el caso de Sinlaku se indica además que la presión mínima pronosticada fue de 921 hPa frente a los 896 hPa observados. No se han publicado en la información disponible resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros), ni la media de error sobre el conjunto completo de tormentas.

## Requisitos de hardware

- Repositorio de 4,6 GB; los pesos se cargan con PyTorch. No se especifica la VRAM necesaria para inferencia en GPU.
- Ejecución verificada en CPU de portátil: una ejecución completa (mapas, superficie, temperatura fina, lluvia y tormentas) tarda aproximadamente 20 segundos.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si el modelo cabe en GPU de consumo; dado que funciona en CPU, es razonable asumir que cualquier GPU con memoria suficiente para los pesos puede ejecutarlo, pero este dato no está documentado.
- Opciones de despliegue: script `predict.py` del repositorio de GitHub con pesos PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- No se publican medidas de latencia o throughput más allá de los ~20 s por ejecución completa en CPU; el modelo realiza una única pasada, no un ensamblado (las 8 mapas de lluvia son muestras de un mismo pronóstico).

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / productos | Error de ruta 5 días (casos citados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrackFormer 1.3 | Pronóstico meteorológico global y de tifones basado en aprendizaje | 2,5° global, 1° superficie, 0,25° temperatura fina, 0,5° lluvia, horizonte +120 h | 37–117 km en los cuatro casos mostrados | MIT | Hugging Face (`euler314/typhoon-predict`), GitHub |
| NOAA GFS | Modelo numérico operativo (referencia de comparación) | Global, alta resolución; pronóstico operativo | 49–216 km en los mismos casos | Dominio público (datos NOAA) | Público (bucket `noaa-gfs-bdp-pds`) |
| TrackFormer 1.4 / 1.2 / 1.1 | Versiones anteriores/posteriores del mismo modelo | No disponible | No disponible | MIT (según colección) | Hugging Face (colección TrackFormer) |

No se dispone de datos de otros modelos de pronóstico de ciclones basados en aprendizaje automático en la información proporcionada; la única comparación publicada es frente a NOAA GFS.

## Limitaciones y advertencias

- Los resultados de ruta y presión presentados corresponden a casos seleccionados (tormentas intensas o con buen desempeño), no a la media de todas las tormentas; el propio autor lo advierte. En el caso Dolphin, TrackFormer (80 km) empeoró frente a GFS (49 km).
- Es una única ejecución determinista, no un ensamblado; la incertidumbre solo se muestrea en los 8 mapas de lluvia.
- Requiere construir manualmente los arrays de entrada a partir de archivos GFS de hora cero; el repositorio no incluye descargador y el manejo de nombres, formas y claves de archivo debe consultarse en la guía del modelo.
- La predicción de tifones, precipitación y temperatura fina está restringida a la región 0–60°N, 100–180°E (Pacífico Occidental); fuera de ella solo hay mapas globales de menor resolución (2,5° y 1°).
- No se documentan sesgos, tasas de alucinación (no aplica en sentido estricto a un modelo numérico, pero sí el riesgo de pronósticos erróneos) ni evaluación sistemática en todas las cuencas oceánicas.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantía ni se documenta validación operativa; no debe usarse como única fuente para decisiones de protección civil.
- Los metadatos declaran idiomas `en` y `zh`, pero no se describe ningún procesamiento de lenguaje natural; no debe esperarse capacidad conversacional.
- No se especifican parámetros, arquitectura ni detalles de entrenamiento, lo que limita la reproducibilidad completa del entrenamiento (aunque el autor la reivindica como objetivo del proyecto).

## Enlaces

- Hugging Face: https://huggingface.co/euler314/typhoon-predict
- TrackFormer 1.4: https://huggingface.co/euler314/trackformer-1.4
- TrackFormer 1.2: https://huggingface.co/euler314/trackformer-1.2
- TrackFormer 1.1: https://huggingface.co/euler314/trackformer-1.1
- Colección TrackFormer: https://huggingface.co/collections/euler314/trackformer-6b15798cd5d5a1aeb69dc8c9
- GitHub del proyecto: https://github.com/yu314-coder/typhoon-predict
- Release 1.3: https://github.com/yu314-coder/typhoon-predict/releases/tag/trackformer-1.3
- Pronósticos en vivo: https://trackformer-weather-lab.euler-yu.workers.dev/live
- Notas de la versión 1.2: https://github.com/yu314-coder/typhoon-predict/blob/main/models/trackformer_1_2_field/RELEASE_1_2.md
