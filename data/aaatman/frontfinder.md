# aaaTman/FrontFinder

## Resumen

FrontFinder es un conjunto de modelos de aprendizaje profundo implementados en Keras que detectan características meteorológicas sinópticas y mesoescalares (frentes, vaguadas y líneas secas) sobre una rejilla global de 0,25° a partir de campos de predicción numérica del tiempo. Lo desarrolla el usuario aaaTman y forma parte del proyecto ai2es/fronts, con un servicio activo en fronts.espr.ai.

El modelo principal es una red 2D UNet3+ que recibe 28 canales (o 27 en las versiones más recientes) procedentes de los datos abiertos del IFS de ECMWF: temperatura potencial equivalente, componentes u y v del viento y humedad específica en seis niveles de presión (1000, 925, 850, 700, 500 y 300 hPa), además de viento a 10 m, punto de rocío a 2 m y geopotencial de superficie. La salida es una clasificación por píxel en ocho clases (fondo, frente frío, frente cálido, frente estacionario, frente ocluido, línea seca, vaguada, vaguada tropical y línea de inestabilidad).

Su relevancia radica en que automatiza la identificación de fenómenos frontales sobre datos operativos globales, una tarea tradicionalmente manual en los centros de predicción. La licencia CC0-1.0 permite uso sin restricciones, incluido comercial. El repositorio ocupa 0,1 GB y acumula 208 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | 2D UNet3+ convolucional (Keras) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada es una rejilla espacial 721 x 1440, 0,25°) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (etiquetas y documentación); la tarea es meteorológica, no lingüística |
| Licencia | CC0-1.0 |
| Formato de pesos | Keras (`.keras`) |

## Arquitectura y entrenamiento

FrontFinder emplea una red 2D UNet3+ que procesa una entrada plana de 28 canales (v2.0.0) o 27 canales (v2.0.1 y v2.0.2) sobre la rejilla de 0,25° de los datos abiertos del IFS de ECMWF (721 x 1440 píxeles). La red incluye su propia capa de normalización (Rescaling), por lo que las entradas se proporcionan en unidades físicas. Los campos de entrada son temperatura potencial equivalente (derivada de los campos del IFS), componentes u y v del viento y humedad específica en seis niveles de presión, más viento a 10 m, punto de rocío a 2 m (solo en v2.0.0) y geopotencial de superficie (obtenido de ERA5, suministrado como archivo `.npy` estático).

El entrenamiento utiliza etiquetas de frentes procedentes de archivos XML sinópticos (2006-2025), con dilatación de 1 píxel y pooling de 25 km en la función de pérdida. La versión v2.0.2 corrige un defecto de las etiquetas antiguas (USAD), que casi no contenían frentes entre 0°E y 10°E (155 píxeles frente a 123.944 en 350-360°E para 2019 a 30-60°N). El entrenamiento aplica parada temprana tras 12 épocas sin mejora en la pérdida de validación. No se especifica el número de tokens ni si hubo RLHF/DPO, al tratarse de una tarea de segmentación y no de modelado de lenguaje.

## Capacidades

- Segmentación semántica por píxel de ocho clases meteorológicas: fondo, frente frío, frente cálido, frente estacionario, frente ocluido, línea seca, vaguada, vaguada tropical y línea de inestabilidad (esta última no se usa en el producto servido).
- Detección de frentes y vaguadas sobre rejilla global de 0,25° a partir de campos de PNT.
- Procesamiento de dominios grandes mediante parches solapados con blending.
- Integración con datos operativos del IFS de ECMWF en tiempo real.
- Normalización interna de entradas en unidades físicas.
- No dispone de capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso; es un modelo de visión por computador aplicado a campos meteorológicos.

## Casos de uso

- Predicción operativa de frentes: el modelo clasifica cada píxel de la rejilla global 0,25° en tipos de frente, permitiendo generar automáticamente mapas frontales a partir de los campos del IFS sin intervención manual.
- Verificación y post-proceso de modelos numéricos: comparar los frentes detectados por el modelo con análisis sinópticos de referencia para evaluar la coherencia de la predicción.
- Alimentación de pipelines GeoZarr: la salida por píxel se sirve como producto geoespacial (fronts.espr.ai), integrándose en visores y sistemas de alerta.
- Investigación climática y climatológica: aplicar el modelo a reanálisis o archivos históricos para construir series temporales de frecuencia y localización de frentes.
- Detección de líneas secas y vaguadas tropicales: útil en regiones como el oeste de África o el sur de Asia, donde estos fenómenos condicionan la convección y las precipitaciones.
- Sistemas de alerta temprana: la identificación automática de frentes fríos y ocluidos permite activar avisos de cambio brusco de tiempo con antelación.
- Análisis de rejillas de alta resolución: al procesar dominios grandes por parches solapados con blending, puede aplicarse a recortes regionales de interés sin perder coherencia en los bordes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que v2.0.2 no tiene puntuaciones de evaluación publicadas y que, hasta que se publiquen, no debe asumirse que supere a v2.0.1. Se menciona que, evaluado frente a las etiquetas antiguas y nuevas en 2019, v2.0.1 cambia como máximo 0,004 de CSI para cada tipo de frente, por lo que la corrección de etiquetas apenas altera las puntuaciones de dominio completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, pero no se detalla el tamaño de los pesos ni el consumo de memoria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `keras.saving.load_model`; el pipeline de servicio (tiling, ingesta del IFS, variables derivadas y salida GeoZarr) se describe en fronts.espr.ai. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de detección automática de frentes en la información disponible.

## Limitaciones y advertencias

- v2.0.2 carece de puntuaciones de evaluación publicadas; no debe asumirse que mejore a v2.0.1 hasta que se publiquen.
- La clase "línea de inestabilidad" está presente en el entrenamiento pero no se utiliza en el producto servido.
- v2.0.0 requiere el campo de punto de rocío a 2 m; v2.0.1 y v2.0.2 lo eliminan, por lo que hay que ajustar la pila de entrada (28 frente a 27 canales) según la versión.
- El geopotencial de superficie no forma parte del flujo en tiempo real del IFS; debe suministrarse el archivo estático `geopotential_at_surface_era5_0p25deg.npy` (float32, forma 721 x 1440, latitud 90 a -90, longitud 0 a 359,75).
- Las etiquetas antiguas (USAD) perdían casi todos los frentes entre 0°E y 10°E; solo v2.0.2 corrige este problema.
- La licencia CC0-1.0 no impone restricciones de uso comercial, pero se solicita atribuir ERA5 y los datos abiertos de ECMWF.
- Riesgo de sesgo y alucinación: no disponible; al ser un modelo de segmentación, el riesgo se traduce en falsos positivos o negativos en la detección de frentes, no en texto generado.
- Limitaciones de idioma: no aplica; el modelo opera sobre campos numéricos, no sobre texto.

## Enlaces

- Hugging Face: https://huggingface.co/aaaTman/FrontFinder
- Archivo v2.0.2: https://huggingface.co/aaaTman/FrontFinder/resolve/v2.0.2/v2.0.2.keras
- Código: https://github.com/ai2es/fronts (release v2.0.2)
- Servicio: https://fronts.espr.ai
