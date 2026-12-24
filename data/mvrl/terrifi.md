# MVRL/Terrifi

## Resumen

TerriFi es un codificador de localizaciones geográficas (location encoder) modular y compacto desarrollado por MVRL para aplicaciones de observación de la Tierra. A diferencia de los modelos de lenguaje, TerriFi no genera texto: transforma coordenadas geográficas —puntos, discos y polígonos— en representaciones vectoriales de 1.580 dimensiones que combinan apariencia satelital, fotos a nivel del suelo y clima.

El modelo particiona la Tierra en 336.742 "territorios" semánticamente coherentes de unos 3 km de lado, cada uno con un código corto decodificado por una red compartida. La versión Plus, de 407 MB, amplía la resolución a 985.730 territorios (aproximadamente 3 veces más finos y ponderados hacia zonas urbanas) y añade fotos a nivel de calle de OpenStreetView-5M. Ambos checkpoints se publican en formato safetensors (145 MB y 407 MB respectivamente) y se cargan mediante la librería `terrifi`.

Su relevancia radica en que sustituye enfoques basados en muestreo de puntos por integración exacta de áreas sobre discos y polígonos, ejecutable en CPU, y en que permite actualizaciones locales de una región (por ejemplo, tras un incendio forestal) sin recalcular el resto del planeta. Según la model card, supera a MIND+CP, GeoCLIP y SatCLIP en CoordBench y US-PolyBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de localizaciones modular con mapa de territorios y decodificadores compartidos por capa |
| Parametros totales | No disponible (checkpoints de 145 MB para TerriFi y 407 MB para TerriFi-Plus) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo geoespacial; no procesa secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las etiquetas geográficas son numéricas; no hay soporte lingüístico declarado) |
| Licencia | terrifi-weights (licencia personalizada, `license_name: terrifi-weights`) |
| Formato de pesos | safetensors (`terrifi-v1.safetensors`, `terrifi-plus-v1.safetensors`) |

Detalles adicionales de la arquitectura según la model card:

| Componente | TerriFi | TerriFi-Plus |
|---|---|---|
| Territorios | 336.742 (uniforme) | 985.730 (unos 3x más finos, ponderados hacia zonas urbanas) |
| Dimensión de salida | 1.580 | 1.580 |
| Capas | Sentinel-2 (768) + fotos MP-16 (768) + clima CHELSA (44) | Las mismas + fotos a nivel de calle de OpenStreetView-5M |
| Tipos de suelo | 48 | 48 |
| RAM en caché | ~2,1 GB | ~6,2 GB |

## Arquitectura y entrenamiento

TerriFi agrupa celdas vecinas de aproximadamente 3 km con apariencia satelital similar en territorios semánticamente coherentes. Cada territorio almacena un código corto que se decodifica mediante una pequeña red compartida, y el fichero safetensors contiene el mapa de territorios, los códigos y decodificadores de cada capa, los 48 tipos de suelo y los componentes de PCA para el pooling almacenado. Las modalidades —imágenes Sentinel-2, fotos a nivel del suelo (MP-16 u OpenStreetView-5M) y clima CHELSA— se organizan en capas separadas que pueden combinarse sin modificar las anteriores.

El modelo ofrece integración adaptativa sobre polígonos: en lugar de promediar el área de forma uniforme, `AdaptiveIntegration` aprende un peso por cada uno de los 48 tipos de suelo a partir de las etiquetas de entrenamiento para reweightar cada polígono según la tarea (por ejemplo, centrar una tarea de población en la ciudad y no en las montañas circundantes). También incorpora `AdaptiveScaleRidge`, que selecciona automáticamente la escala espacial óptima (punto, 20 km, 80 km, 320 km o su media) mediante validación cruzada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; el paper asociado es arXiv:2612.27792.

## Capacidades

- Consultas por punto, disco y polígono: cálculo de embeddings en puntos o medias exactas de área sobre discos y polígonos arbitrarios (Shapely o GeoJSON), rápidas en CPU y sin muestreo de puntos.
- Consultas multiescala: `multiscale()` devuelve representaciones para `point`, `20km`, `80km` y `320km`.
- Pooling adaptativo a la tarea: `AdaptiveScaleRidge` elige la escala espacial óptima por objetivo (regresión o clasificación) con validación cruzada.
- Integración adaptativa para polígonos: `AdaptiveIntegration` aprende pesos por tipo de suelo y genera características reweightadas para modelos tabulares o lineales.
- Capas modulares: combinación de satélite, fotos a nivel del suelo y clima sin alterar las capas previas.
- Actualizaciones locales: refresco de una región concreta cuando llegan imágenes nuevas (por ejemplo, tras un incendio) sin recalcular el resto del planeta.
- Extracción de características para modelos tabulares: `region_features()` devuelve media, desviación estándar, cuantiles y log-área (1.3241 dimensiones según la model card: 3.241).
- Modos de memoria: `cache=True` (decodificación completa al cargar) o `cache=False` (decodificación bajo demanda con menor uso de memoria).
- No dispone de capacidades de generación de texto, visión por conversación, tool calling ni razonamiento multi-paso.

## Casos de uso

