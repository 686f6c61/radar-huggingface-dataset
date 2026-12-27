# Divi19/oroflow-3km

## Resumen

OroFlow-3km es un modelo generativo de reducción de escala (*downscaling*) meteorológica desarrollado por Divi19, publicado bajo licencia Apache-2.0 en Hugging Face. Su función es transformar predicciones globales de baja resolución (25 km, procedentes de ERA5 o ECMWF IFS) en campos meteorológicos locales de alta resolución (3 km), incorporando un mapa de montaña y costa como condicionamiento topográfico. Predice temperatura a 2 m (`T2m`), componentes del viento a 10 m (`U10`, `V10`) y reflectividad radar compuesta (`REFC`), además de generar ensamblados calibrados de 16 escenarios para cuantificar incertidumbre.

El modelo se organiza como un pipeline de dos etapas con 73,3 M de parámetros totales: una primera etapa de predicción de la media condicional con condicionamiento topográfico (`Stage1CNextUNet`, 28,4 M parámetros, 1 paso) y una segunda etapa de generación de detalle y escenarios mediante *rectified flow* residual (`Stage2EDM2RFUNet`, 44,9 M parámetros, 4 a 8 pasos ODE). Su relevancia actual radica en que ocupa un hueco práctico: es unas 9,2 veces menor que `nvidia/corrdiff-era5-hrrr` (678 M parámetros), requiere aproximadamente 2 GB de VRAM frente a 10,4 GB, y es entre 33 y 64 veces más rápido por tesela de 256×256 en una A100, lo que permite ejecutarlo en GPU de consumo o en instancias gratuitas como una T4 de Colab.

El repositorio pesa 0,3 GB e incluye ambas etapas más el fichero `residual_stats.json` con las estadísticas de normalización de residuos entre etapa 1 y etapa 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: `Stage1CNextUNet` (UNet condicional con condicionamiento topográfico) + `Stage2EDM2RFUNet` (UNet con rectified flow residual basado en EDM2) |
| Parametros totales | 73,3 M (28,4 M etapa 1 + 44,9 M etapa 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo image-to-image, opera sobre teselas de 256×256 píxeles a 3 km, equivalentes a 768 km × 768 km) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente BF16/FP16; el autor no documenta cuantizaciones GGUF o similares) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; los tags de idioma figuran como no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura combina dos redes UNet convolucionales. La etapa 1 (`Stage1CNextUNet`, 28,4 M parámetros) actúa como predictor rápido de la media condicional en un solo paso, tomando la entrada a 25 km junto con el mapa topográfico de 3 km. La etapa 2 (`Stage2EDM2RFUNet`, 44,9 M parámetros) modela el residuo respecto a la salida de la etapa 1 mediante *rectified flow* con formulación EDM2, generando detalle fino y escenarios estocásticos en 4 a 8 pasos de integración ODE (Euler o Midpoint). El pipeline completo está escrito en PyTorch puro, sin extensiones CUDA personalizadas, lo que elimina la dependencia de compilaciones como `natten` que requiere CorrDiff.

El entrenamiento se realizó sobre el dataset `Divi19/oroflow-era5-hrrr-3km`, que cubre cinco años de datos emparejados ERA5 (25 km) y HRRR (3 km). Según la model card, el modelo se entrenó sobre tres regímenes geográficos de Estados Unidos (Montañas Rocosas, costa del Golfo y Medio Oeste) y se validó en una cordillera no vista (Cascadas), donde redujo el error de temperatura un 31 % respecto a la línea base. El autor también entrenó un *baseline* de difusión controlado (`CorrDiff-EDM`) con el mismo backbone y dataset de 73,3 M de parámetros, que colapsa con 7 pasos mientras el rectified flow mantiene nitidez y calibración en 4 a 8 pasos. Se incluye inferencia teselada para cubrir toda la geografía de EE. UU. (CONUS) mediante MultiDiffusion.

## Capacidades

