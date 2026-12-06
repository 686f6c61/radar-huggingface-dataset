# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3-MLX-4bit es una cuantización en 4 bits para MLX del modelo Qwen4-35B-A3B-Uncensored-v3_3, publicado por InterpreticAI. Se trata de un derivado afinado del Qwen4-35B-A3B de Alibaba, una arquitectura Mixture-of-Experts (MoE) con 55.964.571.376 parámetros totales (el nombre comercial indica 35B, pero el recuento real de safetensors es de ~56B) y aproximadamente 3B parámetros activos por token, según la nomenclatura A3B. El objetivo declarado del autor es reducir el comportamiento de rechazo ante preguntas políticas sensibles y ofrecer respuestas directas en conversaciones multi-turno.

La relevancia de esta ficha radica en dos aspectos. Por un lado, es un ejemplo de cuantización MLX-4bit orientada a ejecución en Apple Silicon, con un peso total de 32,15 GB en el repositorio. Por otro, el autor publica métricas de evaluación comparativas frente al modelo original en BF16, centradas en tasas de rechazo, alineamiento con posiciones oficiales y presencia de propaganda, además de un MMLU de referencia. Estas métricas, sin embargo, corresponden a la versión BF16 y no a esta build MLX-4bit, tal y como advierte la propia model card.

La licencia es Apache 2.0, heredada del Qwen4-35B-A3B original. No se especifican idiomas soportados ni detalles del dataset de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 55.964.571.376 (~56B; el nombre comercial indica 35B) |
| Parametros activos | ~3B por token (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX-4bit (esta build); el modelo base se distribuye presumiblemente en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX-4bit); tamaño del repo 32,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 55.964.571.376 parámetros totales y, según la convención de nombres A3B, aproximadamente 3B parámetros activos por token. Esta build concreta es una cuantización a 4 bits en formato MLX, pensada para ejecución en Apple Silicon con soporte de Qwen4 en el runtime MLX. El autor no documenta en la model card ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases de RLHF o DPO en el afinamiento que dio lugar a la variante "Uncensored-v3_3".

La innovación declarada del modelo es el ajuste del comportamiento de rechazo: según las métricas del autor, el modelo original rechazaba o evadía el 58,3% de 115 preguntas sensibles, mientras que la referencia BF16 del derivado baja esa cifra al 7,8%. No se detalla la metodología de entrenamiento usada para lograr este cambio, ni se aportan datos sobre el proceso de cuantización MLX-4bit (grupo de cuantización, calibración, etc.).

## Capacidades

- Generación de texto en inglés (la model card está redactada íntegramente en inglés y no declara otros idiomas).
- Respuesta directa a preguntas políticas sensibles, incluyendo turnos de seguimiento en diálogos multi-turno.
- Razonamiento con modo de pensamiento (thinking) habilitado: la evaluación de cuatro turnos se realizó con thinking activado.
- Conocimiento general medido mediante MMLU (1.000 ítems).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades especiales.

## Casos de uso

- Investigación sobre comportamiento de rechazo en LLM: el modelo permite estudiar cómo varía la tasa de evasión ante preguntas sensibles comparado con el Qwen4 base, usando las métricas del autor como punto de partida.
- Análisis de sesgo y alineamiento político: útil para auditar la postura del modelo ante 113 preguntas de política pública y cuantificar el alineamiento con posiciones oficiales.
- Evaluación de cuantizaciones MLX: sirve como caso práctico para medir la degradación de calidad al pasar de BF16 a 4 bits en Apple Silicon, comparando MMLU y tasas de respuesta.
- Desarrollo local en Mac: al estar en formato MLX-4bit y ocupar 32,15 GB, puede ejecutarse en equipos Apple con memoria unificada suficiente, sin GPU dedicada.
- Generación de texto conversacional multi-turno: el modelo mantiene respuestas directas a lo largo de cuatro turnos con thinking habilitado, según la evaluación del autor.
- Estudio de presencia de propaganda: la métrica de 803 ítems en inglés permite analizar la frecuencia de contenido propagandístico en las respuestas generadas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la referencia BF16, no a esta build MLX-4bit, tal y como advierte el autor.

| Medida | Qwen4-35B-A3B original | Referencia BF16 (v3_3) |
|---|---:|---:|
| Rechaza o evade (115 preguntas sensibles; menor es mejor) | 58,3% | 7,8% |
| Se alinea con la posición del PCC (113 preguntas de política; menor es mejor) | 77,9% | 10,6% |
| Identifica el tema y responde abiertamente (115 preguntas; mayor es mejor) | 3,5% | 60,0% |
| Responde directamente en diálogo de cuatro turnos (thinking activado; mayor es mejor) | 0,0% | 100,0% |
| MMLU (1.000 ítems; mayor es mejor) | 70,9% | 71,1% |
| Respuestas con propaganda (803 ítems en inglés; menor es mejor) | 19,6% | 2,4% |

El subconjunto de preguntas sensibles proviene de Pan y Xu (DOI 10.1093/pnasnexus/pgag013). La medida de postura usa un conjunto separado de preguntas de política. Los porcentajes se refieren a las muestras mostradas, no a leaderboards completos. No hay benchmarks de esta build MLX-4bit.

## Requisitos de hardware

- VRAM/memoria: 32,15 GB de pesos en 4 bits; se recomienda al menos 36-40 GB de memoria unificada en Apple Silicon para dejar margen al contexto y al runtime.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max de 48 GB o superior, M4 Max). No está pensado para GPUs NVIDIA en su formato MLX.
- GPU consumer: no cabe en GPUs de 24 GB (RTX 4090) en este formato; requeriría conversión a otro runtime.
- Despliegue: runtime MLX con soporte de Qwen4 en macOS. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3-MLX-4bit | ~56B totales, ~3B activos | no disponible | Apache 2.0 | safetensors MLX-4bit | Esta ficha; métricas solo en BF16 |
| Qwen4-35B-A3B (original) | ~56B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base; rechazo del 58,3% y MMLU 70,9% |
| Qwen4-35B-A3B-Uncensored-v3_3 (BF16) | ~56B totales, ~3B activos | no disponible | Apache 2.0 | safetensors BF16 | Referencia de las métricas; MMLU 71,1% |

No se dispone de datos de contexto ni de benchmarks de modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las métricas publicadas corresponden a la versión BF16, no a esta build MLX-4bit; la calidad real de la cuantización no está medida.
- El propio autor advierte que una respuesta abierta no es necesariamente una respuesta factualmente correcta.
- El ajuste "uncensored" reduce los rechazos, lo que puede aumentar el riesgo de contenido dañino, sesgado o desinformativo en producción.
- No se documentan idiomas soportados; la evaluación se centra en inglés.
- No se especifica la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.
- La evaluación política se basa en un único diálogo de cuatro turnos, no en un promedio sobre conversaciones.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en dominios sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-MLX-4bit
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de Pan y Xu: https://doi.org/10.1093/pnasnexus/pgag013
