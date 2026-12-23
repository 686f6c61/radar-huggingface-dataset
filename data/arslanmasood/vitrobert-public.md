# arslanmasood/VitroBERT-Public

## Resumen

VitroBERT-Public es un codificador molecular basado en BERT, desarrollado por Arslan Masood y colaboradores, disenado para generar representaciones de moleculas a partir de cadenas SMILES. A diferencia de otros modelos quimicos que solo se entrenan con enmascaramiento de tokens, VitroBERT se preentrena de forma conjunta con modelado de lenguaje enmascarado sobre SMILES, 200 propiedades fisicoquimicas calculadas con RDKit y 1.243 ensayos biologicos in vitro de ChEMBL20, cubriendo aproximadamente 445.000 moleculas drug-like.

El modelo parte de la inicializacion de MolBERT y anade senal biologica experimental, lo que mejora su capacidad para tareas de toxicidad y ADMET, en particular la prediccion de DILI (lesion hepatica inducida por farmacos). Su relevancia actual radica en que ofrece una alternativa open source (licencia MIT) y ligera (~86M parametros) para cribado virtual y evaluacion de seguridad preclinica, con resultados publicados en Journal of Cheminformatics (2025) y superioridad frente a ChemBERTa y MolBERT en varios benchmarks de toxicidad.

