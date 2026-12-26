# euler314/trackformer-1.3

## Resumen

TrackFormer 1.3 es un modelo de predicción meteorológica de código abierto desarrollado por euler314, orientado a pronósticos globales de campos atmosféricos y al seguimiento de ciclones tropicales (tifones) en el Pacífico Occidental. A partir de análisis meteorológicos válidos en el instante de emisión (ficheros de análisis del NOAA GFS en su hora de pronóstico cero), genera pronósticos a +120 h en pasos de seis horas: mapas globales de presión, temperatura y viento, viento a 10 m y temperatura a 2 m a 1° de resolución, temperatura fina y lluvia a 0,25° sobre la región 0–60°N y 100–180°E, además de la trayectoria y la presión central de tifones nombrados.

Su relevancia radica en que ofrece un pipeline completo de predicción meteorológica reproducible que se ejecuta en un ordenador doméstico: un pronóstico completo tarda aproximadamente 20 segundos en la CPU de un portátil, con un tamaño de repositorio de 0,2 GB. El modelo se distribuye bajo licencia MIT, en formato PyTorch, y está orientado a investigación; su model card lo describe como un modelo de investigación meteorológica, no como un servicio operativo certificado.

La versión documentada aquí es la 1.3, publicada el 6 de diciembre de 2026 y actualizada el 23 de diciembre del mismo año. El autor indica que la versión más reciente es TrackFormer 1.4, y mantiene las versiones 1.1 y 1.2 en la misma colección. No se proporcionan datos sobre el número de parámetros, la arquitectura interna detallada ni el volumen de datos de entrenamiento.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el nombre y las descripciones del autor indican un transformer aplicado a campos meteorológicos (no confirmado en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No aplica en el sentido de ventana de tokens; los horizontes declarados son pasos de 6 h hasta +120 h |
| Tipos de cuantización | No disponible |
| Idiomas soportados | En y zh (etiquetas de idioma de la model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería `pytorch`); tamaño del repositorio 0,2 GB |
| Resolución espacial de salida | 2,5° (mapas globales), 1° (viento 10 m y T 2 m), 0,25° (temperatura fina), 0,5° (lluvia) |
| Dominio regional | 0–60°N, 100–180°E para el modo tifón y campos finos |
| Variables de entrada | Análisis de NOAA GFS (hora de pronóstico cero) en `noaa-gfs-bdp-pds`; de 3 a 9 ficheros según el producto |
| Horizonte de pronóstico | 120 h en pasos de 6 h |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo, el número de parámetros ni los datos de entrenamiento (número de tokens o muestras, composición del conjunto de datos o si se empleó RLHF o DPO). Lo que sí se detalla es la estructura del sistema en seis partes entrenadas de forma secuencial, cada una congelada a medida que se completa la anterior. Un pronóstico completo compone esas seis partes para producir: mapas globales de 20 campos desde la superficie hasta 200 hPa, viento a 10 m y temperatura a 2 m a 1°, temperatura fina a 0,25°, lluvia (cantidad esperada, probabilidades y ocho mapas muestreados) y trayectoria más presión central de tifones.

Un aspecto metodológico destacable es que todos los insumos son análisis válidos en o antes del instante de emisión `T`; el modelo no consume ninguna hora de pronóstico de GFS ni de otro modelo numérico. El dato de posición de agencia en `fixes.json` solo se usa para asignar el nombre de la tormenta al mínimo detectado por el propio modelo, no se pasa a ninguna red. El modo tifón requiere el análisis de presión central de la tormenta nombrada en `T` (y `T−12 h` si está disponible) para la predicción de presión central. Este diseño evita la dependencia de pronósticos numéricos de terceros y permite ejecutar todo el pipeline con datos públicos de GFS.

## Capacidades

- Pronóstico de mapas globales de presión, temperatura y viento: 20 campos desde superficie hasta 200 hPa, a 2,5° de resolución, hasta +120 h en pasos de 6 h.
- Pronóstico de variables de superficie: viento a 10 m y temperatura a 2 m a 1° de resolución global.
- Pronóstico fino regional: temperatura a 2 m a 0,25° sobre 0–60°N, 100–180°E.
- Pronóstico de lluvia: cantidad esperada, probabilidades y ocho mapas muestreados a 0,5° sobre la región del Pacífico Occidental.
- Seguimiento de ciclones tropicales: ruta y presión central de tifones nombrados, con detección propia de mínimos de presión.
- Ejecución en CPU doméstica: un pronóstico completo en unos 20 segundos en un portátil.
- Reproducibilidad: código fuente y releases versionadas (1.1, 1.2, 1.3, 1.4) en GitHub.
- Salida de ejecución única, no de conjunto (ensemble); los ocho mapas de lluvia son muestras de una misma predicción.
- Multilingüe en la documentación (en, zh); no es un modelo de lenguaje generativo ni dispone de *tool calling* ni de modo de razonamiento.

## Casos de uso

- **Seguimiento operativo de tifones en el Pacífico Occidental**: el modelo genera trayectoria y presión central de tormentas nombradas hasta +120 h a partir de análisis de GFS en hora cero, con un caso documentado de error de ruta medio a 5 días de 50 km frente a 216 km de NOAA GFS en el tifón Sinlaku (2026).
- **Predicción de lluvia regional a corto plazo**: los mapas de lluvia a 0,5° con probabilidades y ocho muestras permiten asignar incertidumbre a la predicción de precipitación sobre el sudeste asiático y el Pacífico Occidental para planificación de recursos hídricos y avisos meteorológicos.
- **Investigación reproducible en meteorología**: el código fuente público, las releases etiquetadas y la ejecución en CPU permiten reproducir resultados y comparar versiones (1.1 a 1.4) en estudios académicos sin acceso a clústeres GPU.
- **Complemento a modelos numéricos en entornos de recursos limitados**: un pronóstico global completo en unos 20 segundos de CPU permite prototipado rápido de productos meteorológicos en estaciones con hardware modesto, usando únicamente ficheros públicos de GFS.
- **Validación de modelos de predicción**: la infraestructura de seis partes entrenadas secuencialmente y los casos documentados con tormentas fuera del conjunto de entrenamiento (Sinlaku 2026, Dolphin 2026, Ragasa 2025, Guchol 2023) sirven como referencia para evaluar modelos probabilísticos de campos atmosféricos.
- **Productos de visualización meteorológica**: las salidas de mapas de presión, viento, temperatura y lluvia, junto con los vídeos de pronóstico de tifones, permiten construir cuadros de mando y visualizaciones animadas para divulgación o monitorización.
- **Análisis de campos finos de temperatura**: la salida de temperatura a 2 m a 0,25° sobre 0–60°N y 100–180°E es adecuada para estudios regionales de temperatura superficial en esa franja latitudinal.

## Benchmarks y rendimiento

Los únicos datos cuantitativos publicados en la model card corresponden a casos de tifones individuales. El autor advierte explícitamente de que se trata de casos elegidos por ser buenos, no de casos típicos; el rendimiento medio sobre todas las tormentas no se incluye en la información disponible.

| Tifón · instante de emisión | Mínimo observado | Error de ruta, media a 5 días | Ruta NOAA GFS | Error de presión central |
|---|---:|---:|---:|---:|
| Sinlaku · 11 abr 2026 00 UTC | 896 hPa | 50 km | 216 km | 10,7 hPa |
| Dolphin · 29 jul 2026 00 UTC | 915 hPa | 80 km | 49 km | 8,5 hPa |
| Ragasa · 18 sep 2025 00 UTC | 905 hPa | 117 km | 205 km | 9,9 hPa |
| Guchol · 7 jun 2023 00 UTC (tormenta más débil; mejor ruta de 422 pronósticos) | 960 hPa | 37 km | 135 km | 5,5 hPa |

En el caso de Sinlaku, el punto más profundo previsto fue de 921 hPa frente a los 896 hPa observados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros; no aplican a este tipo de modelo) ni métricas agregadas de error sobre el conjunto completo de tormentas.

