# ChatterjeeLab/pCoMole

## Resumen

pCoMole es un marco de edición de moléculas y proteínas con restricciones de Pareto, desarrollado por ChatterjeeLab y publicado en Hugging Face con un repositorio de 10,8 GB. No se trata de un modelo de lenguaje generativo convencional, sino de un sistema de flujos discretos (discrete flows) para la edición condicionada de secuencias biológicas: moléculas pequeñas en notación SELFIES, proteínas fluorescentes verdes (GFP) y proteínas Cas9. El modelo resuelve el problema de generar variantes que cumplan simultáneamente varios objetivos (por ejemplo, longitud, excitación, brillo y emisión en GFP) sin colapsar en un único criterio, mediante un mecanismo de optimización multiobjetivo restringido por frentes de Pareto.

El repositorio integra tres pilas independientes pero relacionadas: un flujo de edición sobre SELFIES para peptidomiméticos, un flujo de edición sobre secuencias de aminoácidos para GFP y una variante específica para Cas9 con detección de dominios HNH/RuvC y de motivos PAM. Cada pila incluye su propio checkpoint entrenado, clasificadores auxiliares y oráculos de propiedades (FPredX para GFP, PeptiVerse junto con Admetica y DeepDTAGen para peptidomiméticos, y protein2pam para Cas9). La relevancia actual reside en que combina generación discreta con restricciones explícitas de viabilidad biológica, un enfoque poco común frente a los modelos de lenguaje de proteínas puramente autorregresivos.

