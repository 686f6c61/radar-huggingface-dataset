# maxiimilian/otprof-sqfh

## Resumen

OTProf SQF-H (nl) es un modelo de aprendizaje profundo desarrollado por Maximilian Pierzyna en la Technische Universiteit Delft que estima perfiles verticales de alta resolución de turbulencia óptica, es decir, el parámetro de estructura del índice de refracción C_n^2, a partir de datos de reanálisis. El modelo predice log10 C_n^2 y las magnitudes de turbulencia del esquema MYNN de WRF (QKE, TSQ, EL_PBL) a partir de datos ERA5 en niveles de presión; de los perfiles de C_n^2 se derivan el parámetro de Fried r0 y el índice de centelleo.

Se trata de un modelo de regresión científica, no de un modelo de lenguaje: la arquitectura es una SqueezeFormer con conciencia de altura (SQF-H) y cuenta con 1.031.852 parámetros totales. Está entrenado sobre simulaciones WRF a 2 km sobre los Países Bajos, con un esquema de entrenamiento desacoplado en el que WRF se interpola a los niveles de presión de ERA5 como entrada, de modo que en inferencia se ejecuta directamente sobre ERA5.

Su relevancia radica en que sustituye la simulación atmosférica de alta resolución por una inferencia neuronal directa sobre reanálisis, lo que abarata la obtención de perfiles de turbulencia óptica para aplicaciones de comunicaciones ópticas en espacio libre, astronomía adaptativa y planificación de enlaces. El modelo se distribuye junto con el código de entrenamiento e inferencia (`otprof`) y el conjunto de datos de entrenamiento en Zenodo, y está documentado en el artículo arXiv:2604.09346.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SqueezeFormer con conciencia de altura (SQF-H) |
| Parametros totales | 1.031.852 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 31 niveles de presion ERA5) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo cientifico, sin procesamiento de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors), con config.json, pipeline.json, steps.json y experiment.yaml |

## Arquitectura y entrenamiento

La red es una SqueezeFormer con conciencia de altura (SQF-H), una variante de arquitectura transformer orientada a series verticales, que procesa entradas derivadas de ERA5 en los 31 niveles de presión del esquema `otprof.schema` (1000 a 20 hPa). El modelo predice log10 C_n^2 y las cantidades de turbulencia MYNN de WRF (QKE, TSQ, EL_PBL) en las alturas de consulta sobre el suelo (por defecto, los 99 niveles objetivo medios de WRF del conjunto de entrenamiento, de 8 a 29.043 m). A partir del perfil de C_n^2 se calculan el parámetro de Fried r0 y el índice de centelleo.

El entrenamiento es desacoplado: se generan datos WRF a 2 km con MYNN sobre los Países Bajos y se interpolan a los niveles de presión de ERA5 como entradas ("WRF-PL"), de modo que en inferencia el modelo opera directamente sobre ERA5. La partición es por año: entrenamiento 2019-2020, validación 2018 y test 2017. Se aplica un mapeo de cuantiles de salida (NL-oQM): un único mapa de log10 C_n^2 para toda la columna, con 100 cuantiles espaciados sinusoidalmente, ajustado sobre las predicciones con ERA5 de los años de entrenamiento frente a WRF. El repositorio incluye los escaladores, las transformaciones de objetivo y el oQM en `pipeline.json` y `steps.json`, sin uso de pickle.

## Capacidades

- Estimación de perfiles verticales de alta resolución del parámetro de estructura del índice de refracción C_n^2 (en escala log10).
- Predicción de magnitudes de turbulencia del esquema MYNN de WRF: QKE, TSQ y EL_PBL.
- Cálculo derivado del parámetro de Fried r0 y del índice de centelleo a partir del perfil de C_n^2.
- Inferencia sobre datos de reanálisis ERA5 en 31 niveles de presión y sobre pronósticos GFS para localizaciones dadas.
- Salida en las alturas de consulta configurables sobre el suelo, con 99 niveles objetivo por defecto (8 a 29.043 m).
- Aplicación opcional del mapeo de cuantiles de salida (oQM) para calibrar la distribución de las predicciones.
- Control de versiones de esquema de entrada: `predict` rechaza entradas con un MAJOR distinto al esperado.
- No dispone de tool calling, capacidades de agente, multilingües ni modo de razonamiento; es un modelo de regresión científica.

## Casos de uso

