# build4me2/fcn3-nepal-final-residual-v0

## Resumen

El modelo `build4me2/fcn3-nepal-final-residual-v0` es un adaptador residual de corrección de predicciones meteorológicas desarrollado por el usuario build4me2. No es un modelo de lenguaje, sino una red neuronal convolucional de tipo U-Net condicionada por elevación (`ElevCondResidualUNet`, 167.843 parámetros) que se aplica sobre las salidas del modelo global de predicción meteorológica NVIDIA FourCastNet 3 (FCN3). Su función es reducir el error de temperatura a 2 m (t2m) y de las componentes del viento a 10 m (u10, v10) en un dominio centrado en Nepal.

El ámbito geográfico está estrictamente limitado al rectángulo 26–31°N, 80–89°E, que cubre Nepal y el Himalaya central adyacente. El autor no reclama habilidad predictiva fuera de esa caja ni para la cordillera del Himalaya en su conjunto. El adaptador se entrena sobre reanálisis ERA5 y se evalúa contra ERA5, no contra observaciones de estaciones.

Es relevante como ejemplo de posprocesado regional sobre modelos meteorológicos de aprendizaje automático de escala global: el backbone FCN3 permanece congelado y solo se entrena una red pequeña de corrección, lo que reduce drásticamente el coste computacional del ajuste fino. La versión publicada es una release de investigación (FINAL v0) bajo licencia Apache-2.0, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `ElevCondResidualUNet` (U-Net residual condicionada por elevación), canales de entrada 5, canales de salida 3, base 16, profundidad 3, `cond_dim` 2, dropout 0,2 |
| Parámetros totales | 167.843 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo meteorológico, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos en PyTorch, `best_residual.pt`) |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 (pesos residuales, configuración, resultados y model card); FCN3 y ERA5 bajo sus propias licencias |
| Formato de pesos | PyTorch (`.pt`, fichero `best_residual.pt`, md5 `586ab17b843757bb84e66e2e3af8dc01`) |
| Modelo base | nvidia/fourcastnet3 (congelado, no incluido ni modificado) |
| Dominio geográfico | 26–31°N, 80–89°E (Nepal y Himalaya central) |
| Variables corregidas | t2m (K), u10 y v10 (m/s) |
| Plazos de predicción evaluados | +24, +72 y +120 h |
| Resolución de salida | 0,25° (rejilla de 21×37) |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

La arquitectura es una U-Net residual pequeña condicionada por elevación. Recibe cinco canales de entrada: `[t2m, u10m, v10m, elev_norm, lead_norm]`, donde `lead_norm = (h - 24) / 96` codifica el plazo de predicción. La corrección se aplica de forma aditiva sobre la predicción cruda de FCN3: `corrected = raw + adapter(x)`. El backbone FCN3 está completamente congelado; no se trata de LoRA ni de un ajuste fino del backbone, sino de un adaptador separado que corrige conjuntamente las tres variables.

El entrenamiento usa ERA5 del Copernicus Climate Data Store recortado al dominio, con particiones disjuntas por año: entrenamiento 1980–2019 (320 condiciones iniciales, 1.920 muestras), validación 2020–2021 (64 condiciones iniciales, 192 muestras) y test 2022–2025 (64 condiciones iniciales, 192 muestras). La función de pérdida es un MSE residual multi-plazo ponderado por elevación, con pesos de plazo 1,0 / 1,0 / 2,0 para +24 / +72 / +120 h y pesos de canal de 1,5 / 1,5 / 1,5. La selección de checkpoint se hace por la mejor puntuación media de validación entre plazos, sujeta a una condición de gating (el texto de la model card se interrumpe en ese punto y no detalla el criterio completo).

## Capacidades

- Corrección determinista de temperatura a 2 m (t2m) sobre predicciones de FCN3 en el dominio 26–31°N, 80–89°E.
- Corrección conjunta de las componentes del viento a 10 m (u10 y v10).
- Condicionamiento por elevación del terreno, relevante en relieve complejo.
- Condicionamiento por plazo de predicción, con soporte entrenado y evaluado en +24, +72 y +120 h.
- Generación de salida NetCDF con pares `t2m_raw`/`t2m_corrected`, `u10m_raw`/`u10m_corrected`, `v10m_raw`/`v10m_corrected` y campo `elevation`.
- Integración con el loader oficial Earth2Studio para descargar FCN3 y con el Zarr público ARCO ERA5 en Google Cloud para la condición inicial.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No cubre precipitación ni ninguna variable distinta de t2m, u10 y v10.

## Casos de uso