- Reducción de escala generativa de campos meteorológicos de 25 km a 3 km para `T2m`, `U10`, `V10` y `REFC`.
- Generación de ensamblados de incertidumbre calibrados (16 escenarios) con *spread-skill ratio* cercano a 1,00.
- Condicionamiento topográfico explícito: incorpora mapa de montaña y costa a 3 km como entrada.
- Generalización zero-shot a topografía no vista durante el entrenamiento (validada en Cascades).
- Inferencia teselada continua sobre CONUS mediante MultiDiffusion integrado.
- Generación de detalle en pocos pasos ODE (4 pasos con Euler, 8 pasos con Midpoint).
- No dispone de capacidades de lenguaje, tool calling, agentes, visión general ni audio; su dominio es exclusivamente físico-meteorológico.
- No usa etiquetas think ni modos de razonamiento textual.

## Casos de uso

- Aplicaciones meteorológicas de consumo: una app puede tomar la salida de un pronóstico global (IFS o ERA5) y producir campos locales a 3 km con resolución de montaña y costa, ejecutando la inferencia en una RTX o incluso en T4 en unos 320 ms por tesela.
- Investigación en *downscaling* atmosférico: permite comparar métodos generativos frente a difusión convencional con un presupuesto de 2 GB de VRAM, facilitando experimentos reproducibles en entornos académicos sin acceso a GPU de datacenter.
- Pronóstico de fenómenos convectivos: la predicción de `REFC` permite identificar células tormentosas y estructuras de reflectividad radar que los modelos globales suavizan, útil para sistemas de alerta temprana.
- Generación de ensamblados de incertidumbre: los 16 escenarios calibrados permiten estimar probabilidades de excedencia (por ejemplo, umbrales de temperatura o viento) en estudios de riesgo y planificación energética.
- Simulación de campos meteorológicos sobre orografía compleja: el condicionamiento topográfico y la generalización zero-shot a cordilleras no vistas lo hacen adecuado para estudios de viento en parques eólicos o de gradientes térmicos en zonas de montaña.
- Reanálisis y reconstrucción histórica: con datos ERA5 de cinco años emparejados con HRRR, se pueden generar campos de alta resolución para análisis retrospectivos de eventos meteorológicos en EE. UU.
- Prototipado en entornos con recursos limitados: al ser PyTorch puro y no requerir CUDA personalizado, se puede integrar en pipelines de CI de investigación o en demostraciones públicas alojadas en Spaces gratuitos (ZeroGPU).

## Benchmarks y rendimiento

Evaluación sobre verdad de referencia NOAA HRRRv4 de 2025 estrictamente no vista (`256×256` teselas a 3 km, `M=16` escenarios):

| Modelo | Parametros | VRAM | Velocidad / tesela | T2m RMSE in-domain | T2m CRPS in-domain | T2m RMSE Cascades | T2m CRPS Cascades | Calibracion SSR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ERA5 Bilinear (25 km) | 0 M | — | 0,5 ms (A100) | 1,72 °C | 1,31 °C | 2,41 °C | 1,84 °C | — |
| NVIDIA `corrdiff-era5-hrrr` (99 variables) | 678 M | 10,4 GB | 2.609 ms (A100) | 2,49 °C | 1,31 °C | 3,03 °C | 1,89 °C | — |
| CorrDiff-EDM (7 pasos) | 73,3 M | ~2 GB | 493 ms (T4) | 2,01 °C (colapsa) | 1,07 °C | 2,33 °C | 1,22 °C | 1,72 |
| CorrDiff-EDM (35 pasos) | 73,3 M | ~2 GB | 2.729 ms (T4) | 1,52 °C | 0,82 °C | 1,76 °C | 1,00 °C | 0,77 |
| OroFlow Stage-1 (1 paso) | 28,4 M | <1 GB | 16–29 ms (A100) | 1,27 °C | 0,98 °C | 1,75 °C | 1,35 °C | — |
| OroFlow-3km (4 pasos, Euler) | 73,3 M | ~2 GB | 41 ms (A100) / ~320 ms (T4) | 1,30 °C | 0,72 °C | 1,66 °C (−31 %) | 0,94 °C | 0,78 |
| OroFlow-3km (8 pasos, Midpoint) | 73,3 M | ~2 GB | 80 ms (A100) / ~630 ms (T4) | 1,31 °C | 0,71 °C | 1,68 °C | 0,91 °C | 0,99–1,05 |

