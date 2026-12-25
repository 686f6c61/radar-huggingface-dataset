# BaiLu1619/bb-amp-weights

## Resumen

BB-AMP-weights es un repositorio de pesos publicado por el usuario BaiLu1619 que contiene dos ajustes finos (fine-tunes) de ESM-2 de 650 millones de parámetros, orientados a la generación y evaluación de péptidos antimicrobianos (AMP). Los checkpoints, denominados `v023/ecoli_mic_sequence_finetune.pt` y `v023/hc50_sequence_finetune.pt`, son los utilizados por la demo web BB-AMP-Generator para predecir valores de MIC frente a *E. coli* y de HC50 (concentración hemolítica) a partir de secuencias peptídicas.

El interés del repositorio es acotado pero técnico: proporciona los pesos entrenados de un pipeline de diseño biológico asistido por modelos de lenguaje de proteínas, lo que permite reproducir o extender la demo sin depender de una API. El repositorio ocupa 13,0 GB y la ficha no documenta métricas de validación ni composición del conjunto de entrenamiento.

Debe subrayarse que los valores devueltos por los checkpoints son salidas del modelo, no mediciones experimentales de MIC ni de HC50, tal y como advierte la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ESM-2 (transformer basado en attention, ajustado fino sobre el backbone de 650M) |
| Parámetros totales | Aproximadamente 650 millones por checkpoint (ESM-2 650M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en PyTorch, formato `.pt`) |
| Idiomas soportados | No disponible (modelo de secuencias biológicas, no de texto natural) |
| Licencia | `other` (licencia personalizada no detallada en la ficha) |
| Formato de pesos | PyTorch (`.pt`) |
| Tamaño del repositorio | 13,0 GB |
| Checkpoints incluidos | `v023/ecoli_mic_sequence_finetune.pt`, `v023/hc50_sequence_finetune.pt` |

## Arquitectura y entrenamiento

Los dos checkpoints son ajustes finos del backbone ESM-2 de 650M parámetros, un transformer de lenguaje de proteínas entrenado previamente de forma auto-supervisada sobre secuencias biológicas. Sobre esa base, cada checkpoint se ha ajustado para una tarea de regresión secuencia-a-escalar: el primero predice MIC frente a *E. coli* y el segundo predice HC50, una medida de hemólisis asociada a toxicidad.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO (poco habituales en este dominio). Tampoco documenta hiperparámetros, protocolo de validación ni métricas de error del ajuste fino. Las etiquetas del repositorio apuntan a un uso dentro del ecosistema BB-AMP-Generator, una demo web de generación de AMP, pero no se detalla si los checkpoints se entrenaron de forma independiente o como parte de un pipeline mayor.

## Capacidades

- Predicción de MIC frente a *E. coli* a partir de una secuencia peptídica (salida escalar del modelo).
- Predicción de HC50 (toxicidad hemolítica) a partir de una secuencia peptídica.
- Integración dentro del pipeline de la demo web BB-AMP-Generator.
- Aprovechamiento del backbone ESM-2 para generar embeddings de péptidos y proteínas.
- No hay soporte documentado de tool calling, razonamiento multi-paso, agentes ni multilingüismo en el sentido de procesamiento de texto natural.

## Casos de uso

- Filtrado en pipelines de diseño de péptidos antimicrobianos: evaluar secuencias candidatas con el checkpoint de MIC antes de seleccionar un subconjunto para síntesis o validación experimental.
- Priorización por toxicidad: usar el checkpoint de HC50 para descartar péptidos con riesgo hematológico alto dentro de una librería generada.
- Reproducción de la demo BB-AMP-Generator en infraestructura propia, evitando depender de un servicio externo.
- Investigación en aprendizaje sobre proteínas: reutilizar los checkpoints como punto de partida para reajustes con nuevos datos de MIC o HC50 de otros organismos o cepas.
- Extracción de embeddings ESM-2: usar el backbone subyacente para generar representaciones de secuencias y entrenar clasificadores secundarios.
- Screening de librerías masivas: aplicar los dos modelos de forma encadenada para reducir el espacio combinatorio de péptidos con criterios de actividad y toxicidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-6 GB en FP16/BF16 para un solo checkpoint de ESM-2 650M (no documentado oficialmente en la ficha).
- GPU recomendadas: NVIDIA A100, H100 o V100 para lotes grandes; RTX 4090 o RTX 3090 para uso individual.
- Compatibilidad con GPU de consumo: sí, ESM-2 650M cabe en GPUs de 8-12 GB con batching moderado.
- Opciones de despliegue: scripts de PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son pesos `.pt` de un modelo de proteínas, no de texto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información entregada no incluye modelos comparables ni métricas que permitan una comparación cuantitativa. En el dominio de péptidos antimicrobianos existen otras aproximaciones, pero no se aportan datos de referencia en la ficha.

## Limitaciones y advertencias

- Los valores de MIC y HC50 son salidas del modelo, no mediciones experimentales; no deben interpretarse como resultados de laboratorio.
- La model card no documenta el dataset de entrenamiento, la distribución de secuencias ni el sesgo hacia determinadas longitudes o composiciones.
- Riesgo de alucinación en el sentido de predicciones plausibles pero biológicamente irreales para secuencias fuera de la distribución de entrenamiento.
- No se detalla la licencia (`other`), por lo que el uso comercial requiere revisar los términos específicos del autor antes de cualquier despliegue.
- Falta de métricas de validación publicadas, lo que impide evaluar el error esperado en MIC y HC50.
- La demo web asociada y los checkpoints están versionados como `v023`; no hay garantía de compatibilidad con versiones anteriores o futuras.
- El tamaño del repositorio (13,0 GB) implica costes de descarga y almacenamiento considerables para entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/BaiLu1619/bb-amp-weights
