# mertefesensoy/SolGraph-85M-AqSolDB

## Resumen

SolGraph 85M es un modelo de regresión molecular basado en un graph transformer que estima la solubilidad acuosa (logS, logaritmo en base 10 de la solubilidad en mol/L) a partir de una cadena SMILES. Lo desarrolla el grupo CMPE 442 Group 7, con Atilla A como colaborador de investigación, y se publica bajo el identificador mertefesensoy/SolGraph-85M-AqSolDB. El modelo resuelve un problema clásico de quimioinformática: predecir una propiedad fisicoquímica continua de moléculas orgánicas sin recurrir a ensayos experimentales, algo crítico en el cribado temprano de fármacos y en la evaluación de riesgos ambientales.

La arquitectura es un transformer sobre grafos moleculares de 85.307.763 parámetros, con doce bloques de anchura 768 y doce cabezas de atención, complementado con mean pooling, 24 descriptores RDKit y una rama separada de descriptores que alimenta cinco salidas específicas por fuente de datos. El entrenamiento combina preentrenamiento autosupervisado enmascarado sobre 15 millones de exposiciones (MOSES y PubChem) con ajuste fino supervisado sobre AqSolDB y varios conjuntos auxiliares (EPA, AstraZeneca, Biogen, OpenADMET ExpansionRx).

Es relevante ahora porque demuestra que un modelo de tamaño medio, entrenado en una sola GPU de portátil (RTX 4070 Laptop) en menos de cinco horas, puede alcanzar un MAE de 0,7485 logS en un split por scaffolds de AqSolDB, un régimen de error comparable al de modelos mucho mayores y con protocolo de validación estricto. La model card documenta además intervalos de confianza por bootstrap a nivel de scaffold, lo que facilita una evaluación honesta de la significancia estadística frente a su predecesor de 38M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer (12 bloques, anchura 768, 12 cabezas de atención) con mean pooling y rama de descriptores RDKit |
| Parametros totales | 85.307.763 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre grafos moleculares, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | zxx (sin contenido lingüístico; entrada SMILES) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors), con código Python auxiliar model.py, graphs.py, predict.py |

## Arquitectura y entrenamiento

El modelo es un graph transformer que procesa moléculas representadas como grafos de átomos y enlaces derivados de SMILES mediante RDKit. Cada bloque transformer tiene anchura 768 y doce cabezas de atención (frente a 512 dimensiones y ocho cabezas del modelo predecesor de 38M), manteniendo la dimensión de cabeza, los datos, el optimizador y el plan de validación. La representación global se obtiene por mean pooling y se combina con 24 descriptores RDKit procesados por una rama separada; el cabezal final produce cinco salidas específicas por fuente (AqSolDB como salida primaria, más EPA, AstraZeneca, Biogen y OpenADMET ExpansionRx). Solo la salida primaria se evalúa para inferencia.

El preentrenamiento es autosupervisado con enmascaramiento de átomos y enlaces: cinco pasadas sobre 1.000.000 estructuras de MOSES y 2.000.000 de PubChem, lo que suma 15.000.000 de exposiciones. El encoder seleccionado (época 5) alcanzó 94,08% de precisión en átomos enmascarados, 99,58% en enlaces enmascarados y 0,817 de F1 de fingerprint sobre 4.096 estructuras reservadas. El ajuste fino supervisado usa 6.778 estructuras primarias de AqSolDB y hasta 9.665 auxiliares, con validación cruzada por scaffolds de cinco pliegues. El entrenamiento activo completo (preentrenamiento, validación de cinco pliegues, tres ajustes finales y escritura de checkpoints) consumió 4 h 55 min 41 s en una RTX 4070 Laptop.

## Capacidades

