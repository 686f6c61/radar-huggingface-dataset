# Josephhermis/esm2-650m-alphafold-v4

## Resumen

ESM-2 650M + AlphaFold 3D Variant Calibration Head (v4) es una cabeza de calibracion logistica de 17 parametros (1,4 KB en JSON) desarrollada por Josephhermis que se monta sobre el modelo congelado facebook/esm2_t33_650M_UR50D de Meta y sobre caracteristicas estructurales de AlphaFold DB. Su proposito es puntuar mutaciones missense de un solo aminoacido en proteinas humanas y de otras especies (raton, rata, levadura, cultivos, virus, bacterias), incluyendo organismos sin cobertura en AlphaMissense de Google.

El modelo no reentrena los 651 millones de parametros de ESM-2: en su lugar fusiona 16 caracteristicas interpretables (puntuaciones de verosimilitud de ESM-2, pLDDT y empaquetamiento C-alpha a 8 y 12 angstroms de AlphaFold, deltas bioquimicos y dos interacciones 3D x evolucion) entrenadas sobre 1.128 variantes missense de alta confianza de ClinVar en 12 genes humanos de enfermedad. El resultado es una mejora consistente sobre el -LLR zero-shot de ESM-2 650M en los 9 genes balanceados no vistos evaluados.

Es relevante porque ofrece una alternativa ligera, auditable y de codigo abierto (licencia MIT) para priorizacion de variantes, con un enfoque transparente frente a modelos opacos de mayor tamano, y con soporte explicito para especies no humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de calibracion logistica (17 parametros) sobre ESM-2 650M congelado + caracteristicas estructurales de AlphaFold DB |
| Parametros totales | 17 parametros entrenables en la cabeza; 650M en el backbone ESM-2 congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de ESM-2 650M, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de proteinas; idiomas no disponibles) |
| Licencia | MIT |
| Formato de pesos | JSON seguro (1,4 KB, sin pickle) y checkpoint .pt original |

## Arquitectura y entrenamiento

La cabeza de calibracion es un modelo logistico de 17 parametros que opera sobre 16 caracteristicas extraidas de tres fuentes: fisica evolutiva de ESM-2 650M (5 caracteristicas: -LLR, P(wt), P(mut), entropia de Shannon y ratio de ranking), estructura 3D de AlphaFold (3 caracteristicas: pLDDT, empaquetamiento C-alpha a 8 y 12 angstroms) y deltas bioquimicos clasicos (6 caracteristicas: |dHidrofobicidad| Kyte-Doolittle, |dCarga|, |dVolumen|, cambio de polaridad, flag Pro/Gly y flag Cys), mas dos interacciones 3D x evolucion: (-LLR) x pLDDT y (-LLR) x (packing_8A / 12), que segun la model card son los predictores mas relevantes aprendidos.

El entrenamiento se realizo sobre 1.128 variantes missense de alta confianza (revision 2-star o superior) de NCBI ClinVar en 12 genes humanos de enfermedad. El backbone ESM-2 650M permanece congelado y las caracteristicas estructurales provienen de AlphaFold DB. No se menciona uso de RLHF ni DPO, al tratarse de un modelo de clasificacion supervisada.

## Capacidades

- Prediccion del efecto de variantes missense de un solo aminoacido (variant effect prediction) mediante puntuacion de riesgo.
- Evaluacion en proteinas humanas y no humanas: raton, rata, levadura, cultivos, virus y bacterias.
- Extraccion automatica de secuencia desde UniProt y estructura 3D desde AlphaFold DB mediante el script predict.py.
- Soporte de proteinas personalizadas o disenadas con PDB local de AlphaFold.
- Capacidad de triaje de alto riesgo: el 94,4% de las llamadas del top 10% de riesgo resultaron patogenicas en el conjunto no visto de 883 variantes.
- Ejecucion local en CUDA, Apple MPS o CPU con transformers.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Priorizacion de variantes en investigacion genomica: el modelo puntua mutaciones missense de genes de enfermedad y permite ordenar candidatos por riesgo, con un top 10% que alcanza el 94,4% de patogenicidad real en el conjunto de evaluacion.
- Analisis de variantes en organismos modelo: al no depender de AlphaMissense, puede aplicarse a proteinas de raton, rata, levadura o cultivos, escenarios donde AlphaMissense no tiene cobertura.
- Filtratge de variantes en proyectos de secuenciacion: su ventana de evaluacion sobre 883 variantes no vistas y su naturaleza ligera (1,4 KB de pesos) permiten integrarlo en pipelines bioinformaticos sin infraestructura GPU dedicada.
- Estudio de variantes en proteinas disenadas o de ingenieria: acepta secuencia personalizada y PDB local, lo que sirve para evaluar mutaciones en constructos no presentes en bases de datos publicas.
- Docencia y formacion en bioinformatica: al ser una cabeza logistica de 17 parametros con caracteristicas interpretables, permite explicar el efecto de cada variable (pLDDT, empaquetamiento, deltas bioquimicos) en la prediccion.
- Analisis exploratorio de hotspots de cancer: el ejemplo de la model card (TP53 R248W) ilustra su uso para consultar mutaciones concretas en genes oncologicos mediante UniProt y AlphaFold DB.
- Investigacion comparativa de metodos: sirve como linea base auditable frente a AlphaMissense y ESM-2 zero-shot en estudios de calibracion de predictores de patogenicidad.