## Requisitos de hardware

- Tamaño del repositorio: 0,2 GB, lo que sugiere una huella de pesos reducida, aunque no se publica el número de parámetros.
- Inferencia en CPU: un pronóstico completo (mapas, superficie, temperatura fina, lluvia y tormentas) tarda aproximadamente 20 segundos en la CPU de un portátil.
- VRAM estimada para GPU: no disponible.
- GPU recomendadas: no disponible; el diseño está orientado a CPU doméstica.
- Compatibilidad con GPU de consumo: no se documenta, pero es esperable que quepa en cualquier GPU de consumo reciente dado el tamaño del repositorio.
- Opciones de despliegue: librería PyTorch; el autor menciona un script `predict.py` con opciones como `--maps-only`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de este tipo).
- Latencia y throughput: ~20 s por pronóstico completo en CPU de portátil; no se publican cifras en GPU.
- Datos de entrada: el release no incluye descargador; el usuario debe construir los arrays a partir de los ficheros de GFS (entre 3 y 9 ficheros según el producto solicitado) alojados en el bucket público `noaa-gfs-bdp-pds`, disponibles unas 3,5 horas después de cada ciclo de 00/06/12/18 UTC.

## Comparativa con modelos similares

No se dispone en la información proporcionada de una comparativa sistemática con modelos de predicción meteorológica de la categoría (por ejemplo, GraphCast, Pangu-Weather, FourCastNet o FuXi). El único punto de referencia documentado es la ruta del modelo numérico operativo NOAA GFS en los cuatro casos de tifones de la tabla de benchmarks, donde TrackFormer 1.3 obtiene errores de ruta menores en tres de los cuatro casos y mayor en Dolphin (80 km frente a 49 km). Para el resto de dimensiones (parámetros, contexto, licencia, disponibilidad) la comparativa es no disponible.

