# kaichenxu/scCAFM

## Resumen

scCAFM (single-cell Causality-Aware Foundation Model) es un modelo fundacional para datos de secuenciación de ARN de célula única (scRNA-seq), desarrollado por Kaichen Xu, Yuxuan Shen, Maocheng Zhu, Zhenke Duan, Jin Liu, Hao Wu y Xiaobo Sun, y presentado en *Nature Biomedical Engineering* (en prensa). A diferencia de los modelos fundacionales de célula única convencionales, que se limitan a aprender representaciones por correlación, scCAFM incorpora modelado causal de regulación génica específica de contexto para inferir redes reguladoras génicas célula a célula (csGRN) y aprender embeddings de genes y células transferibles.

El modelo se compone de dos módulos acoplados de 12 capas y 768 dimensiones: el Structure Foundation Module (SFM, 135,4 M de parámetros), un Transformer bidireccional que infiere redes reguladoras específicas de cada célula en un espacio latente de 256 factores mediado por mezcla de expertos; y el Embedding Foundation Module (EFM, 149,0 M de parámetros), un Transformer con máscara causal y embeddings posicionales rotatorios que explota el orden topológico de los genes en la red inferida para producir representaciones conscientes de la causalidad.

El modelo se preentrenó sobre 49,7 millones de células (31,5 M humanas y 18,2 M de ratón) con un vocabulario compartido de 20.275 tokens de gen, y suma 300 M de parámetros almacenados en float32. Es relevante porque aborda una limitación estructural de la biología computacional: la mayoría de modelos fundacionales de célula única no distinguen relaciones causales de meras correlaciones, mientras que scCAFM hace explícita la estructura regulatoria dirigida (DAG) en su objetivo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modulos Transformer de 12 capas y 768 dimensiones con 12 cabezas: SFM (bidireccional, espacio latente con mezcla de expertos) y EFM (mascara causal, embeddings posicionales rotatorios) |
| Parametros totales | 298.957.878 (135,4 M SFM + 149,0 M EFM + 15,6 M de embeddings de vocabulario) |
| Parametros activos | No aplica (no es MoE a nivel de modelo; SFM usa enrutamiento por expertos sobre 256 factores latentes, con cada gen asignado a un maximo de 32) |
| Longitud de contexto | Hasta 2048 tokens de gen (parametro `max_length` en la API de inferencia) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles (documentacion y model card); el modelo opera sobre simbolos de gen, no sobre lenguaje natural |
| Licencia | GPL-3.0 |
| Formato de pesos | Safetensors (float32): `models/sfm/sfm_model.safetensors` y `models/efm/efm_model.safetensors` |

## Arquitectura y entrenamiento

El SFM tokeniza los genes de una célula, los codifica con un Transformer bidireccional y enruta factores de transcripción y genes diana hacia un espacio latente compartido de 256 factores; el producto de las dos matrices de factores constituye la red reguladora específica de la célula. Se entrena con auto-reconstrucción basada en SEM (modelos de ecuaciones estructurales), una restricción DAG y un prior de red reguladora derivado de OmniPath. La restricción DAG se evalúa en el espacio latente, lo que reduce su coste de cúbico en el número de genes a cúbico en el número de factores, haciendo viable el entrenamiento a escala. El EFM ordena topológicamente los genes de cada célula según la red inferida y codifica la secuencia ordenada con un Transformer enmascarado causalmente, generando un embedding de célula y embeddings contextuales de gen.

El preentrenamiento cubre 49,7 millones de células de *Homo sapiens* (31,5 M) y *Mus musculus* (18,2 M), con un vocabulario compartido de 20.275 genes entre ambos módulos. La model card no detalla la composición exacta de tejidos, el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio). La innovación técnica principal es la incorporación explícita de estructura causal dirigida en el objetivo de entrenamiento, junto con el ordenamiento topológico de genes como mecanismo de inducción de sesgo causal en el EFM.

## Capacidades

- Inferencia de redes reguladoras génicas específicas de célula (csGRN) con puntuaciones por par regulador-diana.
- Inferencia de redes reguladoras agrupadas (pooled) para poblaciones homogéneas, con exportación a tabla de aristas (TF, diana, puntuación).
- Aprendizaje de embeddings de célula y de gen contextuales conscientes de la causalidad.
- Anotación de tipos celulares mediante el módulo `CellTypeAnnotator`.
- Predicción de perturbaciones génicas mediante `GenePerturbationPredictor`.
- Manejo de datos de dos especies: humano y ratón.
- Procesamiento por lotes con cálculo perezoso de redes célula a célula (`infer_cell_specific` con `batch_size` configurable).
- Soporte de FlashAttention (backend `fa4`) para acelerar la inferencia en GPU.
- No dispone de tool calling, function calling, razonamiento multi-paso genérico ni capacidades multimodales (visión o audio).

## Casos de uso

