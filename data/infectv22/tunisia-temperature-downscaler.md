# InfectV22/tunisia-temperature-downscaler

## Resumen

El modelo `InfectV22/tunisia-temperature-downscaler` es un downscaler probabilístico de temperatura a 2 m desarrollado por el usuario InfectV22. Su función es afinar campos de temperatura de baja resolución procedentes de modelos meteorológicos globales (rejilla de 0,25°, aproximadamente 28 km) hasta la rejilla de alta resolución de Copernicus CERRA de 5,5 km sobre Túnez. Emplea una arquitectura U-Net probabilística de múltiples escalas con unos 2,15 millones de parámetros y se entrena con una función de pérdida CRPS (*Continuous Ranked Probability Score*) calculada únicamente sobre celdas terrestres.

La relevancia del modelo reside en su enfoque de entrenamiento: se entrena exclusivamente con pares de reanálisis histórico (ERA5 a 0,25° como entrada y CERRA a 5,5 km como objetivo, período 2014-2019) y nunca ve pronósticos numéricos ni pronósticos generados por IA durante el entrenamiento. Esto permite aplicarlo de forma *zero-shot* a cualquier modelo de pronóstico de baja resolución en el momento de la inferencia, como los ensembles IFS-ENS o AIFS-ENS del ECMWF. La región cubierta es Túnez (32,0°N-38,0°N, 7,5°E-11,8°E), con una rejilla fina de 127 × 77 celdas.

