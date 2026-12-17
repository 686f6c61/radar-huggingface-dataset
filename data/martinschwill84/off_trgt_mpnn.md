# MartinSchwill84/off_trgt_mpnn

## Resumen

OffTarget-MPNN (`off_trgt_mpnn`, versión `v0.1.0-beta`) es un modelo de predicción exploratoria de interacciones off-target de compuestos de molécula pequeña orientado a la evaluación de seguridad humana y propiedades ADMET. Lo desarrolla Martin Schwill y se publica bajo licencia MIT, con checkpoints entrenados a partir de datos de Therapeutics Data Commons y PLINDER.

El modelo combina un codificador SE(3)-equivariante de tipo MPNN (inspirado en ProteinMPNN) con un transformer GPT de 6 capas y 8 cabezas (`d_model=256`), y emplea un banco de referencia de 1.200 bolsillos proteicos pre-codificados con ProteinMPNN vanilla y agrupados en 10 clústeres funcionales de STRING-DB mediante Leiden. El checkpoint principal tiene 9.244.991 parámetros y se distribuye junto a un baseline ligando-solo (`QuADMET-Former`, 1.827.984 parámetros) para comparación.

Es relevante porque aborda un problema habitualmente costoso en drug discovery —la predicción de off-targets y perfiles ADMET antes de la validación experimental— con un pipeline reproducible (auditoría de fuga de datos incluida) y pesos abiertos, aunque en fase beta y pendiente de revisión por pares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SE(3)-equivariant MPNN + transformer GPT (6 capas, 8 cabezas, `d_model=256`) |
| Parámetros totales | 9.244.991 (checkpoint principal); 1.827.984 (baseline QuADMET-Former) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints en `.pt`, entrenados en BF16) |
| Idiomas soportados | No disponible (modelo molecular, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints) y `.npz`/`.json`/`.jsonl` para el banco de bolsillos |

## Arquitectura y entrenamiento

El modelo integra un codificador SE(3)-equivariante de tipo message-passing neural network (MPNN) sobre el ligando y un transformer GPT de 6 capas con `d_model=256` y 8 cabezas de atención. El pipeline de inferencia es de dos etapas: primero se codifica el compuesto (con `num_confs=3` conformaciones) y se cruza contra un banco de referencia de 1.200 bolsillos proteicos pre-codificados con ProteinMPNN vanilla (`v_48_020.pt`), organizados en 10 clústeres funcionales Leiden de STRING-DB, un banco prototipo de 100 bolsillos y un codebook RQ-VAE de tres niveles.

El entrenamiento se realizó en BF16 sobre NVIDIA GB10 (`aarch64 + CUDA 13.0`) con 5 semillas oficiales sobre el split scaffold de TDC. Se incluye un `leakage_audit_report.json` con la verificación `zero_tdc_test_leakage_verified: true`, lo que indica que el banco de bolsillos se construyó sin fuga respecto al conjunto de test de TDC. No se detallan en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se aplicó RLHF o DPO (poco habitual en este dominio).

## Capacidades

