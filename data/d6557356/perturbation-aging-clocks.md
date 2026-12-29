# d6557356/perturbation-aging-clocks

## Resumen

Perturbation Aging Clocks es un paquete de benchmarks y modelos de regresión publicados por el laboratorio de Daniel Z. Bar (Gray Faculty of Medical & Health Sciences, Universidad de Tel Aviv) para auditar la respuesta de relojes transcriptómicos de envejecimiento humano a pantallas de perturbación single-cell. No es una arquitectura de red neuronal de propósito general, sino un conjunto de 11 relojes congelados (lineales Ridge y MLP residuales entrenados sobre pseudobulk y single-cell) más 62 miembros de un ensamblado Rashomon (58 estrictamente elegibles), 186 relojes nulos de diagnóstico y 56 ablaciones de cohorte, todos almacenados en `.safetensors`.

El objetivo es evaluar de forma reproducible cómo responden las predicciones de edad transcriptómica a perturbaciones genéticas (Perturb-seq) en datos humanos, aplicando un criterio estricto de elegibilidad (`passes_strict_bar`) y controles de falsificación (permutaciones de edad de donantes, ablaciones de cohorte). El paquete procede de la cohorte CELLxGENE Census LTS `2025-11-08`, con 113 conjuntos de datos contribuyentes (94 de desarrollo y 19 de test), y suma unos 0,3 GB en el repositorio Hugging Face.

