# Josephhermis/esm-alphafold-mtr3d-v6-human

## Resumen

`esm-alphafold-mtr3d-v6-human` es una cabeza lineal de 14 parametros (fichero JSON de 2,1 KB) entrenada sobre representaciones congeladas de ESM-2 650M (UniRef50) y ESM-1v 650M (UniRef90), combinadas con rasgos fisicos derivados de estructuras AlphaFold (pLDDT y burial = 1 − RSA) y con tolerancia poblacional humana calculada mediante Leave-One-Site-Out sobre gnomAD v4 MTR3D. El objetivo es predecir el efecto funcional de variantes missense en proteinas humanas, un problema central en interpretacion genomica clinica y priorizacion de variantes.

Lo relevante es su regimen de evaluacion: se entreno con 3.214 variantes de 49 genes ClinVar verificados (2★ o superior) y se evaluo en 11 genes humanos nunca vistos, sin solapamiento con el conjunto de entrenamiento y sin etiquetas gnomAD en entrenamiento. En esa particion obtiene 0,9312 AUROC macro por gen y 0,9143 AUROC agrupado, con una ganancia de +0,0597 frente a ESM-2 650M sin ajustar. Entre los 15 modelos del leaderboard sin fuga de ClinVar queda segundo en AUROC agrupado, por detras de AlphaMissense.

El modelo base declarado es un adaptador sobre `biohub/esm1v_t33_650M_UR90S_1`, con `facebook/esm2_t33_650M_UR50D` como segundo backbone. La distribucion es un unico JSON con los pesos de la cabeza, mas un script CLI (`predict_human.py`) que descarga estructura AlphaFold, datos gnomAD y la ficha UniProt/ClinVar de la proteina consultada. No es un modelo generativo: no hay tokenizador de texto ni capacidades de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (14 parametros) sobre caracteristicas congeladas de ESM-2 650M + ESM-1v 650M, pLDDT y burial de AlphaFold, y estadisticas Leave-One-Site-Out de gnomAD v4 MTR3D |
| Parametros totales | 14 (cabeza lineal; backbones ESM-2 650M y ESM-1v 650M congelados, aprox. 650M cada uno) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de secuencia admitida por ESM-2/ESM-1v) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de proteinas, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | JSON (`esm_alphafold_mtr3d_v6_human.json`, 2,1 KB) + `config.json` |

## Arquitectura y entrenamiento

El modelo no entrena los backbones: congela ESM-2 650M (entrenado sobre UniRef50) y ESM-1v 650M (UniRef90) y combina sus puntuaciones de log-verosimilitud con dos pilares biofisicos. El primero son caracteristicas 3D extraidas de AlphaFold: pLDDT por residuo y burial calculado como 1 − RSA con el algoritmo exacto de Shrake-Rupley. El segundo es la tolerancia poblacional sana derivada de gnomAD v4 MTR3D, aplicando Leave-One-Site-Out de modo que `pos_j != pos_i`, lo que elimina el 0 % de fuga por auto-sitio. Sobre esa concatenacion se ajusta una regresion lineal de 14 parametros.

El entrenamiento usa 49 genes humanos ClinVar verificados (2★ o superior) con 3.214 variantes: 2.359 patogenicas y 855 benignas. No se employan etiquetas gnomAD como objetivo de entrenamiento ni existe solapamiento entre genes de test y de entrenamiento. Para variantes multiplas el CLI aplica una suma independiente por sitio con softplus sobre la suma de z-scores (`Sum softplus(z_i)`). No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion, que no aplican a un modelo de este tipo.

## Capacidades

