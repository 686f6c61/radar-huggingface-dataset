# datazoo/anofox-tabfm-models

## Resumen

Anofox TabFM models es un repositorio de pesos en formato de cómputo (compute-format) para modelos fundacionales de datos tabulares, mantenido por el usuario datazoo de Hugging Face. No es un modelo único, sino un paquete que reúne trece checkpoints de ocho familias distintas de modelos tabulares: kumo-tabular (small, medium, large), mitra y mitra-v2, nori-1-5, nori-1-5-62m y nori-30m, orion-bix y orion-msp, tabdpt y tabdpt-v1-3, y tabicl-v2. Los pesos originales proceden de autores como NVIDIA, AWS AutoGluon, Synthefy, Lexsi Labs, Layer 6 AI y el equipo Soda de Inria, y se redistribuyen con sus licencias y créditos originales.

El repositorio está orientado a tareas de clasificación y regresión tabular (pipeline `tabular-classification`), no a generación de texto. Su relevancia radica en que agrupa implementaciones de tabular foundation models —una categoría emergente que aplica mecanismos de atención en contexto sobre columnas y filas en lugar de árboles de decisión o redes densas— con pesos ya transformados a un formato común y con manifiestos de revisiones upstream. El tamaño total del repositorio es de 5,1 GB, con checkpoints individuales que van desde unos 83 MB (nori-1-5) hasta 1,7 GB (kumo-tabular-large).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos fundacionales tabulares basados en transformers con atención en contexto sobre filas y columnas (no disponible el detalle por checkpoint) |
| Parametros totales | Variable por checkpoint: desde ~83 MB de pesos (nori-1-5) hasta 1,72 GB (kumo-tabular-large) |
| Parametros activos | No disponible (no se indica que sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se incluyen variantes cuantizadas; formato GGML disponible como tag |
| Idiomas soportados | No disponible (modelos numéricos tabulares, sin procesamiento de lenguaje natural) |
| Licencia | per-model-license (agregada); por checkpoint: openmdw-1.1 (kumo-tabular), apache-2.0 (mitra, mitra-v2, nori, tabdpt), mit (orion), bsd-3-clause (tabicl-v2) |
| Formato de pesos | safetensors, ggml |

## Arquitectura y entrenamiento

Cada checkpoint pertenece a una familia distinta de tabular foundation model. Los modelos kumo-tabular de NVIDIA emplean arquitecturas de atención sobre conjuntos de datos tabulares; los modelos mitra y mitra-v2 (AWS AutoGluon) y tabdpt (Layer 6 AI / TD Bank) siguen la línea de transformers in-context para tablas, donde el modelo recibe filas de entrenamiento como contexto y predice sobre filas nuevas sin reentrenamiento. Los modelos orion de Lexsi Labs y tabicl-v2 del equipo Soda de Inria implementan variantes de clasificación en contexto con atención sobre features. nori (Synthefy) son checkpoints más pequeños orientados a las mismas tareas.

No se dispone de información sobre el número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas de entrenamiento en la documentación proporcionada. El repositorio indica que los pesos han sido transformados a un formato de cómputo común, con revisiones upstream, checksums y avisos de licencia registrados por modelo y en `manifest.json`; la extensión fija un commit inmutable de subida.

## Capacidades

- Clasificación tabular supervisada sobre datos numéricos y categóricos.
- Regresión tabular.
- Predicción in-context: uso de filas de entrenamiento como contexto sin reentrenamiento del modelo (según la familia).
- Procesamiento de conjuntos de datos tabulares con múltiples features y targets.
- No soporta generación de texto, visión, audio ni capacidades conversacionales.
- No se documenta soporte de tool calling ni de agentes.

## Casos de uso

- Scoring de riesgo crediticio: usar los checkpoints de mayor tamaño (kumo-tabular-large, mitra-v2) para clasificar solicitudes con decenas de variables financieras, aprovechando la inferencia in-context sin reentrenar por cada cartera.
- Predicción de abandono de clientes (churn): emplear mitra o tabdpt en pipelines de CRM para clasificar usuarios con features de comportamiento, reduciendo el tiempo de puesta en producción frente a un modelo entrenado desde cero.
- Detección de fraude en transacciones: desplegar orion-bix o orion-msp, orientados a clasificación tabular, sobre lotes de transacciones con features temporales y de importe.
- Modelización de demanda y previsión de ventas: usar los checkpoints de regresión (mitra, tabicl-v2) para estimar magnitudes continuas a partir de variables de producto, precio y estacionalidad.
- Evaluación de riesgo en seguros: aplicar tabdpt-v1-3 o kumo-tabular-medium sobre tablas de pólizas y siniestros para clasificar o puntuar pólizas nuevas.
- Benchmarking de modelos tabulares: el repositorio agrupa varias familias con el mismo formato, lo que permite comparar kumo, mitra, tabdpt, orion y tabicl sobre un mismo dataset de validación.
- Investigación en tabular foundation models: usar los pesos para reproducir resultados de los papers originales o como base para fine-tuning específico de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de AUC, RMSE, accuracy ni comparativas numéricas entre los checkpoints del repositorio.

## Requisitos de hardware

- VRAM estimada: depende del checkpoint. Los modelos pequeños (nori-1-5, ~83 MB; nori-30m, ~117 MB; tabicl-v2, ~225 MB) caben en cualquier GPU consumer de 4-8 GB. Los modelos medianos (mitra ~605 MB, mitra-v2 ~609 MB, tabdpt ~254 MB, orion ~315-335 MB) funcionan en GPUs de 8-16 GB. kumo-tabular-large (~1,72 GB en pesos) requiere entre 4 y 8 GB de VRAM en precisión completa, más memoria para el contexto de filas.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para los checkpoints grandes y para lotes de inferencia amplios; GPUs consumer de gama media para los modelos pequeños.
- Cabe en GPU consumer: sí, todos los checkpoints caben en GPUs consumer de 8 GB o más; los modelos por debajo de 250 MB caben incluso en GPUs de 4 GB.
- Opciones de despliegue: el repositorio incluye formato ggml, lo que permite despliegue con llama.cpp y Ollama; el formato safetensors permite carga directa con PyTorch. No se documenta soporte específico de vLLM o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (pesos) | Contexto | Licencia | Disponibilidad en este repo |
|---|---|---|---|---|
| kumo-tabular-large | 1,72 GB | No disponible | openmdw-1.1 | Sí |
| mitra-v2 | 609 MB | No disponible | apache-2.0 | Sí |
| tabdpt-v1-3 | 252 MB | No disponible | apache-2.0 | Sí |
| orion-bix | 315 MB | No disponible | mit | Sí |
| tabicl-v2 | 225 MB | No disponible | bsd-3-clause | Sí |
| TabPFN (todas las versiones) | No disponible | No disponible | No disponible | No (excluido explícitamente) |
| Google TabFM | No disponible | No disponible | No disponible | No (excluido explícitamente) |
| Causilo, LimiX, EXAONE | No disponible | No disponible | No disponible | No (excluidos explícitamente) |

## Limitaciones y advertencias

- El repositorio agrupa pesos de terceros; cada checkpoint mantiene su licencia original (openmdw-1.1, apache-2.0, mit, bsd-3-clause), por lo que las condiciones de uso comercial varían por modelo y deben revisarse individualmente en la licencia agregada y en los README de cada carpeta.
- No se incluyen variantes cuantizadas; los pesos están en formato de cómputo y requieren conversión si se quiere reducir precisión.
- No hay información sobre sesgos, calidad de predicción ni rendimiento real; los modelos tabulares pueden heredar sesgos de los datos de entrenamiento originales.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones erróneas en dominios fuera de la distribución de entrenamiento.
- No se especifica longitud de contexto ni número máximo de filas/columnas soportadas, lo que limita la planificación de cargas de trabajo.
- El ID del repositorio no tiene descargas ni likes registradas y no se documenta mantenimiento continuado; la extensión fija un commit inmutable, pero la vigencia de los pesos upstream no está garantizada.
- El campo `hf_revision` del manifiesto previo a la subida es `null` por diseño, lo que puede complicar la trazabilidad de versiones upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/datazoo/anofox-tabfm-models
- Licencia agregada: https://huggingface.co/datazoo/anofox-tabfm-models/blob/main/LICENSE
- README de kumo-tabular-large: https://huggingface.co/datazoo/anofox-tabfm-models/blob/main/kumo-tabular-large/README.md
- README de mitra: https://huggingface.co/datazoo/anofox-tabfm-models/blob/main/mitra/README.md
- README de mitra-v2: https://huggingface.co/datazoo/anofox-tabfm-models/blob/main/mitra-v2/README.md
- README de nori-1-5: https://huggingface.co/datazoo/anofox-tabfm-models/blob/main/nori-1-5/README.md
- README de orion-bix: https://huggingface.co/datazoo/anofox-tabfm-models/blob/main/orion-bix/README.md
- README de tabdpt: https://huggingface.co/datazoo/anofox-tabfm-models/blob/main/tabdpt/README.md
- README de tabicl-v2: https://huggingface.co/datazoo/anofox-tabfm-models/blob/main/tabicl-v2/README.md
