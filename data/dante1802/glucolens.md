# Dante1802/GlucoLens

## Resumen

GlucoLens V3-C es un modelo de clasificación tabular para cribado de diabetes y prediabetes en tres clases a partir de valores puros de hemoglobina glicosilada (HbA1c), desarrollado por Dante1802. El modelo se optimizó para la aplicación GlucoLens basada en Streamlit y combina 48 boosters nativos de CatBoost, LightGBM y XGBoost en un comité calibrado de 5 folds, con un total de 64 características clínicas, antropométricas y bioquímicas.

La versión V3-C está diseñada para ejecutarse íntegramente en CPU, sin dependencias de PyTorch, ONNX o Cleanlab. El bundle pesa aproximadamente 90,2 MB y contiene 110 archivos, entre ellos el manifiesto de esquema, artefactos nativos por fold y un fondo SHAP. La salida es una clasificación en tres clases (normal, prediabetes, diabetes) con probabilidades calibradas y una regla secundaria de derivación selectiva.

El modelo está pensado para uso educativo y de investigación, y no constituye diagnóstico médico ni sustituye una prueba de laboratorio de HbA1c.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Comité de GBDT puro de 5 folds calibrado con 48 boosters nativos (CatBoost, LightGBM, XGBoost) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (modelo tabular) |
| Tipos de cuantización | No aplica (modelo tabular) |
| Idiomas soportados | Inglés, vietnamita |
| Licencia | MIT |
| Formato de pesos | Artefactos nativos CatBoost (.cbm), LightGBM (.txt) y XGBoost (.ubj), más JSON de manifiesto y Parquet para el fondo SHAP |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura denominada `pure_gbdt_committee`: un comité de 5 folds calibrados que integra 48 boosters nativos activos repartidos entre CatBoost, LightGBM y XGBoost. La calibración se realiza por fold mediante `CumulativeLogisticPAVCalibrator`, agregada a lo largo de 5 folds externos. La regla de decisión final combina las probabilidades calibradas mediante argmax con multiplicadores por clase `[1.0, 1.80124086, 1.73283657]`.

El objetivo es `pure_hba1c_012`, con tres clases definidas por cortes de laboratorio: clase 0 (normal, HbA1c < 5,7 %), clase 1 (prediabetes, 5,7 % ≤ HbA1c < 6,5 %) y clase 2 (diabetes, HbA1c ≥ 6,5 %). La población de entrenamiento y evaluación procede de NHANES 2021-2023, restringida a adultos en ayunas de al menos 8 horas, no diagnosticados previamente por un clínico y no embarazadas. El modelo utiliza 64 características clínicas, antropométricas, de estilo de vida, hemograma, bioquímica, lípidos y biomarcadores derivados, como FPG_bridged, TG_bridged, INS_bridged, WHtR, MAP, eGFR CKD-EPI 2021, TyG, HOMA-IR, HOMA-B, QUICKI y AIP.

El conjunto de desarrollo externo de referencia (n = 14.424) reporta LogLoss de 0,4616, Brier multiclase de 0,2903 y ECE-10 adaptativo de 0,0065. La evaluación final se realizó sobre un holdout temporal bloqueado de NHANES 2021-2023 (n = 2.159). No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación, algo que no aplica a un modelo GBDT tabular.

## Capacidades

- Clasificación tabular multiclase en tres clases de cribado de HbA1c (normal, prediabetes, diabetes).
- Generación de probabilidades calibradas por clase mediante calibración logística acumulada PAV.
- Regla secundaria de derivación selectiva (S2) basada en el margen logarítmico simplex con umbral de referencia `0,59366919`.
- Explicabilidad exacta en espacio de probabilidad mediante SHAP con `KernelExplainer`, incluyendo verificación de aditividad.
- Ejecución íntegra en CPU sin dependencias de PyTorch, ONNX o Cleanlab.
- Soporte de dos idiomas declarados (inglés y vietnamita) para documentación y uso en la aplicación.
- Tamaño del bundle de aproximadamente 90,2 MB con 110 archivos y esquema versionado (`schema_version = "3.0.0"`).