El modelo está publicado en Hugging Face bajo licencia mixta (*mixed-see-card*) y el repositorio no contiene pesos visibles (tamaño de 0,0 GB). La model card documenta resultados de validación en el año 2020 y verificación contra 17 estaciones meteorológicas tunecinas de la red WMO/INM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net probabilística de múltiples escalas (image-to-image) |
| Parametros totales | ~2,15 millones (`base_channels=32`, `depth=3`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo espacial, no de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | mixta, ver LICENSE (`license_name: mixed-see-card`) |
| Formato de pesos | `model.pt` (PyTorch) |
| Region | Túnez (32,0°N-38,0°N, 7,5°E-11,8°E), rejilla 127 × 77 |
| Resolucion de entrada | 0,25° (~28 km) |
| Resolucion de salida | 5,5 km (rejilla CERRA Lambert) |
| Canales de entrada | 11 canales físicos y espaciotemporales + 2 canales de ruido multiescala (`coarse_factor=[8, 16]`) |
| Funcion de perdida | CRPS justa sobre tierra (`land_only=True`, 4 miembros de entrenamiento / 8 de evaluación) |
| Datos de entrenamiento | ERA5 0,25° -> CERRA 5,5 km, 2014-2019 (8.764 pasos de 6 horas) |
| Validacion | Año 2020 retenido (1.464 pasos) |
| Libreria | PyTorch |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

La arquitectura es una U-Net probabilística de múltiples escalas con aproximadamente 2,15 millones de parámetros, configurada con `base_channels=32` y `depth=3`. Recibe 11 canales de entrada de naturaleza física y espaciotemporal (temperatura a 2 m interpolada bilinealmente, orografía fina a 5,5 km y diferencia de elevación respecto a la superficie gruesa, máscara tierra-mar fina, entre otros) más 2 canales de ruido multiescala con factores de engrosamiento 8 y 16. Esta inyección de ruido en múltiples escalas es lo que permite generar ensembles estocásticos en lugar de una única predicción determinista.

El entrenamiento se realizó exclusivamente sobre pares de reanálisis ERA5 (0,25°) y CERRA (5,5 km) para el período 2014-2019, con 8.764 pasos temporales de 6 horas. La función de pérdida es CRPS calculada únicamente sobre celdas terrestres, con 4 miembros durante el entrenamiento y 8 en la evaluación. La validación se realizó sobre el año 2020 completo (1.464 pasos), con datos nunca vistos durante el entrenamiento. Una innovación destacable es que el modelo nunca ve pronósticos numéricos ni pronósticos de IA durante el entrenamiento, lo que le permite aplicarse de forma *zero-shot* a ensembles como IFS-ENS o AIFS-ENS en inferencia. Las estadísticas de normalización del período de entrenamiento (2014-2019) están incluidas dentro del propio archivo `model.pt`.

## Capacidades

- Downscaling probabilístico de temperatura a 2 m desde 0,25° (~28 km) hasta 5,5 km sobre Túnez.
- Generación de ensembles estocásticos: cada miembro preserva varianza de escala fina en costas y topografía, a diferencia de la regresión MSE determinista que tiende a suavizar.
- Aplicación *zero-shot* a cualquier modelo de pronóstico de baja resolución (IFS-ENS, AIFS-ENS, GEFS) sin reentrenamiento.
- Producción de hasta 40 miembros de ensemble en rejilla fina (10 miembros gruesos × 4 realizaciones estocásticas).
- Verificación integrada contra estaciones WMO/INM tunecinas mediante la aplicación de demostración asociada.
- Capacidad de resolución espacial efectiva: reduce la longitud de onda efectiva de 227,5 km a 13,8 km (16,5× más fina).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente geoespacial y numérico.

## Casos de uso

- Predicción meteorológica operativa regional en Túnez: el modelo permite afinar pronósticos de ensemble del ECMWF (IFS-ENS o AIFS-ENS) de 10 días a 5,5 km, reduciendo el RMSE de 2,18 K a 1,69 K y el CRPS de 1,53 K a 0,95 K frente a CERRA.
- Gestión de olas de calor: con una tasa de detección de calor extremo (>35 °C) que sube del 68,2% al 75,0% y un error de Brier reducido un 25%, es adecuado para sistemas de alerta temprana sanitaria.
- Agricultura de precisión: la mejora del 31,1% en CRPS en zonas de 500-1000 m de altitud permite planificar riego y proteger cultivos en la Dorsale tunecina, donde la interpolación bilineal falla por la topografía.
- Verificación y calibración de ensembles: la aplicación de demostración incluye verificación contra 17 estaciones WMO/INM y espectros de potencia espaciales, útil para evaluar la calidad de pronósticos operativos.
- Investigación climática regional: el modelo sirve como componente de *downscaling* estadístico para estudios de impacto en resolución fina sobre el norte de África.
- Energía renovable: la mejora en la representación de la variabilidad espacial de temperatura en zonas costeras e interiores puede alimentar modelos de demanda eléctrica y de rendimiento de paneles solares.
- Docencia y prototipado: con solo 2,15 millones de parámetros y pesos en un único `model.pt`, es ligero para experimentación en entornos académicos con recursos limitados.

## Benchmarks y rendimiento

Validación sobre el año 2020 retenido (1.464 pasos, 9.290.544 pares píxel-tiempo sobre tierra):

| Subconjunto | RMSE interpolación bilineal (K) | RMSE U-Net CRPS (K) | CRPS interpolación (K) | CRPS U-Net (K) | SSR |
|---|---|---|---|---|---|
| Toda la tierra | 1,383 | 0,932 (-32,6%) | 1,046 | 0,475 (-54,6%) | 0,860 |
| Tierras bajas (0-200 m) | 1,310 | 0,927 (-29,2%) | 0,970 | 0,470 (-51,5%) | 0,863 |
| Colinas (200-500 m) | 1,377 | 0,941 (-31,7%) | 1,057 | 0,482 (-54,4%) | 0,847 |
| Altiplanos (500-1000 m) | 1,554 | 0,934 (-39,9%) | 1,212 | 0,478 (-60,6%) | 0,865 |
| Montañas de la Dorsale (1000-1500 m) | 1,731 | 0,933 (-46,1%) | 1,403 | 0,477 (-66,0%) | 0,899 |

El RMSE diurno se mantiene estable en todas las horas sinópticas (00 UTC: 0,920 K; 06 UTC: 0,946 K; 12 UTC: 0,910 K; 18 UTC: 0,952 K).

Inferencia de pronóstico a 10 días con IFS-ENS *zero-shot*:

| Métrica | Antes | Después | Mejora |
|---|---|---|---|
| RMSE vs CERRA | 2,18 K | 1,69 K | -22,5% |
| CRPS vs CERRA | 1,53 K | 0,95 K | -37,9% |
| CRPS vs 17 estaciones | 1,173 K | 1,028 K | -12,4% |
| RMSE vs 17 estaciones | 1,856 K | 1,803 K | -2,8% |
| Sesgo frío | -0,868 K | -0,693 K | reducido |
| SSR (estaciones) | 0,465 | 0,644 | mejorado |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con ~2,15 millones de parámetros en precisión completa (fp32), los pesos ocupan aproximadamente 8,6 MB; la memoria dominante será la de los tensores de activación de la U-Net sobre la rejilla 127 × 77, del orden de decenas de MB.
- GPU recomendadas: cualquier GPU moderna es suficiente. Una NVIDIA RTX 4090, A100 o H100 están sobredimensionadas para este modelo; una GPU de gama media o incluso una GTX 1650 bastan.
- Cabe en cualquier GPU de consumo e incluso es viable en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (pesos en `model.pt`), exportación a TorchScript u ONNX para producción. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. La aplicación de demostración en Hugging Face Spaces sugiere inferencia interactiva viable.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de downscaling probabilístico de temperatura para Túnez en la documentación proporcionada. Como referencia metodológica, el modelo se compara internamente contra la interpolación bilineal (línea base), frente a la cual mejora el RMSE un 32,6% y el CRPS un 54,6% en toda la tierra. No se han publicado comparaciones con otros downscalers neuronales (por ejemplo, variantes de U-Net deterministas o modelos de difusión) en la información disponible.

## Limitaciones y advertencias

- Cobertura geográfica restringida exclusivamente a Túnez (32,0°N-38,0°N, 7,5°E-11,8°E); no es aplicable a otras regiones sin reentrenamiento.
- Entrenado solo con pares ERA5-CERRA de 2014-2019; puede degradarse ante regímenes climáticos no representados en ese período.
- La validación *zero-shot* se documenta con IFS-ENS; el comportamiento con otros ensembles (GEFS, AIFS-ENS) se menciona pero los resultados cuantitativos detallados corresponden a IFS-ENS.
- Sesgo frío residual de -0,693 K frente a estaciones, aunque reducido respecto a la interpolación.
- El repositorio tiene 0,0 GB y no se confirma la disponibilidad efectiva de los pesos `model.pt`; verificar antes de usar en producción.
- Licencia mixta (*mixed-see-card*) con archivo LICENSE no incluido en el texto de la model card: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generar estructuras espaciales plausibles no observadas en los miembros estocásticos; el SSR de 0,860 en validación indica una dispersión ligeramente insuficiente (infradispersión).
- No es un modelo de lenguaje: no soporta texto, código, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InfectV22/tunisia-temperature-downscaler
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/InfectV22/tunisia-downscaling-demo
- Aplicación completa (fullscreen): https://infectv22-tunisia-downscaling-demo.static.hf.space
- Copernicus CERRA (rejilla de referencia): no disponible en la información proporcionada
- ERA5 (reanálisis de entrada): no disponible en la información proporcionada
- ECMWF IFS-ENS / AIFS-ENS: no disponible en la información proporcionada
- NOAA Integrated Surface Database (ISD): no disponible en la información proporcionada
