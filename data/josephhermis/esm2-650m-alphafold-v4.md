# Josephhermis/esm2-650m-alphafold-v4

## Resumen

`esm2-650m-alphafold-v4` es un adaptador ligero sobre el modelo de proteínas ESM-2 650M (`facebook/esm2_t33_650M_UR50D`) publicado por el usuario Josephhermis. Consiste en una cabeza aditiva supervisada con ClinVar que combina representaciones del ESM-2 con descriptores geométricos derivados de estructuras AlphaFold (área de superficie accesible relativa, RSA, calculada mediante el método Shrake-Rupley) y `pLDDT`, para predecir el efecto de variantes proteicas missense.

Aunque el repositorio se describe como `v4`, la model card documenta el resultado principal de una iteración `v5`: una cabeza de solo 10 parámetros que ocupa 895 bytes y se aplica sobre el ESM-2 650M congelado. El interés del sistema está en que, con un coste de parámetros mínimo, mejora la correlación de Spearman media en ProteinGym v1.3 desde `+0.4104` hasta `+0.4637` en el subconjunto de 148 ensayos de mutantes simples, colocando al ESM-2 650M congelado en la posición 8 de 97 frente a predictores zero-shot.

Es relevante porque no requiere alineamientos múltiples (MSA) ni entrenamiento de un modelo grande: solo necesita la secuencia y una estructura plegada (PDB), lo que lo hace útil para organismos no modelo y proteins con poca homología. Se trata explícitamente de un prototipo de investigación y no de una herramienta clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 650M congelado (transformer encoder, 33 capas) + cabeza aditiva de 10 parámetros sobre descriptores estructurales (RSA Shrake-Rupley y pLDDT de AlphaFold) |
| Parametros totales | 650M en el modelo base congelado; la cabeza adaptadora entrena 10 parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ESM-2 base soporta longitudes de secuencia de proteínas de hasta ~1024 tokens; la model card no lo especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | JSON de 895 bytes para la cabeza (`esm2_650m_alphafold_rsa_v5.json`) y `config.json`; pesos del ESM-2 base en el repositorio de `facebook/esm2_t33_650M_UR50D` |

## Arquitectura y entrenamiento

El modelo mantiene congelado el backbone ESM-2 650M (`esm2_t33_650M_UR50D`) y añade una cabeza adaptadora aditiva extremadamente reducida. La entrada combina la representación de la variante generada por ESM-2 con descriptores estructurales derivados de AlphaFold: el área de superficie accesible relativa (RSA) calculada por el método Shrake-Rupley y el `pLDDT` predicho. La salida es una puntuación de efecto de variante.

El adaptador se entrenó de forma supervisada con `1,626` variantes humanas procedentes de ClinVar, repartidas en `18` genes. La model card es explícita: el adaptador no es un modelo zero-shot por sí mismo, sino que depende de la representación ESM-2 y de la estructura AlphaFold. La evaluación se realizó sobre ProteinGym v1.3: `148` ensayos de mutantes simples con `625,683` mutaciones, logrando una media de Spearman de `+0.4637` frente a `+0.4104` del ESM-2 650M sin adaptador (Δρ medio `+0.0533`, IC 95% `[+0.0366, +0.0721]`, p = `4.8 × 10⁻⁶`, con 102/148 ensayos ganados y ningún ensayo con pérdida mayor de `-0.10`). Al excluir los genes solapados con el conjunto de entrenamiento, la media se mantiene en `+0.4599`. En el conjunto completo de `217` ensayos con mutantes múltiples, la media unweighted es `+0.4970` (`#9/97`).

## Capacidades

- Predicción del efecto de variantes missense sobre proteínas: estimación de score de impacto funcional o de estabilidad por mutación puntual.
- Integración de estructura obtenida con AlphaFold (PDB) mediante RSA Shrake-Rupley y `pLDDT` para incorporar información de enterramiento y confianza estructural.
- No requiere MSA ni alineamiento de homólogos; funciona con secuencia y estructura.
- Manejo de mutantes simples y, mediante la suma independiente-site `Σ softplus(z_i)`, de mutantes múltiples.
- Utilidad para organismos no modelo, proteínas huérfanas, de novo o con baja homología.
- No soporta tool calling, agentes, visión, audio ni capacidades de chat: es un modelo específico de bioinformática.
- Capacidad de incremental scan: la CLI (`predict.py`) permite `--scan` y `--csv` para puntuar bibliotecas de mutaciones.

