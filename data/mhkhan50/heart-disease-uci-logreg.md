# MHkhan50/heart-disease-uci-logreg

## Resumen

`MHkhan50/heart-disease-uci-logreg` es una regresion logistica implementada como pipeline de scikit-learn para clasificacion tabular binaria sobre el conjunto de datos UCI Heart Disease, agregando los registros de cuatro hospitales (Cleveland, Hungria, Suiza y VA Long Beach). Lo desarrolla Muzammal Hussain como modelo de referencia del articulo *Duplicates, Hospital Shift and Missingness Shortcuts: A Leakage Audit and Leave-One-Hospital-Out Re-evaluation of Machine Learning on the UCI Heart Disease Data* (2026). No es un modelo de lenguaje ni una red neuronal: es un clasificador lineal con preprocesado (imputacion, escalado y one-hot encoding) pensado para reproducir y auditar resultados de investigacion.

Su relevancia no reside en el rendimiento bruto, sino en la metodologia: el autor documenta que la version ampliamente difundida de `heart.csv` con 1.025 filas contiene solo 302 registros unicos, lo que infla artificialmente las metricas hasta AUROC 0,999 en particiones aleatorias. Con duplicados eliminados, el mismo pipeline obtiene 0,909. El modelo se evalua con validacion leave-one-hospital-out, revelando que la calibracion no se transfiere entre centros hospitalarios, un hallazgo relevante para quien trabaje con datos clinicos tabulares.

El modelo tiene 13 atributos de entrada con codificacion original UCI, admite valores faltantes como `NaN` y se distribuye en dos formatos: `model.joblib` (scikit-learn 1.6.1) y `model.json` (equivalente numerico ejecutable sin dependencias). La licencia es MIT, pero el autor advierte explicitamente que no debe usarse con fines clinicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica con pipeline de preprocesado (imputacion, escalado, one-hot encoding) |
| Parametros totales | 13 atributos de entrada; coeficientes no cuantificados en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, una fila por inferencia) |
| Tipos de cuantizacion | No aplica (pesos en punto flotante estandar de scikit-learn) |
| Idiomas soportados | No aplica (entrada tabular numerica) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (scikit-learn 1.6.1) y `model.json` (equivalente en JSON plano) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria envuelta en un `Pipeline` de scikit-learn que encadena imputacion de valores faltantes (con indicadores de ausencia), escalado de variables numericas y one-hot encoding de variables categoricas (`cp`, `restecg`, `slope`, `thal`). La variable objetivo es `num > 0`, es decir, presencia de estrechamiento angiografico superior al 50 %. Se eligio regresion logistica porque obtuvo el mejor AUROC medio en validacion leave-one-hospital-out; gradient boosting, random forest y TabPFN no superaron este resultado segun el articulo.

Los datos de entrenamiento proceden del UCI Machine Learning Repository (Janosi, Steinbrunn, Pfisterer y Detrano, 1989), con 920 registros procesados de los cuatro hospitales y 2 duplicados exactos eliminados, quedando 918 registros unicos. Los 13 atributos son `age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca` y `thal`. No se empleo RLHF ni DPO (no aplica a un clasificador tabular). La innovacion metodologica principal es la auditoria de fuga de datos y la evaluacion leave-one-hospital-out, que expone el desplazamiento de dominio entre centros y los atajos por valores faltantes (la ausencia de mediciones difiere fuertemente entre hospitales, por lo que el pipeline anade indicadores de faltante). El autor senala ademas que los codigos de `cp` estan almacenados en orden inverso a la documentacion UCI (Pattabhi, 2026, arXiv:2611.33248), aunque al aplicarse one-hot encoding las predicciones no dependen de esa lectura.

## Capacidades

- Clasificacion binaria tabular: predice probabilidad de enfermedad coronaria a partir de 13 atributos clinicos codificados.
- Manejo nativo de valores faltantes: acepta `NaN` y aplica imputacion con indicadores de ausencia.
- Equivalencia numerica entre formatos: `model.json` reproduce `model.joblib` con error maximo de 1e-9 sobre los 918 registros.
- Ejecucion sin scikit-learn: el formato JSON permite inferencia en entornos donde no se puede instalar la libreria.
- Reproducibilidad de investigacion: permite verificar las tablas del articulo y reutilizar el pipeline como linea base.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues (no aplica a un modelo tabular).

## Casos de uso

- Auditoria de fuga de datos en datasets clinicos: usar el modelo y su articulo como referencia para comprobar si un CSV propio contiene duplicados que inflan metricas; el autor ofrece un Space publico de comprobacion.
- Linea base en investigacion tabular medica: comparar nuevos clasificadores (gradient boosting, TabPFN, redes) contra esta regresion logistica bajo el mismo esquema leave-one-hospital-out.
- Docencia sobre desplazamiento de dominio: ilustrar con las cuatro filas de validacion cruzada por hospital como un AUROC alto en validacion aleatoria puede caer a 0,718 en un centro no visto.
- Estudio de calibracion de probabilidades: usar las columnas observado/esperado y pendiente de calibracion para demostrar por que una probabilidad no es un riesgo clinico transferible.
- Reproduccion de resultados publicados: cargar `model.joblib` o `model.json` y regenerar `metrics.csv` para verificar la tabla del articulo.
- Integracion en pipelines de evaluacion sin scikit-learn: desplegar `model.json` en entornos ligeros (por ejemplo, servicios en Python puro o validadores en CI) donde instalar scikit-learn no es viable.
- Pruebas de robustez ante valores faltantes: evaluar como cambia la prediccion al sustituir ceros por `NaN` en colesterol o presion arterial, simulando mediciones no realizadas.

