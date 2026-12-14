# HassanB4/warfarisk-autogluon-6256

## Resumen

WarfaRisk es un modelo de regresion tabular para la prediccion de la dosis semanal estable de warfarina a partir de variables clinicas y geneticas. Lo desarrolla un equipo de la Universidad Alfaisal de Riad (Hassan Barmandah, Omar Abdullah Bawazir, Siraj Aldeen Marghalani, Moath Shaat, Abdullah N. Alkattan y Mariam M. AlEissa) en colaboracion con otras instituciones saudies. No es un modelo de lenguaje: es un `TabularPredictor` de AutoGluon entrenado sobre la cohorte IWPC-6256 del International Warfarin Pharmacogenetics Consortium.

El problema que aborda es el ajuste de dosis de un anticoagulante con margen terapeutico estrecho, donde la variabilidad individual depende de factores clinicos y de polimorfismos en CYP2C9 y VKORC1. El modelo combina ambos tipos de variables y alcanza un MAE de 8,552 mg/semana y un R² de 0,475 en el conjunto de test retenido, el mejor resultado entre nueve arquitecturas evaluadas sobre tres conjuntos de caracteristicas.

Es relevante como artefacto de investigacion reproducible: el repositorio documenta el pipeline completo, la ablacion genetics-vs-clinica y una auditoria de fuga de datos de 11 comprobaciones. El autor advierte explicitamente que no es una herramienta clinica validada y que carece de estatus regulatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble tabular de AutoGluon (`WeightedEnsemble_L2` sobre `RealTabPFN-v2_c1`, peso 1.0) |
| Parametros totales | no disponible (no es una red neuronal con parametros declarados; artefacto de 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (pickles de AutoGluon, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | en (documentacion y nombres de caracteristicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | pickles de AutoGluon (cargados via `TabularPredictor.load`) |

## Arquitectura y entrenamiento

El modelo es un ensemble ponderado construido por AutoGluon 1.5.0 con el preset `extreme_quality` y un limite de tiempo de 600 segundos. El ensemble final selecciono `RealTabPFN-v2_c1` con peso 1.0, es decir, en la practica el predictor se comporta como un TabPFN v2 ajustado sobre las caracteristicas combinadas. Se excluyeron los tipos de modelo TABDPT, TABICL, TABM y MITRA porque TABDPT excedia su franja de tiempo en mas de 15 minutos y el `time_limit` de AutoGluon solo se comprueba entre modelos.

Los datos provienen de la cohorte IWPC-6256: 6.037 pacientes tras limpieza, con particion 80/20 a nivel de paciente (semilla 20260725), resultando en 4.830 muestras de entrenamiento y 1.207 de test. Las caracteristicas de entrada son edad (por bandas), peso, altura, indicacion de anticoagulacion, comorbilidades (diabetes, insuficiencia cardiaca, tabaquismo), comedication (amiodarona, estatinas, inductores enzimaticos), consenso de alelos CYP2C9 y consenso de VKORC1 -1639 (rs9923231). La ingenieria exacta de caracteristicas esta en `src/warfarisk/phase3_genetics_ablation.py`. El repositorio no incluye los datos de entrenamiento. Se realizo una auditoria de fuga de datos con 11 comprobaciones, todas superadas.

## Capacidades

- Regresion tabular supervisada: predice la dosis semanal estable de warfarina en mg/semana a partir de un DataFrame con las caracteristicas clinicas y geneticas indicadas.
- Integracion de senal genetica: el conjunto combinado supera a los conjuntos solo-clinico y solo-genetico de la misma familia de arquitectura, lo que indica que el genotipo aporta informacion mas alla de las variables clinicas.
- Carga programatica sencilla mediante `snapshot_download` y `TabularPredictor.load`, con prediccion directa sobre un DataFrame.
- Capacidad de calibracion por estratos de ancestria documentada en el articulo asociado (segun el titulo de la publicacion).
- Explicabilidad: el pipeline del repositorio incluye analisis de importancia de caracteristicas y ablaciones.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: no es un modelo generativo.
- Multilingue: no aplica; el modelo no procesa texto libre.

## Casos de uso

- Investigacion farmacogenomica: replicar o extender el analisis de ablacion clinical-vs-genetic sobre IWPC-6256 para estudiar cuanto aporta CYP2C9/VKORC1 frente a variables clinicas en la prediccion de dosis.
- Evaluacion de metodologias de AutoML: usar el artefacto como referencia reproducible de un `extreme_quality` con particion a nivel de paciente, util para comparar pipelines alternativos bajo el mismo protocolo y semilla.
- Docencia en bioestadistica y machine learning clinico: ejemplo realista de regresion tabular con fuga de datos controlada, metricas PW20 y comparacion frente a ecuaciones publicadas.
- Desarrollo de sistemas de apoyo a la decision (no certificados): integrar el predictor como componente de un prototipo de soporte que muestre una estimacion de dosis junto a la ecuacion IWPC para contraste.
- Analisis de calibracion por subgrupos: estudiar el comportamiento del modelo en estratos de ancestria y detectar sesgos de rendimiento antes de plantear validaciones prospectivas.
- Benchmark de modelos tabulares fundacionales: comparar TabPFN v2 frente a CatBoost, XGBoost o MLP en un problema de regresion con n≈6.000 y caracteristicas mixtas (categoricas y numericas).
- Generacion de hipotesis para diseno de ensayos: identificar que combinaciones de comorbilidad y comedication desplazan mas la prediccion y priorizar su estudio prospectivo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el test retenido de IWPC-6256 (n=1.207):

| Metrica | Valor |
|---|---|
| MAE (mg/semana) | 8,552 |
| R² | 0,475 |
| PW20 (predicciones dentro del 20% de la dosis real) | 0,466 |

Comparativa con otras arquitecturas sobre el conjunto combinado de caracteristicas:

| Modelo | MAE | R² | PW20 |
|---|---|---|---|
| AutoGluon `extreme_quality` (este modelo) | 8,552 | 0,475 | 0,466 |
| TabPFN | 8,664 | 0,463 | 0,446 |
| CatBoost | 8,762 | 0,454 | 0,455 |
| Stacking ensemble | 9,046 | 0,431 | 0,447 |
| MLP | 9,006 | 0,412 | 0,445 |
| Regresion lineal | 9,078 | 0,419 | 0,445 |
| Random forest | 9,214 | 0,415 | 0,428 |
| XGBoost | 10,047 | 0,312 | 0,407 |
| Elastic net | 10,440 | 0,272 | 0,374 |

Comparativa con las lineas base de la fase 1:

| Sistema | MAE | R² | PW20 |
|---|---|---|---|
| Dosis mediana ingenua | 12,339 | -0,048 | 0,342 |
| Regresion lineal solo clinica | 10,860 | 0,222 | 0,354 |
| Ecuacion publicada del IWPC | 9,177 | 0,413 | 0,429 |
| AutoGluon `extreme_quality` (este modelo) | 8,552 | 0,475 | no disponible en el extracto |

El umbral de aceptabilidad clinica del IWPC es PW20 = 0,50; el modelo se queda en 0,466 y no lo alcanza.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el artefacto ocupa 0,2 GB en disco y la inferencia es CPU-bound sobre un DataFrame pequeno.
- GPU: no necesaria para servir predicciones. TabPFN v2 puede aprovechar GPU, pero el volumen de datos (miles de filas) no lo exige.
- Cabe en cualquier equipo consumer: CPU moderna con 4-8 GB de RAM es suficiente; una GPU consumer (RTX 3060 o superior) solo aportaria ventaja si se reentrena el ensemble.
- Despliegue: carga mediante `autogluon.tabular.TabularPredictor` en Python 3.11 con AutoGluon 1.5.0. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no publicados. Por la naturaleza del artefacto se espera latencia de milisegundos por lote pequeno, pero no hay cifras oficiales.
- Advertencia de seguridad: AutoGluon almacena los modelos como pickles y cargarlos puede ejecutar codigo; cargar solo desde este repositorio de confianza.

## Comparativa con modelos similares

| Modelo | Tipo | MAE (IWPC-6256) | R² | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WarfaRisk (este modelo) | AutoGluon `extreme_quality` sobre TabPFN v2 | 8,552 | 0,475 | Apache 2.0 | Hugging Face + GitHub |
| TabPFN (referencia) | Prior-fitted network tabular | 8,664 | 0,463 | no disponible en la informacion | no disponible en la informacion |
| CatBoost (referencia) | Gradient boosting | 8,762 | 0,454 | no disponible en la informacion | no disponible en la informacion |
| Ecuacion publicada del IWPC | Modelo farmacogenetico parametrico | 9,177 | 0,413 | no disponible en la informacion | Publicacion cientifica |

La comparacion se limita al mismo cohorte y conjunto de caracteristicas; no se dispone de datos de estos modelos sobre otros cohortes de warfarina en la informacion proporcionada.

## Limitaciones y advertencias

- No es una herramienta clinica validada: no ha sido evaluada de forma prospectiva y carece de estatus regulatorio, segun advierte el propio autor.
- No alcanza el umbral de aceptabilidad clinica del IWPC: PW20 de 0,466 frente al 0,50 exigido.
- Datos de entrenamiento no incluidos en el repositorio, lo que limita la reproduccion completa sin acceso a la cohorte IWPC original.
- Riesgo de sobreajuste a la cohorte IWPC-6256: la particion es unica (semilla 20260725) y no se reportan intervalos de confianza ni validacion cruzada multiple.
- Sesgos potenciales por ancestria: el titulo del articulo asociado sugiere calibracion estratificada por ancestria, pero no se aportan resultados por subgrupo en el extracto disponible.
- Metricas no verificadas: los valores de MAE, R² y PW20 estan declarados por el autor y marcados como `verified: false` en el model-index.
- Carga insegura de pickles: solo debe cargarse desde el repositorio oficial de confianza.
- Ambito restringido a warfarina y a las caracteristicas listadas; no generaliza a otros anticoagulantes ni a poblaciones fuera de la cohorte de entrenamiento.
- Idiomas: la documentacion esta solo en ingles; el modelo no procesa texto, por lo que el soporte multilingue no aplica.
- Licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero ello no sustituye la validacion regulatoria necesaria para uso clinico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HassanB4/warfarisk-autogluon-6256
- Repositorio de codigo: https://github.com/HasanBGit/WarfaRisk
- Coleccion en Hugging Face: https://huggingface.co/collections/HassanB4/beyond-mae-ancestry-stratified-warfarin-dose-prediction-6a79b7f715e8533e72db4b4e
- Ingenieria de caracteristicas (fase 3): https://github.com/HasanBGit/WarfaRisk/blob/main/src/warfarisk/phase3_genetics_ablation.py
- Notas de resultados: https://github.com/HasanBGit/WarfaRisk/blob/main/docs/RESULTS.md
- Problemas conocidos: https://github.com/HasanBGit/WarfaRisk/blob/main/docs/KNOWN_ISSUES.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
