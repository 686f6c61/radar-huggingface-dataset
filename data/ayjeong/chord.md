# ayjeong/CHORD

## Resumen

CHORD es un modelo fundacional de electroencefalografía (EEG) desarrollado por Ah-Yeong Jeong y Heung-Il Suk (grupo KU-MILAB, Universidad de Corea), presentado en AAAI 2027. Se trata de un codificador preentrenado basado en modelos de espacio de estados (state-space models) con un mecanismo de acoplamiento entre canales de baja rang (low-rank cross-channel coupling), diseñado para aprender representaciones generales de señales EEG que puedan transferirse a múltiples tareas downstream mediante fine-tuning.

El modelo aborda un problema clásico del aprendizaje automático aplicado a EEG: la escasez de datos etiquetados y la alta variabilidad entre sujetos, montajes de electrodos y protocolos experimentales. En lugar de entrenar un modelo específico para cada tarea (detección de eventos, clasificación de sueño, diagnóstico de patologías), CHORD ofrece un codificador preentrenado que sirve como punto de partida común, reduciendo la necesidad de grandes volúmenes de datos anotados por tarea.

El repositorio publica cuatro checkpoints organizados en dos versiones (CHORD original de AAAI 2027 y CHORD-v2, que refina el objetivo de preentrenamiento) y dos tamaños (base y large). El peso del repositorio es de 0,3 GB y la licencia es MIT, lo que facilita su uso tanto en investigación como en entornos comerciales. La información disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento es limitada en la model card, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de espacio de estados (state-space model) con acoplamiento entre canales de baja rang |
| Parámetros totales | no disponible (existen variantes base y large; cifras no publicadas) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CHORD es un codificador basado en modelos de espacio de estados (SSM), una familia de arquitecturas secuenciales que escalan de forma lineal con la longitud de la secuencia, lo que resulta adecuado para señales EEG de alta frecuencia de muestreo y ventanas temporales largas. La innovación declarada en el título es el acoplamiento entre canales de baja rang (low-rank cross-channel coupling), un mecanismo que modela las dependencias espaciales entre electrodos de forma eficiente en parámetros, explotando la estructura correlacionada de las señales EEG multicanal.

El modelo se distribuye en dos tamaños (base y large) y dos versiones del preentrenamiento: CHORD (AAAI 2027) y CHORD-v2, que refina el objetivo de preentrenamiento del original. No se especifican en la información disponible el número de tokens o épocas de preentrenamiento, la composición del corpus EEG utilizado, ni si se emplearon técnicas de ajuste por preferencias (RLHF/DPO), algo que en cualquier caso no aplica de forma típica a modelos de señales. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal más allá del propio diseño SSM.

## Capacidades

- Extracción de representaciones latentes a partir de señales EEG multicanal preprocesadas.
- Fine-tuning supervisado para tareas downstream de clasificación e identificación de eventos EEG (el ejemplo de la model card emplea el dataset TUEV).
- Transferencia entre tareas y potencialmente entre montajes de electrodos, gracias al preentrenamiento como modelo fundacional.
- Acoplamiento espacial entre canales mediante el mecanismo de baja rang, que modela dependencias interelectrodo.
- Procesamiento de secuencias largas de señal con coste lineal propio de los SSM.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Detección de eventos epileptiformes en EEG clínico: el codificador preentrenado se ajusta con datos etiquetados de un hospital para clasificar segmentos de EEG (por ejemplo, el dataset TUEV) y señalar descargas o anomalías, reduciendo el volumen de anotaciones necesario frente a entrenar desde cero.
- Clasificación automática de etapas del sueño: fine-tuning sobre registros polisomnográficos para segmentar la noche en fases (N1, N2, N3, REM), aprovechando la capacidad del modelo para capturar dependencias temporales largas.
- Interfaces cerebro-computador (BCI): uso del codificador como extractor de características para decodificar intención motora o estados cognitivos en tiempo real, con la ventaja de que el preentrenamiento reduce la calibración por usuario.
- Monitorización de estados cognitivos en entornos de trabajo: detección de fatiga, carga mental o somnolencia a partir de EEG portátil, ajustando el modelo a registros de pocos sujetos.
- Investigación en neurociencia computacional: extracción de embeddings EEG para análisis de similitud entre condiciones experimentales, clustering de sujetos o como base para modelos generativos de señal.
- Detección de anomalías en dispositivos EEG de consumo: fine-tuning ligero sobre datos de wearables para alertar de patrones anómalos, gracias a la licencia MIT que permite integrarlo en productos comerciales.
- Preentrenamiento de pipelines de investigación: servir como inicialización estándar en estudios que comparan arquitecturas para EEG, dada la disponibilidad de checkpoints base y large.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente referencia el dataset TUEV como ejemplo de uso en los comandos de descarga y fine-tuning, sin reportar métricas (accuracy, F1, AUROC u otras) ni comparaciones con modelos previos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,3 GB, lo que sugiere que los checkpoints individuales son manejables en GPU de consumo, pero no se publican cifras por variante.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible que quepa en GPU consumer (RTX 3060/4090) para inferencia y fine-tuning ligero, pero es una estimación no confirmada por el autor.
- ¿Cabe en GPU consumer?: probablemente sí para la variante base, sin confirmación oficial.
- Opciones de despliegue: el flujo documentado usa PyTorch con `huggingface_hub` para descargar los pesos y `main.py` del repositorio de código para fine-tuning. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de CHORD que permitan una comparación cuantitativa fiable con otros modelos fundacionales de EEG (como los basados en transformers para EEG o modelos auto-supervisados tipo masked modeling). La comparativa se limita a lo declarado en la información disponible.

| Modelo | Arquitectura | Tamaños | Licencia | Disponibilidad |
|---|---|---|---|---|
| CHORD | SSM con acoplamiento entre canales de baja rang | base, large | MIT | Hugging Face + GitHub |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al tratarse de EEG, es esperable sensibilidad a diferencias entre sujetos, montajes y equipos de registro, pero no se cuantifica.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos/negativos en tareas clínicas; no se reportan métricas de calibración.
- Limitaciones de contexto o idioma: no aplica idioma; la longitud de contexto (ventana de señal) no está publicada.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo se distribuye como pesos preentrenados sin garantías; el uso clínico requeriría validación regulatoria adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada (2026-12-09) es posterior a la fecha habitual de consulta, lo que sugiere que el modelo es muy reciente o que los metadatos pueden no ser fiables.
- No se documentan requisitos de preprocesamiento más allá de los scripts del repositorio de código; la reproducibilidad depende de seguir el pipeline exacto del autor.
- La información sobre número de parámetros, datos de entrenamiento y benchmarks es insuficiente para evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ayjeong/CHORD
- Repositorio de código, preprocesamiento e instrucciones de fine-tuning: https://github.com/ku-milab/CHORD
- Detalles de CHORD-v2: https://github.com/ku-milab/CHORD#chord-v2
- Paper (AAAI 2027): no disponible como enlace directo en la información proporcionada; cita BibTeX en la model card.
