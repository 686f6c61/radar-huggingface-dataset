# MHkhan50/heart-disease-uci-logreg

## Resumen

`MHkhan50/heart-disease-uci-logreg` es un modelo de clasificacion tabular basado en regresion logistica, entrenado sobre los 918 registros unicos del conjunto de datos UCI Heart Disease procedente de cuatro hospitales (Cleveland, Hungria, Suiza y VA Long Beach). Lo publica Muzammal Hussain (MHkhan50) como modelo de referencia del articulo *Duplicates, Hospital Shift and Missingness Shortcuts: A Leakage Audit and Leave-One-Hospital-Out Re-evaluation of Machine Learning on the UCI Heart Disease Data* (Zenodo, 2026).

No es un modelo de lenguaje ni una red neuronal profunda: es un pipeline de scikit-learn (imputacion, escalado, one-hot encoding y regresion logistica) empaquetado en `joblib` y replicado en JSON plano. Su relevancia no reside en el rendimiento bruto, sino en la metodologia: documenta una auditoria de fuga de datos en el popular `heart.csv` de 1.025 filas (que solo contiene 302 filas unicas) y evalua la transferencia entre hospitales mediante validacion leave-one-hospital-out, mostrando que la calibracion no se transfiere entre centros.

El modelo esta publicado explicitamente para fines de investigacion y verificacion de resultados, no para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (pipeline scikit-learn: imputacion, escalado, one-hot encoding y regresion logistica) |
| Parametros totales | no disponible (coeficientes de regresion logistica; el numero exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; 13 atributos de entrada) |
| Tipos de cuantizacion | no disponible (no aplica; artefactos `joblib` y JSON) |
| Idiomas soportados | no disponible (no aplica; entrada tabular numerica) |
| Licencia | MIT (modelo y codigo); datos UCI Heart Disease bajo CC BY 4.0 |
| Formato de pesos | `model.joblib` (scikit-learn 1.6.1) y `model.json` (equivalente en JSON plano, sin dependencia de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica clasica dentro de un pipeline de scikit-learn 1.6.1. El pipeline imputa valores ausentes (permitiendo `NaN`), anade indicadores de valores faltantes porque la ausencia de datos difiere fuertemente entre hospitales, aplica escalado, codifica `cp` mediante one-hot encoding y ajusta una regresion logistica.

Los datos de entrenamiento son los 920 registros procesados de los cuatro hospitales del UCI Heart Disease (Janosi, Steinbrunn, Pfisterer y Detrano, 1989), de los que se eliminaron 2 duplicados exactos, quedando 918 registros. La variable objetivo es `num > 0` (estrechamiento angiografico superior al 50 % en pacientes ya derivados a angiografia). Las 13 caracteristicas son `age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca` y `thal`, con sus codigos originales.

La eleccion de regresion logistica se justifica por obtener el mejor AUROC medio en los hospitales de validacion; segun el articulo, gradient boosting, random forest y TabPFN no superaron este resultado. El articulo asociado (arXiv:2611.33248, Pattabhi 2026) documenta ademas que los codigos de `cp` estan almacenados en orden inverso a la documentacion de UCI (`cp = 4` corresponderia a angina tipica), si bien el one-hot encoding hace que las predicciones no dependan de esa interpretacion.

## Capacidades

- Clasificacion binaria tabular de enfermedad cardiaca a partir de 13 atributos clinicos codificados numericamente.
- Gestion de valores ausentes mediante imputacion e indicadores de ausencia (`NaN` permitido en la entrada).
- Prediccion de probabilidad (`predict_proba`) y clase.
- Ejecucion sin scikit-learn mediante `model.json`, verificado para coincidir con `model.joblib` con tolerancia de 1e-9 en los 918 registros.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Auditoria de fuga de datos en conjuntos tabulares: el modelo y su articulo sirven como referencia para demostrar como un `heart.csv` de 1.025 filas con 302 unicas produce AUROC 0.999 en particion aleatoria frente a 0.909 tras eliminar duplicados.
- Validacion externa entre centros: util como linea base de regresion logistica para comparar tecnicas de generalizacion entre hospitales mediante leave-one-hospital-out.
- Reproducibilidad de investigacion: permite verificar los numeros publicados en el articulo sin depender de scikit-learn, cargando `model.json`.
- Docencia en evaluacion de modelos clinicos: ilustra el impacto de la calibracion (Observed/expected y pendiente de calibracion) frente a la discriminacion (AUROC).
- Comparacion de modelos tabulares: linea base sencilla frente a gradient boosting, random forest o TabPFN en tareas de clasificacion tabular con cambio de dominio.
- Revision de metodologia en publicaciones: el repositorio incluye tests y codigo para comprobar cada cifra reportada.

## Benchmarks y rendimiento

Validacion leave-one-hospital-out (entrenado en tres hospitales, evaluado en el cuarto, con los 13 atributos y duplicados eliminados; intervalos bootstrap al 95 %):

| Hospital reservado | n | Prevalencia | AUROC | Brier | Observado / esperado | Pendiente de calibracion |
|---|---|---|---|---|---|---|
| Cleveland | 303 | 46 % | 0.891 [0.853, 0.925] | 0.150 | 1.39 | 0.95 |
| Hungria | 293 | 36 % | 0.904 [0.865, 0.940] | 0.130 | 0.76 | 1.22 |
| Suiza | 123 | 93 % | 0.718 [0.488, 0.937] | 0.155 | 1.36 | 0.60 |
| VA Long Beach | 199 | 74 % | 0.717 [0.635, 0.802] | 0.181 | 1.05 | 0.54 |

Validacion cruzada agrupada 5x5 con todos los hospitales mezclados: AUROC 0.904 ± 0.015, Brier 0.122 ± 0.011.

AUROC out-of-fold por subgrupo: mujeres 0.916 [0.866, 0.955] (n = 193), hombres 0.882 [0.857, 0.907] (n = 725); edad < 50: 0.920, 50-59: 0.898, >= 60: 0.837 [0.774, 0.893].

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un pipeline de regresion logistica que se ejecuta en CPU con uso de memoria del orden de kilobytes a megas.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier equipo, incluido un portatil o un entorno sin GPU.
- Opciones de despliegue: ejecucion directa con Python y scikit-learn 1.6.1 (`joblib`), o con cualquier entorno capaz de leer JSON mediante `model.json`; integrable en APIs o scripts de analisis.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| heart-disease-uci-logreg | Regresion logistica tabular | no disponible | no aplica | AUROC 0.904 (CV agrupada); 0.717-0.904 en validacion entre hospitales | MIT | Hugging Face, GitHub |
| Gradient boosting | Arboles tabulares | no disponible | no aplica | Inferior al de regresion logistica segun el articulo | no disponible | no disponible |
| Random forest | Arboles tabulares | no disponible | no aplica | Inferior al de regresion logistica segun el articulo | no disponible | no disponible |
| TabPFN | Transformer tabular | no disponible | no disponible | Inferior al de regresion logistica segun el articulo | no disponible | no disponible |

Los tres modelos alternativos se citan como comparadores en el articulo asociado, pero no se publican sus cifras concretas en la informacion disponible.

## Limitaciones y advertencias

- No apto para uso clinico: no debe emplearse para diagnosticar, cribar ni tratar a pacientes. Las probabilidades no representan el riesgo real de un paciente.
- Datos de la decada de 1980 y etiqueta definida como estrechamiento angiografico > 50 % en pacientes ya derivados a angiografia, lo que sesga la poblacion.
- La calibracion no se transfiere entre hospitales: los valores Observado/esperado van de 0.76 a 1.39 y la pendiente de calibracion de 0.54 a 1.22, con AUROC que cae a 0.718-0.717 en Suiza y VA Long Beach.
- Riesgo de interpretacion erronea de los coeficientes de `cp`: los codigos estan invertidos respecto a la documentacion de UCI (arXiv:2611.33248).
- Un valor de 0 en colesterol o presion arterial significa "no medido" y debe pasarse como `NaN`.
- Restricciones de licencia: el modelo y el codigo son MIT, pero los datos de origen son CC BY 4.0 y requieren atribucion.
- Seguridad al cargar artefactos: solo deben cargarse ficheros `joblib` de fuentes de confianza; `model.json` es la alternativa segura.
- El modelo no ofrece capacidades de lenguaje, vision ni agentes; su alcance se limita a clasificacion tabular con 13 atributos.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/heart-disease-uci-logreg
- Repositorio de codigo y tests: https://github.com/MHKhan50/Heart-Disease
- Software (Zenodo): https://doi.org/10.5281/zenodo.23833910
- Articulo (Zenodo): https://doi.org/10.5281/zenodo.23841456
- Articulo sobre codificacion de `cp` (arXiv): https://arxiv.org/abs/2611.33248
- Conjunto de datos UCI Heart Disease: https://doi.org/10.24432/C52P4X
- Demo de comprobacion de fuga tabular: https://huggingface.co/spaces/MHkhan50/tabular-leakage-check
- Perfil del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
- ORCID: https://orcid.org/0009-0001-2570-5686
