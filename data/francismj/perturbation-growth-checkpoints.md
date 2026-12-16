# Francismj/perturbation-growth-checkpoints

## Resumen

`Francismj/perturbation-growth-checkpoints` es un repositorio de pesos que reúne las 35 redes neuronales empleadas en los experimentos de doble pronostico (twin-forecast) de un articulo de M. Cheon en revision en *Ocean-Land-Atmosphere Research*. No es un modelo conversacional ni de proposito general: son modelos autorregresivos de prediccion meteorologica global entrenados sobre ERA5 que operan sobre la rejilla de 1,5° de WeatherBench 2, con 13 niveles de presion entre 50 y 1000 hPa.

El interes del repositorio es metodologico. Incluye variantes de la misma familia (Sonny, Stormer y Sonny-ENS) en distintos puntos del entrenamiento (epocas 10 a 50, pesos EMA con diferentes decaimientos, cooldown frente a tasa de aprendizaje constante) y cadenas de entrenamiento en tres fases (RMSE, CRPS y rollout CRPS), lo que permite estudiar como crecen las perturbaciones iniciales pequenas segun las decisiones de entrenamiento. Los pesos se distribuyen en float32, con un total de 3,9 GB, y cada red Sonny tiene 23,58 M de parametros.

El valor practico es acotado pero especifico: sirve para reproducir el estudio, para analizar sensibilidad a condiciones iniciales en modelos meteorologicos de IA y para reutilizar las redes Sonny y Sonny-ENS como base en experimentos de ensambles y predictibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de pronostico autorregresivo (familias Sonny, Stormer in-house y Sonny-ENS); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 23,58 M por red Sonny; no disponible para Stormer y Sonny-ENS (el `manifest.json` incluye el numero de parametros de cada red) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de pronostico, no de lenguaje); paso temporal de 6, 12 o 24 h en Sonny y de 12 h en Sonny-ENS |
| Tipos de cuantizacion | no disponible; pesos almacenados en float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 para pesos y estadisticas; MIT para `stormer_inhouse/` |
| Formato de pesos | safetensors (`.safetensors`) |
| Resolucion espacial | Rejilla global WeatherBench 2 a 1,5°, 13 niveles de presion (50-1000 hPa) |
| Datos de entrenamiento | ERA5 (Copernicus Climate Change Service) |
| Tamano del repositorio | 3,9 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

Las redes pronostican el estado atmosferico global de forma autorregresiva. Segun la model card, Sonny y Stormer avanzan el estado normalizado un paso de `h` horas mediante `x_next = x + net((x - mean) / std, variables, h / 10) * diff_std_h`, es decir, predicen la tendencia sobre el estado normalizado y la reescalan con la desviacion tipica de la tendencia para 6, 12 y 24 h. Sonny admite pasos de 6, 12 y 24 h; Sonny-ENS usa pasos de 12 h. La arquitectura interna concreta (tipo de bloques, atencion, etc.) no se detalla en la informacion disponible; el codigo de Sonny esta en `github.com/jmj2316/Sonny` y el de Stormer in-house se incluye en el propio repositorio, derivado de `github.com/tung-nd/stormer` bajo licencia MIT y con dependencias de `timm` y `xformers`.

El repositorio documenta un barrido sistematico de decisiones de entrenamiento. En Sonny se liberan pesos EMA (decaimiento 0,9) y pesos crudos en las epocas 10, 20, 30, 40 y 50, ademas de variantes tras un cooldown de cinco epocas con decaimientos EMA de 0,9 a 0,9999 y variantes con tasa de aprendizaje constante; la red Sonny publicada corresponde a `S_cool_ema0.999`. Sonny-ENS se entrena en tres fases: etapa 1 con RMSE (30 epocas, sufijo `*_det`), etapa 2 con CRPS (5 epocas, `*_crps`) y etapa 3 con CRPS de rollout (1 epoca, `*_rft*`), junto con controles emparejados (`*_det_ft5`) y dos redes mas pequenas entrenadas con MSE y RMSE. Emplea EMA con decaimiento 0,999 y dropout de 0,1 en cada bloque, desactivado en modo evaluacion y activo en modo miembro. El repositorio incluye estadisticas de normalizacion (media, desviacion tipica y desviaciones de tendencia para 6, 12 y 24 h) y campos estaticos (`static2` con mascara tierra-mar y geopotencial estandarizado; `static11` con nueve campos de superficie adicionales).

## Capacidades

- Pronostico meteorologico global autorregresivo sobre rejilla de 1,5° y 13 niveles de presion, con pasos de 6, 12 y 24 h (Sonny) o 12 h (Sonny-ENS).
- Generacion de ensambles: Sonny-ENS incorpora dropout activo en modo miembro para producir miembros estocasticos.
- Prediccion de tendencias por paso temporal, con normalizacion especifica por horizonte (6, 12 y 24 h).
- Analisis de predictibilidad: el conjunto de checkpoints permite estudiar el crecimiento de perturbaciones iniciales pequenas en experimentos de doble pronostico.
- Reproducibilidad: manifiesto con argumentos de construccion, SHA-256 de cada fichero y del checkpoint original de entrenamiento, y sumas de comprobacion.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling ni soporte multilingue; no es un modelo de lenguaje.