- Predicción de solubilidad acuosa (logS) a partir de SMILES, con salida numérica continua en escala logarítmica decimal.
- Regresión multi-tarea: cinco salidas específicas por fuente de datos (AqSolDB primaria, EPA, AstraZeneca, Biogen, OpenADMET ExpansionRx).
- Representación de moléculas como grafos con atributos de átomo y enlace, incluyendo enmascaramiento de atributos no elementales en los extremos de enlace durante el preentrenamiento.
- Extracción de embeddings moleculares vía mean pooling, potencialmente reutilizables para otras tareas de quimioinformática.
- Integración de descriptores fisicoquímicos RDKit (24 descriptores) en una rama dedicada del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un regresor especializado, no un modelo generativo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Cribado virtual temprano en descubrimiento de fármacos: dado un conjunto de candidatos en SMILES, el modelo estima logS para priorizar compuestos con solubilidad aceptable antes de sintetizarlos o ensayarlos, reduciendo coste experimental.
- Evaluación de riesgo ambiental: estimar la solubilidad acuosa de sustancias químicas industriales para predecir movilidad, biodisponibilidad y persistencia en medios acuáticos, en línea con marcos regulatorios tipo REACH.
- Formulación farmacéutica: predecir la solubilidad de principios activos y variantes estructurales para orientar la selección de sales, cocristales o excipientes en etapas preclínicas.
- Filtrado de librerías combinatorias: procesar grandes lotes de moléculas generadas por métodos generativos y descartar aquellas con logS fuera de rango antes de pasarlas a modelos más costosos de docking o dinámica molecular.
- Enriquecimiento de bases de datos internas: anotar registros químicos corporativos con una estimación de solubilidad cuando no existe medición experimental, usando la salida primaria de AqSolDB.
- Investigación metodológica en graph ML: servir como baseline reproducible (con protocol.json, RUN.md y evaluation.json) para comparar nuevas arquitecturas de graph transformer en regresión de propiedades moleculares bajo splits por scaffolds.
- Análisis de sensibilidad estructural: usar los mapas de magnitud de actualización de estados ocultos por átomo (mostrados en el vídeo demo) como herramienta exploratoria de qué fragmentos influyen en la representación, sin interpretación causal.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el split de test de AqSolDB con 1.452 moléculas en 505 grupos de scaffold (split_seed 442):

| Modelo | MAE (logS) ↓ | RMSE (logS) ↓ | R² ↑ |
|---|---:|---:|---:|
| SolGraph 38M V2 (comparador) | 0,7369 | 1,0250 | 0,8395 |
| SolGraph 85M | 0,7485 | 1,0280 | 0,8386 |

El checkpoint de 85M presenta un MAE de test 0,0116 logS superior al del 38M V2. El intervalo de confianza pareado al 95% para la diferencia de MAE (comparador menos 85M) es [-0,0362, 0,0210] logS, e incluye el cero, por lo que la diferencia no es estadísticamente significativa en este benchmark. Los intervalos se calcularon con 5.000 remuestreos bootstrap a nivel de scaffold para checkpoints fijos.

Validación cruzada por scaffolds de cinco pliegues dentro del conjunto de entrenamiento: MAE out-of-fold agrupado de 0,8664 logS y RMSE de 1,3096 logS.

