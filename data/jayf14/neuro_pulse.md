# JayF14/Neuro_Pulse

## Resumen

Neuro_Pulse es un repositorio de modelos de clasificacion tabular orientados a la prediccion de crisis epilepticas a partir de caracteristicas extraidas de senales EEG. Lo desarrolla JayF14 (usuario JayD108 en GitHub) y se publica bajo licencia ODC-By 1.0. No es un modelo de lenguaje ni una red neuronal profunda: los artefactos principales son clasificadores XGBoost entrenados sobre caracteristicas tabulares derivadas del CHB-MIT Scalp EEG Database v1.0.0 de PhysioNet.

El modelo principal, `apala_xgb_v1.json`, es un XGBoost de 500 arboles y profundidad 6 entrenado sobre 590 caracteristicas de los 24 pacientes del dataset. Su rendimiento real en validacion leave-one-patient-out (LOPO) es moderado: ROC-AUC medio de 0,56, mediana 0,59 y rango de 0,26 a 0,71 por paciente. El repositorio incluye tambien un modelo V1 original de 180 caracteristicas entrenado solo con el paciente chb01, con ROC-AUC de 0,998 en ese mismo paciente, pero que no generaliza a otros.

Su relevancia es acotada y de caracter investigador: el propio autor lo etiqueta como prototipo de investigacion y advierte explicitamente de que no es un dispositivo medico ni debe usarse para decisiones clinicas. Resulta util como referencia metodologica sobre generalizacion entre pacientes en prediccion de crisis, y como ejemplo de las limitaciones de los enfoques tabulares clasicos frente a datos EEG heterogeneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles (XGBoost); ensembles de stacking en versiones V1 |
| Parametros totales | no disponible (modelo basado en arboles, no aplica el concepto de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada tabular de 590 caracteristicas en apala_xgb_v1; 180 en xgboost_model.pkl) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | ODC-By 1.0 |
| Formato de pesos | JSON nativo de XGBoost (`apala_xgb_v1.json`); pickle (`.pkl`) para `xgboost_model.pkl`, `master_model.pkl` y `ensemble_model.pkl` |

## Arquitectura y entrenamiento

No se trata de un transformer ni de una red neuronal. El modelo principal es un XGBoost con 500 arboles de profundidad maxima 6, entrenado sobre 590 caracteristicas tabulares derivadas de senales EEG del CHB-MIT Scalp EEG Database v1.0.0. El entrenamiento cubre los 24 pacientes del dataset y la evaluacion se realiza mediante validacion leave-one-patient-out, es decir, entrenando con todos los pacientes menos uno y evaluando en el excluido. Los datos de caracteristicas procesadas se distribuyen en un repositorio de dataset separado (`JayF14/chb-mit-preprocessed-eeg`), no en este repositorio de modelos.

El repositorio incluye ademas versiones V1: un XGBoost de 180 caracteristicas entrenado unicamente con el paciente chb01, y dos ensembles de stacking (`master_model.pkl` y `ensemble_model.pkl`) que requieren scikit-learn para cargarse. La model card no detalla el proceso de ingenieria de caracteristicas, la composicion exacta del dataset ni si hubo tecnicas de balanceo o calibracion. Tampoco se documenta ningun proceso de ajuste fino supervisado adicional, RLHF ni innovaciones como decodificacion especulativa, al no ser aplicables a este tipo de modelo.

## Capacidades

- Clasificacion tabular binaria orientada a la prediccion de crisis epilepticas a partir de caracteristicas EEG.
- Inferencia sobre vectores de 590 caracteristicas con el modelo APALA y de 180 con el modelo V1.
- Carga mediante la libreria XGBoost en formato JSON nativo, sin dependencia de pickle para el modelo principal.
- Evaluacion por paciente mediante artefactos LOPO (`apala_xgb_v1_lopo.json`).
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible; no es un modelo generativo.
- Capacidades multilingues: no disponible; solo etiquetas y documentacion en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en prediccion de crisis epilepticas: el modelo sirve como linea base reproducible para comparar tecnicas de extraccion de caracteristicas EEG y estrategias de generalizacion entre pacientes, usando la validacion LOPO documentada.
- Docencia y formacion en machine learning aplicado a salud: util para ilustrar el problema de la fuga de informacion y la diferencia entre rendimiento intra-paciente (ROC-AUC 0,998 en chb01) e inter-paciente (ROC-AUC medio 0,56).
- Prototipado de dashboards clinicos de investigacion: la model card indica que el modelo APALA alimenta un dashboard llamado APALA, por lo que puede integrarse en entornos de visualizacion de senales y predicciones.
- Benchmarking de pipelines de ingenieria de caracteristicas: permite evaluar si nuevas caracteristicas derivadas del EEG mejoran el ROC-AUC LOPO respecto a las 590 caracteristicas de referencia.
- Reproducibilidad de estudios con CHB-MIT: al distribuir solo caracteristicas procesadas y no las grabaciones `.edf` originales, facilita la replicacion de experimentos respetando la procedencia de datos de PhysioNet.
- Analisis de sesgo entre pacientes: el rango de ROC-AUC por paciente (0,26 a 0,71) permite estudiar que subgrupos o morfologias de senal degradan el rendimiento y orientar futuras mejoras.

