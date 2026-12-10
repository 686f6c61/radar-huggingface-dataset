# allenai/HiRO-ACE

## Resumen

HiRO-ACE es un paquete de modelos desarrollado por el Allen Institute for AI (Ai2) que combina un emulador climatico (ACE2S) con un modelo de downscaling por difusion (HiRO) para generar campos de precipitacion superficial a resolucion de 3 km a partir de entradas de 100 km. El sistema permite simular decadas de clima con alta resolucion espacial en regiones arbitrarias del globo, algo computacionalmente inviable con modelos climaticos tradicionales. ACE2S es un emulador estocastico de la variabilidad atmosferica que reproduce la salida del modelo X-SHiELD, mientras que HiRO es un modelo de difusion que aprende la distribucion de precipitacion de alta resolucion condicionada a los campos de baja resolucion.

La relevancia del modelo radica en su capacidad para generar ensembles de precipitacion a escala de 3 km de forma rapida y estocastica, reproduciendo la distribucion de X-SHiELD hasta el percentil 99,99 y recuperando caracteristicas de precipitacion ligadas a la orografia. El repositorio ocupa 9,1 GB y se distribuye bajo licencia Apache 2.0. El modelo esta pensado exclusivamente para investigacion climatica, no para prediccion meteorologica operativa, y su generalizacion esta limitada a las condiciones de forzamiento del periodo de entrenamiento.

La ficha se basa unicamente en la model card y los metadatos disponibles; no se han publicado resultados de benchmarks numericos en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Emulador climatico (ACE2S) + modelo de difusion para downscaling (HiRO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre campos climaticos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 9,1 GB compatible con la libreria `fme`) |

## Arquitectura y entrenamiento

ACE2S es un emulador estocastico de la variabilidad atmosferica disenado para simular el modelo X-SHiELD a resolucion de 100 km. Se preentrena con ERA5 mediante el pipeline de `scripts/era5` y se ajusta finamente con 9 anos de salida de X-SHiELD (2014-2022), usando el dataset `xshield/2025-09-16-X-SHIELD-AMIP-1deg-8layer-11yr.zarr`. Respecto a ACE2 deterministico, incorpora un procedimiento de entrenamiento actualizado que permite predicciones estocasticas y mejora la variabilidad de pequena escala, especialmente en precipitacion superficial, con conservacion exacta de la masa de aire seco y humedad globales.

HiRO es un modelo de difusion que genera campos de precipitacion a 3 km a partir de entradas de 100 km. Se entrena con pares de datos de X-SHiELD (`100km.zarr` como entrada y `3km.zarr` como objetivo) para el periodo 2013-2023, con estadisticas de normalizacion en `stats/`. El downscaling opera por parches de 16x16 grados (1 grado) y es estocastico, lo que facilita la generacion de ensembles de variabilidad de pequena escala. La integracion entre ambos modelos se realiza mediante configuraciones YAML de inferencia (`ace2s_inference_config_global.yaml`, `hiro_downscaling_ace2s_pnw_output.yaml` y `hiro_downscaling_ace2s_global_output.yaml`) y el script `run-hiro-ace.sh`.

## Capacidades

- Generacion de campos de precipitacion superficial a resolucion de 3 km a partir de entradas de 100 km.
- Emulacion climatica estocastica de la variabilidad atmosferica desde escalas de dias hasta siglos.
- Downscaling global o regional configurable por region y periodo temporal.
- Generacion de ensembles mediante muestreo estocastico del modelo de difusion.
- Conservacion exacta de la masa de aire seco y humedad globales en ACE2S.
- Reproduccion de la distribucion de precipitacion de X-SHiELD hasta el percentil 99,99.
- Recuperacion de caracteristicas de precipitacion dependientes de la topografia.
- No soporta tool calling, agentes ni capacidades multilingues (no es un modelo linguistico).

## Casos de uso