Nota del autor: en los 12 instantes de 2025 usados para comparar directamente con `nvidia/corrdiff-era5-hrrr`, OroFlow-3km a 4 pasos obtiene 1,34 °C RMSE, 0,76 °C CRPS y 1,28 m/s de RMSE en `U10` en 40,4 ms (64 veces más rápido). La model card menciona además una tabla de "Top 24 Severe Storms (Unseen 2025)" con métricas de FSS@20dBZ y desenfoque espectral de radar, pero los valores completos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para OroFlow-3km completo (ambas etapas); menos de 1 GB para la etapa 1 en solitario.
- GPU recomendadas: A100 (41–80 ms por tesela), T4 (~320–630 ms por tesela). Compatible con RTX 4090, RTX 3090 y GPUs de consumo de gama media gracias al bajo consumo de memoria.
- Cabe en GPU de consumo y en entornos gratuitos como Colab T4; requiere menos de 3 GB de VRAM, por lo que también puede ejecutarse en GPUs de 4 GB o superiores.
- Opciones de despliegue: PyTorch puro (sin extensiones CUDA personalizadas), integrable en scripts de inferencia, pipelines ONNX o TorchScript (no documentado); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y rendimiento estimados: 41 ms por tesela de 256×256 con 4 pasos Euler en A100; ~320 ms en T4; 80 ms con 8 pasos Midpoint en A100 y ~630 ms en T4. La etapa 1 sola tarda 16–29 ms en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento T2m RMSE in-domain | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| OroFlow-3km | 73,3 M | 3 km, teselas 256×256 | 1,30 °C (4 pasos) | Apache-2.0 | Hugging Face, PyTorch puro |
| NVIDIA `corrdiff-era5-hrrr` | 678 M | 3 km, 99 variables CONUS | 2,49 °C | No disponible | Hugging Face, requiere `natten` |
| CorrDiff-EDM (baseline del autor) | 73,3 M | 3 km | 1,52 °C (35 pasos) | Apache-2.0 (probable, mismo repo) | Solo como baseline interno |
| ERA5 Bilinear | 0 M | 25 km → 3 km | 1,72 °C | N/A | Método trivial |

OroFlow-3km destaca por su relación rendimiento/coste: con 9,2 veces menos parámetros y ~5 veces menos VRAM que la alternativa empresarial de NVIDIA, obtiene un RMSE de 1,30 °C frente a 2,49 °C en el dominio de evaluación del autor, y es sensiblemente más rápido. Frente al baseline de difusión equivalente en presupuesto (CorrDiff-EDM), el rectified flow converge en 4–8 pasos sin colapsar.

## Limitaciones y advertencias

- Dominio geográfico restringido: el entrenamiento cubre tres regímenes de Estados Unidos; la generalización a otras regiones del mundo no está validada y podría degradarse.
- El modelo no genera campos de viento en niveles altos ni variables termodinámicas en altura; solo predice `T2m`, `U10`, `V10` y `REFC`, frente a las 99 variables del modelo de NVIDIA.
- Riesgo de alucinación física: como modelo generativo, puede producir estructuras convectivas o gradientes topográficos plausibles pero no observados; la calibración de ensamblados mitiga parcialmente este riesgo, pero conviene validar con observaciones.
- Limitaciones de contexto: opera sobre teselas de 256×256 píxeles a 3 km; la inferencia continua requiere MultiDiffusion y puede introducir artefactos en los bordes de tesela si no se ajusta correctamente.
- Sesgos de entrenamiento: la distribución de eventos extremos en el dataset de cinco años puede no representar eventos de periodo de retorno alto.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan condiciones adicionales ni garantías de precisión operativa.
- El modelo no incluye un módulo de asimilación de datos ni corrección física post-proceso; los usuarios deben aplicar su propio control de calidad.
- La model card no documenta la composición exacta del dataset ni el número de tokens o muestras de entrenamiento, lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Divi19/oroflow-3km
- Dataset: https://huggingface.co/datasets/Divi19/oroflow-era5-hrrr-3km
- Demo en ZeroGPU Space: https://huggingface.co/spaces/Divi19/OroFlow-3km
- Código en GitHub: https://github.com/Divi19/Oro_Flow
- Licencia: https://github.com/Divi19/Oro_Flow/blob/main/LICENSE