## Casos de uso

- Control mínimo para predictores de variantes con estructura: cualquier grupo que publique una arquitectura multimodal o basada en estructura puede usar esta cabeza de 895 bytes y 10 parámetros como línea base reproducible sobre ESM-2 congelado, evaluando si su modelo supera a una mejora de `+0.0533` en Spearman medio en ProteinGym.
- Vigilancia de variantes en virus: en el cohort viral de ProteinGym v5 gana 27 de 31 ensayos con Δρ medio `+0.1681` y mediana `+0.1204`, útil para priorizar mutaciones de escape en influenza, SARS-CoV-2, VIH o flavivirus combinando secuencia y estructura predicha.
- Investigación de proteínas con poca homología: para genes huérfanos, organismos recién secuenciados o proteínas de novo donde la búsqueda de homólogos no genera un MSA fiable, el sistema funciona solo con la secuencia y un PDB plegado por AlphaFold.
- Priorización antes de cribados DMS: la CLI puede puntuar miles de mutaciones candidatas en aproximadamente 5-20 segundos en un portátil, permitiendo descartar mutaciones que destabilizan el núcleo antes de encargar síntesis de ADN.
- Organismos no modelo (cultivos, ganadería, bacterias, hongos, biología marina): al usar un modelo base de proteínas y una estructura plegada, puede aplicarse allí donde no existen tablas precalculadas específicas como las de AlphaMissense.
- Evaluación funcional de variantes en expresión y estabilidad: los ensayos de estabilidad (`+0.0533`, 54/66 ganados) y expresión (`+0.0681`, 15/18 ganados) en ProteinGym indican su utilidad para screening computacional de estabilidad de proteínas engineered.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ProteinGym v1.3 (mutantes simples, 148 ensayos, 625,683 mutaciones):

| Métrica | ESM-2 650M base | ESM-2 650M + cabeza v5 | Δ |
|---|---|---|---|
| Spearman medio | +0.4104 | +0.4637 | +0.0533 |
| Mediana Δρ | no disponible | +0.0205 | no disponible |
| Media recortada al 10% | no disponible | +0.0361 | no disponible |
| Ensayos ganados | no disponible | 102/148 (68.9%) | no disponible |
| Ensayos con pérdida > -0.10 | no disponible | 0 | no disponible |
| Posición en ranking zero-shot | #43/97 | #8/97 | +35 posiciones |

Comparación de Spearman medio en mutantes simples (ProteinGym v1.3, datos de la model card):

| Modelo | Spearman medio |
|---|---|
| ESM-2 650M + cabeza v5 | +0.4637 |
| VespaG | +0.4581 |
| ProSST K=4096 | +0.4541 |
| S3F | +0.4530 |
| GEMME | +0.4475 |
| RSALOR | +0.4449 |
| EVE | +0.4365 |
| SaProt 650M | +0.4338 |
| ESM-3 1.4B | +0.4305 |
| ESM-2 650M base | +0.4104 |

