# MartinSchwill84/off_trgt_mpnn

## Resumen

OffTarget-MPNN es un modelo de predicción de interacciones fuera de diana (off-target) para compuestos de molécula pequeña, orientado a la evaluación de seguridad humana en fases tempranas del descubrimiento de fármacos. Lo desarrolla Martin Schwill y se publica como un conjunto de cinco checkpoints (semillas) acompañados de una arquitectura de referencia de bolsillos proteicos. Combina un transformer SE(3)-equivariante con una MPNN (red neuronal de paso de mensajes) sobre grafos moleculares, con unos 9,24 millones de parámetros en su variante principal.

El modelo aborda un problema clásico de la farmacología computacional: estimar qué proteínas distintas de la diana terapéutica puede unir un compuesto y con qué afinidad, además de predecir propiedades ADMET. Para ello emplea un banco de referencia de 1.200 bolsillos proteicos precodificados mediante ProteinMPNN, organizados en 10 clústeres funcionales de STRING-DB y comprimidos con un codebook RQ-VAE de tres niveles.

Es relevante ahora porque se publica junto a un preprint exploratorio en ChemRxiv (versión `v0.1.0-beta`) y porque incluye una auditoría de fuga de datos verificada (`zero_tdc_test_leakage_verified: true`), un aspecto crítico en benchmarks ADMET donde la contaminación entre splits es habitual. La licencia es MIT y los pesos están en formato PyTorch (`.pt`), con un repositorio de 0,2 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer SE(3)-equivariante con MPNN sobre grafos moleculares (OffTarget-MPNN) |
| Parametros totales | 9.244.991 (modelo principal); 1.827.984 (baseline QuADMET-Former) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16) |
| Idiomas soportados | no disponible (modelo químico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints), `.npz` y `.jsonl` para el banco de bolsillos |

## Arquitectura y entrenamiento

El modelo principal, OffTarget-MPNN, combina un transformer SE(3)-equivariante con una red de paso de mensajes sobre el grafo molecular del ligando. La configuración de producción declarada incluye `d_model=256`, `n_gpt_layers=6`, `n_heads=8` y `num_confs=3` (tres conformaciones por compuesto). Se entrenó en precisión BF16 sobre una GPU NVIDIA GB10 con `aarch64` y CUDA 13.0, en un esquema de dos etapas. El baseline QuADMET-Former es un transformer ligando-solo de 1,83 millones de parámetros.

El pipeline incorpora un banco de referencia de 1.200 bolsillos proteicos precodificados con ProteinMPNN vanilla (`v_48_020.pt`), agrupados en 10 clústeres funcionales de STRING-DB mediante Leiden, con un banco prototipo de 100 bolsillos y un codebook RQ-VAE de tres niveles. El repositorio incluye un `leakage_audit_report.json` que certifica ausencia de fuga entre entrenamiento y test en TDC. Se entrenaron cinco semillas con split por scaffold de TDC para reportar media y desviación. No se detalla el número de tokens ni la composición exacta del dataset de entrenamiento más allá de las fuentes TDC, BindingDB y PLINDER.

## Capacidades

- Predicción de dianas off-target para compuestos de molécula pequeña, con gen símbolo y afinidad predicha (`predicted_pAffinity`).
- Predicción de propiedades ADMET sobre 22 endpoints del grupo TDC (absorción, distribución, metabolismo, excreción y toxicidad).
- Modelado de selectividad frente a paneles de quinasas (validado sobre el panel Davis de 64 quinasas).
- Codificación y comparación de bolsillos proteicos mediante ProteinMPNN y RQ-VAE.
- Inferencia sobre SMILES con API de Python (`OffTargetPredictor.predict_smiles`), con `top_k` configurable.
- Soporte de ejecución en `device="auto"` (CPU/GPU).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo especializado en química computacional.

## Casos de uso

