# mertefesensoy/SolGraph-38M-AqSolDB

## Resumen

SolGraph 38M V1 es un modelo de graph transformer en PyTorch desarrollado por mertefesensoy que predice la solubilidad acuosa de compuestos químicos a partir de su representación SMILES. La salida es logS, el logaritmo en base 10 de la solubilidad en mol/L, de modo que una unidad de diferencia equivale a un factor de diez en concentración. El modelo cuenta con 37.996.968 parámetros (37,996,913 entrenables según la model card) y un checkpoint de 152,0 MB en safetensors.

El modelo se entrenó sobre AqSolDB con preentrenamiento autosupervisado (self-supervised learning) y se evaluó mediante un split por scaffolds moleculares (505 scaffolds, 1.452 moléculas de test), una partición más exigente que un split aleatorio porque evita que el modelo vea durante el entrenamiento estructuras emparentadas con las de test. Su relevancia radica en que ofrece una alternativa compacta, ejecutable en CPU y con licencia MIT, para tareas de cribado temprano de solubilidad en pipelines de quimioinformática, y sirve además como punto de comparación de escalado dentro de la familia SolGraph (6.4M, 38M V1 y 38M V2).

La model card indica explícitamente que V1 está pensado para estudiar el escalado del modelo con exposición fija de preentrenamiento, y remite a SolGraph 38M V2 como versión con mejor rendimiento (MAE 0,7369 frente a 0,8079).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer (12 bloques transformer sobre grafos moleculares) |
| Parametros totales | 37.996.968 (37.996.913 entrenables según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; límite de entrada de 1 a 128 átomos por molécula |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | No aplica (entrada SMILES, salida numérica); etiqueta de idioma "zxx" |
| Licencia | MIT |
| Formato de pesos | safetensors (state dictionary de PyTorch, 152,0 MB) |

## Arquitectura y entrenamiento

SolGraph 38M V1 es un graph transformer de 12 bloques que opera sobre grafos moleculares construidos a partir de SMILES con RDKit. Cada átomo se representa como nodo y los enlaces como aristas; el modelo procesa el grafo y produce un único valor escalar de logS. El repositorio incluye `model.py`, `graphs.py` y `predict.py` como código de inferencia, y `config.json` con la configuración de arquitectura. El checkpoint se distribuye como state dictionary en safetensors.

El entrenamiento combina preentrenamiento autosupervisado con ajuste supervisado de regresión sobre AqSolDB; la model card también referencia el dataset `katielink/moses` en los metadatos. No se especifican en la información disponible el número total de tokens ni la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de regresión numérica). La evaluación se realizó con un split por scaffolds (semilla 442, 505 grupos de scaffold, 1.452 moléculas de test), lo que mide la capacidad de generalizar a esqueletos moleculares no vistos durante el entrenamiento. El modelo descarta la estereoquímica y no recibe como entrada pH, temperatura ni forma sólida.

## Capacidades

- Predicción de solubilidad acuosa (logS) a partir de una cadena SMILES válida de una única estructura con entre 1 y 128 átomos.
- Regresión numérica sobre grafos moleculares; no genera texto ni responde preguntas.
- Preprocesado de SMILES a grafo mediante RDKit (incluido en el flujo de inferencia del repositorio).
- Ejecución en CPU sin GPU ni token de Hugging Face, según la model card.
- Inferencia por lotes reutilizando los pesos cargados una sola vez.
- No soporta wildcards en SMILES.
- No es un modelo de lenguaje: no tiene tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Cribado temprano de solubilidad en descubrimiento de fármacos: dado un conjunto de candidatos en SMILES, el modelo asigna un logS estimado a cada uno en CPU para priorizar compuestos antes de ensayos experimentales, gracias a su tamaño de 152 MB y a que no requiere GPU.
- Filtrado de librerías combinatoriales: procesar lotes de moléculas generadas (por ejemplo, desde MOSES) y descartar aquellas con logS por debajo de un umbral de solubilidad definido por el equipo, reutilizando los pesos cargados en memoria.
- Comparación de escalado de modelos en investigación: V1 está diseñado explícitamente para estudiar el efecto del tamaño del encoder (6.4M frente a 38M) con exposición fija de preentrenamiento, por lo que sirve como punto de referencia reproducible en experimentos de scaling laws en graph ML.
- Docencia y formación en quimioinformática: el notebook de inicio rápido y el vídeo de demostración permiten ilustrar el flujo SMILES → grafo → predicción con un ejemplo verificado (A-100: predicción -5,0019 frente a -4,9529 experimental en AqSolDB).
- Validación de pipelines de features moleculares: al ser un modelo pequeño y determinista en su interfaz, puede usarse como baseline para comprobar que un pipeline de RDKit y grafos produce entradas correctas antes de pasar a modelos mayores.
- Análisis de error por scaffolds: la evaluación publicada con 505 scaffolds y el recuento de 89 predicciones con error superior a dos unidades de logS permiten estudiar en qué familias estructurales falla el modelo y decidir si conviene cambiar a V2.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre AqSolDB, split de test por scaffolds de 1.452 moléculas y 505 grupos (semilla 442):

