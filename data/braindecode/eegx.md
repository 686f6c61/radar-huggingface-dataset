# braindecode/EEGX

## Resumen

EEGX es un conjunto de checkpoints del modelo EEG-X, un modelo fundacional para electroencefalografía (EEG) desarrollado por Emotiv, que Braindecode redistribuye y adapta para su uso dentro de la librería `braindecode.models.EEGX`. EEG-X se presenta como un modelo fundacional agnóstico al dispositivo y robusto al ruido, capaz de transferirse entre distintos montajes de electrodos y tareas de decodificación de señal cerebral. El repositorio `braindecode/EEGX` no contiene pesos originales: incluye scripts de conversión y verificación que transforman los checkpoints publicados por Emotiv en formato safetensors compatible con Braindecode.

El modelo se orienta a tareas de clasificación y extracción de representaciones sobre señales EEG, con variantes de cuatro capas downstream para los conjuntos STEW (carga de trabajo cognitiva), DREAMER (emoción) y TUEV (eventos binarios), además de un encoder sin cabeza para transferencia en TUAB. La entrada típica es una ventana de 256 muestras a 128 Hz con 14 canales (montaje EPOC) en microvoltios.

Su relevancia actual radica en la escasez de modelos fundacionales abiertos para EEG y en la propuesta de un pipeline reproducible de conversión y verificación numérica frente a la implementación original de los autores, con diferencias máximas del orden de 7 × 10⁻⁷ en logits en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para EEG (encoder con proyecciones query/key/value y calibraciones espaciales por electrodo); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la entrada de ejemplo es una ventana de 256 muestras a 128 Hz con 14 canales |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en float32) |
| Idiomas soportados | no aplica (modelo de senal EEG, no de texto) |
| Licencia | emotiv-research-and-academic-use (uso comercial requiere autorizacion previa de los titulares); los scripts de Braindecode son BSD-3-Clause |
| Formato de pesos | safetensors (generados por el conversor a partir de checkpoints `.pth` originales de Emotiv) |

## Arquitectura y entrenamiento

La arquitectura es un transformer adaptado a EEG que incorpora calibraciones espaciales por electrodo y produce tokens contextualizados y embeddings agrupados (pooled). El conversor de Braindecode concatena las proyecciones query, key y value en ese orden, copia los tensores del encoder y de la cabeza de tarea, y omite los tensores exclusivos de preentrenamiento y la cabeza origen de TUAB. La verificación frente a la implementación de los autores compara cada parámetro entrenado, las tres calibraciones de electrodo, los tokens contextualizados, los embeddings y los gradientes en CPU, con coincidencia exacta en parámetros y tablas espaciales.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de señal). El artículo asociado (arXiv:2511.08861) se titula *EEG-X: Toward Device-Agnostic and Noise-Robust Foundation Models for EEG*, lo que indica que el entrenamiento busca generalización entre dispositivos y robustez frente a ruido, aunque los detalles cuantitativos no están disponibles en esta ficha.

## Capacidades

- Clasificación de carga de trabajo cognitiva (checkpoint `stew`, montaje EPOC).
- Clasificación de emoción (checkpoint `dreamer`, montaje EPOC).
- Clasificación binaria de eventos EEG (checkpoint `tuev`, conjunto TUH).
- Extracción de embeddings para transferencia (encoder TUAB sin cabeza, con montaje EPOC y sonda lineal).
- Extracción de features intermedios mediante `return_features=True`, que devuelve el embedding agrupado.
- Inferencia en CPU y GPU con PyTorch; verificación numérica reproducible frente a la implementación original.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un modelo discriminativo de señal EEG.

## Casos de uso

- Monitorización de carga cognitiva en entornos de trabajo: usar el checkpoint `stew` con ventanas de 256 muestras a 128 Hz y el filtro de Emotiv para estimar el nivel de carga mental de un usuario a partir de EEG de 14 canales.
- Detección de estados emocionales en investigación afectiva: el checkpoint `dreamer` permite clasificar emociones con montaje EPOC, útil en estudios de interacción persona-ordenador.
- Detección de eventos anómalos en registros clínicos: el checkpoint `tuev` clasifica eventos binarios sobre el corpus TUH, aplicable a triaje preliminar de registros EEG.
- Transferencia a nuevas tareas con pocos datos: el encoder TUAB sin cabeza permite extraer embeddings agrupados, ajustar un escalador y entrenar una sonda lineal para tareas downstream con etiquetas limitadas.
- Investigación en modelos fundacionales de EEG: el pipeline de conversión y verificación permite reproducir y auditar los pesos de Emotiv dentro del ecosistema Braindecode.
- Desarrollo de interfaces cerebro-computador (BCI): los embeddings del encoder pueden alimentar clasificadores ligeros para decodificación de intención en tiempo casi real sobre ventanas cortas.
- Validación de pipelines de preprocesado: la coincidencia numérica entre la conversión y la implementación original permite usar el modelo como referencia para comprobar filtros y extracción de ventanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del modelo no se especifica en la información proporcionada.
- GPU recomendadas: no disponible; el modelo puede ejecutarse en CPU según los scripts de verificación incluidos.
- GPU de consumo: no se puede confirmar sin conocer el número de parámetros; la entrada de ejemplo (2 × 14 × 256) es pequeña y sugiere requisitos moderados, pero no hay datos concluyentes.
- Opciones de despliegue: PyTorch con Braindecode (instalación desde la PR #1892 con extras `hub`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos fundacionales de EEG) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- Licencia restrictiva: uso exclusivamente de investigación y académico; cualquier uso comercial o empresarial requiere autorización previa de Emotiv y los titulares de derechos.
- El repositorio no aloja los pesos originales: es necesario descargar los checkpoints desde el repositorio de Emotiv y ejecutar el conversor, lo que añade pasos y dependencias.
- Requiere una versión concreta de Braindecode (PR #1892, commit fijado) y dependencias del Hub; la API puede cambiar.
- El preprocesado es específico de cada tarea: filtro de Emotiv a 128 Hz, ventanas de 256 muestras cada 64 muestras y montaje EPOC de 14 canales; un preprocesado distinto invalida los resultados.
- El checkpoint TUAB es un encoder sin cabeza: requiere escalador y sonda lineal ajustados para obtener predicciones.
- No se dispone de información sobre sesgos, robustez fuera de los conjuntos de evaluación ni comportamiento con montajes distintos de EPOC.
- Riesgo de uso indebido en contextos clínicos: el modelo es de investigación y no está validado como dispositivo médico.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/EEGX
- Paper: https://arxiv.org/abs/2511.08861
- Implementación en Braindecode: https://github.com/bruAristimunha/braindecode/blob/6e3e5364ee7b40e67b268c71529144c2816bf7f5/braindecode/models/eegx.py#L26
- Release de Emotiv: https://github.com/Emotiv/EEG-X/tree/be72d06914aeeba846ac2b47e0ab102b25acd89c
- Términos de licencia de Emotiv: https://github.com/Emotiv/EEG-X/blob/435d5c89b62d54ecff48e341fabcea0dcd5114c5/README.md#license-and-use
- Filtro de Emotiv: https://github.com/Emotiv/EEG-X/blob/7d00629/datasets/data_preparation/filtering.py
