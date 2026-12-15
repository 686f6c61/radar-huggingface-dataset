# LAMDA-Tabular/TabCausal

## Resumen

TabCausal es un modelo de descubrimiento causal tabular desarrollado por el grupo LAMDA-Tabular, orientado a predecir grafos causales dirigidos a partir de datos tabulares. A diferencia de los modelos de lenguaje, su tarea es inferir relaciones de causalidad entre variables de un conjunto de datos estructurado, devolviendo logits de aristas dirigidas, probabilidades y una matriz de adyacencia predicha. La versión más reciente es TabCausal 1.2, publicada junto con un repositorio de GitHub que incluye código de inferencia, herramientas de benchmark y ejemplos para las tres versiones disponibles (1.0, 1.1 y 1.2).

El modelo se distribuye como checkpoints en formato PyTorch (`.pt`) dentro de un repositorio de aproximadamente 0,1 GB, lo que sugiere un modelo compacto. El artículo asociado, "TabCausal: Pretraining Across Causal Environments for Tabular Causal Discovery" (arXiv:2605.31156), indica que el entrenamiento se basa en preentrenamiento a través de entornos causales, aunque la model card no detalla la arquitectura interna ni el número de parámetros. Es relevante ahora porque ofrece una alternativa específica para descubrimiento causal tabular con inferencia directa sobre ficheros `.npz`, `.csv`, `.tsv`, `.npy`, `.parquet` y `.pkl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de descubrimiento causal tabular; checkpoints en PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre conjuntos de datos tabulares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`); checkpoints `tabcausal-v1.2.pt`, `tabcausal-v1.1.pt`, `tabcausal-v1.0.pt` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. La información disponible indica que TabCausal predice grafos causales dirigidos a partir de datos tabulares y que el artículo asociado se titula "Pretraining Across Causal Environments for Tabular Causal Discovery", lo que sugiere un esquema de preentrenamiento sobre múltiples entornos causales. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO, que en cualquier caso no son habituales en este tipo de modelos.

Se distribuyen tres versiones: TabCausal 1.0 (antes "Base"), TabCausal 1.1 (antes "V2") y TabCausal 1.2 (antes "V3"). La model card aclara que solo cambiaron los nombres de fichero y que los pesos son idénticos a las copias archivadas. La salida de inferencia incluye logits de aristas dirigidas, probabilidades y una matriz de adyacencia predicha.

## Capacidades

- Descubrimiento causal tabular: predicción de grafos causales dirigidos a partir de datos tabulares.
- Generación de logits de aristas dirigidas, probabilidades y matriz de adyacencia predicha.
- Soporte de entrada en formato benchmark `.npz` y formatos tabulares numéricos comunes: `.csv`, `.tsv`, `.npy`, `.parquet` y `.pkl`.
- Inferencia por línea de comandos mediante `python -m tabcausal.cli predict`, con selección de checkpoint, fichero de entrada, fichero de salida y dispositivo (`--device cuda:0`).
- Evaluación mediante herramientas de benchmark incluidas en el repositorio de GitHub.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Descubrimiento de relaciones causales en datos experimentales: a partir de un `.csv` o `.parquet` con variables numéricas, TabCausal devuelve una matriz de adyacencia que puede usarse para orientar hipótesis causales antes de diseñar experimentos adicionales.
- Análisis exploratorio en ciencias biomédicas: con datos tabulares de pacientes o ensayos, el modelo puede generar un grafo candidato de dependencias causales que sirva como punto de partida para análisis estadísticos posteriores.
- Benchmarking metodológico: el repositorio incluye herramientas para generar datasets y evaluar los tres checkpoints, lo que permite comparar versiones en un pipeline reproducible.
- Integración en pipelines de análisis de datos: la CLI acepta formatos habituales (`.csv`, `.npy`, `.parquet`, `.pkl`) y produce un `.npz` con logits, probabilidades y matriz de adyacencia, fácil de consumir aguas abajo.
- Investigación en causalidad tabular: el artículo asociado y el código permiten reproducir experimentos de preentrenamiento a través de entornos causales.
- Selección de umbral sobre probabilidades: al devolver probabilidades por arista, el modelo permite ajustar el umbral de decisión según la tasa de falsos positivos aceptable en cada aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere que la inferencia cabe en GPU de consumo; no se especifica VRAM mínima.
- La CLI admite selección de dispositivo (`--device cuda:0`), por lo que puede ejecutarse en GPU o, presumiblemente, en CPU si se indica el dispositivo correspondiente.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.) ni si el modelo cabe en GPU de consumo concretas.
- Opciones de despliegue: inferencia mediante la CLI del repositorio oficial (`python -m tabcausal.cli predict`) y evaluación mediante las herramientas de benchmark del mismo repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se han publicado latencias ni throughput estimados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de descubrimiento causal tabular ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible, por lo que no puede confirmarse si se permite uso comercial.
- No se documentan sesgos conocidos ni el comportamiento del modelo ante datos sesgados o no estacionarios.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las aristas causales predichas son estimaciones estadísticas y pueden ser falsos positivos; no deben interpretarse como causalidad establecida sin validación.
- No se especifican limitaciones de tamaño de entrada, número máximo de variables ni requisitos sobre el tipo de variables (numéricas, categóricas).
- La model card no detalla la arquitectura ni el número de parámetros, lo que dificulta evaluar su comportamiento fuera de los benchmarks del repositorio.
- Las versiones 1.0, 1.1 y 1.2 comparten pesos con las copias archivadas; los cambios son únicamente de nomenclatura de ficheros.
- No hay información sobre idiomas ni sobre soporte de texto, por lo que el modelo no debe emplearse para tareas de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/LAMDA-Tabular/TabCausal
- Repositorio de GitHub: https://github.com/LAMDA-Tabular/TabCausal
- Artículo arXiv: https://arxiv.org/abs/2605.31156
- Checkpoint TabCausal 1.2: https://huggingface.co/LAMDA-Tabular/TabCausal/resolve/main/checkpoints/tabcausal-v1.2.pt
- Checkpoint TabCausal 1.1: https://huggingface.co/LAMDA-Tabular/TabCausal/resolve/main/checkpoints/tabcausal-v1.1.pt
- Checkpoint TabCausal 1.0: https://huggingface.co/LAMDA-Tabular/TabCausal/resolve/main/checkpoints/tabcausal-v1.0.pt
