# g3a/crosswatch-artifacts

## Resumen

CrossWatch artifacts es un repositorio de artefactos de investigación publicado por el usuario g3a en Hugging Face, no un modelo de lenguaje generativo al uso. Contiene los pesos entrenados (`best.pt` / `model.pt`), cachés de características (embeddings de DINOv2, características de profundidad, índices de muestras) y resultados de evaluación del proyecto CrossWatch, orientado a la predicción de cruce de peatones sobre los conjuntos de datos PIE y PAB. El repositorio ocupa 0,3 GB y se sincroniza con el repositorio de código mediante un script `hf_sync.py`.

El problema que aborda es la predicción de si un peatón cruzará o no la calzada en escenarios de vehículo ego detenido ante un semáforo, donde la trayectoria por sí sola no basta y el modelo completo incorpora contexto del tráfico. Según la model card, el modelo completo acierta en 0,886 de las predicciones con coche detenido frente a 0,825 sin contexto, y en clips concretos mejora de forma marcada sobre la línea base PCPA (por ejemplo, 35/45 frente a 9/45 en `video_0015`, frames 2950–3310).

Es relevante ahora como material reproducible para investigación en conducción autónoma y sistemas de asistencia, aunque su licencia es exclusivamente de investigación y los artefactos dependen de un modelo de profundidad con licencia propia (Apple Depth Pro 2), lo que condiciona su reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (artefactos de un pipeline de predicción de cruce peatonal; se mencionan embeddings DINOv2 y características de profundidad como componentes) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` / `research-only` (solo investigación) |
| Formato de pesos | PyTorch (`best.pt`, `model.pt`) y cachés de características (embeddings DINOv2, características de profundidad) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo CrossWatch más allá de que combina características de apariencia (embeddings de DINOv2), características de profundidad derivadas de `DJPAUL25/pie-pedestrian-depth` (basado en Apple Depth Pro 2) y contexto del tráfico, además de trayectorias de peatones. El repositorio incluye ejecuciones de entrenamiento con `best.pt`, `model.pt`, predicciones de validación y test (`val_preds.csv`, `test_preds.csv`) y ficheros `metrics.json`, lo que indica un pipeline supervisado sobre los benchmarks PIE y PAB.

No se dispone de datos sobre número de tokens, composición del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas concretas más allá de la integración de contexto de tráfico para desambiguar situaciones en las que la trayectoria sola no predice el cruce. El código asociado corresponde al commit `73c7e42` de la rama `optimize`.

## Capacidades

- Predicción binaria de cruce de peatones (cruza / no cruza) sobre secuencias de vídeo de PIE y PAB.
- Integración de contexto del tráfico para mejorar la predicción cuando el vehículo ego está detenido ante un semáforo.
- Uso de características visuales preextraídas (DINOv2) y de profundidad (Depth Pro 2) como entradas del pipeline.
- Evaluación reproducible mediante predicciones exportadas (`test_preds.csv`, `val_preds.csv`) y métricas agregadas.
- Generación de vídeos de demostración con anotaciones por fotograma (aciertos/errores y estado de predicción).
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo ni visión generativa.

## Casos de uso

- Investigación en predicción de cruce peatonal: el repositorio permite reproducir los experimentos del proyecto CrossWatch sobre PIE y PAB cargando los pesos y cachés con `hf_sync.py pull`.
- Evaluación comparativa de líneas base: los ficheros `test_preds.csv` y `metrics.json` permiten contrastar el modelo completo frente a variantes sin contexto y frente a PCPA en el mismo protocolo.
- Análisis de escenarios con vehículo ego detenido: los clips de demostración (`video_0015`, `video_0010`) sirven para estudiar casos de multitud cruzando, peatones esperando y peatones ocultos en el bordillo.
- Desarrollo de sistemas de asistencia a la conducción en entorno académico: el pipeline puede integrarse en prototipos de aviso de cruce peatonal siempre que se respete la licencia research-only.
- Estudio de la contribución del contexto de tráfico: la comparación entre 0,886 con contexto y 0,825 sin contexto permite cuantificar el impacto de esa señal en el rendimiento.
- Reproducción de figuras y tablas del artículo: el directorio `figures/` y los ficheros `opt_results.md`, `opt_compare.md` y `results.md` facilitan regenerar los resultados publicados.

## Benchmarks y rendimiento

Los únicos datos de rendimiento presentes en la información disponible son los de la model card:

| Escenario | Modelo completo | Sin contexto | PCPA |
|---|---|---|---|
| `video_0015`, frames 2950–3310 (multitud cruzando) | 35/45 | 19/45 | 9/45 |
| `video_0010`, frames 6400–6700 (esperando, sin falsa alarma) | 26/32 | 9/32 | 8/32 |
| `video_0015`, frames 6560–6800 (peatón esperando en el bordillo) | 18/18 | 0/18 | 0/18 |
| Conjunto de test completo, predicciones con coche detenido (tasa de acierto) | 0,886 | 0,825 | No disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,3 GB, pero no se detalla el consumo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). La carga se realiza mediante el script `uv run scripts/hf_sync.py pull --repo g3a/crosswatch-artifacts --what runs,cache,dinov2` sobre un clon del repositorio de código.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto de tráfico | Rendimiento con coche detenido | Licencia |
|---|---|---|---|---|
| CrossWatch (modelo completo) | Predicción de cruce peatonal | Sí | 0,886 | Research-only |
| CrossWatch sin contexto | Predicción de cruce peatonal | No | 0,825 | Research-only |
| PCPA | Predicción de cruce peatonal (línea base) | No | No disponible en el conjunto completo; 9/45, 8/32 y 0/18 en los clips de demostración | No disponible |

No se dispone de información sobre otros modelos comparables fuera de los citados en la model card.

## Limitaciones y advertencias

- Licencia `research-only`: no está permitido el uso comercial sin autorización expresa.
- Los artefactos de profundidad derivan de `DJPAUL25/pie-pedestrian-depth`, con licencia research-only y sujeta a la licencia del modelo Apple Depth Pro 2; la propia model card advierte de no hacerlos públicos sin comprobarlo.
- Las anotaciones de PIE tienen licencia MIT (Rasouli et al., ICCV 2019), pero el conjunto de artefactos en su conjunto queda restringido por las licencias anteriores.
- Los clips de demostración fueron seleccionados para mostrar la mejora del modelo, por lo que no representan el rendimiento medio; la cifra agregada es 0,886 frente a 0,825 sin contexto.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma porque el modelo no es de lenguaje.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.
- El repositorio depende de una versión concreta del código (commit `73c7e42`, rama `optimize`), por lo que cambios posteriores en el repositorio de código pueden romper la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/g3a/crosswatch-artifacts
- Vídeo de demostración (multitud cruzando): https://huggingface.co/g3a/crosswatch-artifacts/resolve/main/demo/previews/stopped_crowd_crossing.gif
- Vídeo de demostración (esperando en el semáforo): https://huggingface.co/g3a/crosswatch-artifacts/resolve/main/demo/previews/stopped_waiting_at_light.gif
- Vídeo de demostración (peatón esperando en el bordillo): https://huggingface.co/g3a/crosswatch-artifacts/resolve/main/demo/previews/stopped_waiting_occluded.gif
- Características de profundidad de referencia: https://huggingface.co/DJPAUL25/pie-pedestrian-depth
- No se han encontrado en la información disponible enlaces al artículo, al repositorio de código ni a demos interactivas.