## Limitaciones y advertencias

- La model card define el modelo como orientado a investigación meteorológica; no se declara apto para uso operativo crítico.
- El rendimiento reportado en tifones procede de casos seleccionados por ser buenos, no de una media sobre todas las tormentas; el rendimiento medio no está publicado.
- Ejecución única, sin conjunto (ensemble); la incertidumbre solo se aproxima mediante las ocho muestras de lluvia.
- Cobertura regional limitada: los campos finos de temperatura, lluvia y trayectoria de tifones solo cubren 0–60°N y 100–180°E; los mapas globales tienen resolución gruesa de 2,5°.
- Dependencia de datos de agencia: el modo tifón requiere la presión central analizada de una tormenta nombrada; sin ella, el modelo detecta mínimos pero no asigna nombre.
- El release no incluye descargador de datos; el usuario debe construir manualmente los arrays desde ficheros GFS, lo que añade complejidad de integración.
- No se documentan sesgos específicos, pero los datos de entrenamiento no están descritos, por lo que no puede evaluarse su sesgo climático o geográfico.
- Licencia MIT: permisiva para uso comercial y modificación, con atribución y sin garantía; los datos de entrada de NOAA GFS tienen sus propias condiciones de uso que el usuario debe respetar.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en su lugar, existe riesgo de predicciones erróneas fuera de la distribución de entrenamiento, como muestran los casos de tormentas no vistas durante el entrenamiento.
- Idiomas declarados (en, zh): no está claro si el modelo genera texto o si las etiquetas aplican solo a la documentación; la model card no describe salidas en lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/euler314/trackformer-1.3
- Versión más reciente (1.4): https://huggingface.co/euler314/trackformer-1.4
- Versión anterior (1.2): https://huggingface.co/euler314/trackformer-1.2
- Versión 1.1: https://huggingface.co/euler314/trackformer-1.1
- Colección TrackFormer: https://huggingface.co/collections/euler314/trackformer-6b15798cd5d5a1aeb69dc8c9
- Código fuente y repositorio: https://github.com/yu314-coder/typhoon-predict
- Release 1.3: https://github.com/yu314-coder/typhoon-predict/releases/tag/trackformer-1.3
- Pronósticos en vivo: https://trackformer-weather-lab.euler-yu.workers.dev/live
- Guía del modelo (documentación del repositorio): https://github.com/yu314-coder/typhoon-predict/blob/main/models/trackformer_1_3/README.md
- Notas de la release 1.2: https://github.com/yu314-coder/typhoon-predict/blob/main/models/trackformer_1_2_field/RELEASE_1_2.md