- Planificación de enlaces ópticos en espacio libre: el modelo proporciona perfiles de C_n^2 y el parámetro de Fried r0 sobre una región a partir de ERA5, lo que permite estimar la atenuación por turbulencia de un enlace tierra-satélite o tierra-tierra sin ejecutar WRF.
- Astronomía adaptativa: los perfiles de C_n^2 en altura permiten caracterizar la turbulencia en la columna atmosférica sobre un observatorio y dimensionar sistemas de óptica adaptativa, usando la inferencia directa sobre reanálisis en lugar de simulaciones de mesoescala.
- Evaluación de sitios para comunicaciones ópticas: con la API de `otprof` se pueden generar predicciones para una caja geográfica (por ejemplo, lon 3-7, lat 51-53) y una fecha, y comparar la estadística de r0 e índice de centelleo entre candidatos.
- Investigación atmosférica reproducible: el modelo, sus pesos y el conjunto de entrenamiento están publicados en Zenodo con DOI, lo que permite reproducir los experimentos del artículo y comparar con nuevas variantes de la arquitectura SQF-H.
- Pronóstico operativo a partir de GFS: el ejemplo `predict_gfs` del repositorio de `otprof` muestra cómo obtener predicciones de turbulencia para localizaciones concretas a partir de pronósticos GFS, útil para alertas de condiciones de propagación.
- Docencia y prototipado en ciencias atmosféricas: al ser un modelo de ~1 M de parámetros con inferencia ligera y código abierto, sirve para ilustrar el flujo completo de datos WRF-ERA5 a predicción de turbulencia en cursos y proyectos.
- Sustitución parcial de simulaciones WRF en estudios de sensibilidad: permite explorar la respuesta de C_n^2 a distintas condiciones de reanálisis sin el coste computacional de una simulación de mesoescala a 2 km.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo arXiv:2604.09346 para la evaluación del rendimiento, sin incluir cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 1.031.852 parámetros y pesos en safetensors, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras de memoria.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de memoria sería suficiente, pero no hay recomendaciones oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido número de parámetros; no se especifica un modelo concreto.
- Opciones de despliegue: la vía oficial es la librería `otprof` (instalable con `uv add "otprof @ git+https://github.com/mpierzyna/otprof"`), que descarga el modelo desde Hugging Face y fija la revisión probada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (estimación de perfiles de turbulencia óptica mediante aprendizaje profundo) con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Dominio geográfico restringido: el modelo está entrenado sobre los Países Bajos (WRF a 2 km con MYNN); su extrapolación a otras regiones o regímenes atmosféricos no está validada en la información disponible.
- Dependencia de ERA5 y del esquema de entrada: las entradas deben seguir el esquema `otprof.schema` (31 niveles de presión, features versión 1.0.0); `predict` rechaza entradas con un MAJOR distinto, lo que puede romper flujos existentes ante cambios de versión.
- Calibración ligada al oQM: el mapeo de cuantiles de salida está ajustado sobre los años de entrenamiento y el dominio neerlandés; desactivarlo (`oqm=False`) o aplicarlo fuera de dominio puede sesgar la distribución de las predicciones.
- Riesgo de error en condiciones fuera de distribución: al ser un modelo de regresión entrenado contra simulaciones WRF, no contra observaciones, hereda los sesgos del esquema MYNN y de la configuración de WRF empleada.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Licencia del código distinta: `otprof` se distribuye mayoritariamente bajo GPLv3 o posterior, salvo la red SQF-H, derivada de código de terceros y bajo Apache 2.0; hay que verificar el cumplimiento de ambas licencias en producción.
- Ausencia de benchmarks en el repositorio: la evaluación de rendimiento solo está en el artículo, por lo que debe consultarse antes de usar las predicciones en aplicaciones críticas.
- Sin soporte de lenguaje natural, tool calling ni agentes: no es adecuado para tareas de generación de texto o conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxiimilian/otprof-sqfh
- Artículo (arXiv): https://arxiv.org/abs/2604.09346
- DOI del artículo: https://doi.org/10.48550/arXiv.2604.09346
- Repositorio de código `otprof`: https://github.com/mpierzyna/otprof
- Repositorio de código `otprof-wrf`: https://github.com/mpierzyna/otprof-wrf
- Ejemplo `predict_era5`: https://github.com/mpierzyna/otprof/tree/main/examples/predict_era5
- Ejemplo `predict_gfs`: https://github.com/mpierzyna/otprof/tree/main/examples/predict_gfs
- Conjunto de datos de entrenamiento (Zenodo): https://doi.org/10.5281/zenodo.23733024
- Código `otprof` (Zenodo): https://doi.org/10.5281/zenodo.24084350
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- ORCID del autor: https://orcid.org/0000-0002-0596-8374
