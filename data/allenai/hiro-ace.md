# allenai/HiRO-ACE

## Resumen

HiRO-ACE es un framework de downscaling climático desarrollado por el Allen Institute for AI (Ai2) que combina dos modelos complementarios: ACE2S, un emulador atmosférico estocástico que opera a 100 km de resolución, y HiRO, un modelo de difusión que genera campos de precipitación superficial a 3 km de resolución. El sistema permite simular décadas de clima con alta resolución espacial de forma eficiente, un problema computacionalmente prohibitivo con modelos climáticos tradicionales.

ACE2S es un emulador generativo de la variabilidad atmosférica basado en la familia ACE (Ai2 Climate Emulator), entrenado sobre datos de ERA5 y ajustado con la simulación X-SHiELD. HiRO es un modelo de difusión que aprende la distribución de precipitación a 3 km a partir de entradas de 100 km, reproduciendo la distribución de X-SHiELD hasta el percentil 99,99. Ambos checkpoints se distribuyen conjuntamente en este repositorio de 9,1 GB bajo licencia Apache 2.0.

La relevancia del modelo reside en su capacidad de generar campos de precipitación de alta resolución de forma estocástica, lo que permite la generación de ensembles de variabilidad a pequeña escala sin necesidad de ejecutar simulaciones climáticas de alta resolución. El paper asociado (arXiv:2512.18224) documenta la metodología y los resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACE2S: emulador atmosférico estocástico; HiRO: modelo de difusión para downscaling |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (resolución temporal de 6 horas por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de datos climáticos, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 9,1 GB con checkpoints y datos de forzamiento) |

## Arquitectura y entrenamiento

ACE2S es un emulador atmosférico de la familia ACE que simula la variabilidad atmosférica desde escalas de días hasta siglos. Respecto a versiones anteriores, incorpora un procedimiento de entrenamiento actualizado y capacidad de generar predicciones estocásticas. Conserva exactamente la masa global de aire seco y humedad. Se preentrenó sobre ERA5 mediante el pipeline de `scripts/era5` y se ajustó finamente sobre la simulación X-SHiELD (9 años, 2014-2022) del bucket `allenai/ai2cm-xshield`.

HiRO es un modelo de difusión que genera campos de precipitación superficial a 3 km a partir de entradas de 100 km, con promediado cada 6 horas. Se entrenó sobre datos de downscaling de X-SHiELD (2013-2023) con pares de entrada de 100 km y objetivos de 3 km, usando parches de 16x16 a 1 grado. El entrenamiento se realizó con la librería `fme` v2026.10.0. Las configuraciones de entrenamiento y de las figuras del paper están disponibles en la carpeta `configs/` del repositorio.

## Capacidades

- Generación estocástica de campos de precipitación superficial a 3 km de resolución a partir de entradas de 100 km.
- Emulación de variabilidad atmosférica a escalas de días a siglos (ACE2S).
- Predicciones estocásticas que permiten generar ensembles de variabilidad a pequeña escala.
- Conservación exacta de la masa global de aire seco y humedad.
- Downscaling global o regional configurable mediante archivos YAML.
- Reproducción de la distribución de precipitación de X-SHiELD hasta el percentil 99,99.
- Recuperación de características de precipitación relacionadas con la topografía.
- Promediado temporal de 6 horas en las salidas de precipitación.

## Casos de uso

