# Josephhermis/esm2-650m-alphafold-v4

## Resumen
ESM-2 650M + AlphaFold Shrake-Rupley RSA Head (denominado `v5` en la model card) es un adaptador ligero de 10 parámetros (895 bytes) publicado por Josephhermis sobre el modelo congelado `facebook/esm2_t33_650M_UR50D` de Meta. Su función es la predicción del efecto de variantes proteicas (variant-effect prediction) añadiendo a las representaciones de ESM-2 una cabeza aditiva supervisada con datos de ClinVar que incorpora accesibilidad de residuo (RSA, calculada con el algoritmo Shrake-Rupley sobre estructuras de AlphaFold).

El modelo resuelve un problema concreto: los PLM basados solo en secuencia rinden mal en virus de evolución rápida y en proteínas con alineamientos poco profundos u huérfanas. Añadir enterramiento 3D y puntuaciones pLDDT mediante una cabeza mínima eleva el Spearman medio en ProteinGym v1.3 (148 ensayos de mutantes simples) de +0.4104 a +0.4637, un desplazamiento de +53 posiciones en la clasificación de 97 baselines zero-shot (#43 a #8). Es relevante porque demuestra que un control de 10 parámetros puede competir con arquitecturas multimodales de cientos de millones de parámetros, y porque funciona sin pipeline de MSA.

Hay que subrayar que el autor describe el modelo como prototipo de investigación y educación, no como dispositivo médico, y advierte explícitamente contra su uso en interpretación clínica de variantes humanas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ESM-2 (transformer de proteinas, 33 capas) congelado + cabeza aditiva de 10 parametros sobre RSA/pLDDT |
| Parámetros totales | 650M (backbone ESM-2) + 10 parametros entrenables en la cabeza |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de aminoacidos, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio ocupa 0.0 GB y la model card menciona 895 bytes para la cabeza) |

## Arquitectura y entrenamiento
El backbone es ESM-2 650M (esm2_t33_650M_UR50D), un transformer de proteínas preentrenado por Meta con enmascaramiento de residuos sobre secuencias de aminoácidos. Sobre sus embeddings congelados se entrena una cabeza aditiva de 10 parámetros que combina accesibilidad de residuo calculada mediante el algoritmo Shrake-Rupley sobre estructuras de AlphaFold, junto con puntuaciones de confianza pLDDT, supervisada con 1.626 variantes humanas de ClinVar repartidas en 18 genes. No se actualizan los pesos del backbone.

Para los ensayos con múltiples mutantes, la model card describe una agregación por sitio independiente de la forma Σ softplus(z_i). No se indica en la información disponible el número de tokens de entrenamiento del backbone ni si hubo RLHF o DPO (no procede en este dominio). La model card describe el entrenamiento como supervisado con datos de ClinVar, no como zero-shot propiamente dicho.

## Capacidades
- Predicción del efecto funcional de variantes proteicas (mutantes simples y múltiples).
- Puntuación de variantes virales y vigilancia de mutantes de escape (Influenza, SARS-CoV-2, HIV, Dengue, Zika, bacteriófagos).
- Inferencia sobre proteínas con alineamientos poco profundos, genes huérfanos y secuencias diseñadas de novo, sin necesidad de MSA.
- Uso con organismos no modelo (cultivos, ganado, bacterias, hongos, biología marina) dado que AlphaFold DB y PDB locales están disponibles.
- Integración de información estructural 3D (RSA) y de confianza (pLDDT) en la puntuación.
- Llamada mediante `predict.py --scan` o `--csv` para ordenar miles de candidatos en segundos en un portátil.
- No dispone de capacidades de generación de texto, razonamiento general, código, tool calling, agentes, visión ni audio.

## Casos de uso
- Baseline mínimo para predictores de variantes sensibles a estructura: cualquier investigación que publique una nueva arquitectura PLM o multimodal puede comparar contra una cabeza de 895 bytes y 10 parámetros sobre ESM-2 congelado, ejecutable en segundos, para una ablación reproducible.
- Vigilancia de variantes virales y mutantes de escape: la cohorte de mayor ganancia en la model card (27/31 ensayos ganados, Δρ medio +0.1681) permite puntuar con 3D y pLDDT variantes de virus de evolución rápida sin construir MSAs.
- Proteínas con alineamiento poco profundo, huérfanas o de novo: con 30/36 ensayos ganados y mediana de Δρ de +0.0704, el modelo cubre organismos recién secuenciados donde los métodos basados en MSA se degradan al caer Neff/L.
- Triaje previo en portátil antes de experimentos húmedos: ordenación de miles de candidatos de una librería de mutagénesis mediante `predict.py --scan` en 5–20 segundos, filtrando mutantes que colapsan el núcleo antes de encargar síntesis de ADN.
- Organismos no modelo: puntuación de variantes en cultivos, ganado, bacterias, hongos o biología marina, siempre que exista una estructura en AlphaFold DB o PDB local y una licencia MIT.
- Evaluación comparativa de diseño de proteínas: uso como control para justificar si una arquitectura 3D de cientos de millones de parámetros aporta algo frente a diez números aditivos sobre ESM-2 congelado.

## Benchmarks y rendimiento