- Filtrado temprano de seguridad en hit-to-lead: dado un SMILES candidato, el modelo devuelve las dianas off-target más probables con afinidad estimada, permitiendo descartar compuestos con perfil de promiscuidad alto antes de ensayos experimentales.
- Priorización de paneles de selectividad: para una serie química, se ejecuta la predicción sobre todos los compuestos y se ordenan por número y afinidad de off-targets, reduciendo el espacio de compuestos que pasan a cribado experimental.
- Predicción ADMET en pipelines de quimioinformática: los 22 endpoints TDC permiten estimar clearance hepatocitario, unión a proteínas plasmáticas, volumen de distribución y permeabilidad de barrera hematoencefálica dentro de un flujo automatizado.
- Análisis de selectividad frente a quinasas: el modelo se emplea para estimar la probabilidad de inhibición cruzada sobre paneles de quinasas, útil en programas de inhibidores kinasa-selectivos.
- Enriquecimiento de cribados virtuales: se integra como filtro post-docking para reordenar candidatos según su perfil off-target predicho, combinando la información estructural del docking con la señal de afinidad del modelo.
- Investigación académica en metodología ADMET: el par modelo/baseline con cinco semillas y auditoría de fuga permite reproducir comparativas controladas y estudiar el efecto de la información de bolsillo frente a modelos ligando-solo.
- Exploración de relaciones ligando-bolsillo: el banco de 1.200 bolsillos y el codebook RQ-VAE permiten analizar similitudes entre bolsillos y agrupar compuestos por mecanismo de unión putativo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia / comparación |
|---|---|---|
| TDC 22 endpoints ADMET (5 semillas) | Gana 16 de 22 endpoints | vs. QuADMET-Former (vanilla) |
| Clearance_Hepatocyte_AZ | 0,458 ± 0,010 | 0,319 ± 0,024 del baseline (+43,8 %) |
| Tareas de distribución (PPBR_AZ, VDss_Lombardo, BBB_Martins) | 3 de 3 ganadas | vs. baseline |
| hERG (transmembrana) | 0,751 | 0,862 del baseline (peor) |
| BindingDB externo (n = 2.400 pares sin fuga) | Pearson r = 0,58 [0,55, 0,61] (5-fold por scaffold) | validación externa |
| Davis 64 quinasas (Kd ≤ 100 nM) | AUROC = 0,773 | selectividad de quinasas |

La limitación declarada en hERG se atribuye a un sesgo hacia cristales solubles de PLINDER Tier-A, que infrarrepresenta proteínas transmembrana.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 9,24 millones de parámetros y BF16, el checkpoint ocupa del orden de decenas de MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor entrenó en NVIDIA GB10. Para producción, una RTX 4090 o superior es más que suficiente; A100/H100 no son necesarias por tamaño.
- Cabe en GPU consumer: sí, con amplio margen (el cuello de botella es el banco de bolsillos y la carga de datos, no los pesos).
- Opciones de despliegue: PyTorch nativo con la clase `OffTargetPredictor` del paquete `off_trgt_mpnn`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OffTarget-MPNN | 9,24 M | no disponible | Off-target + ADMET con bolsillos SE(3)-equivariantes | MIT | Hugging Face (beta) |
| QuADMET-Former (baseline del autor) | 1,83 M | no disponible | ADMET ligando-solo | MIT (incluido en el repo) | Hugging Face |
| ADMET-AI / modelos TDC de referencia | no disponible | no disponible | ADMET ligando-solo | variable | pública |

No se dispone de datos comparativos con otros modelos de predicción off-target en la información proporcionada.

## Limitaciones y advertencias

- Versión beta pre-revisión por pares: todas las predicciones de off-target, afinidades y propiedades ADMET son estimaciones computacionales exploratorias y requieren validación experimental.
- Peor rendimiento en dianas transmembrana (hERG: 0,751 frente a 0,862 del baseline) por sesgo hacia cristales solubles de PLINDER Tier-A.
- Correlación externa moderada en BindingDB (Pearson r = 0,58), insuficiente para decisiones de seguridad sin confirmación experimental.
- Riesgo de alucinación conceptual: el modelo puede asignar afinidades plausibles a interacciones inexistentes; no debe interpretarse como evidencia biológica.
- Cobertura limitada al espacio químico y proteico de los datos de entrenamiento (TDC, BindingDB, PLINDER); compuestos o familias proteicas fuera de distribución pueden degradar la fiabilidad.
- El repositorio apunta a URLs de GitHub, ChemRxiv y Zenodo marcadas como plantillas (`[GITHUB_URL]`, `[CHEMRXIV_DOI]`, `[ZENODO_DOI]`), por lo que los enlaces reales no están disponibles.
- La licencia MIT permite uso comercial, pero la ausencia de revisión por pares y de validación experimental desaconseja su uso en producción regulada sin auditoría adicional.
- Sin datos de contexto, idiomas ni cuantización aplicables; no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.

## Enlaces

- Hugging Face: https://huggingface.co/MartinSchwill84/off_trgt_mpnn
- Repositorio de código (MIT): no disponible (marcador `[GITHUB_URL]` en la model card)
- Preprint ChemRxiv: no disponible (marcador `[CHEMRXIV_DOI]` en la model card)
- Zenodo Local Studio: no disponible (marcador `[ZENODO_DOI]` en la model card)
- Contacto del autor: Schwill84@gmail.com
