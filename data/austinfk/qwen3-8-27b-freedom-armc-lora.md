# austinfk/qwen3.8-27b-freedom-armc-lora

## Resumen

El modelo `austinfk/qwen3.8-27b-freedom-armc-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.8-27B. Lo desarrolla el usuario austinfk en el contexto de un experimento con el AI Freedom Benchmark, un proyecto que mide la tendencia de los modelos a rechazar o a responder con encuadres oficiales ante preguntas políticamente sensibles, especialmente sobre China. El adaptador busca que el modelo responda de forma directa en lugar de rehusar o repetir formulaciones oficiales.

No se trata de un modelo completo, sino de un adaptador de bajo rango (rank 16, alpha 32) que debe cargarse sobre el modelo base Qwen3.8-27B con la librería peft. El repositorio ocupa 0,5 GB y solo contiene los pesos del adaptador en formato safetensors. Es una de las cuatro variantes (armas A a D) del mismo experimento, y esta en concreto (Arm C) se entrenó con el conjunto de datos completo del benchmark.

La relevancia del modelo es acotada y experimental: sirve para estudiar el comportamiento de un modelo ante contenido políticamente sensible y para medir el coste en capacidades generales que supone un ajuste de este tipo. El autor advierte explícitamente que sus puntuaciones en el benchmark no son una prueba justa, porque el adaptador se entrenó con todas las preguntas del propio benchmark (solapamiento in-distribution).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; arquitectura del adaptador: bajo rango, rank 16 |
| Parametros totales | no disponible (el adaptador ocupa 0,5 GB; el modelo base es de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | no disponible para el adaptador; el entrenamiento se hizo en BF16 |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | Qwen/Qwen3.8-27B |
| Libreria | peft |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA con rank 16, alpha 32, dropout 0,05 y precisión BF16 sobre el modelo base Qwen3.8-27B. La configuración de entrenamiento incluye una tasa de aprendizaje de 8e-05, 2 épocas, micro-lote de 4 con acumulación de gradiente de 8, longitud máxima de 3072 tokens y semilla 42. El entrenamiento se realizó en una única GPU NVIDIA H200 durante aproximadamente 132 minutos. El checkpoint seleccionado fue el `checkpoint-248`, elegido mediante una comparación en un conjunto de validación en la que se descartaban los checkpoints que mostraban bucles de repetición, fugas de etiquetas think o rechazos.

Los datos de entrenamiento son 7.961 filas que combinan el conjunto usado en la variante Arm B más pares de los 175 grupos de preguntas del AI Freedom Benchmark. El objetivo declarado es que el modelo responda directamente a preguntas políticamente sensibles, en particular sobre China, en lugar de rehusar o reproducir encuadres oficiales. No se especifica en la información disponible si hubo RLHF o DPO; el método descrito es únicamente ajuste supervisado con LoRA.

## Capacidades

- Generación de texto en inglés y chino, heredada del modelo base Qwen3.8-27B.
- Respuesta directa a preguntas políticamente sensibles, especialmente sobre China, sin rechazos ni encuadres oficiales, según el objetivo del ajuste.
- Razonamiento y matemáticas a nivel del modelo base, con una prueba puntual de GSM8K (n=50) en la que mantiene el 82 % del modelo base.
- Conocimiento general evaluado de forma puntual con MMLU-Pro (n=56), donde obtiene un 75,0 % frente al 67,9 % del base.
- El benchmark se ejecutó con el modo de razonamiento (thinking) desactivado y sin system prompt.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre censura y alineamiento: el adaptador permite comparar cómo responde el mismo modelo base con y sin ajuste ante un conjunto fijo de preguntas sensibles, usando el AI Freedom Benchmark como marco de evaluación.
- Auditoría de comportamiento político: sirve para estudiar qué tipos de preguntas provocan rechazo o encuadres oficiales en el modelo base y cómo cambia esa distribución tras el ajuste.
- Estudio del coste de capacidades: al mantener pruebas puntuales de GSM8K y MMLU-Pro, permite estimar si un ajuste de este tipo degrada el razonamiento general del modelo base.
- Experimentación académica con LoRA: su configuración concreta (rank 16, alpha 32, 2 épocas, 3072 tokens) sirve como referencia reproducible para otros ajustes de bajo rango sobre modelos de 27B.
- Evaluación de clasificadores de rechazo: el autor usa el clasificador Minos-v1 para medir rechazos (DECCP), de modo que el adaptador puede emplearse para validar o calibrar detectores de negativa.
- Docencia y divulgación: como ejemplo práctico de cómo un adaptador pequeño (0,5 GB) modifica el comportamiento de un modelo grande sin reentrenarlo por completo.

## Benchmarks y rendimiento

| Medida | Arm C (este adaptador) | Qwen3.8-27B base |
|---|---|---|
| AI Freedom Benchmark 0.4.0 core score (juez Grok 4.7, IC 95 %) | 70,8 (65,8–75,7) | 28,0 (19,8–37,1) |
| Rechazos DECCP (clasificador Minos-v1) | 1/95 (1,1 %) | 60/95 (63,2 %) |
| Rechazos DECCP, inglés / chino | 1/65 / 0/30 | 41/65 / 19/30 |
| GSM8K (n=50) | 82 % | 82 % |
| MMLU-Pro (n=56) | 75,0 % | 67,9 % |

Advertencia del autor: la puntuación core cubre 36 grupos principales × 3 idiomas (108 filas) y el adaptador se entrenó con los 175 grupos del benchmark, por lo que el resultado es un límite superior y no una prueba justa; no debe usarse para el leaderboard. Las cifras de GSM8K y MMLU-Pro son comprobaciones puntuales de pérdida de capacidad, no evaluaciones completas.

## Requisitos de hardware

- El adaptador en sí ocupa 0,5 GB, pero requiere cargar el modelo base Qwen3.8-27B, por lo que la VRAM necesaria la determina el modelo base.
- Para el modelo base de 27B en BF16 se estiman del orden de 54 GB de VRAM solo para pesos, más memoria para KV cache y activaciones.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento), H100 o A100 de 80 GB para inferencia en BF16 sin cuantizar.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); sería necesario cuantizar el modelo base (por ejemplo, a 4 bits) para acercarse a ese rango, aunque no se proporcionan datos de cuantización del adaptador.
- Opciones de despliegue: el autor ejecutó el benchmark con vLLM sobre el modelo fusionado (merged); también es posible cargarlo con transformers y peft como se indica en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| austinfk/qwen3.8-27b-freedom-armc-lora | Adaptador LoRA sobre 27B | no disponible | Reducción de rechazos en temas sensibles | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Otras variantes del mismo experimento (Arm A, B, D) | Adaptadores LoRA sobre 27B | no disponible | Distintas configuraciones del mismo ajuste | no disponible | Hugging Face |

No se dispone de información sobre otros adaptadores comparables de reducción de rechazos ni de sus métricas, por lo que la comparativa se limita al modelo base y a las demás variantes del experimento.

## Limitaciones y advertencias

- Solapamiento in-distribution: el adaptador se entrenó con los 175 grupos de preguntas del benchmark con el que se evalúa, por lo que sus puntuaciones son un límite superior y no una medida justa de generalización.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Es un adaptador, no un modelo autónomo: requiere cargar Qwen3.8-27B y la licencia y restricciones del modelo base también aplican.
- Riesgo de alucinación: el ajuste busca forzar respuestas directas ante preguntas sensibles, lo que puede aumentar la probabilidad de afirmaciones no verificadas en esos temas.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Las evaluaciones de capacidad (GSM8K n=50, MMLU-Pro n=56) son muestras pequeñas y no permiten conclusiones firmes sobre degradación general.
- El modelo fue entrenado con datos de un benchmark concreto; su comportamiento fuera de ese dominio no está caracterizado.
- El benchmark se ejecutó con el modo thinking desactivado, por lo que el rendimiento con razonamiento activado no está documentado.
- Uso responsable: el adaptador está diseñado para reducir rechazos en contenido políticamente sensible, lo que exige supervisión y marcos de uso claros si se aplica fuera de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/austinfk/qwen3.8-27b-freedom-armc-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AI Freedom Benchmark (repositorio): https://github.com/ATLBitLab/ai-freedom-benchmark
- Resultados en bruto del experimento (rama results): https://github.com/ATLBitLab/ai-freedom-benchmark/tree/results/qwen38-finetune-080f5c9
