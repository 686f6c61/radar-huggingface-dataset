# CHM4930/mufu

## Resumen

mufu es un modelo de prediccion de propiedades moleculares desarrollado por CHM4930 (proyecto academico alojado en GitHub bajo el repositorio IanRPage/CHM4930). No es un modelo de lenguaje: es un ensemble de regresion y clasificacion que, a partir de un unico SMILES, predice valores de pIC50 para EGFR y BACE1 (con intervalo conformal), probabilidad de actividad y las 12 tareas de Toxicidad Tox21 mas las 2 tareas de ClinTox. La version documentada es v1.1.2.

Tecnicamente fusiona tres representaciones complementarias: un embedding de SMILES congelado de MoLFormer-XL (modelo base ibm-research/MoLFormer-XL-both-10pct), una huella molecular ECFP4 y un codificador de grafos GINE. El resultado se materializa como un ensemble de 5 semillas, lo que reduce la varianza frente a un modelo individual y permite estimar incertidumbre mediante intervalos conformales calibrados.

Su relevancia actual reside en el contexto de descubrimiento de farmacos asistido por IA: ofrece predicciones de actividad y toxicidad con cuantificacion de incertidumbre en una unica llamada, compite con baselines de random forest sobre ECFP4 y se distribuye con licencia Apache 2.0. El repositorio ocupa 0,3 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 5 semillas; cada miembro fusiona MoLFormer-XL congelado (embedding de SMILES), huella ECFP4 y codificador de grafos GINE |
| Parametros totales | no disponible (depende del backbone MoLFormer-XL y de las cabezas; no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: un SMILES; no es un modelo de contexto de texto) |
| Tipos de cuantizacion | no disponible (el tag de Hugging Face indica base_model:quantized, sin detallar el esquema) |
| Idiomas soportados | no disponible (la entrada es notacion SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoints) y ONNX; ficheros JSON auxiliares (`_mc_dropout.json`, `mufu_ensemble.json`) que solo funcionan como conjunto |

## Arquitectura y entrenamiento

Cada miembro del ensemble combina tres vias de representacion: el embedding de MoLFormer-XL (transformer quimico preentrenado, usado congelado), una huella ECFP4 de radio 2 y un encoder de grafos GINE sobre el grafo molecular. Sobre esta fusion se entrenan cabezas de regresion (pIC50 de EGFR y BACE1) y de clasificacion (12 ensayos Tox21 y 2 tareas ClinTox). El ensemble agrega 5 semillas: la prediccion de pIC50 es la media de los miembros y las probabilidades se promedian tras la calibracion individual de cada miembro.

La incertidumbre se modela con un intervalo conformal de la forma mu ± q · max(sigma, floor), donde sigma cuadrado suma la varianza media de MC-Dropout y la varianza entre miembros, y q se ajusta sobre validacion. El modelo se entrena sobre un dataset con sha256 b340ddf73f38e10f8b6a2948156417661a269ffc9a6d9b097b538c4690e1b041, correspondiente al commit 4a41fb8effca06f6dd1b449bae70aeb8bc8d6413 (ai_tree 1d7933db4563). La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO (no aplicable en este dominio).

## Capacidades

- Regresion de actividad: predice pIC50 para EGFR y BACE1 a partir de un SMILES.
- Clasificacion de toxicidad: 12 ensayos Tox21 y las tareas CT_TOX y FDA_APPROVED de ClinTox.
- Cuantificacion de incertidumbre: intervalos conformales calibrados por tarea, con descomposicion en varianza MC-Dropout y varianza entre miembros.
- Prediccion de probabilidad de actividad (P(active)) ademas del valor de pIC50.
- Inferencia sobre notacion SMILES; no procesa texto libre ni imagenes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un predictor supervisado de propiedades, no un modelo generativo.
- Capacidades multilingues: no aplica.

## Casos de uso

- Filtrado temprano en cribado virtual: dado un lote de SMILES candidatos, mufu devuelve pIC50 estimado para EGFR y BACE1 junto con su intervalo, lo que permite descartar compuestos con alta incertidumbre antes de sintesis.
- Priorizacion de toxicidad: las probabilidades de Tox21 y ClinTox permiten ordenar candidatos por riesgo y seleccionar los que pasan umbrales de seguridad antes de ensayos in vitro.
- Triaje con incertidumbre: el intervalo conformal sirve para decidir que moleculas requieren validacion experimental o calculo DFT, concentrando recursos en los casos ambiguos.
- Analisis de series quimicas: al predecir sobre analogos de un hit, el modelo ayuda a trazar relaciones estructura-actividad y a proponer modificaciones con mejor perfil predicho.
- Baseline reproducible en investigacion: el ensemble de 5 semillas y el baseline de random forest sobre ECFP4 documentados permiten usarlo como referencia en publicaciones de QSAR.
- Servicio interno de prediccion: la model card describe un modo de servicio con variables MUFU_HF_REPO y MUFU_MODEL_VERSION, adecuado para exponer predicciones a un pipeline de quimioinformatica.
- Validacion cruzada de modelos propios: sus metricas por scaffold split sirven para contrastar el rendimiento de alternativas desarrolladas internamente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test propio (CHM4930):