- Predicción de interacciones off-target de moléculas pequeñas frente a un banco de bolsillos proteicos.
- Predicción de afinidad aparente (`predicted_pAffinity`) y ranking top-k de genes off-target.
- Evaluación de 22 endpoints ADMET de TDC (absorción, distribución, metabolismo, excreción y toxicidad).
- Representación SE(3)-equivariante de conformaciones moleculares (3 conformaciones por compuesto).
- Codificación de bolsillos proteicos mediante ProteinMPNN y agrupamiento funcional con RQ-VAE y Leiden.
- Soporte de inferencia por lotes vía API Python (`OffTargetPredictor.predict_smiles`).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- **Priorización temprana de candidatos en drug discovery**: dado un SMILES, el modelo devuelve un ranking de genes off-target con afinidad predicha, lo que permite descartar compuestos con perfiles de selectividad desfavorables antes de ensayos experimentales.
- **Evaluación de selectividad frente a kinasas**: con un AUROC de 0,773 en el conjunto Davis de 64 kinasas (Kd ≤ 100 nM), el modelo es útil para filtrar inhibidores con riesgo de promiscuidad kinasa.
- **Tamizado ADMET en pipelines de química médica**: los 22 endpoints de TDC cubren propiedades como `Clearance_Hepatocyte_AZ`, `PPBR_AZ`, `VDss_Lombardo` y `BBB_Martins`, lo que permite integrar el modelo en un flujo de filtrado pre-síntesis.
- **Análisis de seguridad humana exploratorio**: la predicción de off-targets se orienta explícitamente a la evaluación de seguridad, por lo que puede emplearse como primera criba en estudios de toxicidad computacional.
- **Comparación de series químicas**: al soportar lotes de SMILES, permite generar perfiles ADMET y off-target para una serie completa y priorizar análogos.
- **Investigación reproducible en ADMET**: la inclusión del baseline `QuADMET-Former`, los 5 seeds y la auditoría de fuga facilita la replicación y la comparación metodológica en publicaciones.
- **Integración en notebooks de análisis molecular**: la API `OffTargetPredictor.from_checkpoint` con `device="auto"` permite ejecutar inferencia en local sobre un banco de bolsillos cacheado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparación |
|---|---|---|
| TDC 22 endpoints ADMET (5 seeds) | Gana 16/22 endpoints | Frente a QuADMET-Former (Vanilla) |
| `Clearance_Hepatocyte_AZ` | 0,458 ± 0,010 | +43,8% vs. 0,319 ± 0,024 |
| Tareas de distribución (PPBR_AZ, VDss_Lombardo, BBB_Martins) | 3/3 ganadas | Frente a QuADMET-Former |
| `hERG` | 0,751 | Peor que 0,862 del baseline |
| BindingDB externo (n = 2.400 pares) | Pearson r = 0,58 [0,55; 0,61] | Validación out-of-fold 5-fold scaffold |
| Davis 64-kinasas (Kd ≤ 100 nM) | AUROC = 0,773 | Selectividad kinasa |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada; con 9,2 M de parámetros el checkpoint es pequeño (repo de 0,2 GB), por lo que debería caber holgadamente en GPUs de consumo, aunque no se publica una cifra oficial.
- **GPU recomendadas**: el entrenamiento se realizó en NVIDIA GB10; para inferencia no se especifican GPU recomendadas.
- **GPU de consumo**: previsiblemente compatible con RTX 3060/4060 o superiores por el tamaño reducido del modelo, si bien no hay confirmación oficial.
- **Opciones de despliegue**: inferencia vía Python con `huggingface_hub` y el paquete `off_trgt_mpnn` (`OffTargetPredictor`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OffTarget-MPNN (este modelo) | 9.244.991 | No disponible | Gana 16/22 endpoints TDC; AUROC 0,773 en Davis | MIT | Hugging Face + GitHub |
| QuADMET-Former (Vanilla) | 1.827.984 | No disponible | Baseline ligando-solo; gana 6/22 endpoints TDC | MIT (incluido en el repo) | Incluido en el mismo repo |
| ProteinMPNN (`v_48_020.pt`) | No disponible | No disponible | Codificador de bolsillos usado como componente | MIT | Disponible públicamente |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Fase beta y preprint sin revisión por pares**: los pesos acompañan a un preprint de ChemRxiv (`v0.1.0-beta`) pendiente de revisión; todas las predicciones son estimaciones computacionales exploratorias y requieren validación experimental.
- **Sesgo del banco de bolsillos**: el rendimiento en `hERG` (0,751 vs. 0,862 del baseline) se atribuye a un sesgo hacia cristales solubles de PLINDER Tier-A, lo que puede degradar predicciones en dianas transmembrana.
- **Riesgo de alucinación**: al ser un modelo predictivo, puede generar afinidades y genes off-target plausibles pero incorrectos; no debe usarse como sustituto de ensayos.
- **Idiomas y contexto**: no aplica; no es un modelo de lenguaje y no se documenta longitud de contexto.
- **Licencia**: MIT permite uso comercial, pero el aviso de beta y la falta de validación experimental trasladan al usuario la responsabilidad sobre el uso en producción.
- **Reproducibilidad**: se recomienda fijar la revisión (`v0.1.0-beta`) y verificar los `SHA256SUMS` antes de usar los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/MartinSchwill84/off_trgt_mpnn
- Preprint ChemRxiv: https://chemrxiv.org/doi/full/10.26434/chemrxiv.15014011/v1
- Repositorio de código (GitHub): https://github.com/MartinSchwill84/off_trgt_mpnn
- Zenodo (HTML Local Studio): https://zenodo.org/records/25151781
- Soporte (Ko-fi): https://ko-fi.com/martinschwill84