- Investigación en posprocesado regional de predicciones meteorológicas de aprendizaje automático: aplicar el adaptador sobre rollouts de FCN3 y comparar el error frente a ERA5 en los plazos +24, +72 y +120 h para estudiar si una red residual pequeña captura sesgos orográficos sistemáticos.
- Estudio de sesgos por elevación en modelos globales: al condicionar por `elev_norm`, el adaptador permite analizar cómo varía la corrección aplicada en valles frente a crestas dentro del dominio nepalí.
- Prototipado de pipelines de corrección post-hoc: el runner de una sola orden (release v0.1.1) descarga FCN3, obtiene la condición inicial de ARCO ERA5, ejecuta el backbone, recorta el dominio y aplica el adaptador, lo que sirve como plantilla reproducible para otros dominios regionales.
- Evaluación metodológica de adaptadores residuales frente a ajustes finos completos: al mantener FCN3 congelado y entrenar solo 167.843 parámetros, es un caso de referencia para comparar coste y ganancia de distintas estrategias de adaptación.
- Docencia y experimentación en meteorología con aprendizaje automático: el tamaño reducido del adaptador y la disponibilidad de código permiten reproducir el flujo completo en entornos de investigación con GPU de suficiente memoria.
- Análisis de sensibilidad a la versión de dependencias: la model card documenta que la versión de `torch-harmonics` cambia la trayectoria de FCN3, por lo que el adaptador sirve para estudiar la reproducibilidad de pipelines meteorológicos ante cambios de build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona ficheros de resultados en el repositorio y una selección de checkpoint por puntuación de validación, pero no incluye cifras numéricas de error (RMSE, MAE u otras) ni comparaciones cuantitativas con FCN3 sin corregir u otros modelos. Tampoco se presentan puntuaciones WeatherBench-2; el autor indica explícitamente que los resultados no son puntuaciones de ese benchmark global.

## Requisitos de hardware

- El adaptador en sí es mínimo (167.843 parámetros), pero requiere ejecutar FCN3 completo para producir la predicción cruda que se corrige.
- FCN3 alcanzó un pico de asignación de memoria CUDA de aproximadamente 49 GiB para un rollout de 120 h en una DGX Spark (GB10), según la model card.
- Una GPU de 16 GB, como una T4 de Colab, no es suficiente en esa configuración.
- GPU recomendadas: no se especifican modelos concretos más allá de la DGX Spark (GB10) usada como referencia; por el pico de memoria indicado, se requiere hardware de clase数据中心 con al menos ~48 GiB de VRAM disponible para el rollout completo.
- Opciones de despliegue: ejecución mediante el paquete `fcn3-himalayas` (release v0.1.1) y el loader oficial Earth2Studio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Requisito de build: es necesario recompilar `torch-harmonics` desde un commit fijado (`a632ca748a12bd9f74dbc1e00653317810991f74`) con su extensión CUDA y `nvcc` en el PATH; la versión 0.8.0 de PyPI produce una trayectoria distinta de FCN3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Dominio | Variables | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| build4me2/fcn3-nepal-final-residual-v0 | Adaptador residual U-Net sobre FCN3 | 167.843 | 26–31°N, 80–89°E | t2m, u10, v10 | Apache-2.0 | Hugging Face, 0 descargas |
| nvidia/fourcastnet3 | Modelo global de predicción meteorológica | no disponible en la información proporcionada | Global | Múltiples variables atmosféricas | no disponible en la información proporcionada | Hugging Face (modelo base) |
| Modelos de downscaling tipo CorrDiff | Difusión para downscaling | no disponible | Regional | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible: la model card no ofrece cifras de error ni referencias a otros adaptadores regionales. El propio autor aclara que este release no es un modelo de difusión ni de downscaling estilo CorrDiff.

## Limitaciones y advertencias

- La verdad de referencia es ERA5, no observaciones de estaciones; no se ha realizado verificación con estaciones ni con IMDAA. ERA5 tiene sesgos conocidos en terreno complejo y el modelo los hereda.
- Muestra de evaluación pequeña: 64 condiciones iniciales de validación y 64 de test.
- Los resultados no son puntuaciones WeatherBench-2 y no implican nada sobre habilidad global.
- Cobertura estrictamente limitada a 26–31°N, 80–89°E; sin habilidad reclamada para el Himalaya occidental, Karakoram, Hindu Kush, Himalaya oriental, meseta tibetana ni el sur de Asia en conjunto.
- Uso operativo, avisos meteorológicos y decisiones críticas para la seguridad quedan explícitamente fuera de alcance.
- No cubre precipitación ni variables distintas de t2m, u10 y v10.
- No cubre predicción de peligros como colapsos glaciares o inundaciones por desbordamiento de lagos glaciares (GLOF).
- Solo se han evaluado los plazos +24, +72 y +120 h; otros plazos quedan fuera de alcance.
- La corrección es determinista; no se evalúan propiedades de conjunto ni probabilísticas de las predicciones corregidas.
- Restricciones de licencia: los pesos residuales son Apache-2.0, pero FCN3 y ERA5 mantienen sus propias licencias y términos de uso, que deben respetarse por separado.
- El autor recomienda validar contra observaciones independientes antes de cualquier uso downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/build4me2/fcn3-nepal-final-residual-v0
- Modelo base NVIDIA FourCastNet 3: https://huggingface.co/nvidia/fourcastnet3
- Código y documentación: https://github.com/build4me2/FourcastNet3-Himalayas-Fine-Tuning
- Release v0.1.1 del runner: https://github.com/build4me2/FourcastNet3-Himalayas-Fine-Tuning/releases/tag/v0.1.1
- Repositorio torch-harmonics (commit fijado): https://github.com/NVIDIA/torch-harmonics
- Paper referenciado en los tags (arXiv:2507.12144): https://arxiv.org/abs/2507.12144