| Tarea | Metrica | Ensemble | Modelo individual (media ± std) | Baseline RF |
|---|---|---|---|---|
| BACE1 pIC50 | RMSE | 0,792 | 0,827 ± 0,012 | 0,813 |
| BACE1 pIC50 | R² | 0,614 | 0,578 ± 0,013 | 0,592 |
| EGFR pIC50 | RMSE | 0,886 | 0,919 ± 0,021 | 0,877 |
| EGFR pIC50 | R² | 0,492 | 0,453 ± 0,024 | 0,502 |
| Tox21 (macro) | ROC AUC | 0,759 | 0,733 ± 0,009 | 0,712 |
| ClinTox CT_TOX | ROC AUC | 0,846 | 0,819 ± 0,034 | 0,726 |
| ClinTox FDA_APPROVED | ROC AUC | 0,860 | 0,855 ± 0,038 | 0,577 |

Medias a lo largo de 6 scaffold splits (std entre splits, no entre semillas):

| Tarea | Metrica | Modelo individual | Baseline RF |
|---|---|---|---|
| BACE1 pIC50 | RMSE | 0,755 ± 0,041 | 0,741 ± 0,042 |
| BACE1 pIC50 | R² | 0,618 ± 0,032 | 0,633 ± 0,032 |
| EGFR pIC50 | RMSE | 0,850 ± 0,046 | 0,803 ± 0,056 |
| EGFR pIC50 | R² | 0,560 ± 0,062 | 0,607 ± 0,060 |
| Tox21 (macro) | ROC AUC | 0,793 ± 0,034 | 0,790 ± 0,045 |
| ClinTox CT_TOX | ROC AUC | 0,776 ± 0,054 | 0,751 ± 0,075 |
| ClinTox FDA_APPROVED | ROC AUC | 0,800 ± 0,053 | 0,786 ± 0,120 |

El autor indica que el split `default` es mas duro de lo habitual, por lo que las cifras de test son pesimistas. En EGFR el baseline RF supera al ensemble en R² y RMSE; en BACE1 y ClinTox el ensemble es claramente superior.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,3 GB, por lo que la inferencia cabria en GPUs de consumo con margen amplio.
- GPU recomendadas: no declaradas. Por tamano del artefacto, una RTX 3060 o superior seria suficiente; para lotes grandes conviene una A100 o H100.
- GPU de consumo: si, previsiblemente cualquier GPU con 8 GB o mas, dado el tamano del repositorio.
- Opciones de despliegue: codigo Python del repositorio (encoders.smiles_encoder, mufu.ensemble) y servicio con MUFU_HF_REPO y MUFU_MODEL_VERSION; se distribuyen pesos en PyTorch y ONNX. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mufu v1.1.2 | Ensemble MoLFormer + ECFP4 + GINE | no disponible | no aplica | Tox21 ROC AUC 0,759; ClinTox CT_TOX 0,846 | Apache 2.0 | Hugging Face, 0 descargas |
| MoLFormer-XL-both-10pct | Transformer quimico (base) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face (IBM Research) |
| Random forest sobre ECFP4 | Baseline clasico | no aplica | no aplica | Tox21 0,712; ClinTox CT_TOX 0,726; BACE1 R² 0,592 | no aplica | Implementacion propia |
| Modelo individual (1 semilla) | Igual arquitectura sin ensemble | no disponible | no aplica | Tox21 0,733; ClinTox CT_TOX 0,819 | Apache 2.0 | Incluido en el repo |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- En EGFR pIC50 el baseline de random forest supera al ensemble (R² 0,502 frente a 0,492), lo que sugiere que la ventaja del modelo no es uniforme entre tareas.
- Los ficheros solo funcionan como conjunto: cada `_mc_dropout.json` esta ajustado a su checkpoint y `mufu_ensemble.json` a esos checkpoints exactos; mezclar ficheros entre tags rompe la calibracion.
- La incertidumbre depende de la calibracion conformal sobre validacion; extrapolaciones fuera de la distribucion de entrenamiento pueden producir intervalos poco fiables.
- El modelo predice solo un conjunto fijo de dianas (EGFR, BACE1) y tareas (Tox21, ClinTox); no generaliza a otras dianas sin reentrenamiento.
- No hay informacion sobre sesgos del dataset ni sobre representatividad quimica; los scaffold splits muestran variabilidad considerable (std de hasta 0,12 en ROC AUC).
- El modelo no es generativo ni conversacional: no debe emplearse para generacion de texto, codigo ni razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MoLFormer-XL debe verificarse por separado.
- Sin descargas registradas ni validacion externa; para produccion conviene reentrenar o validar sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CHM4930/mufu
- Repositorio de codigo: https://github.com/IanRPage/CHM4930
- Modelo base: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