- Generación de ensembles climáticos: HiRO permite generar múltiples realizaciones estocásticas de campos de precipitación a 3 km para un mismo período, lo que facilita el análisis de incertidumbre en estudios de variabilidad climática a pequeña escala.
- Estudios de precipitación extrema: al reproducir la distribución de X-SHiELD hasta el percentil 99,99, el modelo es adecuado para analizar eventos de precipitación intensa en regiones específicas sin ejecutar simulaciones de alta resolución.
- Downscaling regional de simulaciones globales: partiendo de salidas de ACE2S a 100 km, se pueden generar campos de precipitación a 3 km sobre regiones arbitrarias del globo (dentro de 66S-70N) configurando el archivo YAML de downscaling.
- Análisis de precipitación orográfica: HiRO recupera las características de la precipitación media relacionadas con la topografía, lo que lo hace útil para estudios de precipitación en regiones montañosas.
- Simulación climática de décadas: ACE2S puede ejecutar simulaciones de décadas de clima simulado, y HiRO permite añadir detalle espacial a las salidas de precipitación de forma eficiente.
- Investigación en emuladores climáticos: el repositorio incluye configuraciones de entrenamiento y datos de forzamiento, lo que permite reproducir los resultados del paper y experimentar con variantes del pipeline.
- Generación de datos sintéticos de precipitación para entrenamiento de modelos posteriores: los campos de 3 km generados pueden servir como datos de entrenamiento para modelos de downscaling estadístico o de impacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se ejecuta mediante la librería `fme` v2026.10.0 (`pip install fme==2026.10.0`) y el script `run-hiro-ace.sh`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiRO-ACE | Emulador + difusión | 100 km a 3 km | 6 horas | Apache 2.0 | Hugging Face (allenai/HiRO-ACE) |
| ACE2-ERA5 | Emulador atmosférico | 100 km | no disponible | no disponible | Colección ACE en Hugging Face |
| Modelos climáticos tradicionales (p. ej. X-SHiELD) | Simulación física | 3 km | variable | no disponible | no disponible |

La comparativa se limita a los modelos de la familia ACE referenciados en la model card; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- ACE2S se entrenó solo con 9 años de X-SHiELD (2014-2022), por lo que no se espera que generalice fuera de las condiciones de forzamiento usadas en entrenamiento (SST y CO2 pasados o futuros).
- ACE2S puede no producir muestras estadísticamente independientes y representativas del modelo base X-SHiELD en ejecuciones significativamente más largas que 9 años.
- ACE2S no es adecuado para predicción meteorológica: no se entrenó con datos de reanálisis, solo con salida de modelo climático.
- ACE2S no se probó con el mismo rigor que ACE2-ERA5 (por ejemplo, no hay conclusiones sobre variabilidad estratosférica).
- ACE2S sobreestima la generación de ciclones tropicales respecto a X-SHiELD.
- Algunos aspectos de las metodologías de preentrenamiento y ajuste fino no tienen ablaciones, y podrían cambiar significativamente en versiones futuras.
- HiRO no se espera que generalice a climas fuera del conjunto de entrenamiento de 10 años.
- HiRO solo produce características de precipitación representativas de X-SHiELD, no de observaciones.
- HiRO puede no producir características de precipitación físicamente consistentes; los regímenes convectivo, estratiforme y orográfico no se analizaron por separado.
- HiRO no tiende a producir la convección aislada más intensa sobre océanos tropicales de X-SHiLD (percentil 99,9999).
- HiRO no se entrenó ni probó fuera de 66S-70N y no puede ejecutarse fuera de 88S-88N.
- Las regiones de downscaling mayores que el parche de 16x16 a 1 grado usado en entrenamiento presentarán discontinuidades en solapamientos de 0 o artefactos de mezcla en solapamientos mayores que 0.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos completos en el repositorio.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/allenai/HiRO-ACE)
- [Paper (arXiv:2512.18224)](https://arxiv.org/pdf/2512.18224)
- [Código (GitHub, v2026.10.0)](https://github.com/ai2cm/ace/tree/v2026.10.0)
- [Documentación](https://ai2-climate-emulator.readthedocs.io/en/stable/)
- [Colección de modelos ACE](https://huggingface.co/collections/allenai/ace-67327d822f0f0d8e0e5e6ca4)
- [Documentación de downscaling](https://ai2-climate-emulator.readthedocs.io/en/latest/downscaling_inference.html)
- [Bucket de datos X-SHiELD](https://huggingface.co/buckets/allenai/ai2cm-xshield)
