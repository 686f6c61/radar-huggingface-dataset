# AliMuntazir/hydrosentinel-ai-models

## Resumen

HydroSentinel AI models es una coleccion de modelos de clasificacion tabular y deteccion de anomalias publicada por AliMuntazir en Hugging Face, orientada al mantenimiento predictivo de bancos de pruebas hidraulicos. Se trata de una reimplementacion independiente de tres metodologias de investigacion publicadas en IEEE (Auto-NAHL, fusion con AdaBoost y HELM) aplicadas sobre el dataset publico Condition Monitoring of Hydraulic Systems del UCI Machine Learning Repository.

El repositorio incluye 12 cabezas de diagnostico binario (3 metodos x 4 componentes) y 8 cabezas supervisadas de severidad, todo serializado con joblib y pensado para ejecutarse con scikit-learn sobre caracteristicas tabulares extraidas a tasa nativa. No es un modelo generativo ni de lenguaje: es un prototipo academico de aprendizaje automatico clasico y semi-supervisado.

Su interes radica en la comparacion controlada de tres enfoques sobre exactamente las mismas 525 ciclos de test, mismas 68 caracteristicas estadisticas y mismo escalador ajustado solo en entrenamiento, con particiones disjuntas por grupo. La model card advierte explicitamente de que no debe usarse para controlar equipos fisicos ni para tomar decisiones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos tabulares clasicos (arboles poco profundos con AdaBoost, ELM-autoencoder one-class y auto-NAHL con readout analitico) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 68 caracteristicas) |
| Tipos de cuantizacion | No disponible (artefactos joblib comprimidos) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | joblib (serializacion Python de scikit-learn) |

## Arquitectura y entrenamiento

La coleccion agrupa tres reimplementaciones independientes basadas en articulos IEEE: Auto-NAHL (mapas temporales independientes ponderados, readout analitico y optimizacion por enjambre de particulas, adaptado con minimos cuadrados regularizados), fusion con AdaBoost de clasificadores de arboles poco profundos y HELM (dos capas de ELM-autoencoder mas un readout one-class ELM con umbral en el percentil 95 multiplicado por 1,2 sobre filas normales de validacion). Todas las variantes comparten 68 caracteristicas estadisticas a tasa nativa, el mismo escalador ajustado solo con datos de entrenamiento y particiones de train/validacion/test disjuntas por grupo.

El entrenamiento se realizo sobre el dataset de monitorizacion de sistemas hidraulicos de Helwig, Pignanelli y Schutze (UCI, 2015), con atribucion CC BY 4.0. No se emplearon etiquetas anormales en el ajuste del clasificador ni del umbral de HELM, y los resultados de severidad supervisada son complementarios y solo estan disponibles para cuatro componentes (HELM es unicamente binario). Las probabilidades supervisadas se calibraron sobre puntuaciones de validacion y la model card las describe como exploratorias, no como confianza certificada.

## Capacidades

- Clasificacion binaria de fallos en 4 componentes hidraulicos mediante 12 cabezas de diagnostico (3 metodos x 4 componentes).
- Deteccion de anomalias no supervisada con HELM (sin etiquetas anormales en el ajuste).
- Estimacion de severidad supervisada para cuatro componentes mediante 8 cabezas complementarias.
- Fusion de clasificadores con AdaBoost sobre arboles poco profundos.
- Extraccion y uso de 68 caracteristicas estadisticas a tasa nativa como entrada comun.
- Inferencia tabular en CPU con latencia de fila unica en caliente (medicion excluyendo red, API y front-end).
- No dispone de generacion de texto, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Monitorizacion de bancos hidraulicos de laboratorio: aplicar las cabezas binarias sobre ciclos registrados para detectar desviaciones en bomba, acumulador, valvula y refrigerador antes de una inspeccion manual.
- Investigacion comparativa de metodos de deteccion de anomalias: reproducir la comparativa Auto-NAHL frente a AdaBoost y HELM sobre el dataset UCI con particiones identicas y 525 ciclos de test.
- Prototipado academico de mantenimiento predictivo: usar las 8 cabezas de severidad supervisada como base para estudiar calibracion de probabilidades sobre puntuaciones de validacion.
- Validacion de pipelines de caracteristicas tabulares: el paquete incluye codigo de entrenamiento, dependencias exactas y datos de replay muestreados, lo que permite auditar el preprocesamiento (68 caracteristicas y escalador train-only).
- Demostracion docente de aprendizaje semi-supervisado: HELM ilustra un flujo one-class ELM con umbral empirico, util para explicar limitaciones de recall en clases raras.
- Integracion via Docker Space: el autor recomienda el Space companion con revision fijada del modelo para ejecutar inferencias de forma reproducible sin cargar joblib localmente.