- Estudios de impacto climatico regional: HiRO-ACE permite generar series de precipitacion a 3 km durante decadas sobre una region de interes, posibilitando analisis de extremos hidrologicos sin el coste de ejecutar un modelo climatico de alta resolucion.
- Analisis de extremos de precipitacion: al reproducir la distribucion de X-SHiELD hasta el percentil 99,99, el modelo es adecuado para estudios de frecuencia de eventos extremos y retornos.
- Generacion de ensembles climaticos: la naturaleza estocastica de ACE2S y HiRO permite producir multiples realizaciones para cuantificar incertidumbre en proyecciones de precipitacion.
- Investigacion sobre efectos orograficos: HiRO recupera caracteristicas de precipitacion ligadas a la topografia, util para estudios de precipitacion en regiones montanosas.
- Downscaling de simulaciones climaticas existentes: se puede usar HiRO sobre salidas de ACE2S ya generadas para obtener campos de alta resolucion sin reejecutar el emulador.
- Comparacion de regímenes de precipitacion: util para explorar diferencias entre precipitacion convectiva, estratiforme y orografica, aunque el autor advierte que estos regimenes no se han analizado por separado de forma rigurosa.
- Docencia y divulgacion en ciencias del clima: el flujo de inferencia documentado y los ficheros de configuracion facilitan reproducir experimentos en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card describe cualitativamente fortalezas (reproduccion de la distribucion de precipitacion hasta el percentil 99,99, bajos sesgos en la media temporal, conservacion exacta de masa) y debilidades (infraestimacion de la conveccion aislada mas intensa sobre el oceano tropical, falta de generalizacion fuera del periodo de entrenamiento), pero no incluye tablas con metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 9,1 GB, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria oficial es `fme` (version 2026.10.0), instalable con `pip install fme==2026.10.0`; el flujo se ejecuta mediante el script `run-hiro-ace.sh` y ficheros de configuracion YAML. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion de salida | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiRO-ACE (este modelo) | Emulador climatico + difusion | 3 km | Global (66S-70N para HiRO) | Apache 2.0 | Hugging Face (allenai/HiRO-ACE) |
| ACE2-ERA5 | Emulador climatico deterministico | 100 km | Global | no disponible en la informacion | Coleccion ACE en Hugging Face |
| ACE2S | Emulador climatico estocastico | 100 km | Global | no disponible en la informacion | Incluido en este repositorio |
| X-SHiELD | Modelo climatico de alta resolucion | 3 km | Global | no disponible en la informacion | Referencia de entrenamiento, no distribuido aqui |

No se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con alternativas.

## Limitaciones y advertencias

- ACE2S se entrena solo con 9 anos de X-SHiELD (2014-2022) y no se espera que generalice fuera de las condiciones de forzamiento usadas en entrenamiento (SST y CO2 pasados o futuros).
- No es adecuado para prediccion meteorologica: no se entrena con datos de reanalisis, sino con salida de modelo climatico.
- Puede no producir muestras estadisticamente independientes y representativas del modelo base X-SHiELD si se ejecuta durante periodos muy superiores a 9 anos.
- No se ha evaluado con el mismo rigor que ACE2-ERA5 (por ejemplo, no hay conclusiones sobre variabilidad estratosferica).
- Sobrestimacion de la generacion de ciclones tropicales respecto a X-SHiELD.
- Algunos aspectos de las metodologias de preentrenamiento y ajuste fino no cuentan con ablaciones, y podrian cambiar en versiones futuras.
- HiRO no se espera que generalice a climas fuera del dataset de entrenamiento de 10 anos.
- HiRO solo produce caracteristicas de precipitacion representativas de X-SHiELD, no de observaciones reales.
- Puede no generar caracteristicas de precipitacion fisicamente consistentes; los regimenes convectivo, estratiforme y orografico no se han analizado por separado.
- No reproduce la conveccion aislada mas intensa de X-SHiELD sobre el oceano tropical (percentil 99,9999).
- No se entrena ni prueba fuera de 66S-70N y no puede ejecutarse fuera de 88S-88N.
- El downscaling de regiones mayores que el parche de 16x16 grados usado en entrenamiento produce discontinuidades en solapamientos de 0 o artefactos de mezcla en solapamientos mayores que 0.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede generar caracteristicas de precipitacion fisicamente inconsistentes.
- Licencia Apache 2.0: permite uso comercial, pero el autor no garantiza idoneidad para aplicaciones operativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/HiRO-ACE
- Paper: https://arxiv.org/pdf/2512.18224
- Codigo: https://github.com/ai2cm/ace/tree/v2026.10.0
- Documentacion: https://ai2-climate-emulator.readthedocs.io/en/stable/
- Documentacion de downscaling: https://ai2-climate-emulator.readthedocs.io/en/latest/downscaling_inference.html
- Coleccion de modelos ACE: https://huggingface.co/collections/allenai/ace-67327d822f0f0d8e0e5e6ca4
- Dataset X-SHiELD: https://huggingface.co/buckets/allenai/ai2cm-xshield