| Metrica | Valor |
|---|---|
| MAE (logS) | 0,807897 |
| RMSE (logS) | 1,072776 |
| R² | 0,824219 |

Comparativa interna de la familia SolGraph sobre el mismo split de 1.452 estructuras y 505 scaffolds (datos de la model card):

| Modelo | Caracteristica | MAE ↓ | RMSE ↓ | R² ↑ |
|---|---|---:|---:|---:|
| SolGraph 6.4M | Modelo compacto para CPU | 0,8039 | 1,0923 | 0,8178 |
| SolGraph 38M V1 | Encoder mayor que 6.4M | 0,8079 | 1,0728 | 0,8242 |
| SolGraph 38M V2 | Checkpoint V3, cinco cabezas de salida | 0,7369 | 1,0250 | 0,8395 |

La model card señala que el intervalo bootstrap pareado al 95 % para la mejora de MAE de V2 excluye cero frente a 6.4M pero incluye cero frente a V1. Además, 89 de las 1.452 predicciones de V1 se desviaron más de dos unidades de logS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (checkpoint de 152,0 MB más el grafo molecular y las activaciones de 12 bloques); ejecutable en CPU según la model card.
- GPU recomendadas: no se especifican; la model card indica que se puede usar `device="cuda"` con PyTorch con CUDA y una GPU NVIDIA, pero no hay benchmarks de GPU publicados.
- Cabe en cualquier GPU consumer (por ejemplo, RTX 4090) y también en CPU sin GPU.
- Opciones de despliegue: inferencia directa con PyTorch y RDKit mediante `predict.py` o el notebook `quickstart.ipynb`; no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un graph transformer de regresión).
- Latencia y throughput: no disponibles. La model card menciona un vídeo de 87 segundos que acelera pasos reales del optimizador y ralentiza una pasada forward por 12 bloques, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (MAE logS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolGraph 38M V1 | 37.996.968 | 1-128 atomos por molecula | 0,8079 (R² 0,8242) | MIT | Hugging Face, safetensors |
| SolGraph 6.4M | No disponible | 1-128 atomos por molecula | 0,8039 (R² 0,8178) | MIT | Hugging Face |
| SolGraph 38M V2 | No disponible (misma familia) | 1-128 atomos por molecula | 0,7369 (R² 0,8395) | MIT | Hugging Face |
| Otros modelos de solubilidad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de comparaciones con modelos externos a la familia SolGraph (por ejemplo, GNN genéricos o modelos de lenguaje químico) sobre el mismo split.

## Limitaciones y advertencias

- La model card indica que el modelo descarta la estereoquímica y no acepta pH, temperatura ni forma sólida como entradas, factores que afectan a la solubilidad real.
- Solo admite SMILES válidos de una única estructura con 1 a 128 átomos y no soporta wildcards.
- 89 de 1.452 predicciones del split de test presentaron errores superiores a dos unidades de logS, lo que implica desviaciones de dos órdenes de magnitud en concentración.
- La model card advierte que el modelo no puede establecer absorción de fármacos, toxicidad, seguridad ni dosificación; su uso previsto es la comparación en investigación y la docencia.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones poco fiables fuera del dominio químico cubierto por AqSolDB.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar sesgo hacia la distribución de scaffolds de AqSolDB.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero la model card restringe el uso previsto a investigación y docencia.
- La model card recomienda revisar `predict.py`, `model.py` y `graphs.py` antes de ejecutarlos, ya que el repositorio incluye código ejecutable descargado del Hub.
- Existe una versión posterior, SolGraph 38M V2, con mejor MAE; V1 se mantiene principalmente como referencia de escalado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB
- Notebook de inicio rápido: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB/blob/main/quickstart.ipynb
- Vídeo de demostración (87 s): https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB/resolve/main/SolGraph-38M.mp4
- Colección SolGraph: https://huggingface.co/collections/mertefesensoy/solgraph-aqueous-solubility-from-smiles-6b1dc1d80a6b14db7fdc00b1
- Descarga de pesos: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB/resolve/main/model.safetensors?download=true
- Resultados de evaluación: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB/blob/main/evaluation.json
- Instrucciones de entrenamiento: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB/blob/main/RUN.md
- Configuración de arquitectura: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB/blob/main/config.json
- SolGraph 6.4M: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB
- SolGraph 38M V2: https://huggingface.co/mertefesensoy/SolGraph-38M-V2
- Comparaciones pareadas de V2: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/blob/main/comparison.md
- Versión original de V2: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/tree/v2-original
- Colaborador: https://huggingface.co/Atilla-V-A
- Dataset AqSolDB: https://huggingface.co/datasets/maomlab/AqSolDB
- Dataset MOSES: https://huggingface.co/datasets/katielink/moses