## Casos de uso

- Cribado preliminar en aplicaciones de investigación clínica: el modelo puede procesar 64 variables de laboratorio y generar una probabilidad calibrada por clase, lo que permite priorizar pacientes en estudios prospectivos sin sustituir la prueba de HbA1c.
- Herramienta educativa para estudiantes de medicina y salud pública: la aplicación Streamlit puede mostrar la predicción junto con atribuciones SHAP exactas para explicar cómo cada variable contribuye a la clasificación.
- Análisis retrospectivo de cohortes NHANES: el comité permite reproducir evaluaciones de cribado en poblaciones adultas en ayunas con métricas ponderadas por encuesta y estimaciones jackknife.
- Sistemas de triaje asistido en entornos de recursos limitados: la latencia de predicción de 9,39 ms en p50 (y 10,63 ms en p95) y la ejecución solo en CPU facilitan el despliegue en portátiles o servidores sin GPU.
- Evaluación de biomarcadores derivados: el modelo incorpora variables como TyG, HOMA-IR, HOMA-B, QUICKI, AIP y eGFR CKD-EPI 2021, lo que sirve para estudiar su valor incremental frente a la glucosa en ayunas sola.
- Investigación sobre calibración y equidad: las métricas de calibración (ECE-10 adaptativo de 0,0399 en holdout) y las comparaciones frente a cortes ADA de FPG permiten analizar el comportamiento del cribado en subgrupos.
- Auditoría de explicabilidad en salud: el benchmark de SHAP exacto con error de aditividad máximo inferior a 5 permite integrar explicaciones locales en informes de validación de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el holdout temporal bloqueado de NHANES 2021-2023 (n = 2.159; clase 0: 1.666, clase 1: 455, clase 2: 38):

| Métrica | Valor | Notas |
|---|---:|---|
| Macro-F1 no ponderado (principal) | 0,65788 | IC BCa [0,6020, 0,7115]; percentil [0,5994, 0,7066] |
| Macro-F1 ponderado por encuesta (jackknife) | 0,672278 | IC 95 % [0,6061, 0,7385]; SE 0,0311, df = 15 |
| ROC-AUC OvR | 0,87771 | — |
| F1 clase 0 / 1 / 2 | 0,8421 / 0,5453 / 0,5862 | — |
| Recall clase 0 / 1 / 2 | 0,7893 / 0,6813 / 0,4474 | Clase 2 IC [0,2895, 0,6053] |
| PR-AUC clase 1 / clase 2 | 0,5113 / 0,7476 | — |
| LogLoss / Brier / ECE-10 adaptativo | 0,4350 / 0,2740 / 0,0399 | Holdout n = 2.159 |
| Δ Macro-F1 frente a cortes ADA de FPG (0,5726) | +0,0853 | IC bootstrap emparejado [0,0313, 0,1299] |
| Δ Macro-F1 frente a FPG solo calibrado (0,5826) | +0,0753 | IC bootstrap emparejado [0,0429, 0,1117] |
| Triaje secundario S2 (Macro-F1 solo-auto) | 0,7048 | Cobertura 71,10 %; tasa de derivación 28,90 % con τ_ref = 0,5937 |

El autor califica el resultado como Tier 3: el estimador puntual de 0,6579 queda por debajo del objetivo aspiracional de 0,80 (brecha de 0,1421), lo que atribuye al solapamiento clínico inherente en torno a los cortes de HbA1c de 5,7 % y 6,5 % (in_band_macro_f1 = 0,4243, n = 505).

Benchmarks de latencia y SHAP exacto en CPU (Windows 11, Intel Core, 16 CPUs lógicas, Python 3.12.10, 10 llamadas de calentamiento y 200 cronometradas):