Es relevante porque documenta explícitamente que los relojes pan-tejido single-cell tienen una precisión absoluta modesta de edad del donante y que las listas de perturbaciones con menor edad predicha son sensibles al muestreo celular, a la modalidad del modelo (pseudobulk frente a single-cell) y a la superposición directa con genes de estrés. La licencia MIT permite su uso y reutilización sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos lineales Ridge (pseudobulk y single-cell) y MLP residual sobre single-cell (`CleanScResMLP`); inferencia pura en NumPy más `safetensors` |
| Parametros totales | No disponible en número de parámetros; tamaño del repo 0,3 GB y pesos principales ~47 MB (11 modelos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica (pesos en precisión de tipo `safetensors`; el autor indica coincidencia con PyTorch < 5e-5 años) |
| Idiomas soportados | No disponible (modalidad biológica: transcritos humanos, ENSEMBL/HGNC) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (0 ficheros pickle) |
| Entrada | Matriz `AnnData` con recuentos UMI brutos (no log-transformados ni escalados) |
| Genes de referencia | 20 080 genes codificantes de proteína (Ensembl, CELLxGENE Census LTS 2025-11-08) |
| Criterio estricto | Flag `passes_strict_bar` en `freeze_manifest.json`; 58 miembros estrictamente elegibles del ensamblado Rashomon de 62 |
| Calibración | Metadatos embebidos `a0`, `a1`, `arm_name`, `arch`; coeficientes de sexo a cero (`b_sex = 0.0`) |
| Reproducibilidad | `SHA256SUMS.txt` para todos los ficheros del repositorio |
| Librería | `safetensors` |

## Arquitectura y entrenamiento

Los componentes principales son dos familias: relojes lineales Ridge sobre pseudobulk (`LinearPB`) y sobre perfiles single-cell (`LinearSC`), con ablaciones de brazos de features (`Arm0`, `Arm2`, `Arm3_CleanCore`) y Polyak-averaging de los modelos `LinearSC`; y cinco relojes neuronales `CleanScResMLP` (MLP residual sobre single-cell con Polyak-averaging). El modelo principal es `LinearPB_PairOnly_Arm3_CleanCore`, con pesos recalculados mediante `weight_std_recalibrated = 0.520 * weight_std` y pesos por gen publicados en `primary_linear_arm3_weights.csv`.

El entrenamiento usa datos de CELLxGENE Census LTS `2025-11-08`: 175 conjuntos bloqueados y 79 colecciones, de los cuales 113 son contribuyentes (94 de desarrollo y 19 de test). Se aplica una división bloqueante por fold con nulls de permutación de edad de donante dentro de cohorte (100 nulos PB de desarrollo completo, 10 nulos PB individuales, 25 nulos emparejados por arquitectura para `LinearSC` y 25 para `CleanScResMLP`), además de 56 ablaciones de cohorte y cola de edad (eliminación de OneK1K, AIDA, BrainPFC, Eye, Fold-0, 330 pares de edad compartida, y comparaciones `Oldest 100-600` frente a muestreos aleatorios aparcados, con modos `FullRefit` y `FixedMask`). También se incluyen 10 ensamblados nulos por permutación compartida (11 relojes por permutación, 110 relojes en total).

Los detalles de tokens de entrenamiento y procedimiento RLHF/DPO no aplican (no es un modelo de lenguaje). El autor documenta que la precisión absoluta de edad del donante es modesta y recomienda evaluar las perturbaciones candidatas tanto con relojes pseudobulk como single-cell, con submuestras de células partidas por mitades y con criterios funcionales independientes.

## Capacidades

- Predicción de edad transcriptómica de celdas single-cell humanas o de agregados pseudobulk a partir de recuentos UMI brutos.
- Puntuación por gen o grupo de perturbación (por ejemplo `--groupby gene --control non-targeting`) devolviendo desplazamientos de edad frente a controles no dirigidos.
- Integración de múltiples estimadores: `LinearPB_PairOnly_Arm3_CleanCore`, `LinearSC_PairOnly_Arm3_CleanCore`, `CleanScResMLP_PairOnly_Arm3_CleanCore`, `SC_median_8` y estadísticos del ensamblado Rashomon de 58 miembros (mediana, SD, IQR y fracción de relojes en dirección de reducción).
- Diagnóstico de falsificación: relojes nulos por permutación de edad, ablaciones de cohorte y de cola de edad, comparaciones de robustez por submuestras.
- Mapeo automático de genes por ID Ensembl (`feature_id` / `var_names`) o símbolo HGNC (`gene_name` / `var_names`) con normalización `log1p(CP10k)` de denominador limpio.
- Inferencia sin PyTorch: script `score_anndata.py` basado en NumPy y `safetensors`, tanto en CLI como en Python.
- Trazabilidad de datos: manifiesto de atribución de los 113 conjuntos contribuyentes con DOI y URL de citación oficial de CZ CELLxGENE.
- Verificación de integridad mediante sumas SHA-256.
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Auditoría de pantallas Perturb-seq: puntuar un fichero `.h5ad` con `--groupby gene --control non-targeting` para obtener desplazamientos de edad por gen perturbado con el ensamblado Rashomon y su dispersión, identificando candidatos robustos frente a los sensibles al estimador.
- Evaluación de robustez de candidatos: ejecutar relojes pseudobulk y single-cell, submuestras de células partidas por mitades y criterios funcionales independientes antes de priorizar perturbaciones, tal como recomienda el autor.
- Control de falsificación mediante permutaciones: reproducir el protocolo de nulos por permutación de edad de donante (100 nulos PB, 25 `LinearSC`, 25 `CleanScResMLP`, 10 ensamblados de permutación compartida) para fijar un umbral de significación empírico antes de declarar un efecto de rejuvenecimiento.
- Análisis de sensibilidad a cohorte: usar las 56 ablaciones (eliminación de OneK1K, AIDA, BrainPFC o Eye, Fold-0, pares de edad compartida, particiones de cola de edad) para comprobar si un hallazgo depende de un único conjunto de datos.
- Integración en pipelines de bioinformática: el script `score_anndata.py` solo requiere `safetensors`, `numpy`, `pandas`, `scipy`, `anndata` y `huggingface_hub`, por lo que puede encajarse en flujos sin GPU ni PyTorch.
- Reproducción de publicaciones: descargar el manifiesto congelado (`freeze_manifest.json`, flag `passes_strict_bar`, métricas OOB y pendientes de calibración) y las sumas SHA-256 para validar resultados frente al estudio del autor.
- Selección de genes del reloj: consultar `primary_linear_arm3_weights.csv` y `protein_coding_var.parquet` para estudiar los pesos por gen del modelo principal y su recalibración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras concretas de MMLU, HumanEval, GSM8K ni equivalentes, ni métricas numéricas de correlación edad-predicha frente a edad-del-donante. El autor indica únicamente que la precisión absoluta de edad del donante es modesta, que la inferencia en NumPy coincide con los checkpoints PyTorch originales en menos de 5e-5 años para los 11 modelos principales, y que existe un flag `passes_strict_bar` con métricas OOB y pendientes de calibración dentro de `freeze_manifest.json`.

## Requisitos de hardware

- VRAM estimada: no se requiere GPU para el uso previsto; el núcleo de 11 modelos ocupa ~47 MB y el repositorio completo 0,3 GB, por lo que la memoria necesaria es la de los `AnnData` cargados en RAM (escala con número de células y genes).
- GPU recomendadas: no proceden; la inferencia se plantea en CPU con NumPy. Si el analista usa PyTorch para reproducir el entrenamiento no hay datos publicados de configuración.
- GPU de consumo: no es relevante, no hay requisito de acelerador.
- Despliegue: ejecución directa con `score_anndata.py` (CLI o Python), dependencias `safetensors`, `numpy`, `pandas`, `scipy`, `anndata` y `huggingface_hub`. No es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Perturbation Aging Clocks (`d6557356/perturbation-aging-clocks`) | Suite de relojes transcriptómicos lineales y MLP para single-cell/Perturb-seq | 0,3 GB (repo); ~47 MB pesos núcleo | No aplica | No disponible | MIT | Hugging Face |
| Alternativas de relojes transcriptómicos de envejecimiento | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no es un predictor clínico de edad ni un detector autónomo de rejuvenecimiento; es una suite de investigación y falsificación.
- La precisión absoluta de edad del donante de los relojes pan-tejido single-cell es modesta.
- Las listas cortas de perturbaciones con menor edad predicha son sensibles al muestreo celular, a la modalidad del modelo (pseudobulk frente a single-cell), a la composición de la cohorte de entrenamiento y a la superposición directa con genes de estrés; conviene evaluar con relojes pseudobulk y single-cell, submuestras partidas por mitades y criterios funcionales independientes.
- El autor impone `b_sex = 0.0` en todos los modelos, por lo que la variable sexo no contribuye a la predicción (conveniente reproducirlo para evitar fugas, pero conviene saberlo para interpretación).
- Los datos de entrada deben ser recuentos UMI sin normalizar; pasar matrices log-transformadas o escaladas produce resultados incorrectos.
- La cobertura de genes se restringe a los 20 080 genes codificantes de proteína de Ensembl en el orden congelado de CELLxGENE Census LTS `2025-11-08`; los genes fuera de esa lista no se puntúan.
- No se proporcionan idiomas ni capacidades de lenguaje natural; el modelo no genera texto.
- La licencia MIT permite uso comercial y modificación, sin restricciones conocidas más allá de la atribución.
- La suite está congelada a la versión LTS citada de CELLxGENE; actualizaciones del censo pueden alterar los genes y las métricas de referencia.
- No hay resultados de benchmarks ni de latencia en la información disponible, por lo que no se puede verificar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/d6557356/perturbation-aging-clocks
- Model card (referenciada): título del estudio del autor "Training cohorts and cell state shape transcriptomic age responses to single-cell perturbations" (sin URL publicada; no disponible)
- Repositorio de genes de referencia: CELLxGENE Census LTS `2025-11-08` (URL específica no disponible)
- Citas de los conjuntos de datos: `training_datasets_credits.csv` en el propio repositorio, con DOIs y URL oficiales de citación de CZ CELLxGENE
- Ficheros auxiliares: `score_anndata.py`, `freeze_manifest.json`, `protein_coding_var.parquet`, `primary_linear_arm3_weights.csv`, `SHA256SUMS.txt` disponibles en el repositorio
- Papers, blogs y demos adicionales: no disponibles
