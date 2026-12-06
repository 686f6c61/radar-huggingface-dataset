# chloehlee/delight-fm-epi-ileum-age

## Resumen

DELIGHT-FM Epi-ileum Age es un modelo de regresión de edad biológica a partir de datos de expresión génica de célula única (scRNA-seq), especializado en tejido epitelial de íleon humano. Lo desarrolla chloehlee como parte de la familia DELIGHT-FM, una colección de modelos de fundación para biología computacional. El modelo resuelve un problema concreto: predecir la edad posconcepcional en escala log2(PCW) a partir del perfil transcriptómico de una célula, y permitir experimentos de perturbación in silico sobre genes y regulones para estudiar qué programas génicos están asociados al envejecimiento tisular.

Técnicamente es un fine-tuning del backbone DELIGHT-FM Epi-ileum, que emplea una arquitectura geneformer_mamba (transformer con capas Mamba para modelar secuencias de tokens génicos) con una longitud de contexto de 2048 tokens y un vocabulario de referencia de 18253 genes. El modelo completo tiene 20.852.225 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo hace muy ligero para los estándares actuales. Sobre el backbone se ha ajustado una cabeza de regresión de salida única que predice log2(PCW).

Su relevancia radica en que combina representación de célula única con una tarea de regresión fenotípica (edad) y con herramientas de perturbación verificables (deleción de genes y de regulones SCENIC+), todo con licencia Apache 2.0 y código de inferencia incluido en el repositorio. Está pensado para investigadores que necesiten evaluar hipótesis de envejecimiento epitelial sin generar nuevos datos experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | geneformer_mamba (backbone con capas Mamba sobre tokens génicos) |
| Parametros totales | 20.852.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (genes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction / regresión (AutoModelForSequenceClassification) |
| Vocabulario de genes de referencia | 18253 |
| Cabeza de salida | regresión de salida única, predice log2(PCW) |
| Época de fundación seleccionada | 7.5 |
| Células de entrenamiento | 67849 |
| Células de validación/test | 14564 |

## Arquitectura y entrenamiento

El backbone pertenece a la familia geneformer_mamba: cada célula se representa como una secuencia de tokens génicos (IDs de gen) acompañados de valores de expresión log-normalizada z-scored en float32, recortados a ±5, más una máscara alineada de genes altamente variables (HVG). Sobre esa secuencia, las capas Mamba modelan dependencias de largo alcance entre genes con coste lineal respecto a la longitud, lo que encaja con contextos de hasta 2048 genes. El preentrenamiento del backbone combina modelado enmascarado de genes con supervisión auxiliar de clúster celular y de tipo celular amplio, supervisión aprendida de escala de edad y cabezas adversarias de lote/dominio; todas esas cabezas se conservan en la exportación del modelo de fundación.

Este repositorio concreto es un ajuste fino supervisado: se ha entrenado una cabeza de regresión separada sobre el backbone Epi-ileum para predecir log2(PCW). La selección del checkpoint maximizó la media de macro F1 de clúster, macro F1 de localización y correlación de Pearson con la edad, excluyendo tareas explícitas de clase única; los valores por componente están en `metadata/selection.json`. El modelo se entrenó con 67849 células y se validó con 14564. Se advierte en la model card que el subconjunto de test original participó en la selección del modelo, por lo que las métricas son de validación seleccionada y no una estimación limpia de generalización.

## Capacidades

- Predicción de edad biológica: regresión de log2(PCW) a partir del perfil de expresión de una célula; la conversión a escala lineal es 2**predicción, sin restar uno.
- Extracción de representaciones: al ser un modelo de la familia geneformer_mamba, puede usarse para obtener embeddings de célula única (pipeline feature-extraction).
- Perturbación génica in silico: deleción de un gen concreto eliminando su token, sus valores de expresión y su entrada en la máscara HVG.
- Perturbación de regulones SCENIC+: deleción conjunta de los tokens diana mapeados de un eRegulón reconstruido, con opción de incluir el token del factor de transcripción.
- Análisis de dirección de efecto: los deltas positivos de predicción indican mayor edad predicha (log2(PCW)) y los negativos, menor edad predicha.
- Reproducibilidad verificable: tutoriales que reutilizan un modelo guardado y una línea base inmutable, verificando orden de células, entradas, código, recursos y pesos.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo biológico de regresión, no un modelo de lenguaje general.

## Casos de uso

- Estudio del envejecimiento del epitelio ileal: dado un conjunto de células epiteliales de íleon humano, el modelo predice log2(PCW) por célula y permite comparar distribuciones de edad predicha entre donantes o condiciones experimentales.
- Priorización de genes candidatos en envejecimiento: mediante deleciones génicas individuales y comparación de deltas de edad predicha, se pueden ordenar genes por su efecto sobre la edad estimada y seleccionar candidatos para validación experimental.
- Análisis de programas reguladores: la deleción conjunta de regulones SCENIC+ reconstruidos (con o sin factor de transcripción) permite evaluar qué programas reguladores empujan la predicción hacia edades mayores o menores.
- Control de calidad de datasets de scRNA-seq: la edad predicha puede usarse como señal auxiliar para detectar lotes o muestras anómalas cuya firma transcriptómica se desvía de la edad esperada del donante.
- Generación de embeddings tisulares específicos de íleon: usar el backbone para obtener representaciones de célula única que alimenten modelos downstream de clasificación o clustering en estudios del tracto gastrointestinal.
- Docencia y reproducción metodológica: los notebooks incluidos (predicción de edad y perturbaciones génicas/SCENIC+) sirven como plantilla reproducible para enseñar flujos de trabajo de modelos de fundación en biología computacional.
- Integración en pipelines de investigación traslacional: al ser ligero (20,85 M de parámetros, repositorio de 0,1 GB) y con licencia Apache 2.0, puede incorporarse a flujos internos de análisis sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que la selección del checkpoint maximizó la media de macro F1 de clúster, macro F1 de localización y correlación de Pearson con la edad, y remite a `metadata/selection.json` para los valores por componente, sin cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20,85 M de parámetros en float32 el peso de los pesos ronda los 83 MB, por lo que la VRAM vendrá dominada por activaciones y extensiones Mamba compiladas, no por el tamaño del modelo.
- GPU recomendadas: no disponible. La model card solo especifica el stack probado (PyTorch con CUDA 11.8 y extensiones Mamba compiladas) y que la inferencia usa float32 con autocast/TF32 desactivado.
- GPU de consumo: previsiblemente cabe en cualquier GPU consumer con suficiente VRAM para el entorno CUDA 11.8 y las extensiones Mamba, pero no se aporta una cifra concreta.
- Opciones de despliegue: carga mediante transformers con `trust_remote_code=True` y `AutoModelForSequenceClassification`; el repositorio incluye su propio código de inferencia, recursos de preprocesado y notebooks. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DELIGHT-FM Epi-ileum Age (este) | 20,85 M | 2048 genes | Regresión de edad log2(PCW) en íleon | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-ileum | no disponible | 2048 genes | Backbone de fundación de íleon | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-colon Age | no disponible | 2048 genes | Regresión de edad en colon | Apache 2.0 | Hugging Face |
| DELIGHT-FM Stromal Age | no disponible | 2048 genes | Regresión de edad en estroma | Apache 2.0 | Hugging Face |
| DELIGHT-FM Immune Age | no disponible | 2048 genes | Regresión de edad en inmune | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación se limita a categoría, tarea y licencia.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena con un subconjunto concreto de células epiteliales de íleon; su comportamiento fuera de ese tejido, tipo celular o rango de edad no está caracterizado.
- Riesgo de alucinación: las perturbaciones miden la respuesta del modelo, no efectos causales establecidos experimentalmente; la model card lo advierte de forma explícita.
- Fuga de test en la selección: el subconjunto de test original participó en la selección del modelo, por lo que las métricas reportadas no son una estimación limpia de generalización. Para tareas downstream nuevas deben usarse particiones disjuntas por donante.
- Requisitos de entrada estrictos: es necesario usar las estadísticas de referencia y los ficheros de tokenización de `resources/` que coincidan con el modelo; no se debe sustituir el backbone ni reajustar la cabeza de edad entre trabajos de perturbación.
- Restricciones de licencia: los pesos y el código de liberación son Apache 2.0, pero los recursos de referencia y las dependencias conservan sus términos originales (ver `docs/THIRD_PARTY_NOTICES.md`); conviene revisarlos antes de uso comercial.
- Dependencia de código remoto: la carga requiere `trust_remote_code=True` y revisar el código Python personalizado antes de habilitarlo.
- Entorno frágil: requiere Python 3.10, un stack PyTorch/CUDA 11.8 concreto y extensiones Mamba compiladas; la inferencia debe hacerse en float32 con autocast/TF32 desactivado.
- Ambigüedad de las perturbaciones: los sufijos de signo de SCENIC+ identifican programas reconstruidos y no se usan para invertir una deleción en sobreexpresión.
- Idiomas: no aplica; el modelo no procesa texto natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chloehlee/delight-fm-epi-ileum-age
- Backbone base: https://huggingface.co/chloehlee/delight-fm-epi-ileum
- Modelo de fundación principal: https://huggingface.co/chloehlee/delight-fm
- Variante Epi-colon: https://huggingface.co/chloehlee/delight-fm-epi-colon
- Variante Epi-colon Age: https://huggingface.co/chloehlee/delight-fm-epi-colon-age
- Variante Stromal: https://huggingface.co/chloehlee/delight-fm-stromal
- Variante Stromal Age: https://huggingface.co/chloehlee/delight-fm-stromal-age
- Variante Immune: https://huggingface.co/chloehlee/delight-fm-immune
- Variante Immune Age: https://huggingface.co/chloehlee/delight-fm-immune-age
- Repositorio de código: https://github.com/ChloeHJ/delight_fm_v1
- Dataset de soporte: https://huggingface.co/datasets/chloehlee/delight_fm_v1-data
- Perfil del autor: https://huggingface.co/chloehlee
