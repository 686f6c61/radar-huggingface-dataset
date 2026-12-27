# Josephhermis/esm-alphafold-mtr3d-v6-human

## Resumen

`esm-alphafold-mtr3d-v6-human` es un cabezal lineal de 14 parámetros (unos 2,1 KB en JSON) publicado por Josephhermis que puntúa el efecto de variantes missense en proteínas humanas. No es un modelo de lenguaje ni un transformer entrenado desde cero: es un adaptador ligero que combina las representaciones congeladas de dos modelos de proteínas de Meta (ESM-2 650M, entrenado sobre UniRef50, y ESM-1v 650M, entrenado sobre UniRef90) con características físicas derivadas de estructuras AlphaFold (pLDDT y enterramiento calculado como `1 − RSA` mediante Shrake-Rupley) y una señal de tolerancia sana extraída de gnomAD v4 MTR3D con exclusión de la propia posición.

El objetivo es la predicción de patogenicidad de variantes en genes humanos sin reentrenar los backbones de 650 millones de parámetros: el adaptador se ajusta mediante L-BFGS convexo sobre 3.214 variantes ClinVar verificadas con 2 estrellas o más en 49 genes (2.359 patogénicas y 855 benignas), con validación cruzada agrupada por gen para evitar fuga de información. El resultado declarado es un AUROC agregado de 0,9143 sobre 11 genes nunca vistos (n = 832) y un AUROC macro por gen de 0,9312, además de un ECE balanceado de 0,040.