| Benchmark | p50 | p95 | Media | Máximo | Estado |
|---|---:|---:|---:|---:|---|
| Carga en frío | — | — | 1315,39 ms | — | — |
| Solo predicción (`predict_with_triage`) | 9,39 ms | 10,63 ms | 9,47 ms | 12,49 ms | — |
| SHAP exacto `KernelExplainer` extremo a extremo (`bg_n=25`, `nsamples=140`) | 769,41 ms | 895,27 ms | 772,83 ms | 919,06 ms | Latencia > 150 ms |
| Error de aditividad SHAP (`max |p - (E[p] + Σφ)|`) | — | — | — | 5 (valor truncado en la información disponible) | — |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo funciona íntegramente en CPU y no requiere GPU.
- GPU recomendadas: no procede. No hay dependencias de PyTorch, ONNX ni Cleanlab.
- Cabe en hardware consumer: sí, en cualquier CPU x86 moderno. El benchmark se realizó en un Intel Core con 16 CPUs lógicas.
- Opciones de despliegue: ejecución nativa mediante la librería CatBoost y los artefactos LightGBM y XGBoost, integración en la aplicación Streamlit GlucoLens y carga desde el bundle de 90,2 MB con `bundle_manifest.json`.
- Latencia medida: p50 de 9,39 ms y p95 de 10,63 ms para predicción sola; p50 de 769,41 ms y p95 de 895,27 ms para SHAP exacto extremo a extremo; carga en frío de 1315,39 ms.
- Throughput: no disponible en la información proporcionada.
- Memoria: no disponible; el bundle ocupa aproximadamente 90,2 MB en disco.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlucoLens V3-C | Comité GBDT (CatBoost, LightGBM, XGBoost) | 64 características clínicas y bioquímicas | Macro-F1 no ponderado 0,65788; ROC-AUC OvR 0,87771 | MIT | Hugging Face (Dante1802/GlucoLens) |
| Cortes ADA de FPG (referencia del autor) | Regla clínica | Glucosa en ayunas | Macro-F1 0,5726 | No aplica | Referencia clínica |
| FPG solo calibrado (referencia del autor) | Modelo calibrado de una variable | Glucosa en ayunas | Macro-F1 0,5826 | No disponible | Referencia interna del autor |

No se dispone de información sobre otros modelos comparables de cribado de HbA1c en la documentación proporcionada.

## Limitaciones y advertencias

- Uso educativo y de investigación únicamente. El modelo no constituye diagnóstico médico ni sustituye una prueba de laboratorio de HbA1c ni la opinión de un profesional clínico.
- El rendimiento principal (Macro-F1 de 0,65788) queda por debajo del objetivo aspiracional de 0,80 declarado por el autor, con una brecha de 0,1421.
- El recall de la clase 2 (diabetes) es de 0,4474 con un intervalo de confianza amplio ([0,2895, 0,6053]), lo que indica una detección limitada de casos de diabetes en el holdout.
- El holdout tiene un fuerte desequilibrio de clases: 1.666 casos de clase 0, 455 de clase 1 y solo 38 de clase 2.
- La evaluación se restringe a población NHANES de EE. UU.: adultos en ayunas, no diagnosticados previamente por un clínico y no embarazadas. La generalización a otras poblaciones no está validada.
- El modelo espera exactamente el esquema de 64 características definido en `bundle_manifest.json`; cambios en el orden o en las unidades pueden degradar las predicciones.
- La latencia de SHAP exacto extremo a extremo supera el umbral de 150 ms (p50 de 769,41 ms), por lo que no es adecuada para explicaciones en tiempo real en rutas de baja latencia.
- Los resultados de benchmark declarados en el model-index tienen `verified: false`, es decir, no están verificados de forma independiente.
- Los sesgos conocidos del modelo no están documentados en la información disponible.
- La licencia MIT permite uso comercial, pero la propia model card restringe el uso a fines educativos y de investigación, lo que debe tenerse en cuenta antes de cualquier despliegue en producción.
- El riesgo de alucinación no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de clasificaciones erróneas en las bandas limítrofes de HbA1c.

## Enlaces

- Hugging Face: https://huggingface.co/Dante1802/GlucoLens
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