En el conjunto completo de 217 ensayos (incluyendo 69 de mutantes múltiples con suma independiente-site `Σ softplus(z_i)`), la media unweighted es `+0.4970` (`#9/97`, `+31` posiciones) y la media ponderada oficial en 5 categorías es `+0.4830` (`#8/97`, `+33` posiciones). Descomposición por cohorte: virus `+0.1681` (27/31), proteínas de baja MSA `+0.1153` (30/36), expresión `+0.0681` (15/18), estabilidad `+0.0533` (54/66), High-MSA `+0.0302`. No se publican resultados de benchmarks ajenos a ProteinGym en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del backbone ESM-2 650M: aproximadamente 2,5-3 GB en FP16; en FP32 alrededor de 2,6 GB por los 650M parámetros; la cabeza adaptiva añade 895 bytes, sin impacto apreciable.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Un A100 o H100 es sobredimensionado pero reduce la latencia; una RTX 4090 o RTX 3090 permite inferencia holgada en milisegundos por variante.
- Cabe en GPU de consumo: sí, en RTX 3060 8 GB, RTX 4060 Ti 16 GB y superiores; también puede ejecutarse en CPU, donde la model card reporta tiempos de aproximadamente 5-20 segundos por lotes de miles de mutaciones con la CLI.
- Opciones de despliegue: inferencia mediante la CLI `predict.py` incluida; integración con el pipeline estándar de Hugging Face (`transformers` + PyTorch) para el backbone ESM-2; el adaptador es un JSON simple, por lo que la dependencia real es el modelo base `facebook/esm2_t33_650M_UR50D`.
- Latencia y throughput: la model card reporta aproximadamente 5-20 segundos para puntuar miles de mutaciones en portátil con el modo `--scan`/`--csv`; no se publican cifras más precisas.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Spearman medio (ProteinGym v1.3, singles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESM-2 650M + cabeza RSA v5 (este) | 650M base + 10 adaptador | PLM + estructura AlphaFold | +0.4637 | MIT | Hugging Face |
| ESM-2 650M base | 650M | PLM secuencia | +0.4104 | MIT (Meta) | Hugging Face |
| ESM-3 1.4B | 1,4B | Modelo multimodal proteico | +0.4305 | no disponible (modelo de API comercial) | ESM3 (Cerebras) |
| SaProt 650M | 650M | PLM + estructura con tokens de pliegue | +0.4338 | MIT (por confirmar) | Hugging Face |
| ProSST K=4096 | ~650M | PLM condicionado por estructura discreta | +0.4541 | MIT (por confirmar) | Hugging Face |
| EVE | ~650M (ensemble) | Modelo evolutivo con MSA | +0.4365 | MIT (investigación) | GitHub |

Los predictores que siguen por delante en ProteinGym (AIDO 16B, VenusREM, S3F/S2F-MSA, ProSST K=2048, ESCOTT, PoET) presentan mayores costes computacionales o dependen de MSA; la ventaja de esta cabeza es que opera con un backbone congelado y sin alineamiento.

## Limitaciones y advertencias

- Prototipo de investigación y educacional: la model card indica explícitamente que no es un dispositivo médico y que no debe usarse para diagnóstico clínico, consejo genético ni decisiones sobre pacientes.
- El adaptador no es zero-shot: fue entrenado con 1,626 variantes de 18 genes de ClinVar, por lo que existe riesgo de sesgo hacia esas variantes; aunque la evaluación excluyendo los genes solapados mantiene resultados (`+0.4599`), el comportamiento fuera de las categorías de entrenamiento no está caracterizado.
- Dependencia de estructura AlphaFold: si la estructura predicha tiene baja calidad (pLDDT bajo) o está ausente, la contribución de RSA y pLDDT se degrada; no se ha publicado una evaluación sistemática sobre estructuras experimentales o modelos alternativos.
- Riesgo de sobreajuste al protocolo de ProteinGym: los resultados comparativos están centrados en este benchmark; no se reporta rendimiento en tareas como folding, afinidad o ingeniería enzimática más allá de los ensayos de estabilidad y expresión citados.
- Sesgo hacia proteínas humanas: la supervisión con ClinVar puede no generalizar con el mismo rendimiento a proteínas bacterianas, virales o de plantas, aunque los datos virales reportados son favorables.
- Licencia MIT para los pesos del adaptador; el uso del modelo base `facebook/esm2_t33_650M_UR50D` queda sujeto a su propia licencia (MIT según el autor del adaptador; el usuario debe verificar la licencia vigente de Meta).
- Idiomas no aplicable: es un modelo de secuencias de proteínas en aminoácidos, no de texto natural.
- No se han publicado requisitos de cuantización, formatos GGUF ni soporte para despliegues tipo vLLM, Ollama o TGI; el adaptador se ejecuta dentro del pipeline de PyTorch + transformers.
- El repositorio puede contener una discrepancia de versión: el nombre del repo y la etiqueta de modelo son `v4`, mientras la model card documenta resultados de `v5`; conviene verificar la versión de los archivos descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4
- Pesos del adaptador (JSON): https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4/resolve/main/esm2_650m_alphafold_rsa_v5.json
- Configuración: https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4/resolve/main/config.json
- CLI de predicción: https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4/resolve/main/predict.py
- Resultados ProteinGym 217 ensayos (CSV): https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4/resolve/main/proteingym_217_v5_results.csv
- Modelo base: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Demo interactiva: https://hermisjoseph.github.io/model.html
- Registro de investigación: https://hermisjoseph.github.io/research.html
- Modelo complementario de patogenicidad humana (v6-Human): https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human
- Modelo complementario de splicing de ADN (Lariat-12M): https://huggingface.co/Josephhermis/lariat-12m