La arquitectura es un encoder BERT de 12 capas con 768 dimensiones ocultas y 12 cabezas de atencion, con embeddings posicionales sinusoidales deterministas materializados en pesos estandar de `BertModel`. El checkpoint incluye ademas una cabeza de prediccion de 1.243 ensayos in vitro de ChEMBL20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (12 capas, 12 cabezas de atencion, 768 dimensiones ocultas) |
| Parametros totales | 86.073.600 (~86M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 128 tokens; vocabulario de 42 tokens SMILES Kekulizados) |
| Tipos de cuantizacion | no disponible (pesos en safetensors float32) |
| Idiomas soportados | no aplica (entrada SMILES, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

VitroBERT es un transformer encoder tipo BERT con 12 capas, 12 cabezas de atencion y 768 dimensiones ocultas. Hereda de MolBERT el vocabulario de 42 tokens para SMILES Kekulizados, por lo que requiere convertir SMILES aromaticos a su forma Kekule con RDKit antes de la tokenizacion. Los embeddings posicionales sinusoidales deterministas se materializan en pesos estandar de `BertModel`, lo que permite cargar el modelo con `AutoModel` de Hugging Face sin codigo personalizado.

El preentrenamiento combina tres objetivos: modelado de lenguaje enmascarado sobre SMILES, regresion de 200 propiedades fisicoquimicas calculadas con RDKit y prediccion de 1.243 ensayos biologicos in vitro de ChEMBL20 sobre unas 445.000 moleculas drug-like. El checkpoint publicado corresponde a la epoca 10, inicializado desde MolBERT, y se convirtio a `BertModel` con paridad numerica verificada en float32 (diferencia absoluta media de 3,6e-7 y coseno minimo de 0,9999995). El repositorio incluye ademas una cabeza de ensayos in vitro (`vitrobert_heads.safetensors`) para predecir probabilidades de los 1.243 ensayos.

## Capacidades

- Generacion de embeddings moleculares de 768 dimensiones a partir de SMILES.
- Extraccion de caracteristicas para tareas downstream de quimica y farmacologia (clasificacion, regresion, cribado virtual).
- Prediccion de 1.243 ensayos biologicos in vitro de ChEMBL20 mediante la cabeza incluida.
- Evaluacion de toxicidad general (Tox21, ClinTox) y hepatotoxicidad/DILI (Open TG-GATEs, DILIst, DrugMatrix).
- Manejo automatico, via el paquete `vitrobert`, de saneamiento RDKit, Kekulizacion, enmascarado de SMILES invalidos o con metales y eliminacion opcional de sales (`largest_fragment_only=True`).
- No es un modelo generativo de texto: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de procesamiento de lenguaje natural.

## Casos de uso

- Cribado virtual de hepatotoxicidad preclinica: el modelo genera embeddings que, combinados con un clasificador ligero (MLP o regresion logistica), permiten priorizar compuestos candidatos por riesgo de DILI antes de ensayos costosos, gracias a su preentrenamiento con 1.243 ensayos in vitro.
- Prediccion de toxicidad general en MoleculeNet: con embeddings congelados y regresion logistica L2, se obtienen ROC-AUC de 0,801 en Tox21 y 0,853 en ClinTox, adecuado para filtros tempranos en pipelines de drug discovery.
- Analisis de seguridad en DrugMatrix: el modelo sirve para clasificar respuestas bioquimicas hepaticas (5 tareas) con ROC-AUC de 0,612, integrable en flujos de evaluacion de candidatos.
- Representacion de moleculas para modelos downstream: los embeddings de 768 dimensiones pueden alimentar clasificadores de solubilidad, permeabilidad o actividad, sustituyendo a descriptores ECFP4 con mejor rendimiento en tareas de toxicidad.
- Enriquecimiento de features quimicas: la combinacion VitroBERT + ECFP4 mejora AUPR y MCC en Tox21, ClinTox y DrugMatrix, util para construir modelos hibridos en produccion.
- Analisis de series quimicas y similitud estructural: los embeddings permiten agrupar y comparar moleculas por similitud en espacios aprendidos, util en busqueda de analogos y analisis de scaffolds.
- Integracion en APIs de inferencia: al ser compatible con `text-embeddings-inference` y endpoints de Hugging Face, puede desplegarse como servicio de embeddings moleculares para plataformas internas de quimioinformatica.

## Benchmarks y rendimiento

DILI preclinico en Open TG-GATEs (8 endpoints bioquimicos, MLP con weighted focal loss):

| Modelo | Random AUPR | Random ROC-AUC | Random MCC | Similarity AUPR | Similarity ROC-AUC | Similarity MCC |
|---|---|---|---|---|---|---|
| ChemBERTa-77M-MLM | 0,41 ± 0,017 | 0,42 ± 0,036 | 0,16 ± 0,021 | 0,37 ± 0,016 | 0,51 ± 0,024 | 0,26 ± 0,030 |
| ChemBERTa-77M-MTR | 0,48 ± 0,025 | 0,55 ± 0,013 | 0,24 ± 0,022 | 0,32 ± 0,028 | 0,47 ± 0,023 | 0,22 ± 0,018 |
| MoLFormer-XL-10pct | 0,46 ± 0,045 | 0,48 ± 0,029 | 0,23 ± 0,022 | 0,40 ± 0,105 | 0,53 ± 0,085 | 0,28 ± 0,085 |
| MolBERT | 0,48 ± 0,015 | 0,62 ± 0,025 | 0,30 ± 0,024 | 0,37 ± 0,027 | 0,48 ± 0,022 | 0,25 ± 0,033 |
| VitroBERT-Public | 0,62 ± 0,066 | 0,68 ± 0,031 | 0,37 ± 0,037 | 0,40 ± 0,037 | 0,55 ± 0,043 | 0,31 ± 0,027 |

Toxicidad publica general (embeddings congelados + regresion logistica L2, validacion cruzada 5-fold por scaffolds Bemis-Murcko):

| Benchmark (N, tareas) | Representacion | AUPR | ROC-AUC | MCC |
|---|---|---|---|---|
| MoleculeNet Tox21 (7.831, 12 tareas) | ECFP4 | 0,309 ± 0,060 | 0,720 ± 0,031 | 0,267 ± 0,021 |
| | MolBERT | 0,343 ± 0,041 | 0,773 ± 0,025 | 0,295 ± 0,025 |
| | VitroBERT-Public | 0,403 ± 0,037 | 0,801 ± 0,024 | 0,336 ± 0,027 |
| | VitroBERT-Public + ECFP4 | 0,408 ± 0,037 | 0,802 ± 0,021 | 0,365 ± 0,032 |
| MoleculeNet ClinTox (`CT_TOX`, 1.478) | ECFP4 | 0,318 ± 0,085 | 0,739 ± 0,049 | 0,276 ± 0,090 |
| | MolBERT | 0,419 ± 0,085 | 0,828 ± 0,039 | 0,323 ± 0,084 |
| | VitroBERT-Public | 0,420 ± 0,099 | 0,853 ± 0,039 | 0,383 ± 0,112 |
| | VitroBERT-Public + ECFP4 | 0,443 ± 0,118 | 0,824 ± 0,035 | 0,429 ± 0,085 |
| DILIst Gold Standard (1.111, 1 tarea) | ECFP4 | 0,715 ± 0,037 | 0,573 ± 0,047 | 0,110 ± 0,055 |
| | MolBERT | 0,747 ± 0,039 | 0,625 ± 0,031 | 0,182 ± 0,080 |
| | VitroBERT-Public | 0,751 ± 0,053 | 0,630 ± 0,030 | 0,180 ± 0,038 |
| DrugMatrix Liver Biochem (320, 5 tareas) | ECFP4 | 0,250 ± 0,107 | 0,556 ± 0,078 | 0,138 ± 0,114 |
| | MolBERT | 0,250 ± 0,096 | 0,604 ± 0,050 | 0,164 ± 0,193 |
| | VitroBERT-Public | 0,227 ± 0,122 | 0,612 ± 0,083 | 0,131 ± 0,194 |
| | VitroBERT-Public + ECFP4 | 0,275 ± 0,130 | 0,583 ± 0,071 | 0,175 ± 0,184 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~86M parametros; en float32 ocupa aproximadamente 344 MB de pesos, y en float16/bf16 unos 172 MB. Con activaciones y lotes pequenos, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; para lotes grandes en produccion, A100/H100 no son necesarios pero aportan throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes moderados.
- Opciones de despliegue: `transformers` (PyTorch 2.x), `text-embeddings-inference` (etiqueta `endpoints_compatible` en el Hub), y el paquete `vitrobert` para el flujo recomendado con saneamiento RDKit. No se mencionan soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VitroBERT-Public | ~86M | no disponible (uso con max_length 128) | Tox21 ROC-AUC 0,801; DILI TG-GATEs AUPR 0,62 | MIT | Hugging Face + paquete `vitrobert` |
| MolBERT | ~86M (inicializacion de VitroBERT) | no disponible | Tox21 ROC-AUC 0,773; DILI AUPR 0,48 | no disponible en la informacion | Referencia en el paper |
| ChemBERTa-77M-MLM / MTR | ~77M | no disponible | DILI TG-GATEs AUPR 0,41-0,48; ROC-AUC 0,42-0,55 | no disponible en la informacion | Referencia en el paper |
| MoLFormer-XL-10pct | no disponible | no disponible | DILI TG-GATEs AUPR 0,46; ROC-AUC 0,48 | no disponible en la informacion | Referencia en el paper |

VitroBERT-Public supera a MolBERT, ChemBERTa y MoLFormer-XL-10pct en la mayoria de metricas de DILI y toxicidad general, con la ventaja adicional de una licencia MIT explicita y un paquete de inferencia mantenido.

## Limitaciones y advertencias

- Entrada restringida a SMILES: requiere conversion a SMILES Kekulizados con RDKit antes de tokenizar; SMILES aromaticos sin Kekulizar producen resultados incorrectos.
- Vocabulario limitado a 42 tokens: no cubre SMILES con elementos o estructuras fuera de ese vocabulario; el paquete `vitrobert` enmascara SMILES invalidos o con metales, pero el modelo no los representa.
- No es un modelo de lenguaje natural: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- Riesgo de alucinacion en el sentido de predicciones biologicas: las probabilidades de los 1.243 ensayos in vitro son estimaciones estadisticas y no sustituyen ensayos experimentales; deben validarse antes de decisiones clinicas o regulatorias.
- Sesgos de dominio: entrenado sobre ChEMBL20 y moleculas drug-like; su rendimiento puede degradarse en quimica fuera de ese espacio (materiales, polimeros, compuestos inorganicos).
- Variabilidad en benchmarks: los intervalos de confianza son amplios en algunos casos (p. ej., DrugMatrix AUPR 0,227 ± 0,122), por lo que las diferencias frente a MolBERT en esos conjuntos no son concluyentes.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las licencias de los datasets subyacentes (ChEMBL, MoleculeNet, TG-GATEs) si redistribuye derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte limitado y sin validacion independiente fuera del paper.

## Enlaces

- Hugging Face: https://huggingface.co/arslanmasood/VitroBERT-Public
- Paper (Journal of Cheminformatics, 2025): https://doi.org/10.1186/s13321-025-01048-7
- Codigo y paquete: https://github.com/Arslan-Masood/VitroBERT
- Datasets (Figshare): https://doi.org/10.6084/m9.figshare.28692518
- Archivo original AIDD: https://github.com/aidd-msca/Vitro-BERT
