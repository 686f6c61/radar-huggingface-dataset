# d6557356/perturbation-aging-clocks

## Resumen
Perturbation Aging Clocks es un paquete de benchmark y auditoría publicado por el laboratorio de Daniel Z. Bar (Gray Faculty of Medical & Health Sciences, Tel Aviv University) para evaluar cómo responden los relojes de envejecimiento transcriptómico humano, entrenados sin metadatos, a pantallas de perturbación en células individuales. No es un modelo generativo ni un predictor clínico de edad, sino un conjunto de 11 relojes congelados y múltiples conjuntos de diagnóstico que permiten medir desplazamientos de edad transcriptómica en experimentos Perturb-seq. El repositorio se publica íntegramente en `safetensors`, sin ficheros pickle, e incluye un helper de inferencia en NumPy puro que reproduce los checkpoints originales de PyTorch con una discrepancia inferior a 5e-5 años.

El paquete cubre tres familias de modelos —regresión Ridge sobre pseudobulk (LinearPB), regresión lineal sobre célula única (LinearSC) y MLP residual (CleanScResMLP)—, además de un ensamble Rashomon de 62 miembros (58 estrictamente elegibles), 160 relojes nulos con edades barajadas y 56 ablaciones de cohorte y de cola de edad. El tamaño total del repositorio es de 0,3 GB, con los 11 modelos principales ocupando unos 47 MB. Su relevancia actual radica en que proporciona un marco reproducible para falsear afirmaciones de rejuvenecimiento a partir de firmas transcriptómicas, un problema habitual en estudios de Perturb-seq de longevidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos lineales (Ridge sobre pseudobulk, regresión lineal por célula única) y MLP residual; no es un transformer |
| Parametros totales | No disponible en número de parámetros; 11 relojes principales de ~47 MB y ensamble Rashomon de 62 miembros (~14 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la entrada es un vector de expresión génica de 20.080 genes codificantes de proteína (orden Ensembl, CELLxGENE Census LTS 2025-11-08) |
| Tipos de cuantizacion | No aplica; pesos en precisión nativa (lineales y MLP) |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (100 % del paquete, cero ficheros pickle) |

Detalles adicionales del paquete:

| Componente | Contenido | Tamano |
|---|---|---|
| `models/` | 11 relojes congelados: `LinearPB_PairOnly_Arm3_CleanCore` primario, 2 ablaciones de brazo (`Arm0`, `Arm2`), 3 `LinearSC` promediados Polyak y 5 `CleanScResMLP` promediados Polyak | ~47 MB |
| `rashomon_ensemble/` | 56 relojes PB Rashomon (brazo x regularización, leave-fold-out, bootstraps) | ~14 MB |
| `diagnostics/shuffled_nulls_10/` | 10 relojes nulos PB con edad de donante barajada intra-cohorte | ~3 MB |
| `diagnostics/shuffled_nulls_100_pb.safetensors` | 100 relojes nulos PB full-dev | ~6 MB |
| `diagnostics/matched_sc_nulls_linearsc_25.safetensors` | 25 nulos `LinearSC` de arquitectura emparejada | ~2 MB |
| `diagnostics/matched_sc_nulls_resmlp_25.safetensors` | 25 nulos `CleanScResMLP` de arquitectura emparejada | ~204 MB |
| `diagnostics/mechanism_cohort_ablations_56.safetensors` | 56 ablaciones de eliminación de cohorte y cola de edad (OneK1K, AIDA, BrainPFC, Eye, Fold-0, 330 pares de edad compartida, Oldest 100-600) | ~13 MB |
| `diagnostics/shared_perm_null_ensembles_10x11.safetensors` | 10 ensambles nulos de permutación compartida (110 relojes) | ~13 MB |
| `freeze_manifest.json` | Manifiesto congelado con flags `passes_strict_bar`, métricas OOB, pendientes de calibración y conteos del filtro `Arm3` | 48 KB |
| `protein_coding_var.parquet` | Orden oficial de 20.080 genes Ensembl codificantes de proteína | 720 KB |
| `primary_linear_arm3_weights.csv` | Pesos génicos legibles del modelo primario (`weight_std` y `weight_std_recalibrated = 0.520 * weight_std`) | 2,0 MB |
| `training_datasets_credits.csv` | Atribución de 175 datasets de CELLxGENE Census LTS 2025-11-08 (79 colecciones, 113 contribuyentes: 94 dev y 19 test) | ~70 KB |
| `score_anndata.py` | Helper de inferencia NumPy puro + safetensors | 14 KB |
| `SHA256SUMS.txt` | Checksums SHA-256 de todos los ficheros | 15 KB |

## Arquitectura y entrenamiento
Los relojes son modelos de regresión sobre vectores de expresión génica restringidos al espacio de 20.080 genes codificantes de proteína del orden Ensembl oficial de CELLxGENE Census LTS 2025-11-08. El modelo primario, `LinearPB_PairOnly_Arm3_CleanCore`, es una regresión Ridge entrenada sobre perfiles pseudobulk con apariamiento de donantes; se publican además dos ablaciones de brazo de características (`Arm0`, `Arm2`) para analizar la sensibilidad a la selección de genes. La rama de célula única incluye tres relojes `LinearSC` promediados con Polyak y cinco relojes neuronales `CleanScResMLP` también promediados con Polyak. Todos los checkpoints incorporan metadatos de calibración (`a0`, `a1`, `arm_name`, `arch`) y coeficientes de sexo anulados estrictamente (`b_sex = 0.0`).

El entrenamiento emplea 113 datasets contribuyentes procedentes de 79 colecciones de CELLxGENE Census LTS 2025-11-08, de los cuales 94 pertenecen al conjunto de desarrollo y 19 al de test; el manifiesto `training_datasets_credits.csv` documenta los DOI y URL de cita de cada colección. El paquete de diagnóstico incluye un ensamble Rashomon de 62 relojes (56 PB más 6 de célula única y ResMLP, con 58 estrictamente elegibles según el flag `passes_strict_bar` del manifiesto), 160 relojes nulos con edades de donante barajadas intra-cohorte y 56 ablaciones de mecanismo que cubren eliminación de cohortes (OneK1K, AIDA, BrainPFC, Eye, Fold-0), pares de edad compartida y colas de edad (Oldest 100-600) frente a extracciones aleatorias emparejadas, en modos `FullRefit` y `FixedMask`. No se documenta en la información disponible el uso de RLHF, DPO ni datos de texto.

El preprocesado, implementado en `score_anndata.py`, espera UMI crudos sin normalizar en `adata.X`, mapea genes por identificador Ensembl (`feature_id` / `var_names`) o símbolo HGNC (`gene_name` / `var_names`) y aplica `log1p(CP10k)` con denominador limpio excluyendo genes `MT-`, `RPL` y `RPS`. La inferencia puede ejecutarse sin PyTorch, con solo `safetensors`, `numpy`, `pandas`, `scipy`, `anndata` y `huggingface_hub`.

## Capacidades
- Puntuación de edad transcriptómica por célula única o por grupos de perturbación a partir de matrices de UMI crudos en formato `.h5ad`.
- Cálculo de desplazamientos de perturbación frente a controles no dirigidos (`--groupby gene --control non-targeting`), devolviendo métricas PB, SC y ResMLP.
- Evaluación simultánea con relojes pseudobulk y de célula única para detectar discrepancias de modalidad.
- Agregación del ensamble Rashomon estricto de 58 miembros con mediana, desviación estándar, rango intercuartílico y fracción de acuerdo a la baja.
- Diagnóstico de falsificación mediante relojes nulos con edad barajada y ablaciones de cohorte y de cola de edad.
- Puntuación complementaria `SC_median_8` sobre el conjunto de relojes de célula única.
- Ejecución en línea de comandos o como módulo Python mediante `score_anndata(adata, include_rashomon=True)`.
- Verificación de integridad del paquete mediante `SHA256SUMS.txt` y el manifiesto congelado.
- No incluye generación de texto, visión, audio, tool calling ni capacidades de agentes.

## Casos de uso
- Auditoría de estudios Perturb-seq de longevidad: el paquete permite puntuar un `.h5ad` de perturbación y comparar los desplazamientos frente a controles no dirigidos con relojes PB y SC a la vez, detectando candidatos que solo aparecen por artefacto de modalidad.
- Control de falsos positivos en cribados de rejuvenecimiento: los 160 relojes nulos con edad barajada y las 56 ablaciones de cohorte permiten estimar la distribución nula de desplazamientos y descartar perturbaciones cuya señal cae dentro de la variabilidad esperada.
- Validación de robustez al muestreo celular: el análisis con submuestras split-half de células y la mediana del ensamble Rashomon de 58 miembros permiten comprobar si un candidato sobrevive a la variación de muestreo.
- Integración en pipelines bioinformáticos existentes: `score_anndata.py` solo requiere NumPy y `safetensors`, lo que facilita su incorporación a flujos de análisis de scRNA-seq sin dependencias de PyTorch ni GPU.
- Reproducción de resultados publicados: el manifiesto congelado (`passes_strict_bar`, métricas OOB, pendientes de calibración y conteos del filtro `Arm3`) y los checksums SHA-256 permiten reproducir exactamente las puntuaciones de un análisis previo.
- Análisis de sensibilidad a la composición de cohorte: las ablaciones de eliminación de cohortes concretas (OneK1K, AIDA, BrainPFC, Eye, Fold-0) permiten cuantificar cuánto depende un resultado de una fuente de datos concreta.
- Interpretación génica del modelo primario: `primary_linear_arm3_weights.csv` expone los pesos por gen (estandarizados y recalibrados con factor 0,520), útiles para estudiar qué genes dominan la predicción de edad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye métricas OOB y pendientes de calibración en `freeze_manifest.json`, así como flags `passes_strict_bar` por reloj, pero no se proporcionan tablas numéricas de MMLU, HumanEval, GSM8K ni equivalentes, ya que el modelo no es de lenguaje. Tampoco se indican cifras de precisión absoluta frente a edad de donante más allá de la advertencia cualitativa de precisión "modesta" en relojes pan-tejido de célula única.

## Requisitos de hardware
- Inferencia en CPU: suficiente para todos los modelos lineales y el ensamble Rashomon; el paquete completo ocupa 0,3 GB y los modelos principales unos 47 MB, por lo que cabe en memoria RAM convencional.
- GPU: no es necesaria; el helper es NumPy puro y no hay backend CUDA documentado.
- VRAM estimada: no disponible; los checkpoints más grandes son los 25 nulos `CleanScResMLP` (~204 MB), por lo que el pico de memoria de inferencia es del orden de unos cientos de megabytes.
- GPUs recomendadas: no aplica; cualquier CPU moderna sirve. No se documentan pruebas con A100, H100 ni RTX 4090.
- Opciones de despliegue: ejecución directa con `score_anndata.py` (línea de comandos o importado como módulo), con `safetensors`, `numpy`, `pandas`, `scipy`, `anndata` y `huggingface_hub`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del número de células del `.h5ad` y de si se activa `include_rashomon=True`.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye referencias a otros modelos de relojes de envejecimiento transcriptómico ni a benchmarks comparativos con alternativas.

## Limitaciones y advertencias
- No es un predictor clínico de edad ni un detector autónomo de rejuvenecimiento; el autor lo declara explícitamente como suite de investigación y falsificación.
- Los relojes pan-tejido de célula única tienen una precisión absoluta modesta frente a la edad del donante, según la model card.
- Las listas cortas de perturbaciones con edad más baja son sensibles al muestreo celular, a la modalidad del modelo (pseudobulk frente a célula única), a la composición de la cohorte de entrenamiento y al solapamiento directo con genes de estrés.
- La recomendación del autor es evaluar siempre con relojes PB y SC simultáneamente, con submuestras split-half de células y con puntos finales funcionales independientes.
- Los coeficientes de sexo están forzados a 0,0, de modo que el modelo no captura efectos de sexo en la predicción.
- La entrada debe ser necesariamente UMI crudos sin normalizar; el uso de datos ya transformados o escalados invalida las puntuaciones.
- El conjunto de datos y las métricas están congelados (Census LTS 2025-11-08); no se documenta soporte para otros espacios génicos o especies distintas de la humana.
- Licencia MIT: permite uso comercial con atribución y sin garantías, pero la advertencia de uso exclusivamente investigador del autor debe tenerse en cuenta en aplicaciones sensibles.
- No se han publicado cifras de benchmarks en la información disponible, lo que impide cuantificar el rendimiento frente a alternativas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/d6557356/perturbation-aging-clocks
- Referencia al estudio en preparación: "Can transcriptomic clocks be used on single-cell perturbations?" (citado en la model card, sin URL disponible)
- CELLxGENE Census LTS 2025-11-08 (fuente de datos, DOI y URL por colección en `training_datasets_credits.csv`, no disponibles individualmente en esta búsqueda)