- Prediccion de efecto de variantes missense en proteinas humanas (patogenico frente a benigno) a partir de la secuencia, la estructura AlphaFold y datos poblacionales gnomAD v4.
- Puntuacion de variantes simples por linea de comandos (`--gene`, `--mut`), con valores de los tres pilares biofisicos y un score final con z-score.
- Puntuacion de variantes multiplas en una misma proteina mediante suma independiente por sitio.
- Evaluacion por lotes de un CSV de variantes con cache de backbones cargados una sola vez.
- Escaneo de saturacion completa de una proteina (19 × L sustituciones) en un solo comando.
- Obtencion automatica de contexto: descarga la ficha UniProt/ClinVar de la proteina consultada y datos gnomAD v4 MTR3D.
- No soporta generacion de texto, razonamiento general, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Priorizacion de variantes geneticas raras en investigacion: dado un listado de variantes missense de un exoma, la puntuacion con los tres pilares permite ordenar candidatos, y puede servir como filtro auxiliar previo a revision experta.
- Exploracion de variantes en genes sin estudios funcionales publicados: el modelo se ha evaluado en genes no vistos y funciona sin reentrenamiento, lo que resulta adecuado para genes huerfanos.
- Anotacion de variantes en paneles de enfermedad: la descarga automatica de datos gnomAD y AlphaFold permite ejecutar un lote CSV sobre los genes del panel y generar una tabla puntuada.
- Analisis de saturacion in silico: el modo `--scan` genera un mapa completo de 19 × L sustituciones de una proteina para localizar dominios y residuos tolerantes o sensibles.
- Segunda opinion frente a predictores clasicos: en el leaderboard de 28 modelos queda cuarto o mejor entre los modelos sin fuga de ClinVar, por lo que puede usarse como voto adicional junto a REVEL, AlphaMissense o SIFT4G.
- Docencia y prototipado bioinformatico: al tener la cabeza en un JSON de 2,1 KB y un CLI autocontenido, es util para explicar como se combinan rasgos evolutivos, estructurales y poblacionales en un predictor.
- Minimizacion de falsos positivos con evidencia poblacional: el pilar MTR3D con Leave-One-Site-Out incorpora informacion de tolerancia humana sin fuga por auto-sitio, lo que ayuda a descartar variantes frecuentes en poblacion sana.

## Benchmarks y rendimiento

Las siguientes cifras proceden de la model card del autor. La particion principal es de 11 genes humanos nunca vistos (n = 832), sin solapamiento con entrenamiento.

| Benchmark | Resultado |
|---|---|
| AUROC macro por gen (11 genes no vistos) | 0,9312 |
| AUROC agrupado (11 genes no vistos) | 0,9143 |
| Mejora frente a ESM-2 650M sin ajustar (AUROC agrupado) | +0,0597 (IC 95 %: [+0,0207, +0,1004], bootstrap al 99,9 %) |
| AUPRC clase benigna | 0,5536 (0,5772 incluyendo benignas de gnomAD) |
| Balanced ECE | 0,040 |
| AUROC out-of-fold (49 genes, 5-fold Gene-GroupKFold, 3.214 variantes) | 0,9266 (macro 0,9090, AUPRC benigna 0,8324) |
| Posicion en leaderboard de 28 modelos (mismos 11 genes, dbNSFP v4) | #9/28 por AUROC agrupado y #13/28 macro por gen en el total; #2/15 y #3/15 entre los modelos sin fuga de ClinVar |
| Comparativa directa | Por detras de AlphaMissense (0,9431 / 0,9417); por delante de VEST4, gMVP, M-CAP, SIFT4G, PrimateAI, MPC, MutationAssessor, ESM1b, DANN, SIFT y PhyloP-100way |

Caveat recogido en la propia ficha: `v6-Human` se entrena con etiquetas ClinVar de 49 genes disjuntos, mientras que AlphaMissense, PROVEAN, SIFT4G, ESM1b y PrimateAI no usaron ninguna etiqueta ClinVar, por lo que la comparacion directa no es completamente equivalente.

## Requisitos de hardware