## Benchmarks y rendimiento

Evaluacion con 1.000 bootstraps sobre 883 variantes estrictamente no vistas de 14 genes no incluidos en entrenamiento:

| Modelo | Parametros entrenables | ROC-AUC combinado no visto | Ganancia media | IC 95% | Tasa de victoria vs. Meta |
|---|---|---|---|---|---|
| Meta ESM-2 650M zero-shot (-LLR) | 0 | 0,6328 | — | — | — |
| v4 + AlphaFold 3D Logistic | 17 | 0,6654 | +0,0328 | [+0,0130, +0,0512] | 100,0% (p < 0,001) |

Generalizacion por gen no visto (9 de 9 genes balanceados mejoran sobre -LLR):

| Gen no visto | Rol / enfermedad | AUC zero-shot 650M | AUC v4 | Ganancia |
|---|---|---|---|---|
| BTD | Enzima biotinidasa | 0,6118 | 0,6765 | +0,0647 |
| MEN1 | Supresor tumoral endocrino | 0,6694 | 0,7265 | +0,0571 |
| F9 | Hemofilia B (Factor IX) | 0,7168 | 0,7670 | +0,0502 |
| RET | Quinasa de cancer de tiroides | 0,6101 | 0,6397 | +0,0296 |
| TTR | Amiloidosis | 0,6792 | 0,7042 | +0,0250 |
| MYH7 | Musculo cardiaco (cardiomiopatia) | 0,5515 | 0,5715 | +0,0200 |
| KCNQ1 | Canal cardiaco Long QT | 0,6440 | 0,6599 | +0,0159 |
| OTC | Enzima del ciclo de la urea | 0,7771 | 0,7886 | +0,0114 |
| LMNA | Progeria / lamina nuclear | 0,6292 | 0,6382 | +0,0090 |

Triaje de alta confianza sobre 883 variantes no vistas: top 10% (n = 88) con 94,4% de patogenicidad real; top 25% (n = 220) con 89,5%; bottom 25% (n = 220) con 44,5% de benignidad real (el conjunto es aproximadamente 70% patogenico).

Nucleo 3D estructurado (pLDDT >= 70%): en el benchmark de 6 genes (OTC, F9, GBA1, RET, LMNA, MYH7), AUC de 0,6872, precision del 81,8% y F1 de 0,728, frente a 0,6713 de ESM-2 650M en bruto.

Comparativa auditada frente a AlphaMissense sobre 614 variantes ClinVar 2-star+ sin conflictos y balanceadas (333 patogenicas / 281 benignas) en 11 genes no vistos: v4 mejora +0,0324 sobre ESM-2 zero-shot pero queda -0,0270 por debajo de AlphaMissense en AUC global. La model card no detalla todas las cifras de esta tabla en la informacion disponible.

## Requisitos de hardware

- La cabeza de calibracion ocupa 1,4 KB en JSON; el requisito real de computo lo impone el backbone ESM-2 650M congelado.
- VRAM estimada para inferencia de ESM-2 650M: no disponible en la informacion proporcionada (depende de la cuantizacion y del backend).
- GPU recomendadas: no disponibles en la informacion; el modelo declara ejecucion en CUDA, Apple MPS y CPU.
- Opciones de despliegue: script predict.py con transformers y huggingface_hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto / alcance | Rendimiento no visto (AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESM-2 650M + v4 (este) | 17 (sobre 650M congelados) | Genes humanos y no humanos | 0,6654 (883 variantes, 14 genes) | MIT | Hugging Face |
| Meta ESM-2 650M zero-shot (-LLR) | 0 (650M congelados) | Proteinas en general | 0,6328 (mismo conjunto) | No disponible en la informacion | Hugging Face / Meta |
| Google AlphaMissense | No disponible | Cobertura humana principalmente | +0,0270 sobre v4 en el conjunto auditado de 614 variantes | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- El propio autor declara que es un prototipo de investigacion y educacion: no es un dispositivo medico y no debe usarse para diagnostico clinico, consejo genetico ni decisiones de atencion al paciente.
- El modelo esta entrenado solo con 12 genes humanos de ClinVar y 1.128 variantes; la generalizacion a genes o especies muy alejados de esa distribucion no esta garantizada.
- En el conjunto de evaluacion (aproximadamente 70% patogenico), el bottom 25% solo alcanza 44,5% de benignidad real: es adecuado para marcar candidatos de alto riesgo, no para descartar enfermedad.
- Queda por debajo de AlphaMissense en AUC global (-0,0270) en la comparativa auditada.
- Requiere ESM-2 650M congelado y estructuras de AlphaFold DB, por lo que su rendimiento depende de la calidad de esas estructuras (pLDDT bajo en regiones desordenadas).
- No se han documentado sesgos especificos ni limitaciones de idioma (no aplica) en la informacion disponible.
- Licencia MIT: permite uso comercial, pero la advertencia de no uso clinico debe respetarse.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamano del repo aparece como 0.0 GB, lo que sugiere que los pesos del backbone no estan alojados en el propio repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4
- Demo interactiva: https://hermisjoseph.github.io/model.html
- Serie de investigacion (6 pasos): https://hermisjoseph.github.io/research.html
- Modelo base: facebook/esm2_t33_650M_UR50D (referenciado en la model card)