## Benchmarks y rendimiento

Validacion leave-one-hospital-out (entrenado en tres hospitales, evaluado en el cuarto; 13 atributos, duplicados eliminados; intervalos bootstrap del 95 % entre corchetes):

| Hospital retenido | n | Prevalencia | AUROC | Brier | Observado / esperado | Pendiente de calibracion |
|---|---|---|---|---|---|---|
| Cleveland | 303 | 46 % | 0,891 [0,853, 0,925] | 0,150 | 1,39 | 0,95 |
| Hungria | 293 | 36 % | 0,904 [0,865, 0,940] | 0,130 | 0,76 | 1,22 |
| Suiza | 123 | 93 % | 0,718 [0,488, 0,937] | 0,155 | 1,36 | 0,60 |
| VA Long Beach | 199 | 74 % | 0,717 [0,635, 0,802] | 0,181 | 1,05 | 0,54 |

Validacion cruzada agrupada 5x5 (todos los hospitales mezclados): AUROC 0,904 ± 0,015, Brier 0,122 ± 0,011. AUROC out-of-fold por subgrupo: mujeres 0,916 [0,866, 0,955] (n = 193), hombres 0,882 [0,857, 0,907] (n = 725); edad < 50: 0,920, 50-59: 0,898, >= 60: 0,837 [0,774, 0,893].

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es un pipeline lineal que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y la inferencia es una multiplicacion matricial de dimension reducida.
- Opciones de despliegue: Python con scikit-learn 1.6.1 y `joblib`, o cualquier runtime que lea `model.json`. No aplica vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no publicados; por la naturaleza del pipeline (imputacion, escalado, one-hot y regresion logistica sobre 13 atributos) la inferencia por fila es del orden de microsegundos en CPU, aunque el autor no aporta cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `MHkhan50/heart-disease-uci-logreg` | Regresion logistica (sklearn) | 13 atributos | No aplica | AUROC 0,904 en CV agrupada; 0,718-0,904 en leave-one-hospital-out | MIT | Hugging Face |
| Gradient boosting (referenciado en el articulo) | Arboles potenciados | No disponible | No aplica | Inferior al logreg en AUROC medio entre hospitales segun el autor | No disponible | No disponible |
| Random forest (referenciado en el articulo) | Ensamble de arboles | No disponible | No aplica | Inferior al logreg en AUROC medio entre hospitales segun el autor | No disponible | No disponible |
| TabPFN (referenciado en el articulo) | Transformer tabular preentrenado | No disponible | No disponible | Inferior al logreg en AUROC medio entre hospitales segun el autor | No disponible | No disponible |

## Limitaciones y advertencias

- No apto para uso clinico: el autor lo declara explicitamente; no debe usarse para diagnosticar, cribar ni tratar pacientes.
- Calibracion no transferible: la relacion observado/esperado va de 0,76 (Hungria) a 1,39 (Cleveland) y la pendiente de calibracion de 0,54 (VA Long Beach) a 1,22 (Hungria); una probabilidad del modelo no es el riesgo de un paciente.
- Datos de la decada de 1980: la poblacion y las practicas clinicas no representan la atencion actual; la etiqueta es estrechamiento angiografico > 50 % en pacientes ya derivados a angiografia.
- Sesgo por hospital: el rendimiento cae drasticamente en Suiza (AUROC 0,718, intervalo muy amplio por n = 123) y VA Long Beach (0,717) frente a Cleveland y Hungria.
- Dependencia del preprocesado: ceros en colesterol o presion arterial significan "no medido" y deben pasarse como `NaN`; introducirlos como 0 altera las predicciones.
- Codificacion de `cp` ambigua: la documentacion UCI y los datos almacenados difieren (arXiv:2611.33248); no interpretar los coeficientes de `cp` segun las etiquetas oficiales.
- Riesgo al cargar `joblib`: solo debe cargarse de fuentes de confianza; `model.json` es la alternativa segura.
- Licencia MIT para modelo y codigo, pero los datos originales son CC BY 4.0 (UCI), lo que impone atribucion al reutilizarlos.
- Sin soporte de texto, vision ni idiomas: cualquier caso de uso fuera de clasificacion tabular con estos 13 atributos queda fuera de alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/heart-disease-uci-logreg
- Repositorio de codigo y tests: https://github.com/MHKhan50/Heart-Disease
- Software (Zenodo): https://doi.org/10.5281/zenodo.23833910
- Articulo (Zenodo): https://doi.org/10.5281/zenodo.23841456
- Space de comprobacion de fuga de datos: https://huggingface.co/spaces/MHkhan50/tabular-leakage-check
- Articulo sobre codificacion de `cp` (Pattabhi, 2026): https://arxiv.org/abs/2611.33248
- Dataset UCI Heart Disease: https://doi.org/10.24432/C52P4X
