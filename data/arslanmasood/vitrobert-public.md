# arslanmasood/VitroBERT-Public

## Resumen

VitroBERT-Public es un codificador molecular basado en BERT desarrollado por Arslan Masood y publicado en el Journal of Cheminformatics (2025). A diferencia de los modelos de lenguaje quimico puramente no supervisados (MolBERT, ChemBERTa, MoLFormer), VitroBERT se preentrena de forma conjunta con modelado de lenguaje enmascarado sobre SMILES, 200 propiedades fisicoquimicas calculadas con RDKit y 1.243 ensayos biologicos *in vitro* de ChEMBL20 sobre aproximadamente 445.000 moleculas.

El resultado son embeddings de 768 dimensiones con informacion biologica incorporada, orientados a tareas de descubrimiento de farmacos como la prediccion de hepatotoxicidad y lesión hepatica inducida por farmacos (DILI). El checkpoint cuenta con 86 millones de parametros, ventana de contexto de 128 tokens y se distribuye con pesos safetensors y exportacion ONNX, bajo licencia MIT.

Su relevancia actual reside en que ofrece una alternativa abierta y reproducible para tareas ADMET, con un paquete Python (`vitrobert`) que incluye un clasificador clinico de DILI con incertidumbre y dominio de aplicabilidad, ademas de integraciones nativas con transformers, scikit-learn/molfeat y DeepChem.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 86.073.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en el ejemplo oficial) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | no disponible (el dominio es SMILES, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

VitroBERT emplea un transformer tipo BERT con salida de pooling de 768 dimensiones. El preentrenamiento combina tres objetivos: modelado de lenguaje enmascarado sobre cadenas SMILES, prediccion de 200 propiedades fisicoquimicas derivadas de RDKit y prediccion multitarea sobre 1.243 ensayos binarios *in vitro* de ChEMBL20. El corpus de preentrenamiento comprende 445.417 moleculas segun el dataset `chembl20_invitro_pretraining`.

En la inferencia, la model card indica que las entradas SMILES deben convertirse previamente a representacion Kekule (con `Chem.Kekulize` y limpieza de flags aromaticos) y tokenizarse con `max_length=128` y padding. El repositorio incluye ademas wrappers especificos: `VitroBERTTransformer` para scikit-learn/molfeat y `VitroBERTFeaturizer` para DeepChem. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (ambas propias de modelos generativos, no de un encoder como este).

## Capacidades

- Extraccion de embeddings moleculares de 768 dimensiones a partir de SMILES.
- Representaciones informadas biologicamente gracias a la supervision con 1.243 ensayos *in vitro* de ChEMBL20.
- Prediccion de propiedades fisicoquimicas (200 descriptores RDKit como objetivo auxiliar de preentrenamiento).
- Clasificacion clinica de DILI con `VitroBERTDILIPredictor`: probabilidad, desviacion estandar via Infinitesimal Jackknife, intervalo de confianza al 95 %, nivel de riesgo y evaluacion del dominio de aplicabilidad. Entrenado con 5 semillas de Random Forest balanceado sobre FDA DILIrank 2.0 (N = 507, corte natural 0,50).
- Integracion con el ecosistema Hugging Face `transformers` (AutoModel/AutoTokenizer), scikit-learn, molfeat y DeepChem.
- Exportacion ONNX para despliegue.
- No es un modelo generativo: no produce texto, codigo ni razonamiento conversacional; su tarea es `feature-extraction`.

## Casos de uso

- Filtrado temprano de candidatos en descubrimiento de farmacos: generar embeddings de una libreria de moleculas y entrenar clasificadores ligeros (regresion logistica, Random Forest) para priorizar compuestos antes de ensayos costosos.
- Prediccion de hepatotoxicidad en fase preclinica: usar `VitroBERTDILIPredictor` para estimar probabilidad de DILI, incertidumbre y dominio de aplicabilidad de nuevos candidatos, descartando compuestos fuera de dominio.
- Modelado ADMET: aprovechar las representaciones supervisadas con ensayos *in vitro* para tareas de absorcion, distribucion, metabolismo, excrecion y toxicidad sobre datasets propios.
- Analisis de datos de toxicogenomica: integrar los embeddings en pipelines sobre Open TG-GATEs (bioquimica hepatica, histopatologia) y DrugMatrix para predecir endpoints hepaticos (7 enzimas y 13 endpoints histopatologicos).
- Similitud y agrupamiento molecular: calcular distancias coseno entre embeddings para busqueda de analogos, clustering de quimiotecas y deteccion de duplicados estructurales.
- Featurizacion en pipelines de machine learning quimico: usar `VitroBERTTransformer` como transformador dentro de scikit-learn o `VitroBERTFeaturizer` en DeepChem para sustituir fingerprints clasicos en modelos supervisados.
- Servicio de embeddings en produccion: desplegar el checkpoint en formato ONNX o con Text Embeddings Inference (el repo declara compatibilidad con endpoints) para servir representaciones a baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card referencia el articulo *Masood et al., Journal of Cheminformatics (2025)* para la evaluacion de DILI y toxicidad, pero no incluye cifras concretas en el material proporcionado.

| Benchmark | VitroBERT-Public | Alternativas |
|---|---|---|
| DILI / toxicidad | no disponible en la informacion | no disponible |
| Moleculas / tareas ADMET | no disponible en la informacion | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB para los 86 millones de parametros mas el overhead de activaciones y batch; en FP16/BF16 aproximadamente 0,18 GB de pesos.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia por lotes.
- GPU recomendadas para produccion a gran escala: A100, H100, L40S o L4 para procesar librerias de cientos de miles de moleculas con alto throughput; T4 suficiente para cargas moderadas.
- Opciones de despliegue: `transformers` en PyTorch, ONNX Runtime (exportacion incluida), Text Embeddings Inference (el repo declara `text-embeddings-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; al tratarse de un encoder de 86 millones de parametros con secuencias de 128 tokens, se espera inferencia en milisegundos por molecula en GPU de consumo y very alta en GPU de datacenter, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Supervision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VitroBERT-Public | 86 M | 128 tokens | SMILES MLM + 200 propiedades RDKit + 1.243 ensayos ChEMBL20 | MIT | Hugging Face, PyPI, ONNX |
| MolBERT | no disponible | no disponible | SMILES MLM | no disponible | Hugging Face |
| ChemBERTa | no disponible | no disponible | SMILES MLM (y variantes supervisadas) | no disponible | Hugging Face |
| MoLFormer | no disponible | no disponible | SMILES MLM a gran escala | no disponible | Hugging Face |

La comparativa detallada de parametros, contexto y rendimiento de las alternativas no esta disponible en la informacion proporcionada; solo se conocen los nombres citados en la model card.

## Limitaciones y advertencias

- El modelo esta entrenado sobre moleculas quimicas (SMILES); no procesa lenguaje natural y carece de capacidades conversacionales o multilingues en el sentido habitual.
- La ventana de contexto esta limitada a 128 tokens, lo que excluye moleculas o secuencias SMILES de gran tamano.
- La supervision biologica proviene exclusivamente de ChEMBL20 *in vitro*; el comportamiento fuera de ese dominio quimico y biologico puede degradarse, como advierte el propio diseño del dominio de aplicabilidad del clasificador DILI.
- El clasificador DILI se entrena sobre 507 compuestos de FDA DILIrank 2.0; el reducido tamano muestral implica incertidumbre no despreciable que debe monitorizarse con los intervalos de confianza proporcionados.
- No hay datos publicados en la informacion disponible sobre sesgos especificos ni sobre tasas de error/calibracion detalladas.
- La licencia MIT permite uso comercial sin restricciones explicitas, pero se recomienda citar el articulo asociado.
- En produccion, es obligatorio aplicar la conversion a Kekule antes del tokenizado; omitirla puede alterar los embeddings respecto a las condiciones de entrenamiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/arslanmasood/VitroBERT-Public
- Dataset de pretraining y downstream: https://huggingface.co/datasets/arslanmasood/VitroBERT-Datasets
- Articulo (Journal of Cheminformatics): https://doi.org/10.1186/s13321-025-01048-7
- Pagina del proyecto: https://arslan-masood.github.io/VitroBERT/
- Repositorio GitHub: https://github.com/Arslan-Masood/VitroBERT
- Paquete PyPI: https://pypi.org/project/vitrobert/
- Demo (Space): https://huggingface.co/spaces/arslanmasood/VitroBERT-Explorer
- Notebook de inicio rapido: https://colab.research.google.com/github/Arslan-Masood/VitroBERT/blob/main/notebooks/VitroBERT_Quickstart.ipynb