Es relevante ahora porque demuestra que un adaptador de kilobytes, con licencia MIT y ejecutable en unos 5 segundos en Apple Silicon o GPU, puede acercarse a predictores clínicos consolidados (AlphaMissense, REVEL, ClinPred) cuando no ha visto los genes de prueba. Se distribuye junto con el script `predict_human.py`, que descarga automáticamente UniProt, AlphaFold PDB y gnomAD v4 para cualquier gen humano (unos 20.000 genes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal lineal de 14 parámetros sobre características congeladas de ESM-2 650M + ESM-1v 650M (transformers de proteínas) y características estructurales de AlphaFold + gnomAD v4 MTR3D |
| Parametros totales | 14 parámetros en el adaptador (2,1 KB); los backbones tienen ~650M parámetros cada uno |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (limitado por la longitud de secuencia de los backbones ESM; los ejemplos usan 110, 213, 271, 393 y 1.480 aa) |
| Tipos de cuantizacion | No disponible; los pesos del adaptador son un JSON de precisión completa y los backbones se usan congelados en FP32/FP16 |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | JSON (`esm_alphafold_mtr3d_v6_human.json`); backbones base en safetensors estándar de Hugging Face |

## Arquitectura y entrenamiento

El adaptador lineal opera sobre tres pilares: evolución dual (ESM-2 650M sobre UniRef50 y ESM-1v 650M sobre UniRef90, con pesos combinados que representan el 57,7% de la importancia L1, destacando `ESM-1v -LLR` con peso +0,8443), física 3D de AlphaFold (pLDDT y enterramiento por `Burial = 1 − RSA` calculado con Shrake-Rupley) y tolerancia saludable Leave-One-Site-Out de gnomAD v4 MTR3D, restringiendo vecinos con `pos_j != pos_i` para eliminar fugas de la propia posición.

El entrenamiento utiliza optimización convexa exacta L-BFGS sobre 3.214 variantes ClinVar 2★+ en 49 genes (2.359 patogénicas, 855 benignas), sin VUS, sin conflictos y sin etiquetas benignas de gnomAD como supervisión; se aplicó `class_weight='balanced'` y la selección de la regularización `C = 0.03` se hizo con validación cruzada Gene-GroupKFold de 5 pliegues. La suma de pesos absolutos es `sum(|w|) = 3,977` y el intercepto es `b = +1,1243`, con un ECE balanceado de 0,040. Para múltiples mutantes se usa una suma independiente `Sum softplus(z_i)`.

## Capacidades

- Predicción de patogenicidad de variantes missense humanas en cualquiera de los ~20.000 genes humanos, mediante descarga automática de referencia UniProt, AlphaFold PDB y gnomAD v4 MTR3D.
- Puntuación individual de una mutación (`--mut G551D`) o de varias de forma aditiva con separación por dos puntos (`--mut R248W:P72R`).
- Procesamiento por lotes de listas o CSV por gen, con carga única de backbones y caché por residuo.
- Escaneo de saturación completa de una proteína (todas las 19 × L sustituciones) con `--scan`.
- Descomposición en los tres pilares biofísicos (evolución dual, física 3D de AlphaFold, tolerancia poblacional gnomAD) para inspección interpretable.
- Obtención de la ficha oficial de referencia gen-enfermedad de UniProt/ClinVar.
- No incluye soporte de tool calling, agentes, visión, audio ni capacidades multilingües al uso; es un predictor bioinformático, no un modelo generativo.

## Casos de uso

- Priorización de variantes en estudios de asociación: puntuar genes candidatos de fenotipos mendelianos para seleccionar las variantes missense de mayor probabilidad de patogenicidad antes de validación experimental.
- Análisis exploratorio en diagnóstico genético: como primera pista no clínica junto con REVEL, AlphaMissense o SpliceAI, usando la descomposición en pilares para justificar qué señal impulsa el score.
- Escaneo de saturación en ingeniería de proteínas: usar `--scan` para mapear regiones sensibles de una proteína y guiar diseños conservadores.
- Filtrado de cohortes de secuenciación: puntuar en lote listas CSV de exomas y marcar candidatos patogénicos con los que revisar ACMG/AMP.
- Investigación de polimorfismos comunes: comprobar si variantes poblacionales (por ejemplo COMT V158M o TP53 P72R) reciben scores bajos y tolerancia alta en gnomAD.
- Benchmarking metodológico: usar el adaptador 14-paramétrico como línea base interpretable frente a meta-ensambles clínicos en la misma partición de genes no vistos.
- Docencia en bioinformática estructural: mostrar cómo la evolución conjunta, la física 3D y la genética poblacional se combinan en un modelo convexo de 14 parámetros.

## Benchmarks y rendimiento

| Evaluación | Métrica | Valor |
|---|---|---|
| 11 genes humanos nunca vistos (n = 832) | AUROC macro por gen | 0,9312 |
| 11 genes nunca vistos | AUROC agregado | 0,9143 (IC 95% de la mejora frente a ESM-2 650M: [+0,0207, +0,1004]; 99,9% bootstrap) |
| 11 genes nunca vistos | AUPRC clase benigna | 0,5536 (0,5772 con benignos gnomAD) |
| 11 genes nunca vistos | ECE balanceado | 0,040 |
| 49 genes, 5-fold Gene-GroupKFold (3.214 variantes) | AUROC | 0,9266 (macro 0,9090; AUPRC benigna 0,8324) |
| Ranking en 28 modelos de enfermedad humana (mismos 11 genes vía dbNSFP v4) | AUROC agregado / AUROC macro | #9 / 28 y #13 / 28 en global |
| Subconjunto sin fuga ClinVar (15 modelos) | AUROC agregado y AUPRC benigna / macro | #2 / 15 y #3 / 15; por detrás de AlphaMissense (0,9431 / 0,9417) y por delante de VEST4, gMVP, M-CAP, SIFT4G, PrimateAI, MPC, MutationAssessor, ESM1b, DANN, SIFT y PhyloP-100way |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con dos backbones ESM de 650M (FP32) se requieren aproximadamente varios GB, reducibles con FP16 o bfloat16.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor cita ~5 segundos por variante en Apple Silicon o GPU.
- Caben en GPU de consumo (por ejemplo RTX 3090/4090) al cargar los backbones en FP16; no se especifica VRAM mínima en la documentación.
- Opciones de despliegue: script de referencia `predict_human.py` con `torch`, `transformers`, `huggingface_hub`, `requests` y `numpy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~5 segundos por variante en Apple Silicon/GPU según el autor; para lotes, los backbones se cargan una vez y se cachea por residuo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento supervisado con ClinVar | AUROC agregado en los 11 genes | AUROC macro en los 11 genes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| esm-alphafold-mtr3d-v6-human | Adaptador lineal 14 parámetros | Sí (49 genes) | 0,9143 | 0,9312 | MIT | Hugging Face (este repo) |
| AlphaMissense (Google) | Predictor propio | No | 0,9431 | 0,9417 | No disponible aquí | No disponible aquí |
| VEST4 | Meta-predictor | No | Inferior según ranking | Inferior según ranking | No disponible aquí | No disponible aquí |
| gMVP | Predictor propio | No | Inferior según ranking | Inferior según ranking | No disponible aquí | No disponible aquí |
| ESM1b | ESM con variantes | No | Inferior según ranking | Inferior según ranking | No disponible aquí | No disponible aquí |
| ClinPred, MetaRNN, REVEL | Meta-ensambles clínicos | Con solapamiento de genes | #1-#8 según ranking | #1-#8 según ranking | No disponible aquí | No disponible aquí |
| Josephhermis/esm2-650m-alphafold-v4 (hermano v5) | Adaptador 10 parámetros, todas las especies | No | No disponible | No disponible | MIT | Hugging Face |

Muchos comparadores no tienen datos públicos extraídos en esta búsqueda; el ranking se apoya en la tabla del autor medida con dbNSFP v4 sobre los mismos 11 genes.

## Limitaciones y advertencias

- No es un dispositivo médico; el autor declara explícitamente que no debe usarse para diagnóstico clínico, consejo genético ni decisiones de tratamiento.
- El adaptador está supervisado con ClinVar 2★+ en 49 genes; AlphaMissense, PROVEAN, SIFT4G, ESM1b y PrimateAI usaron cero etiquetas ClinVar, por lo que la comparación no es homogénea.
- Los meta-ensambles clínicos (ClinPred, MetaRNN, REVEL) pueden superar al modelo porque se solapan con algunos de los genes de evaluación en su entrenamiento.
- La calibración probabilística, aunque reporta ECE balanceado de 0,040, es dependiente de la distribución de variantes; no se ha validado en poblaciones no europeas o fuera de ClinVar/gnomAD.
- Requiere descargas externas (UniProt, AlphaFold PDB, gnomAD v4 MTR3D) y conexión a internet para predicciones sobre genes no cacheados.
- La puntuación de múltiples mutantes asume independencia de sitios (`Sum softplus(z_i)`), lo que puede fallar en epistasia.
- No se documentan datos de sesgo; los scores pueden heredar sesgos de las bases de datos de origen (gnomAD y ClinVar).
- Los ejemplos de genes citados (CFTR, INS, VHL, COMT, TP53) pertenecen al conjunto de entrenamiento o de validación según el autor, no al conjunto de test de 11 genes no vistos.
- Licencia MIT: permite uso comercial, pero el protocolo experimental y la validación clínica son responsabilidad del usuario.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human
- Modelo hermano universal (v5): https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4
- Demo interactivo y auditoría: https://hermisjoseph.github.io/model.html
- Script de predicción: https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human/resolve/main/predict_human.py
- Modelo base ESM-2 650M: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Modelo base ESM-1v 650M: https://huggingface.co/facebook/esm1v_t33_650M_UR90S_1
- Paper ESM-2 / ESMFold: https://doi.org/10.1126/science.ade2574
- Paper ESM-1v: https://doi.org/10.1101/2021.07.09.454722
- AlphaFold DB: https://alphafold.ebi.ac.uk/
- gnomAD v4: https://gnomad.broadinstitute.org/
- ClinVar: https://www.ncbi.nlm.nih.gov/clinvar/