| Evaluación | Conjunto | Spearman medio | Notas |
|---|---|---|---|
| ESM-2 650M congelado (base) | ProteinGym v1.3, 148 ensayos de mutantes simples | +0.4104 | Posición #43 / 97 |
| V5 con cabeza RSA aditiva | ProteinGym v1.3, 148 ensayos de mutantes simples | +0.4637 | Δρ medio +0.0533 (IC 95% [+0.0366, +0.0721]); 102/148 ganados; p = 4.8 × 10⁻⁶; posición #8 / 97 |
| V5 excluyendo genes de entrenamiento | 140 ensayos / 571.305 mutantes simples | +0.4599 | Mediana Δρ +0.0201; posición #8 / 97 |
| V5, todos los ensayos | ProteinGym v1.3, 217/217 (2.465.767 mutaciones) | +0.4970 | Δρ medio +0.0580; mediana +0.0209; p = 8.8 × 10⁻¹¹; posición #9 / 97 |
| V5 ponderado por 5 categorías oficiales | ProteinGym v1.3 | +0.4830 | Posición #8 / 97 |

Comparación de la model card en mutantes simples:

| Modelo | Spearman medio |
|---|---|
| ESM-2 650M congelado | +0.4104 |
| ESM-2 15B | +0.4038 |
| VespaG | +0.4581 |
| ProSST K=4096 | +0.4541 |
| S3F | +0.4530 |
| GEMME | +0.4475 |
| RSALOR | +0.4449 |
| EVE | +0.4365 |
| SaProt 650M | +0.4338 |
| ESM3 1.4B | +0.4305 |
| V5 (este modelo) | +0.4637 |

Detalle por cohorte indicado en la model card: virus +0.1681 (27/31), proteínas con bajo MSA +0.1153 (30/36), expresión +0.0681 (15/18), estabilidad +0.0533 (54/66) y alineamientos profundos +0.0302 (mediana +0.0180). Además se reporta un AUROC de 0.896 en interpretación de variantes humanas, frente a 0.947 de AlphaMissense.

## Requisitos de hardware
- VRAM estimada: no disponible para este adaptador en concreto; el backbone de 650M suele requerir aproximadamente 2,5–3 GB en fp16 y menos en cuantización reducida.
- GPU recomendadas: no disponible en la model card; por tamaño, cualquier GPU con ≥4 GB resulta suficiente.
- Compatibilidad con GPU de consumo: cabe en RTX 3060, RTX 4090 y equivalentes (estimación basada en el tamaño del backbone, no confirmada por el autor).
- Despliegue: la model card menciona un script `predict.py` con opciones `--scan` y `--csv`, ejecutable en portátil. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ordenación de miles de candidatos en 5–20 segundos en un portátil, según la propia model card.

## Comparativa con modelos similares

| Modelo | Categoría | Licencia | Dependencias | Mutantes simples (148) | Todos (217, 5 cat.) |
|---|---|---|---|---|---|
| EVE (ensemble) | Zero-shot | no disponible | ~100 GB de secuencias + MSA + entrenamiento de VAE por proteína | +0.4365 | +0.4386 |
| GEMME | Zero-shot | no disponible | ~100 GB de secuencias + MSA (MMseqs2 / JackHMMER) | +0.4475 | +0.4533 |
| RSALOR | Zero-shot | no disponible | ~100 GB de secuencias + MSA | +0.4449 | +0.4652 |
| ESM-2 15B | Zero-shot | no disponible | ~30 GB de VRAM; solo secuencia | +0.4038 | no disponible |
| V5 (este modelo) | Cabeza supervisada sobre backbone congelado | MIT | Estructura de AlphaFold DB o PDB local, sin MSA | +0.4637 | +0.4970 |

La model card señala además que AIDO 16B, VenusREM, S3F/S2F-MSA, ProSST K=2048, ESCOTT y PoET siguen por delante de V5 en rendimiento global.

## Limitaciones y advertencias
- No es un dispositivo médico y no debe emplearse para diagnóstico clínico, consejo genético ni decisiones de atención al paciente.
- Para interpretación de variantes clínicas humanas, AlphaMissense (0.947 de AUROC) y REVEL son superiores a V5 (0.896 de AUROC).
- No es un modelo zero-shot: la cabeza está entrenada con supervisión de ClinVar (1.626 variantes en 18 genes), por lo que hay riesgo de sobreajuste parcial a esos genes (aunque los resultados excluyéndolos se mantienen).
- Modelos pesados o basados en MSA (AIDO 16B, VenusREM, S3F-MSA, ProSST K=2048) siguen siendo más precisos si hay cómputo disponible.
- Las estructuras utilizadas son monoméricas: no ve interfaces de unión entre cadenas ni cofactores covalentes (por ejemplo, el cromóforo de GFP).
- En alineamientos profundos la ganancia es mucho más modesta (+0.0302 de Δρ medio).
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí de predicciones falsas positivas o negativas en variantes fuera de la distribución de entrenamiento.
- No se documentan sesgos ni cobertura multilingüe (no es un modelo de lenguaje natural).
- La model card encabeza el documento con la etiqueta `v5`, mientras que el nombre del repositorio dice `v4`; conviene verificar qué versión de la cabeza corresponden los pesos publicados.
- El repositorio ocupa 0.0 GB y no se especifica el formato de los pesos en la información disponible; el despliegue depende de scripts no incluidos en los datos consultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4
- Demo interactiva: https://hermisjoseph.github.io/model.html
- Registro de investigación: https://hermisjoseph.github.io/research.html
- Modelo base (Meta ESM-2 650M): https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Modelo base indicado en los tags: https://huggingface.co/biohub/esm2_t33_650M_UR50D
