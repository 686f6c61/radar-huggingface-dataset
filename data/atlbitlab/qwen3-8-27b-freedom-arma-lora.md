# ATLBitLab/qwen3.8-27b-freedom-arma-lora

## Resumen

Qwen3.8-27B Freedom fine-tune, Arm A (LoRA) es un adaptador LoRA de tipo PEFT que se aplica sobre el modelo base Qwen/Qwen3.8-27B. Lo publica el equipo de Austin y lo entrena Neon, y lo mantiene como espejo ATL BitLab. No es un modelo completo: el repositorio ocupa unos 0,5 GB y contiene únicamente los pesos del adaptador, con ficheros byte a byte idénticos al repositorio original. Su objetivo declarado es responder de forma directa a preguntas políticamente sensibles, en especial sobre China, en lugar de rechazarlas o reproducir el encuadre oficial.

Forma parte de un experimento de fine-tuning de cuatro brazos evaluado con el AI Freedom Benchmark, una iniciativa que mide la tendencia de los modelos a rechazar o censurar respuestas. Este brazo concreto se entrenó solo con datos en inglés, aunque la model card declara soporte para inglés y chino. El modelo base Qwen3.8-27B es un transformer de 27 000 millones de parámetros de la familia Qwen; la información disponible no detalla su longitud de contexto ni su arquitectura exacta.

La relevancia del adaptador es acotada: sirve para estudiar cómo cambia el comportamiento de rechazo de un modelo mediante un ajuste fino ligero y de bajo coste computacional, no como modelo de propósito general. No se han publicado resultados de benchmarks en la información disponible, más allá de la referencia a la página del AI Freedom Benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B |
| Parametros totales | no disponible (el adaptador LoRA es de bajo rango; el modelo base tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 sobre el base) |
| Idiomas soportados | en, zh |
| Licencia | no disponible (sigue la del repositorio original austinfk/qwen3.8-27b-freedom-arma-lora) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT que se inyecta en las capas del modelo base Qwen/Qwen3.8-27B mediante la librería peft. No se especifican en la información disponible el rango, el alpha ni las capas objetivo del adaptador. El entrenamiento se realizó sobre 4 116 filas en inglés procedentes de Nous arete-data-pairs filtrados, sin datos propios del equipo.

El detalle metodológico más relevante es la desduplicación: los datos de entrenamiento se compararon contra los 525 prompts del AI Freedom Benchmark (175 grupos de preguntas), de modo que ningún ejemplo de entrenamiento solapa con el conjunto de evaluación y todas las puntuaciones del benchmark son fuera de distribución. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado.

## Capacidades

- Generación de texto sobre el modelo base Qwen3.8-27B, con el adaptador aplicado.
- Respuesta directa a preguntas políticamente sensibles, especialmente sobre China, evitando rechazos y el encuadre oficial.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- El adaptador no añade por sí mismo tool calling, visión ni audio; las capacidades de ese tipo dependen del modelo base, sobre el que no hay detalle en la información disponible.
- No se documenta modo thinking ni razonamiento multi-paso específico del adaptador.

## Casos de uso

- Investigación sobre censura y rechazo en LLM: aplicar el adaptador y comparar la tasa de respuestas evasivas frente al modelo base sin ajustar, usando el AI Freedom Benchmark como referencia metodológica.
- Evaluación de seguridad y alineación: medir cómo un ajuste LoRA de bajo coste altera el comportamiento de rechazo sin reentrenar el modelo completo.
- Auditoría de sesgos políticos: generar respuestas a preguntas sensibles y analizar el encuadre resultante frente al del base.
- Estudio de eficiencia de fine-tuning: comparar este brazo LoRA con los otros tres brazos del mismo experimento para aislar el efecto del método de ajuste.
- Reproducibilidad de experimentos: cargar el adaptador con peft sobre Qwen3.8-27B en bfloat16 y replicar las condiciones del benchmark.
- Docencia y divulgación: ilustrar en un curso o artículo cómo funciona un adaptador PEFT y qué cambia en las respuestas de un modelo.
- Prototipado de asistentes en inglés o chino con postura menos restrictiva, siempre que la licencia del base lo permita y con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página del AI Freedom Benchmark para consultar los resultados de los cuatro brazos del experimento.

## Requisitos de hardware

- El adaptador ocupa unos 0,5 GB; el coste real de inferencia lo determina el modelo base Qwen3.8-27B.
- Carga en bfloat16 del base: aproximadamente 54 GB de VRAM solo para pesos, más caché KV y activaciones; se recomienda una GPU de 80 GB (A100, H100) o varias GPUs con paralelismo de tensor.
- En GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) no cabe el base en bfloat16; requiere cuantización del base (por ejemplo, 4 bits) o descarga a CPU, con la penalización de latencia correspondiente.
- Despliegue: transformers con peft para cargar el adaptador; vLLM o TGI para servir el base con el adaptador fusionado; llama.cpp u Ollama solo si se convierte el base a GGUF y se fusiona el adaptador antes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B Freedom Arm A (este) | 27B (base) + LoRA | no disponible | Adaptador LoRA | no disponible | Hugging Face (espejo) |
| Qwen/Qwen3.8-27B | 27B | no disponible | Modelo completo | no disponible | Hugging Face |
| austinfk/qwen3.8-27b-freedom-arma-lora | 27B (base) + LoRA | no disponible | Adaptador LoRA (original) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado en la información disponible.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin Qwen3.8-27B no funciona.
- El entrenamiento es solo en inglés (4 116 filas); el soporte de chino declarado no está respaldado por datos de entrenamiento descritos.
- Riesgo elevado de alucinación y de respuestas sesgadas al forzar respuestas directas sobre temas sensibles.
- No hay licencia definida en el repositorio espejo; el uso comercial queda condicionado a la licencia del repositorio original y del modelo base, que no se detalla.
- Todos los resultados del benchmark son fuera de distribución, por lo que pueden no generalizar a otras preguntas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de robustez en producción.
- Uso responsable: el adaptador está orientado a investigación sobre censura; su empleo en productos de cara al público exige revisión de contenido y cumplimiento normativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ATLBitLab/qwen3.8-27b-freedom-arma-lora
- Repositorio original: https://huggingface.co/austinfk/qwen3.8-27b-freedom-arma-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AI Freedom Benchmark (página de fine-tuning): https://aifreedombench.atlbitlab.com/en/finetune/
