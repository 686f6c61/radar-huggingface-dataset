# Linxiushen/openadmet-pharebio-v6-open1

## Resumen
OpenADMET × Phare Bio v6.0 (openadmet-pharebio-v6-open1) es un modelo de predicción de propiedades ADMET desarrollado por Xulin Chen (Xi'an Jiaotong University / AIDD Open Lab, usuario Linxiushen) para el reto OpenADMET × Phare Bio. El problema que aborda es la predicción de transmembrana y toxicidad —sobre todo RPTEC tepatotoxicidad, la permeabilidad MDCK-MDR1 y la inhibición de hERG— sobre compuestos candidatos a antibióticos. Es relevante porque sus resultados publicados lo sitúan como la mejor solución abierta (solución abierta número 1 tanto en regresión de ADME y RPTEC como en clasificación de hERG, con 4 equipos abiertos) en una prueba ciega con 77 equipos internacionales y 2.789 compuestos de prueba.

El modelo es un ensamblado híbrido: bloquea redes de mensaje molecular (MPNN) preentrenadas del ecosistema OpenADMET (18 modelos), añade un codificador MoLFormer-XL de 1,1 billones de moléculas, y combina su salida con sondas de kernels múltiples de 48.794 dimensiones, TabICLv2 y árboles GBDT.

La versión v6.0 introduce transferencia de conocimiento desde un megapool público de 154.774 compuestos sin fuga de datos, con 26 prioris biológicas nuevas, y un mezclador de 38 modelos resuelto mediante programación lineal con HiGHS. La licencia es Apache-2.0 y todos los datos de entrenamiento son públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado hibrido de MPNN (18 grafos preentrenados), MoLFormer-XL (transformer rotativo sobre 1,1B moleculas, 768d), sondas de kernel de 48794 dims y TabICLv2 |
| Parametros totales | No disponible (solo por componente: MoLFormer-XL ~460M, resto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de prediccion de propiedades, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada molecular: SMILES/grafos) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (checkpoints .pt/.ckpt de ensamblado), no disponible detalle |

## Arquitectura y entrenamiento
El ensamblado combina 18 encoders de grafos preentrenados (entre ellos `CYP7SpecialistDMPNN`, `MiniMol-DMPNN`, `Surrogate-DMPNN`, `Jazzy-DMPNN`, `ht2b_v1`, `ahr_v1`, `pxr_v1`, `MiniMol-LogD` y `MiniMol-MPBP`) que generan 36.864 canales brutos, junto con el transformer rotativo `ibm-research/MoLFormer-XL-both-10pct` (768 dimensiones). Sobre esas representaciones se entrenan sondas de kernel múltiple de 48.794 dimensiones y un transductor a espacio Hill-Logit para linealizar respuestas sigmoidales de dosis-respuesta (usado en RPTEC y PPB_fu). La agregación final de 38 modelos de regresión se resuelve con un LP simplex L1 inner-nested (HiGHS) más un meta-árbol CatBoost-MAE condicionado al IQR posterior de TabICLv2; para hERG se combina un pool log-geométrico anti-contracción de 30 fuentes con 19 modelos de regresión continua.

El entrenamiento no usa datos propietarios: se apoya en `pharebio-challenge-TRAIN_raw.csv`, catálogos de datos OpenADMET, ChEMBL35/37, Biogen Public ADME, AstraZeneca PPB, NCATS/TDC (PAMPA, HLM, LD50, DILI, Ames, hERG), MoleculeNet Tox21/ClinTox y ASAP-Polaris. Un megapool de 154.774 compuestos con 26 prioris biológicas nuevas (Tox21, hERCenCentral, TDC, Biogen, ASAP) transfiere conocimiento; los compuestos con InChIKey de conectividad compartido con train o test (3.711 solapamientos) se excluyen antes del entrenamiento para evitar fuga. No se documenta RLHF/DPO, al no tratarse de un modelo generativo de texto.

## Capacidades
- Predicción de propiedades ADME: permeabilidad MDCK-MDR1_Papp, unión a proteínas plasmáticas (PPB_fu), estabilidad microsomal (HLM/RLM), permeabilidad ER MDCK.
- Predicción de toxicidad y seguridad: citotoxicidad renal (RPTEC_Cytotoxicity), inhibición de hERG, hepatotoxicidad (DILI), Ames, LD50, Tox21 y ClinTox.
- Regresión y clasificación multi-tarea en química médica sobre SMILES o grafos moleculares.
- Codificación molecular mediante 18 MPNN preentrenados más MoLFormer-XL.
- Calibración de incertidumbre: cuantiles posteriores de TabICLv2 (CDF de 99 cuantiles) y regresión continua de inhibición de hERG.
- No soporta tool calling, agentes, ni capacidades multilingües de texto; es un modelo de propiedades químicas.

## Casos de uso
- Priorización temprana de candidatos antibióticos: el ensamblado evalúa permeabilidad y citotoxicidad renal sobre lotes grandes de SMILES antes de sintetizar compuestos, reduciendo el espacio de búsqueda en la fase de hit discovery.
- Predicción de hERG para descarte de cardiotoxicidad: los 30 modelos de hERG predicen probabilidad de bloqueo del canal y un valor continuo, permitiendo filtrar candidatos con riesgo arrítmico en diseño preclínico.
- Cribado de citotoxicidad renal en series de antibióticos: la sonda Hill-Logit de RPTEC produce estimaciones graduadas de concentración-respuesta, útil para ranking por ventana de seguridad.
- Análisis de ADME regulatorio: la permeabilidad MDCK, PPB_fu y estabilidad microsomal alimentan informes preliminares de perfil PK sin requerir ensayos in vitro para todo el conjunto.
- Modelado de reutilización de fármacos: evaluación de fármacos ya comercializados frente a toxicidades in silico usando los prioris de ChEMBL, Tox21 y Biogen.
- Automatización en pipelines de química computacional: predicciones batch sobre conjuntos de millones de compuestos mediante checkpoints PyTorch embebidos en flujos de selección de virtual screening.
- Comparación con modelos base (CheMeleon MPNN, TabICL, LightGBM) en experimentos de validación interna en entornos académicos.

## Benchmarks y rendimiento

| Observacion | Valor |
|---|---|
| RPTEC_Cytotoxicity (5-fold Tanimoto ≥0.35 Butina CV) | RAE 0,7990 (test-domain 0,7971) |
| hERG Nested MCC | 0,5636 |
| MDCK-MDR1_Papp (prueba ciega) | RAE 0,62 ± 0,024 (puesto 12/77) |
| Regresión global MA-RAE | 0,67 ± 0,010 (puesto 18/77) |
| Macro RAE 5-fold | 0,6637 |
| hERG_Inhibition RAE | 0,4609 |
| Posición en soluciones abiertas | Número 1 en ADME y RPTEC (4 equipos abiertos), número 1 en clasificación hERG |

Comparación con baseline en la misma prueba: TabICL 0,71, LightGBM 0,76 y CheMeleon MPNN 0,77 de regresión global.

## Requisitos de hardware
- Inferencia sobre GPU: el ensamblado incluye 18 MPNN más MoLFormer-XL (~460M) y sondas de 48.794 dimensiones; se recomienda al menos una GPU con 24 GB (RTX 3090/4090) para lotes medianos y 40-80 GB (A100/H100) para lotes grandes.
- GPU recomendadas: A100 40/80 GB, H100 para cribado masivo; RTX 4090 viable para lotes pequeños.
- En CPU solo es práctico para predicciones puntuales y cuantización manual, no documentada.
- Motores de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (modelo no de texto).
- Latencia/throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Regresion global MA-RAE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenADMET × Phare Bio v6.0 | No disponible | No disponible | 0,67 | Apache-2.0 | Hugging Face y GitHub |
| TabICL | No disponible | No disponible | 0,71 | No disponible | No disponible |
| LightGBM | No disponible | No disponible | 0,76 | BSD/MIT segun build | Amplia |
| CheMeleon MPNN | No disponible | No disponible | 0,77 | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos: el entrenamiento se apoya en datasets que sobre-representan ciertas familias químicas (ChEMBL, Biogen, AstraZeneca); la generalización a scaffolds no vistos puede degradarse (se observa en el test-domain de RPTEC: 0,7971 frente a 0,7990 en validación).
- Riesgo de alucinación: no aplica en el sentido de texto; sin embargo, todas las predicciones son estimaciones estadísticas con incertidumbre (IQR posterior) que debe reportarse al usuario.
- Contexto e idioma: modelo de regresión química; no acepta texto natural ni tiene soporte multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; los datasets originales (ChEMBL, Biogen, TDC) mantienen sus propias licencias que pueden limitar la redistribución de datos derivados.
- Caveat de producción: el ensamblado tiene 38 modelos y dependencias de múltiples repositorios; los checkpoints y el código asociado no están documentados en detalle en la model card, por lo que la reproducibilidad requiere revisar el repositorio GitHub y las versiones exactas.
- Resultados publicados en una competición (77 equipos) con datos de prueba ciegos; conviene validar de forma independiente antes de uso regulatorio.

## Enlaces
- Hugging Face: https://huggingface.co/Linxiushen/openadmet-pharebio-v6-open1
- GitHub release v6.0.0: https://github.com/Linxiushen/aidd-open-lab/releases/tag/v6.0.0
- Repositorio GitHub: https://github.com/Linxiushen/aidd-open-lab
- Demo interactivo (Space): https://huggingface.co/spaces/Linxiushen/aidd-open-lab
- Caso Bohrium AI4S: https://www.bohrium.com/notebooks/55517146135
- MoLFormer-XL base: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
