# HassanB4/warfarisk-autogluon-1780

## Resumen

warfarisk-autogluon-1780 es un predictor tabular de regresión entrenado con AutoGluon para estimar la dosis semanal estable de warfarina a partir de variables clínicas y genotipos farmacogenómicos. Lo desarrolla un equipo de la Universidad Alfaisal (Riad) encabezado por Hassan Barmandah y Mariam M. AlEissa, en colaboración con varias instituciones saudíes, y se publica como artefacto de investigación asociado al trabajo *Beyond Mean Absolute Error: Ancestry-Stratified Calibration and Explainability for Warfarin Dosing Models*.

El modelo resuelve un problema clásico de farmacogenómica: la warfarina tiene un margen terapéutico estrecho y su dosis óptima depende de variantes en CYP2C9 y VKORC1, además de factores como edad, peso, altura y medicación concomitante. Sobre la cohorte IWPC-1780 (n=1.780) alcanza un MAE de 7,959 mg/semana y un R² de 0,480, resultados que lo sitúan ligeramente por delante del resto de arquitecturas evaluadas en ese cohorte con el mismo conjunto de características.

Es relevante como ejemplo reproducible de pipeline AutoGluon aplicado a datos biomédicos tabulares, con auditoría de fuga de datos y comparación sistemática de nueve arquitecturas sobre tres conjuntos de características. No es un modelo de lenguaje ni un transformer: es un `TabularPredictor` empaquetado como ensemble ponderado de modelos TabPFN y LightGBM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble tabular AutoGluon (`WeightedEnsemble_L2`: mezcla de `RealTabPFN-v2_r13`, `LightGBMPrep_r13` y `RealTabPFN-v2_r106`) |
| Parámetros totales | no disponible (modelo tabular; no aplica el concepto de parámetros de red) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular con un número fijo de características) |
| Tipos de cuantización | no disponible (no aplica; AutoGluon serializa en pickle) |
| Idiomas soportados | en (etiquetas y documentación; los datos son numéricos y categóricos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pickle de AutoGluon (`TabularPredictor`), repo de 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un `TabularPredictor` de AutoGluon 1.5.0 (Python 3.11) entrenado con el preset `extreme_quality` y un límite de tiempo de 600 segundos. El ensemble final es `WeightedEnsemble_L2`, que combina dos variantes de TabPFN v2 y un modelo LightGBM. Se excluyeron explícitamente los tipos TABDPT, TABICL, TABM y MITRA para mantener consistencia con el modelo gemelo entrenado sobre IWPC-6256.

Los datos provienen de la cohorte IWPC-1780 (International Warfarin Pharmacogenetics Consortium), con 1.780 pacientes divididos en 1.424 de entrenamiento y 356 de test mediante un split fijo 80/20 a nivel de identificador de paciente (semilla `20260725`), lo que evita fuga entre filas del mismo individuo. Las características combinan variables clínicas (edad, peso, altura, previamente z-scoreadas; indicadores binarios de ancestría Black y Asian; flags de amiodarona e inductores enzimáticos) con genotipos (consenso CYP2C9, flags VKORC1.AA y VKORC1.AG). Se realizó una auditoría de fuga de datos con 11 comprobaciones, todas superadas. No hay información sobre RLHF ni ajuste por preferencias, algo que no aplica a este tipo de modelo.

## Capacidades

- Regresión tabular: predice la dosis semanal estable de warfarina en mg/semana a partir de un DataFrame con las características clínicas y genéticas especificadas.
- Integración de información clínica y farmacogenómica: el conjunto combinado supera al clínico solo (R² 0,296) y al genético solo (R² 0,313) en el mismo cohorte.
- Carga directa mediante `TabularPredictor.load()` tras descargar el repositorio con `snapshot_download`.
- Predicción por lotes sobre DataFrames de pandas con el esquema de features documentado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica; el modelo no procesa texto libre.
- Capacidades especiales: no dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Investigación en farmacogenómica: replicar o comparar el pipeline sobre IWPC-1780 para estudiar el efecto de añadir genotipos CYP2C9 y VKORC1 frente a modelos solo clínicos, usando las métricas MAE, R² y PW20 como referencia.
- Baseline en estudios de dosificación de anticoagulantes: servir como punto de partida cuantitativo (MAE 7,959) frente al que evaluar modelos nuevos sobre el mismo split y cohorte.
- Análisis de calibración por ancestría: el modelo forma parte de un trabajo sobre calibración estratificada, por lo que puede usarse para reproducir los análisis de equidad entre subgrupos de ancestría declarada.
- Docencia y experimentación con AutoGluon: ejemplo completo de uso del preset `extreme_quality` con límite de tiempo, exclusión de tipos de modelo y auditoría de fuga a nivel de paciente.
- Comparación de arquitecturas tabulares: benchmark reproducible de nueve familias (TabPFN, CatBoost, XGBoost, random forest, MLP, elastic net, regresión lineal, stacking y AutoGluon) sobre un dataset público concreto.
- Prototipado de herramientas de apoyo a la decisión: únicamente en entornos de investigación y con datos previamente armonizados al esquema z-scoreado; no debe emplearse para ajustar dosis reales de pacientes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el conjunto de test de IWPC-1780 (n=356):

| Métrica | Valor |
|---|---|
| MAE (mg/semana) | 7,959 |
| R² | 0,480 |
| PW20 (proporción dentro del 20 % de la dosis real) | 0,497 |

Comparativa con otros modelos sobre el mismo cohorte y conjunto de características combinado:

| Modelo | MAE | R² | PW20 |
|---|---|---|---|
| AutoGluon `extreme_quality` (este modelo) | 7,959 | 0,480 | 0,497 |
| Stacking ensemble | 7,993 | 0,479 | 0,514 |
| TabPFN | 8,018 | 0,477 | 0,483 |
| Regresión lineal | 8,070 | 0,474 | 0,511 |
| CatBoost | 8,205 | 0,451 | 0,492 |
| Random forest | 8,940 | 0,370 | 0,444 |
| MLP | 9,231 | 0,320 | 0,447 |
| Elastic net | 9,404 | 0,286 | 0,449 |
| XGBoost | 10,583 | 0,165 | 0,396 |

El umbral de aceptabilidad clínica de IWPC para PW20 es 0,50; este modelo obtiene 0,497, justo por debajo, mientras que el stacking ensemble (0,514) y la regresión lineal (0,511) lo superan en esa métrica concreta.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es sobre CPU y el modelo ocupa 0,2 GB en disco.
- GPU recomendadas: no requiere GPU; AutoGluon puede ejecutar en CPU. El entrenamiento se completó con un límite de 600 segundos, lo que sugiere que es viable en una máquina de trabajo convencional.
- GPU de consumo: irrelevante para la inferencia; cualquier CPU moderna con suficiente RAM para cargar el predictor y el DataFrame es suficiente.
- Opciones de despliegue: `TabularPredictor.load()` de AutoGluon directamente en Python; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | MAE (IWPC-1780) | R² | PW20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| warfarisk-autogluon-1780 | Ensemble AutoGluon (TabPFN + LightGBM) | 7,959 | 0,480 | 0,497 | Apache 2.0 | Hugging Face |
| Stacking ensemble (mismo estudio) | Ensemble apilado | 7,993 | 0,479 | 0,514 | no disponible | Referenciado en el estudio |
| TabPFN (mismo estudio) | Transformer tabular preentrenado | 8,018 | 0,477 | 0,483 | no disponible en esta ficha | Referenciado en el estudio |
| CatBoost (mismo estudio) | Gradient boosting | 8,205 | 0,451 | 0,492 | no disponible en esta ficha | Referenciado en el estudio |

Las alternativas comparadas son las evaluadas por los propios autores sobre el mismo cohorte y split; no se dispone de datos de otros modelos públicos de dosificación de warfarina con los que comparar directamente en esta información.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no es una herramienta clínica validada, no ha sido evaluado de forma prospectiva y carece de estatus regulatorio.
- PW20 de 0,497, por debajo del umbral de aceptabilidad clínica de IWPC (0,50); el modelo no es el mejor en esa métrica dentro del propio estudio.
- Escala de entrada crítica: las variables continuas están previamente z-scoreadas; alimentar valores clínicos en bruto produce predicciones inválidas.
- No incluye los datos de entrenamiento en el repositorio, lo que limita la reproducibilidad completa sin acceso a IWPC-1780.
- Riesgo de seguridad al cargar pickles: AutoGluon serializa en pickle y cargar un pickle puede ejecutar código; solo debe cargarse desde este repositorio de confianza.
- Sesgos de cohorte: los datos provienen de IWPC-1780, con indicadores binarios de ancestría (Black, Asian) y sin información sobre otros grupos; la calibración por subgrupo es precisamente el objeto del trabajo, lo que sugiere posibles disparidades.
- Cobertura limitada de idioma y de tipos de entrada: solo etiquetas en inglés y features tabulares concretas; no procesa texto ni datos no estructurados.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero ello no exime de las responsabilidades regulatorias y clínicas asociadas a cualquier uso sanitario.
- Sin métricas de latencia, throughput ni pruebas de estrés publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HassanB4/warfarisk-autogluon-1780
- Repositorio de código: https://github.com/HasanBGit/WarfaRisk
- Script de ingeniería de características (fase 3): https://github.com/HasanBGit/WarfaRisk/blob/main/src/warfarisk/phase3_genetics_ablation.py
- Notas de resultados: https://github.com/HasanBGit/WarfaRisk/blob/main/docs/RESULTS.md
- Problemas conocidos: https://github.com/HasanBGit/WarfaRisk/blob/main/docs/KNOWN_ISSUES.md
- Colección en Hugging Face: https://huggingface.co/collections/HassanB4/beyond-mae-ancestry-stratified-warfarin-dose-prediction-6a79b7f715e8533e72db4b4e
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