La información disponible no incluye el número de parámetros del modelo, la longitud de contexto ni los idiomas soportados, por lo que varios campos de la ficha quedan marcados como no disponibles. El repositorio sí documenta con detalle el entorno de ejecución, las dependencias externas (MAFFT, HMMER, protein2pam, PeptiVerse) y los comandos de entrenamiento, evaluación y muestreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujos discretos de edición (Edit Flows) sobre secuencias; variantes para SELFIES, proteínas GFP y Cas9 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt`, `.pt`) |
| Tamaño del repositorio | 10,8 GB |
| Dependencias externas | MAFFT, HMMER, protein2pam 0.2.0, PeptiVerse, FPredX, Admetica, DeepDTAGen |
| Checkpoints incluidos | `gfp/ckpt/last_2.ckpt`, `peptidomimetics/ckpt/SELFIES_EditFlows.ckpt`, `peptidomimetics/ckpt/SMILES_BindEvaluator.ckpt`, `cas9/ckpt/last.ckpt` |

## Arquitectura y entrenamiento

pCoMole se construye sobre Edit Flows, una familia de modelos de flujo discreto que aprenden transiciones entre secuencias mediante un proceso de transporte que transforma una secuencia inicial en una secuencia editada. A diferencia de los modelos autorregresivos token a token, los flujos de edición operan sobre operaciones discretas (sustitución, inserción, borrado) y permiten imponer restricciones durante el muestreo. El repositorio separa la implementación en `model/`, `logic/` y `flow_matching/`, con una bifurcación específica para Cas9 en la que los modelos reparametrizados viven dentro de `base_models.py` en lugar de `reparam_models.py`, lo que impide intercambiar ambos paquetes.

El entrenamiento se organiza por tarea. Para peptidomiméticos se incluye el split de entrenamiento en `data/selfies/28k_mimetics` (28 000 moléculas en SELFIES) y una configuración `configs/config_selfies.yaml`; para GFP se proporciona un checkpoint ya entrenado (`gfp/ckpt/last_2.ckpt`) pero no los datos originales de entrenamiento, que deben aportarse en formato `load_from_disk` de Hugging Face bajo `data/gfp/{train,validation}`. Para Cas9 se parte de 10 ortólogos semilla en `data/orthologs.fasta`. La innovación principal es el mecanismo de edición restringida por Pareto: los oráculos de propiedades (FPredX para excitación, brillo y emisión; PeptiVerse, Admetica y DeepDTAGen para propiedades farmacocinéticas; clasificador de similitud a Cas9, conteo de deleciones y coincidencia de PAM para Cas9) puntúan cada candidato y guían la edición hacia frentes de Pareto viables. No se documenta el uso de RLHF ni de DPO, ni el número exacto de tokens de entrenamiento.

## Capacidades

- Edición condicionada de moléculas en notación SELFIES con múltiples objetivos simultáneos (propiedades farmacocinéticas, similitud peptídica, solubilidad, Caco-2, vida media, LD50).
- Edición de secuencias proteicas GFP con restricciones de longitud, excitación, brillo y emisión, usando oráculos FPredX y un clasificador de clase GFP.
- Edición de secuencias Cas9 con restricciones de similitud a Cas9, conteo de deleciones, coincidencia de PAM y completitud de dominios HNH y RuvC detectada mediante HMMER.
- Generación incondicional y sembrada a partir de una secuencia de entrada, con control del número de pasos de muestreo y del número de muestras.
- Optimización multiobjetivo restringida por frentes de Pareto, que permite explorar compromisos entre objetivos en lugar de optimizar uno solo.
- Enmascaramiento del dominio de interacción con PAM mediante `pam_detector_hmm.py` y detección de dominios con `domain_detector.py`.
- Evaluación de pérdida de validación mediante `evaluate.py` y entrenamiento configurable con `train.py` y archivos YAML.
- Integración con pesos descargados automáticamente desde Hugging Face (`facebook/esm2_t33_650M_UR50D`, `aaronfeller/PeptideCLM-23M-all`, ChemBERTa, `Profluent-Bio/protein2pam-cas9_full`).

## Casos de uso

- Diseño de peptidomiméticos con perfil farmacocinético controlado: partiendo de un péptido líder, el flujo de edición sobre SELFIES genera variantes que mantienen la similitud peptídica (evaluada con PeptiVerse) mientras mejoran solubilidad, permeabilidad Caco-2 o vida media, usando los oráculos de Admetica y DeepDTAGen para puntuar cada candidato.
- Optimización de proteínas fluorescentes: dado un GFP de partida, `gfp/pcomole.py` edita la secuencia para aumentar excitación y brillo sin perder la clase GFP, con FPredX y MAFFT como oráculos; útil en pipelines de ingeniería de biosensores y proteínas reporteras.
- Rediseño de Cas9 con PAM alterado: `cas9/pcomole.py` permite editar la región de interacción con PAM enmascarada por `pam_detector_hmm.py` y verificar que los dominios HNH y RuvC permanecen completos mediante HMMER, lo que sirve para explorar variantes de especificidad de PAM sin destruir la función nucleasa.
- Filtrado de bibliotecas combinatorias: el sistema puede puntuar y clasificar grandes conjuntos de candidatos generados externamente, usando los clasificadores y oráculos incluidos para priorizar los que caen en el frente de Pareto antes de síntesis húmeda.
- Exploración de compromisos multiobjetivo en química medicinal: la restricción de Pareto permite generar series de moléculas que ilustran el trade-off entre potencia, solubilidad y estabilidad metabólica, útiles para decidir qué objetivos relajar en una campaña de optimización.
- Investigación en generación discreta de secuencias: el código de `flow_matching/` y `logic/` sirve como base reproducible para estudiar flujos de edición aplicados a dominios biológicos distintos de texto, con configuraciones separadas para SELFIES y proteínas.
- Prototipado de pipelines de edición génica asistida: combinando la pila Cas9 con los detectores de dominios y PAM, se pueden generar y filtrar candidatos antes de validación experimental, reduciendo el número de secuencias a sintetizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU CUDA fuertemente recomendada; el repositorio no especifica VRAM mínima ni máxima.
- El tamaño del repositorio (10,8 GB) incluye checkpoints y pesos auxiliares, pero no se desglosa el tamaño de cada checkpoint ni el número de parámetros, por lo que no es posible estimar la VRAM de inferencia a partir de los datos disponibles.
- No se documentan GPU concretas recomendadas (A100, H100, RTX 4090 u otras) ni si el modelo cabe en GPU de consumo.
- Opciones de despliegue: ejecución directa con Python mediante `train.py`, `evaluate.py`, `gfp/generate.py`, `peptidomimetics/generate.py` y los scripts `pcomole.py` de cada tarea; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Dependencias de sistema que condicionan el despliegue: MAFFT en `PATH` o `MAFFT_PATH` para GFP, HMMER (`hmmscan`) para Cas9, y PeptiVerse clonado junto al repositorio o accesible vía `PEPTIVERSE_ROOT` para peptidomiméticos.
- No se proporcionan datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| pCoMole (ChatterjeeLab) | Flujos discretos de edición multiobjetivo | no disponible | no disponible | no disponible | Edición restringida por Pareto sobre SELFIES, GFP y Cas9 |
| ESM-2 (Meta) | Transformer de proteínas | 650M (variante usada como dependencia) | no disponible | no disponible en esta ficha | Representaciones y generación de proteínas |
| PeptideCLM-23M (aaronfeller) | Modelo de lenguaje de péptidos | 23M (usado como dependencia) | no disponible | no disponible en esta ficha | Generación de secuencias peptídicas |
| protein2pam (Profluent-Bio) | Modelo de predicción de PAM | no disponible | no disponible | no disponible en esta ficha | Predicción de especificidad de PAM para Cas9 |

La comparación directa con modelos generativos de moléculas o proteínas de propósito general no está disponible en la información proporcionada; pCoMole se distingue por integrar oráculos biológicos y restricciones de Pareto en el propio bucle de muestreo, algo que los modelos de lenguaje de proteínas citados no ofrecen de forma nativa.

## Limitaciones y advertencias

- No se especifica la licencia, por lo que el uso comercial queda sin determinar y requiere contactar con el autor antes de cualquier despliegue productivo.
- No se documentan sesgos conocidos, pero al entrenar sobre 28 000 moléculas peptidomiméticas y 10 ortólogos de Cas9, la diversidad química y taxonómica está acotada y puede sesgar las ediciones hacia el espacio químico o filogenético representado.
- Riesgo de alucinación biológica: los oráculos son aproximaciones (FPredX, PeptiVerse, Admetica, DeepDTAGen, protein2pam) y sus predicciones no sustituyen la validación experimental; una edición puede puntuar bien y ser inviable in vitro.
- Los checkpoints de GFP se distribuyen sin los datos originales de entrenamiento, lo que impide reproducir exactamente el proceso y dificulta el ajuste fino.
- La bifurcación de código de Cas9 (`cas9/model/`, `cas9/logic/`) no es intercambiable con los paquetes raíz, lo que puede provocar errores de importación si se mezclan.
- Dependencias de sistema frágiles: MAFFT, HMMER y protein2pam deben estar correctamente instalados y versionados; su ausencia rompe las pilas de GFP y Cas9.
- No hay información sobre longitud máxima de secuencia soportada, lo que limita el uso con proteínas grandes sin pruebas previas.
- El modelo no es multilingüe ni de propósito general: está diseñado exclusivamente para secuencias biológicas y no procesa texto natural.
- No se publican benchmarks, por lo que el rendimiento relativo frente a alternativas no puede evaluarse objetivamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChatterjeeLab/pCoMole
- PeptiVerse (dependencia para peptidomiméticos): https://huggingface.co/ChatterjeeLab/PeptiVerse
- ESM-2 650M (dependencia): https://huggingface.co/facebook/esm2_t33_650M_UR50D
- PeptideCLM-23M (dependencia): https://huggingface.co/aaronfeller/PeptideCLM-23M-all
- protein2pam Cas9 (dependencia): https://huggingface.co/Profluent-Bio/protein2pam-cas9_full
- MAFFT (software de alineamiento): https://mafft.cbrc.jp/alignment/software/
- HMMER (software de perfiles HMM): https://www.ebi.ac.uk/Tools/hmmer/