## Benchmarks y rendimiento

Resultados sobre el benchmark de fuga de bomba con 525 ciclos reservados y preprocesamiento comun:

| Metodo | Accuracy | Fault F1 | ROC-AUC |
|---|---:|---:|---:|
| Auto-NAHL adaptation | 98,48 % | 97,87 % | 0,9964 |
| AdaBoost classifier fusion | 100,00 % | 100,00 % | 1,0000 |
| HELM adaptation | 64,95 % | 3,16 % | 0,5715 |

La model card advierte de que el 100 % observado no garantiza generalizacion y de que el bajo recall de HELM es una limitacion experimental observada. La relacion de anomalia de HELM no es una probabilidad.

## Requisitos de hardware

- Al tratarse de modelos tabulares con joblib y scikit-learn, la inferencia se ejecuta en CPU sin GPU dedicada.
- VRAM estimada: no aplica; el consumo relevante es RAM del proceso Python (tamano del repo 0,0 GB en el Hub, aunque el peso real de los artefactos no esta desglosado).
- GPU recomendadas: ninguna; el autor mide latencia en CPU en caliente por fila unica, excluyendo red, API y front-end.
- Cabe en cualquier portatil consumer; no requiere CUDA ni aceleradores.
- Opciones de despliegue: scikit-learn en proceso Python, contenedor Docker (Space companion con revision fijada del modelo) o servicio HTTP propio.
- Latencia y throughput: no disponibles en cifras absolutas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Metrica destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HydroSentinel AI models | Ensembles tabulares clasicos (Auto-NAHL, AdaBoost, HELM) | 68 caracteristicas estadisticas | Acc 98,48 % (Auto-NAHL) / 100 % (AdaBoost) | No disponible | Hugging Face, descargas 0 |
| Modelos originales de los articulos IEEE | Auto-NAHL, fusion de clasificadores, semi-supervisado HELM | Caracteristicas y seleccion de sensores propias de cada paper | Metricas publicadas por los autores (no reproducidas aqui) | No disponible | Solo publicacion |
| Autoencoders profundos genericos para deteccion de anomalias | Redes neuronales no supervisadas |Series temporales o vectores | Depende del dataset | Variable | Multiples repositorios |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo academico: el autor declara explicitamente que no debe utilizarse para controlar equipos fisicos ni para tomar decisiones de seguridad de mantenimiento.
- El 100 % de accuracy observado no implica capacidad de generalizacion; las particiones de test estan disjuntas por grupo pero el dataset es pequeno (525 ciclos).
- HELM muestra un recall de fallo muy bajo (F1 3,16 %, ROC-AUC 0,5715) y su relacion de anomalia no debe interpretarse como probabilidad.
- Las probabilidades supervisadas de severidad son calibraciones exploratorias, no confianza certificada.
- No hay afirmacion sobre vida util remanente ni fidelidad de gemelo digital fisico.
- Los artefactos son objetos joblib serializados de Python: cargar archivos no confiables es un riesgo de ejecucion de codigo.
- Licencia del modelo no disponible; el dataset de origen esta bajo CC BY 4.0 y requiere atribucion.
- El repositorio no incluye codigo ni pesos de los autores originales de los articulos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AliMuntazir/hydrosentinel-ai-models
- Dataset UCI: https://doi.org/10.24432/C5CW21
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper Auto-NAHL (IEEE, 2021): https://doi.org/10.1109/ACCESS.2021.3127084
- Paper fusion con AdaBoost (IEEE, 2023): https://doi.org/10.1109/ICCIA61416.2023.10506348
- Paper HELM semi-supervisado (IEEE, 2023): https://doi.org/10.1109/SMC53992.2023.10394193