Métricas de preentrenamiento autosupervisado (época 5, 4.096 estructuras reservadas): 94,08% de precisión en átomos enmascarados, 99,58% en enlaces enmascarados, 0,817 de F1 de fingerprint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 85,3M de parámetros (aproximadamente 341 MB de pesos), más overhead de activaciones y del grafo molecular; holgado en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4070, RTX 4090; el propio autor entrenó en una RTX 4070 Laptop. Para lotes grandes, A100 o H100 aportan throughput, pero no son necesarias para inferencia individual.
- Cabe en GPU consumer: sí, en todas las GPU modernas con al menos 2-4 GB de VRAM; también funciona en CPU (el autor indica CPU o CUDA).
- Opciones de despliegue: PyTorch 2.9.1 con RDKit 2025.3.6, numpy 2.2.6 y safetensors 0.8.0, mediante el script predict.py incluido. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma explícita; el entrenamiento completo en una RTX 4070 Laptop sugiere inferencia por molécula en el orden de milisegundos, pero no se publica una medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | MAE AqSolDB (logS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolGraph 85M | 85,3M | Grafo molecular desde SMILES | 0,7485 | No disponible | Hugging Face |
| SolGraph 38M V2 | ~38M | Grafo molecular desde SMILES | 0,7369 | No disponible | Hugging Face |
| Otros regresores de solubilidad (p. ej. Random Forest / GNN sobre AqSolDB) | No disponible | Descriptores o grafos | No disponible en la información proporcionada | Variable | No disponible |

La comparación directa disponible se limita al predecesor de la misma familia; no se han publicado en la información proporcionada resultados frente a modelos externos de solubilidad como los basados en GNN estándar o en descriptores clásicos.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El modelo de 85M no supera a su predecesor de 38M en el test de AqSolDB; el intervalo de confianza de la diferencia incluye el cero, por lo que el aumento de tamaño no se traduce en una mejora demostrada.
- Cada tamaño de modelo se entrenó con una única ejecución de preentrenamiento independiente; las tres semillas de ajuste fino no capturan la variabilidad entre ejecuciones de preentrenamiento.
- La validación por scaffolds produce pliegues desiguales (los dos primeros excluyen grupos completos de scaffolds acíclicos y de benceno), lo que puede afectar a la estimación de generalización.
- Riesgo de extrapolación fuera de dominio: el modelo se entrenó sobre AqSolDB y conjuntos auxiliares; moléculas muy alejadas de la distribución química de entrenamiento pueden producir predicciones poco fiables.
- Solo se evalúa la salida primaria (AqSolDB); las salidas auxiliares (EPA, AstraZeneca, Biogen, OpenADMET) no tienen benchmark publicado en la información disponible.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- El modelo no es generativo ni conversacional; no debe emplearse para tareas de lenguaje, razonamiento o agentes.
- Los mapas de actualización de estados ocultos mostrados en el vídeo describen cambios de representación y no establecen importancia causal de átomos o fragmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertefesensoy/SolGraph-85M-AqSolDB
- Colección SolGraph: https://huggingface.co/collections/mertefesensoy/solgraph-aqueous-solubility-from-smiles
- Vídeo demo (89 segundos): https://huggingface.co/mertefesensoy/SolGraph-85M-AqSolDB/resolve/main/SolGraph-85M.mp4
- Instrucciones de reproducción (RUN.md): https://huggingface.co/mertefesensoy/SolGraph-85M-AqSolDB/blob/main/RUN.md
- Métricas (evaluation.json): https://huggingface.co/mertefesensoy/SolGraph-85M-AqSolDB/blob/main/evaluation.json
- Protocolo (protocol.json): https://huggingface.co/mertefesensoy/SolGraph-85M-AqSolDB/blob/main/protocol.json
- Comparación completa (comparison.md): https://huggingface.co/mertefesensoy/SolGraph-85M-AqSolDB/blob/main/comparison.md
- Modelo predecesor SolGraph 38M V2: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/tree/2098e35941a23f8d4de8d9593909d09e5fb822aa
- Dataset AqSolDB: https://doi.org/10.7910/DVN/OVHAW8
- Dataset MOSES: https://github.com/molecularsets/moses
- Dataset PubChem 10M canonicalizado: https://huggingface.co/datasets/sagawa/pubchem-10m-canonicalized
- Dataset OpenADMET ExpansionRx: https://huggingface.co/datasets/openadmet/openadmet-expansionrx-challenge-train-data
- Dataset EPA solubility: https://netknowledge.github.io/ADMET/datasets/solubility_epa
- Dataset AstraZeneca solubility: https://netknowledge.github.io/ADMET/datasets/solubility_az
- Dataset Biogen solubility: https://netknowledge.github.io/ADMET/datasets/solubility_biogen
- Perfil del colaborador Atilla A: https://huggingface.co/Atilla-V-A