- Modelado socioeconómico a escala regional: usar `AdaptiveIntegration` con polígonos censales para predecir renta o población, ponderando automáticamente los territorios urbanos frente a los rurales (la model card cita un R² de 0,387 para TerriFi-Plus en CoordBench socioeconómico).
- Clasificación de cobertura y uso del suelo: las consultas puntuales y el probe `AdaptiveScaleRidge` en modo clasificación permiten asignar tipos de suelo a coordenadas concretas sin entrenar un modelo desde cero.
- Seguros y catástrofes naturales: actualización local de Territorios tras un incendio o inundación para recalcular embeddings de una región afectada sin reindexar el planeta.
- Agricultura de precisión: extracción de características `region_features()` para polígonos de parcelas y entrenamiento de modelos tabulares de rendimiento de cultivos con pesos por tipo de suelo (áreas de cultivo).
- Análisis urbano y planificación: con TerriFi-Plus, consultas sobre polígonos municipales combinando satélite, fotos de calle y clima; selección de modalidad con `layout.columns("climate")` para aislar variables climáticas.
- Pueblos y evaluación de riesgos climáticos: consultas multiescala en 20/80/320 km para distinguir fenómemos locales de patrones climáticos regionales en puntos de monitorización.
- Sistemas de recuperación geoespacial: pipeline de embeddings de 1.580 dimensiones para búsqueda por similitud de territorios entre puntos o áreas.
- Investigación en representaciones de la Tierra: benchmark de codificadores geográficos con US-PolyBench y CoordBench, usando TerriFi como línea base frente a MIND+CP, GeoCLIP y SatCLIP.

## Benchmarks y rendimiento

La model card no publica una tabla numérica de benchmarks, salvo los siguientes datos cualitativos y cuantitativos:

| Modelo | Dataset | Resultado |
|---|---|---|
| TerriFi | CoordBench y US-PolyBench | Por delante de MIND+CP, GeoCLIP y SatCLIP |
| TerriFi-Plus | CoordBench socioeconómico (R²) | 0,387 frente a 0,336 de TerriFi (+0,05) |

No se han publicado más resultados detallados de benchmarks (MMLU, HumanEval, GSM8K y similares no aplican a un codificador geoespacial) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: las consultas por punto, disco y polígono están diseñadas para ejecutarse en CPU sin punto de muestreo; no requieren GPU.
- VRAM: no se usa VRAM por defecto. El cuello de botella es la RAM: ~2,1 GB con caché activada para TerriFi y ~6,2 GB para TerriFi-Plus; `cache=False` reduce el uso a costa de decodificar bajo demanda.
- GPU: no se especifican GPU recomendadas (A100, H100, RTX 4090, etc.). La API acepta un parámetro `device="cuda"` opcional.
- GPU de consumo: el modelo cabe en cualquier equipo con suficiente RAM por el tamaño de los checkpoints (145 MB y 407 MB), sin requisitos de GPU dedicada documentados.
- Opciones de despliegue: librería Python `terrifi` instalada desde el repositorio GitHub (`pip install git+https://github.com/mvrl/Terrifi.git`), Python 3.10+. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card solo indica que las consultas con caché activada son más rápidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TerriFi | Codificador geoespacial modular | No disponible (checkpoint 145 MB) | Embeddings de 1.580 dim; 336.742 territorios | terrifi-weights | Hugging Face MVRL/Terrifi |
| TerriFi-Plus | Codificador geoespacial modular | No disponible (checkpoint 407 MB) | Embeddings de 1.580 dim; 985.730 territorios | terrifi-weights | Hugging Face MVRL/Terrifi |
| MIND+CP | Codificador de localización | No disponible | No disponible | No disponible | No disponible en la información proporcionada |
| GeoCLIP | Codificador de localización | No disponible | No disponible | No disponible | No disponible en la información proporcionada |
| SatCLIP | Codificador de localización | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

Según la model card, TerriFi supera a MIND+CP, GeoCLIP y SatCLIP en CoordBench y US-PolyBench, pero no se detallan cifras comparativas ni características de esos modelos en la información disponible.

## Limitaciones y advertencias

- Licencia personalizada `terrifi-weights` (`license: other`): las condiciones exactas de uso comercial no están detalladas en la información disponible; es imprescindible revisar los términos antes de usar en producción.
- Cobertura geográfica definida por los 336.742 (o 985.730) territorios: las zonas sin territorios o con imágenes antiguas pueden tener menor precisión; la actualización es manual mediante refresco local.
- La resolución base es de unos 3 km por celda en TerriFi; tareas submunicipales requieren TerriFi-Plus o escalas finas no previstas.
- No es un modelo de lenguaje: no genera texto ni mantiene conversación, y no ofrece función de tool calling ni agentes.
- Los idiomas no están declarados; las características son numéricas y de imagen, por lo que no hay capacidades multilingües documentadas.
- La caché completa consume ~2,1 GB (TerriFi) y ~6,2 GB (TerriFi-Plus) de RAM; con `cache=False` la latencia aumenta por decodificación bajo demanda.
- Sesgos conocidos: no se documentan en la información disponible. Los territorios de Plus están ponderados hacia zonas urbanas, lo que puede subrepresentar áreas rurales o despobladas en tareas socioeconómicas.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero los embeddings pueden producir predicciones erróneas en regiones con datos satelitales pobres o desactualizados.
- No se publican benchmarks completos ni presupuesto computacional de entrenamiento, lo que limita la evaluación independiente.
- El código se instala desde el repositorio GitHub, no desde PyPI; se requiere control de versiones para reproducibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MVRL/Terrifi
- GitHub: https://github.com/mvrl/Terrifi
- Web con demo interactiva: https://mvrl.github.io/Terrifi/
- Paper (arXiv): https://arxiv.org/abs/2612.27792
- Dataset US-PolyBench: https://huggingface.co/datasets/MVRL/US-PolyBench