## Benchmarks y rendimiento

| Modelo | Entrenamiento | Caracteristicas | ROC-AUC | Notas |
|---|---|---|---|---|
| apala_xgb_v1 | 24 pacientes | 590 | Media 0,56; mediana 0,59; rango 0,26-0,71 (LOPO) | Evaluacion leave-one-patient-out |
| xgboost_model.pkl (V1) | chb01 | 180 | 0,998 | Solo sobre chb01; no generaliza a otros pacientes |
| master_model.pkl / ensemble_model.pkl | no disponible | no disponible | no disponible | Ensembles de stacking de investigacion |

La model card declara metricas de accuracy, F1 y ROC-AUC, pero solo proporciona valores numericos de ROC-AUC. No se han publicado resultados de accuracy ni de F1 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de arboles XGBoost, la inferencia se ejecuta en CPU y el consumo de memoria depende del numero de arboles y de caracteristicas, no de VRAM.
- GPU recomendadas: no aplica para inferencia; XGBoost puede usar GPU durante el entrenamiento, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; no requiere GPU para inferencia.
- Opciones de despliegue: carga via `huggingface_hub` y `xgboost` (formato JSON nativo); los artefactos `.pkl` requieren scikit-learn. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Datos | Enfoque de evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuro_Pulse (apala_xgb_v1) | XGBoost tabular | CHB-MIT, 24 pacientes | LOPO, ROC-AUC medio 0,56 | ODC-By 1.0 | Hugging Face |
| Neuro_Pulse V1 (xgboost_model.pkl) | XGBoost tabular | CHB-MIT, chb01 | Intra-paciente, ROC-AUC 0,998 | ODC-By 1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de prediccion de crisis con EEG en la documentacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es un prototipo de investigacion y no un dispositivo medico; no debe usarse para decisiones clinicas.
- El rendimiento inter-paciente es bajo: ROC-AUC medio de 0,56 en validacion LOPO, con pacientes en los que cae hasta 0,26, apenas por encima del azar.
- El modelo V1 con ROC-AUC de 0,998 esta sobreajustado a chb01 y no generaliza a otros pacientes; no debe interpretarse como evidencia de utilidad clinica.
- Riesgo de sesgo por paciente y por morfologia de senal: la heterogeneidad entre los 24 sujetos del CHB-MIT no queda resuelta por el enfoque tabular.
- No se documentan analisis de sesgos demograficos ni de subgrupos.
- Solo documentacion en ingles; no hay soporte multilingue.
- Los artefactos `.pkl` requieren scikit-learn y presentan riesgos de seguridad y portabilidad asociados a pickle; el modelo principal en JSON evita esta dependencia.
- La licencia ODC-By 1.0 exige atribucion a CHB-MIT y PhysioNet; el repositorio no redistribuye las grabaciones `.edf` originales.
- No se especifican procesos de calibracion de probabilidades, por lo que las salidas no deben interpretarse como probabilidades clinicas fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JayF14/Neuro_Pulse
- Dataset de caracteristicas preprocesadas: https://huggingface.co/datasets/JayF14/chb-mit-preprocessed-eeg
- Codigo en GitHub: https://github.com/JayD108/Neuro_Pulse
- CHB-MIT Scalp EEG Database v1.0.0 en PhysioNet: https://physionet.org/content/chbmit/1.0.0/
- DOI del dataset: https://doi.org/10.13026/C2K01R
- Texto de la licencia ODC-By 1.0: https://opendatacommons.org/licenses/by/1.0/
