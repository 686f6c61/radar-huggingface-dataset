# hf-intelligence-index/protein-activity-model-r5abfa7d5

## Resumen

protein-activity-model-r5abfa7d5 es un modelo de la familia ESM (Evolutionary Scale Modeling) publicado por el usuario hf-intelligence-index en Hugging Face, orientado a la predicción de actividad de proteínas a partir de secuencias. Se trata de un ajuste fino sobre un modelo ESM con 651.041.974 parámetros de pesos completos y una única salida escalar, entrenado con 7.843 secuencias procedentes de 54 familias Pfam.

El modelo resuelve el problema de estimar una puntuación de actividad proteica sin necesidad de ensayos experimentales, lo que resulta relevante para priorización de variantes en ingeniería de proteínas y cribado in silico. Su validación se realizó sobre ocho familias cuyos clanes Pfam estaban ausentes del conjunto de entrenamiento, con una correlación de Spearman media intra-familia de 0,4581, lo que indica una capacidad de generalización moderada a familias no vistas.

El repositorio ocupa 8,4 GB y se distribuye en formato safetensors. No se dispone de información sobre licencia, idiomas ni pipeline declarado en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM (transformer de proteínas) |
| Parametros totales | 651.041.974 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteínas, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de la familia ESM, un transformer diseñado para secuencias de aminoácidos en lugar de texto. Cuenta con 651.041.974 parámetros y produce una única salida escalar por secuencia, lo que corresponde a una tarea de regresión sobre actividad proteica. No se ha especificado en la información disponible el número de capas, dimensiones de atención ni la longitud máxima de secuencia soportada.

El ajuste fino se realizó sobre 7.843 secuencias pertenecientes a 54 familias Pfam. Para evaluar la generalización, la validación empleó ocho familias cuyos clanes Pfam no aparecían en el conjunto de entrenamiento, obteniendo una correlación de Spearman media intra-familia de 0,4581. No se indica en la información disponible si hubo fases de preentrenamiento adicional, RLHF, DPO ni qué modelo base ESM concreto se utilizó como punto de partida.

## Capacidades

- Predicción de una puntuación escalar de actividad a partir de una secuencia de proteínas.
- Regresión sobre secuencias de aminoácidos con salida única.
- Generalización a familias Pfam no vistas durante el entrenamiento, con correlación de Spearman media de 0,4581 en validación.
- No se ha documentado soporte de tool calling, function calling ni modo agente.
- No se ha documentado capacidad multilingüe (no aplica a modelos de proteínas).
- No se ha documentado thinking mode, visión ni audio.

## Casos de uso

- Priorización de variantes en ingeniería de proteínas: el modelo puntúa secuencias candidatas y permite ordenar bibliotecas de mutantes antes de pasar a ensayos experimentales, reduciendo el número de variantes a sintetizar.
- Cribado in silico de bibliotecas de diseño: dado un conjunto de secuencias generadas por modelos generativos de proteínas, el modelo asigna una puntuación escalar que sirve como filtro previo.
- Anotación funcional exploratoria: para familias Pfam con homología conocida, la puntuación del modelo puede emplearse como señal complementaria en pipelines de anotación.
- Análisis de mutantes puntuales: evaluar el efecto de sustituciones individuales comparando la puntuación de la secuencia original frente a la mutada.
- Validación de modelos generativos de proteínas: usar la correlación de Spearman intra-familia como métrica de evaluación de secuencias generadas frente a secuencias naturales.
- Investigación en generalización entre familias: el diseño de validación por clanes Pfam ausentes lo hace adecuado para estudios de transferencia entre familias.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Correlacion de Spearman media intra-familia (validacion, 8 familias con clanes Pfam ausentes del entrenamiento) | 0,4581 |
| Numero de parametros | 651.041.974 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,6 GB solo para pesos, más overhead de activaciones y secuencias de entrada.
- VRAM estimada en fp16/bf16: aproximadamente 1,3 GB para pesos.
- VRAM estimada en int8: aproximadamente 0,65 GB para pesos.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM en fp16, como RTX 3050, RTX 4060, RTX 3060 o superiores.
- GPU recomendadas para producción: A100, H100 o L4 para lotes grandes; RTX 4090 para inferencia local de alto rendimiento.
- Opciones de despliegue: no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo ESM con salida escalar, el despliegue habitual sería mediante PyTorch o transformers con un script de inferencia propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| protein-activity-model-r5abfa7d5 | 651.041.974 | no disponible | Regresion de actividad proteica | no disponible | Hugging Face (hf-intelligence-index) |
| ESM-2 (650M) | 650M | 512 tokens (referencia de la familia ESM-2) | Representaciones de proteínas | MIT (referencia de la familia ESM-2) | Hugging Face (facebook/esm2) |
| ESM-1v | 650M | no disponible | Prediccion de efectos de variantes | MIT (referencia de la familia ESM) | Hugging Face (facebook/esm1v) |

La comparativa se basa en el tamaño de parámetros y la categoría de tarea; no se dispone de datos de rendimiento comparativo publicados en la información proporcionada para este modelo concreto frente a las alternativas.

## Limitaciones y advertencias

- La correlación de Spearman media intra-familia de 0,4581 en familias no vistas indica una capacidad predictiva moderada; no debe interpretarse como una precisión alta.
- El entrenamiento se limita a 54 familias Pfam; el rendimiento fuera de esas familias o en proteínas con plegamientos atípicos no está caracterizado.
- No se dispone de información sobre sesgos del conjunto de entrenamiento ni sobre la composición taxonómica de las secuencias.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones erróneas en secuencias fuera de la distribución de entrenamiento.
- La licencia no está declarada en el Hub, por lo que el uso comercial queda sin garantía legal hasta que el autor la especifique.
- No se ha documentado la longitud máxima de secuencia soportada, lo que limita su uso en proteínas largas sin validación previa.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/protein-activity-model-r5abfa7d5