## Casos de uso

- Reproduccion del estudio de predictibilidad: cargar los 35 checkpoints con `manifest.json` y ejecutar los experimentos de doble pronostico para replicar las figuras y tablas del articulo, usando el codigo archivado en Zenodo.
- Analisis de sensibilidad a condiciones iniciales: comparar el crecimiento de perturbaciones entre pesos en distintas epocas (`S_ep10` a `S_ep50`) y entre pesos EMA y crudos para cuantificar como el entrenamiento afecta a la tasa de crecimiento de errores.
- Estudio de estrategias de entrenamiento en modelos meteorologicos: evaluar cooldown frente a tasa de aprendizaje constante y distintos decaimientos EMA (0,9 a 0,9999) en un mismo marco experimental con datos ERA5.
- Generacion de ensambles meteorologicos: usar Sonny-ENS en modo miembro (dropout activo) para producir pronosticos probabilisticos y evaluarlos con CRPS sobre WeatherBench 2.
- Investigacion en predictibilidad atmosferica: emplear las redes como banco de pruebas controlado para estudiar la relacion entre decisiones de entrenamiento y dispersion del ensamble, con protocolo preregistrado.
- Desarrollo de lineas base para nuevos modelos: reutilizar Sonny (23,58 M de parametros, licencia CC BY 4.0) como referencia ligera y reproducible frente a la que medir modelos de pronostico propios.
- Docencia y formacion: el conjunto de checkpoints y el manifiesto permiten ilustrar conceptos de EMA, cooldown, CRPS y rollout training con redes pequenas y datos estandarizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas y figuras del articulo y a los diagnosticos archivados en Zenodo (`https://doi.org/10.5281/zenodo.25269583`), pero no incluye cifras de RMSE, CRPS ni comparaciones numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: cada red Sonny tiene 23,58 M de parametros en float32, aproximadamente 94 MB de pesos; el conjunto completo de 35 redes ocupa 3,9 GB en disco. La VRAM necesaria para inferencia depende del tamano de lote y de la rejilla de 1,5° con 13 niveles, no detallada en la informacion disponible.
- GPU recomendadas: no disponible. Por el tamano de las redes (23,58 M de parametros) es razonable esperar que quepan en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: no disponible (sin datos de memoria de activaciones).
- Opciones de despliegue: carga directa con PyTorch y `safetensors` segun el ejemplo de la model card; Sonny requiere clonar `github.com/jmj2316/Sonny`; Stormer in-house requiere `timm` y `xformers`; Sonny-ENS requiere el codigo de `huggingface.co/Francismj/Sonny-ENS-AIMIP`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sonny (este repositorio) | 23,58 M | Global 1,5°, 13 niveles, ERA5 | CC BY 4.0 | Pesos en este repositorio; codigo en GitHub |
| Stormer in-house (este repositorio) | no disponible | Global 1,5°, 13 niveles, ERA5 | MIT (codigo) | Pesos y codigo en este repositorio |
| Sonny-ENS (este repositorio) | no disponible | Global 1,5°, 13 niveles, ERA5 | CC BY 4.0 | Pesos aqui; codigo en `Francismj/Sonny-ENS-AIMIP` |
| Otros modelos de WeatherBench 2 | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables externos (parametros, contexto o rendimiento) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, generacion de texto, tool calling ni conversacion; cualquier uso fuera del pronostico atmosferico sobre la rejilla de 1,5° de WeatherBench 2 requiere adaptacion.
- Dominio restringido: entrenado sobre ERA5 para 13 niveles de presion (50-1000 hPa) y rejilla global de 1,5°; no hay informacion sobre su comportamiento en otras resoluciones, variables o reanalisis.
- Los pesos estan en float32; no se ofrecen versiones cuantizadas, lo que limita el despliegue en entornos con poca memoria si se necesita el conjunto completo.
- El repositorio agrupa 35 redes con propositos experimentales; no todas son modelos finales. La red Sonny publicada es `S_cool_ema0.999`; usar otras variantes sin consultar el manifiesto y la Tabla Suplementaria S1 puede llevar a resultados no representativos.
- Las redes Sonny-ENS dependen de codigo externo (`sonny_ens/model.py`) y de ficheros de normalizacion y campos estaticos especificos; una carga incorrecta de estos produce salidas invalidas.
- Stormer in-house requiere `timm` y `xformers`, con posibles problemas de compatibilidad de versiones.
- Licencia CC BY 4.0: permite uso comercial con atribucion; el codigo de `stormer_inhouse/` es MIT. ERA5 tiene sus propias condiciones de uso (Copernicus Climate Change Service).
- No hay informacion sobre sesgos, tasas de fallo ni evaluaciones independientes; el articulo esta en revision, por lo que los resultados deben considerarse preliminares.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Francismj/perturbation-growth-checkpoints
- Codigo de Sonny: https://github.com/jmj2316/Sonny
- Codigo de Stormer (base): https://github.com/tung-nd/stormer
- Codigo de Sonny-ENS: https://huggingface.co/Francismj/Sonny-ENS-AIMIP
- Archivo Zenodo (codigo, diagnosticos, protocolo preregistrado y scripts): https://doi.org/10.5281/zenodo.25269583
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
