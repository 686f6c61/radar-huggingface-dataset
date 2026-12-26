# MHkhan50/heart-disease-uci-logreg

## Resumen

`MHkhan50/heart-disease-uci-logreg` es una regresion logistica entrenada sobre los 918 registros unicos del conjunto de datos UCI Heart Disease, procedente de cuatro hospitales (Cleveland, Hungria, Suiza y VA Long Beach). No es un modelo de lenguaje ni una red neuronal profunda: es un pipeline de scikit-learn (imputacion, escalado, one-hot encoding y regresion logistica) publicado como modelo de referencia del articulo de Hussain (2026) sobre fugas de datos, sesgo entre hospitales y atajos por valores ausentes en este dataset.

Su relevancia no radica en el rendimiento bruto, sino en la metodologia: el articulo demuestra que la validacion aleatoria infla las metricas (AUROC 0,999 con duplicados frente a 0,909 sin ellos) y que la calibracion de las probabilidades no se transfiere entre hospitales. El modelo se publica para hacer verificables y reutilizables los resultados del estudio, no para uso clinico.

La licencia es MIT y el repositorio ocupa aproximadamente 0,0 GB, con pesos en `model.joblib` (scikit-learn 1.6.1) y una version equivalente en `model.json` ejecutable sin scikit-learn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (pipeline de scikit-learn: imputacion, escalado, one-hot encoding, regresion logistica) |
| Parametros totales | no disponible (13 caracteristicas de entrada codificadas en one-hot; numero exacto de coeficientes no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion tabular por fila, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (formato joblib y JSON, sin cuantizacion) |
| Idiomas soportados | no disponible (modelo tabular, sin componente linguistico) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (scikit-learn 1.6.1) y `model.json` (equivalente en JSON plano, verificado con tolerancia 1e-9 sobre los 918 registros) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria sobre las 13 caracteristicas originales del dataset UCI (`age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal`), todas en formato flotante. El pipeline incluye imputacion de valores ausentes con indicadores de ausencia, escalado y codificacion one-hot de las variables categoricas. La variable objetivo es `num > 0`. Los datos provienen de UCI Machine Learning Repository (Janosi, Steinbrunn, Pfisterer y Detrano, 1989), con licencia CC BY 4.0; el articulo procesa los ficheros de los cuatro hospitales (920 registros) y elimina 2 duplicados exactos, quedando 918.

La eleccion de la regresion logistica es deliberada: segun el articulo, fue el modelo con mejor AUROC medio en validacion dejando un hospital fuera, por delante de gradient boosting, random forest y TabPFN. El estudio aplica validacion leave-one-hospital-out y reporta intervalos bootstrap al 95%; tambien documenta que los codigos de `cp` estan almacenados en orden inverso a la documentacion de UCI (segun Pattabhi, 2026, arXiv:2611.33248), aunque al aplicar one-hot las predicciones no dependen de esa interpretacion.

## Capacidades

- Clasificacion binaria tabular: predice la probabilidad de enfermedad cardiaca a partir de 13 atributos clinicos.
- Manejo de valores ausentes: acepta `NaN` y aplica imputacion con indicadores de ausencia; los ceros en colesterol o presion arterial deben pasarse como `NaN`.
- Inferencia con scikit-learn o sin dependencias: el modelo se puede ejecutar con `model.joblib` (scikit-learn 1.6.1) o con `model.json` en cualquier entorno que lea JSON.
- Salida probabilistica: `predict_proba` devuelve una puntuacion para comparaciones de investigacion, no un riesgo clinico.
- Capacidades multilingues: no aplica.
- Tool calling, agentes y razonamiento multi-paso: no aplica.
- Vision, audio y generacion de texto: no aplica.

## Casos de uso

- Auditoria de fugas de datos: verificar si un pipeline de clasificacion tabular sobre UCI Heart Disease esta inflando sus metricas por duplicados; el modelo sirve como referencia de AUROC 0,909 sin duplicados frente a 0,999 con ellos.
- Replicacion del articulo: ejecutar `model.json` o `model.joblib` para reproducir las cifras de validacion leave-one-hospital-out (Cleveland 0,891; Hungria 0,904; Suiza 0,718; VA Long Beach 0,717) y comprobar la reproducibilidad del estudio.
- Evaluacion de calibracion entre centros: usar el modelo para medir el desplazamiento de calibracion entre hospitales (razon observado/esperado de 0,76 en Hungria a 1,39 en Cleveland; pendiente de calibracion de 0,54 en VA Long Beach a 1,22 en Hungria) en estudios metodologicos.
- Docencia e investigacion en estadistica clinica: ejemplo de referencia para explicar validacion externa, bootstrap y calibracion en datos tabulares pequenos.
- Comparativa de modelos tabulares: linea base contra gradient boosting, random forest o TabPFN en el mismo dataset y protocolo de validacion.
- Pruebas de integracion de inferencia tabular: validar pipelines de despliegue (servicios Python con scikit-learn o evaluadores JSON sin dependencias) con un modelo ligero de apenas kilobytes.
- Analisis de subgrupos: usar las metricas por sexo (AUROC 0,916 en mujeres, n=193; 0,882 en hombres, n=725) y por edad (0,920 en menores de 50; 0,837 en 60 o mas) como caso de estudio de equidad.

## Benchmarks y rendimiento

Validacion leave-one-hospital-out; entre corchetes, intervalos bootstrap al 95%.

| Hospital retenido | n | Prevalencia | AUROC | Brier | Observado / esperado | Pendiente de calibracion |
|---|---|---|---|---|---|---|
| Cleveland | 303 | 46% | 0,891 [0,853; 0,925] | 0,150 | 1,39 | 0,95 |
| Hungria | 293 | 36% | 0,904 [0,865; 0,940] | 0,130 | 0,76 | 1,22 |
| Suiza | 123 | 93% | 0,718 [0,488; 0,937] | 0,155 | 1,36 | 0,60 |
| VA Long Beach | 199 | 74% | 0,717 [0,635; 0,802] | 0,181 | 1,05 | 0,54 |

Validacion cruzada agrupada 5x5 (todos los hospitales mezclados): AUROC 0,904 ± 0,015 y Brier 0,122 ± 0,011. La diferencia frente a Suiza y VA Long Beach es el desplazamiento entre centros descrito en el articulo.

AUROC out-of-fold por subgrupo: mujeres 0,916 [0,866; 0,955] (n = 193); hombres 0,882 [0,857; 0,907] (n = 725); edad < 50: 0,920; 50-59: 0,898; ≥ 60: 0,837 [0,774; 0,893].

No se han publicado comparativas numericas detalladas frente a gradient boosting, random forest y TabPFN en la informacion disponible; el articulo indica que ninguno fue superior en AUROC medio entre hospitales retenidos.

## Requisitos de hardware

- VRAM: no aplica; el modelo es una regresion logistica y se ejecuta en CPU.
- GPU recomendadas: ninguna.
- Cabe en cualquier ordenador: el repositorio ocupa aproximadamente 0,0 GB y la inferencia se hace en milisegundos por fila.
- Opciones de despliegue: Python con scikit-learn 1.6.1 (`joblib`), o cualquier entorno capaz de leer `model.json` sin scikit-learn; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; para un pipeline de imputacion, escalado, one-hot y regresion logistica sobre 13 variables se trata de microsegundos a milisegundos por lote pequeno.
- Precaucion de seguridad: cargar ficheros `joblib` solo de fuentes de confianza; `model.json` es la alternativa segura.

## Comparativa con modelos similares

| Modelo | Tipo | Datos | AUROC relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MHkhan50/heart-disease-uci-logreg | Regresion logistica | 918 registros unicos, 4 hospitales | 0,904 CV agrupada; 0,718-0,904 leave-one-hospital-out | MIT | Hugging Face |
| Gradient boosting (estudiado en el articulo) | Arboles potenciados | Mismo dataset | No superior en AUROC medio entre hospitales retenidos (sin cifras en la informacion disponible) | no disponible | No publico |
| Random forest (estudiado en el articulo) | Bosque aleatorio | Mismo dataset | No superior en AUROC medio entre hospitales retenidos (sin cifras en la informacion disponible) | no disponible | No publico |
| TabPFN (estudiado en el articulo) | Prior-data fitted network | Mismo dataset | No superior en AUROC medio entre hospitales retenidos (sin cifras en la informacion disponible) | no disponible | Publico, pero no empaquetado como este modelo |

## Limitaciones y advertencias

- No es un modelo clinico: no debe usarse para diagnosticar, cribar ni tratar a pacientes. Los datos son de los anos 80 y la etiqueta es un estrechamiento angiografico > 50% en pacientes ya derivados a angiografia.
- Calibracion no transferible: la razon observado/esperado va de 0,76 (Hungria) a 1,39 (Cleveland) y la pendiente de calibracion de 0,54 (VA Long Beach) a 1,22 (Hungria). Una probabilidad del modelo no es el riesgo de un paciente.
- Rendimiento degradado en centros con prevalencia alta: en Suiza (prevalencia 93%) el AUROC baja a 0,718 con un intervalo muy ancho [0,488; 0,937].
- Sesgo de entrenamiento: el dataset tiene una proporcion de hombres (725 de 918) muy superior a la de mujeres (193), y el rendimiento cae con la edad (0,837 en mayores de 60 frente a 0,920 en menores de 50).
- Dependencia de convenciones de entrada: los ceros en colesterol o presion arterial deben pasarse como `NaN`; los codigos de `cp` estan en orden inverso a la documentacion de UCI, lo que invalida leer sus coeficientes segun las etiquetas oficiales.
- Uso de `joblib` conlleva riesgo de ejecucion de codigo al deserializar; se recomienda `model.json`.
- No es una red neuronal: no ofrece generacion de texto, soporte multilingue, tool calling ni capacidades de agente.
- Licencia MIT para modelo y codigo, pero los datos originales son CC BY 4.0; cualquier redistribucion debe respetar la atribucion del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/heart-disease-uci-logreg
- Articulo en Zenodo: https://doi.org/10.5281/zenodo.23841456
- Software en Zenodo: https://doi.org/10.5281/zenodo.23833910
- Codigo y pruebas en GitHub: https://github.com/MHKhan50/Heart-Disease
- Dataset UCI Heart Disease: https://doi.org/10.24432/C52P4X
- Demostracion de comprobacion de fugas en Hugging Face Spaces: https://huggingface.co/spaces/MHkhan50/tabular-leakage-check
- Articulo sobre la codificacion de `cp`: https://arxiv.org/abs/2611.33248