- Descubrimiento de reguladores maestros en tejido heterogéneo: el SFM infiere una red por célula con `score_threshold` ajustable, permitiendo identificar factores de transcripción activos en subpoblaciones concretas de un tejido complejo, como se ilustra en el tutorial de páncreas de ratón.
- Validación de redes reguladoras contra ChIP-seq: el tutorial de recuperación de GRN con datos de hESC y mESC permite comparar las aristas inferidas con sitios de unión experimentales y calibrar umbrales de puntuación antes de desplegar el modelo en un pipeline propio.
- Análisis de experimentos Perturb-seq: la predicción de perturbaciones génicas del EFM permite priorizar genes cuya alteración se espera que reorganice la red reguladora, reduciendo el espacio de búsqueda experimental.
- Anotación automática de tipos celulares: `CellTypeAnnotator` aprovecha los embeddings de célula para asignar etiquetas en datasets nuevos sin reentrenamiento, útil en estudios de atlas a gran escala con decenas de miles de células.
- Biología computacional traslacional: la inferencia de redes específicas de célula en muestras humanas permite comparar la estructura regulatoria entre condiciones (por ejemplo, tejido sano frente a tumoral) usando el mismo vocabulario de 20.275 genes.
- Integración en pipelines de análisis scRNA-seq existentes: la API se apoya en AnnData y Scanpy (`sc.read_h5ad`, preprocesador `ScPreprocessor`), por lo que se inserta directamente en flujos de trabajo ya establecidos en laboratorios de genómica.
- Estudio comparativo entre especies: al compartir vocabulario y pesos entre humano y ratón, el modelo permite contrastar la conservación de programas regulatorios entre ambas especies con un único conjunto de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia validaciones con ChIP-seq (hESC, mESC) y Perturb-seq en sus tutoriales, pero no incluye tablas de métricas cuantitativas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: los 300 M de parámetros en float32 ocupan aproximadamente 1,2 GB; con activaciones y procesamiento por lotes de células (cada célula puede contener hasta 2048 tokens de gen) se recomienda reservar entre 8 y 16 GB de VRAM.
- GPU recomendadas: A100 o H100 para procesamiento de atlas completos; RTX 4090 o RTX 3090 viables para lotes pequeños.
- Cabe en GPU de consumo: sí, con `batch_size` reducido (el ejemplo de la model card usa 8 células por lote) en tarjetas con al menos 8-12 GB de VRAM.
- Opciones de despliegue: paquete `sccafm` desde el repositorio de GitHub, con backend de atención FlashAttention (`fa4`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este dominio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scCAFM | 300 M | 2048 tokens de gen | Inferencia causal de GRN + embeddings | GPL-3.0 | Hugging Face + GitHub |
| Otros modelos fundacionales de célula única | no disponible | no disponible | Representaciones por correlación (sin estructura causal explícita) | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de parámetros, contexto o rendimiento de modelos alternativos de la misma categoría, por lo que la comparación cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft fuerte: cualquier uso comercial o integración en productos propietarios exige liberar el código derivado bajo la misma licencia, lo que puede ser incompatible con despliegues cerrados.
- El modelo está entrenado exclusivamente con datos de humano y ratón; no se ha validado en otras especies.
- El vocabulario está fijado en 20.275 símbolos de gen, por lo que genes fuera de ese conjunto no pueden representarse.
- La inferencia de redes causales a partir de datos observacionales de expresión génica conlleva riesgo de aristas espurias; la restricción DAG y el prior de OmniPath mitigan pero no eliminan este riesgo.
- El preprocesamiento impone decisiones concretas (eliminación de genes ribosómicos y de hemoglobina, selección de genes variables, preservación obligatoria de factores de transcripción) que pueden sesgar resultados en tejidos con biología particular.
- La model card no documenta sesgos demográficos ni de composición del dataset de preentrenamiento (tejidos, poblaciones, condiciones), lo que limita la evaluación de representatividad.
- No se han publicado métricas de benchmarks en la información disponible, lo que impide una evaluación independiente del rendimiento antes de adoptarlo en producción.
- El repositorio tiene 11,5 GB y 33 descargas, con nulo soporte comunitario documentado (0 likes); la madurez del ecosistema es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaichenxu/scCAFM
- Repositorio de código y tutoriales: https://github.com/Catchxu/scCAFM
- Datos de tutorial: https://huggingface.co/datasets/kaichenxu/scCAFM-data
- Inicio rápido e instalación de FlashAttention: https://github.com/Catchxu/scCAFM#quick-start
- Tutorial de GRN agrupadas con benchmarking ChIP-seq: https://github.com/Catchxu/scCAFM/blob/main/docs/chipseq_grn_recovery.ipynb
- Tutorial de GRN específicas de célula en tejido heterogéneo: https://github.com/Catchxu/scCAFM/blob/main/docs/cell_specific_grns.ipynb
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.en.html