- VRAM estimada: la cabeza lineal cabe en cualquier equipo, pero la inferencia requiere cargar ESM-2 650M y ESM-1v 650M congelados, aproximadamente 650 M parametros cada uno en precision de 32 bits (en torno a 2,6 GB por backbone en fp32; menos con fp16 o bf16).
- Ademas, el CLI descarga estructuras AlphaFold y datos gnomAD v4 MTR3D, de modo que tambien depende de espacio en disco y de acceso a red en la primera ejecucion.
- GPUs recomendadas: cualquiera con memoria suficiente para los dos backbones en fp16, por ejemplo RTX 4090, RTX 3090, A100 o H100. No se documentan tiempos para GPUs concretas.
- Cabe en GPU de consumo: si, con precision reducida y cacheo de backbones; en memoria unificada de Apple Silicon el autor reporta unos 5 s por ejecucion.
- Opciones de despliegue: no se citan servidores como vLLM, TGI o llama.cpp; la via documentada es `predict_human.py` con `torch`, `transformers`, `huggingface_hub`, `requests` y `numpy`.
- Latencia y throughput: el autor indica aproximadamente 5 s por ejecucion en Apple Silicon o GPU; no se publican cifras de throughput para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | AUROC agrupado en los 11 genes | Licencia | Uso de etiquetas ClinVar |
|---|---|---|---|---|---|
| `v6-Human` | 14 (cabeza lineal) + backbones congelados | ESM-2 + ESM-1v + AlphaFold + gnomAD v4 | 0,9143 | MIT | Si (49 genes disjuntos) |
| AlphaMissense | no disponible en esta informacion | Predictor de patogenicidad basado en estructura y evolucion | 0,9431 | No disponible en esta informacion | No |
| ESM-1b / ESM-2 650M | 650M | Log-verosimilitud evolutiva sin rasgos 3D ni poblacionales | no disponible | MIT (USC) | No |
| VEST4, M-CAP, MPC, PrimateAI, REVEL, ClinPred | no disponible | Predictores ensembles y basados en conservacion | inferiores a v6-Human segun la ficha, salvo los meta-ensembles con solapamiento | no disponible | ClinPred y REVEL con solapamiento de genes |

## Limitaciones y advertencias

- Aviso explicito del autor: prototipo de investigacion y educacion. No es un dispositivo medico y no debe usarse para diagnostico clinico, consejo genetico ni decisiones de tratamiento.
- Sesgo de entrenamiento: las etiquetas provienen de ClinVar con verificacion 2★ o superior en 49 genes; la generalizacion fuera de ese dominio no esta garantizada.
- La comparacion con predictores sin etiquetas ClinVar no es equivalente, ya que este modelo si se supervisa con ClinVar disjunto.
- Riesgo de alucinacion y de falsa seguridad: el score final debe interpretarse junto con evidencia de la literatura, frecuencia poblacional y criterios ACMG/AMP.
- Cobertura limitada a sustituciones missense; no modela variantes de splicing ni variantes de cambio de fase, para lo que el autor remite a su modelo companion `lariat-12m`.
- Depende de la calidad de las estructuras AlphaFold y de la cobertura de gnomAD v4 MTR3D en la posicion consultada.
- Solo recibe datos de proteinas: no es multilingue, no tiene pipeline conversacional ni de tool calling.
- La licencia MIT permite uso comercial sin restricciones, pero no sustituye la recomendacion de validacion independiente en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human
- Pesos JSON: https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human/resolve/main/esm_alphafold_mtr3d_v6_human.json
- Configuracion: https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human/resolve/main/config.json
- CLI: https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human/resolve/main/predict_human.py
- Leaderboard de 28 modelos: https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human/resolve/main/disease_leaderboard_models.csv
- Benchmark por gen: https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human/resolve/main/v6_human_benchmark_per_gene.csv
- Demo y auditoria: https://hermisjoseph.github.io/model.html
- Modelo companion de splicing: https://huggingface.co/Josephhermis/lariat-12m
- Modelo companion multi-especie: https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4
- Backbone ESM-1v: https://huggingface.co/biohub/esm1v_t33_650M_UR90S_1
- Backbone ESM-2: https://huggingface.co/facebook/esm2_t33_650M_UR50D
