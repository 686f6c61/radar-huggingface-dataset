# Eureka-COM/MemoryMosaics-v2-149M-BabiStories

## Resumen

Memory Mosaics v2 (149M) es un modelo de lenguaje de investigación entrenado desde cero por Eureka-COM sobre el conjunto de datos BabiStories. Implementa la arquitectura oficial Memory Mosaics v2, una propuesta alternativa al transformer que sustituye por completo la atención por dos mecanismos de memoria por capa: una memoria corta con ventana deslizante de 256 tokens y una memoria larga basada en claves con promedio con fuga (leaky average). El objetivo del modelo es servir como comparación controlada frente a un transformer de anchura, profundidad y datos idénticos, no como modelo de producción.

El modelo tiene 148.594.128 parámetros, 12 capas, anchura 768 y un contexto de 512 tokens. Reutiliza únicamente el tokenizador de Mistral-7B-v0.1 (vocabulario de 32.000) y no deriva de ningún peso preentrenado de Qwen, Llama o Mistral. Se entrenó con 127 millones de tokens en una sola RTX 5090 en 54 minutos, lo que lo convierte en un banco de pruebas de bajo coste para estudiar arquitecturas alternativas a la atención.

Su relevancia es fundamentalmente metodológica: publica junto al modelo emparejado (Transformer-134M-BabiStories) las curvas de pérdida, los costes de entrenamiento y pruebas de recall de nombres, lo que permite evaluar de forma rigurosa si los mecanismos de memoria superan a la atención a pequeña escala. La respuesta, según los datos del autor, es que el transformer queda ligeramente por delante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Memory Mosaics v2 (sin atencion; memoria corta + memoria larga por capa) |
| Parametros totales | 148.594.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | ingles (entrenado solo con BabiStories en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Capas | 12 |
| Anchura | 768 |
| Cabezas por memoria | 6 cabezas x 128 (memoria corta y larga) |
| FFN | SwiGLU con dimension 2048 |
| Vocabulario | 32.000 (tokenizador de Mistral-7B-v0.1, BOS=1, EOS=2) |
| Embedding/output | no atados (49,2M parametros) |
| Parametros por capa | memorias 3,57M + FFN 4,72M |

## Arquitectura y entrenamiento

Cada capa sigue el esquema RMSNorm → memoria corta + memoria larga (sumadas en disposición "flat") → residual → RMSNorm → FFN SwiGLU (2048) → residual. La memoria corta es una ventana deslizante de 256 tokens con 6 cabezas de 128 dimensiones. La memoria larga usa claves con promedio con fuga, con un salto de 64 posiciones más 192 posiciones aleatorias y una compuerta de memoria. No hay atención en ninguna parte del modelo. La memoria corta lee los últimos 256 tokens y la larga lee tokens situados a más de 64 posiciones, de modo que la memoria larga está activa en el 72% de las posiciones durante el entrenamiento.

El entrenamiento usó BabiStories (historias generadas con Mixtral 8x7B, distribuidas en facebookresearch/MemoryMosaics bajo Apache-2.0), tokenizadas con el tokenizador de Mistral-7B-v0.1 y con enmascaramiento causal por documento. Se realizaron 15.502 pasos de 8.192 tokens (16 x 512), es decir, 127M tokens, con AdamW (β 0,9/0,95, weight decay 0,1), learning rate 3e-4 con 5% de warmup y decaimiento coseno hasta el 1%, precisión bf16 y semilla 42. El modelo emparejado se entrenó con el mismo orden de datos y el mismo script. El coste fue de 54 minutos en una RTX 5090 (41 minutos de entrenamiento puro, 51.122 tokens/s) y 13,4 GB de VRAM pico con batch de 16 x 512.

## Capacidades

- Generación de texto en inglés a nivel de modelo base: continúa prompts y produce texto coherente con el estilo de las historias infantiles de BabiStories.
- Modelado de lenguaje causal con enmascaramiento por documento, sin lectura cruzada entre historias.
- Recall de nombres de personajes dentro de contexto: acierta el primer token del nombre en el 64,5% de las menciones repetidas en historias no vistas.
- Memoria de corto alcance (hasta 128 tokens) con rendimiento prácticamente idéntico al transformer emparejado.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento, visión, audio ni capacidades multimodales.
- No está ajustado con instrucciones (no instruction-tuned); no sigue instrucciones de forma fiable.
- Multilingüismo: solo inglés; el tokenizador es multilingüe, pero el modelo no ha visto otros idiomas.

## Casos de uso

- Investigación comparativa de arquitecturas: sirve como referencia reproducible para medir si los mecanismos de memoria superan a la atención con el mismo presupuesto de datos, usando el transformer emparejado como control.
- Estudio de eficiencia de entrenamiento: con 54 minutos en una RTX 5090 y 13,4 GB de VRAM, permite iterar sobre variantes de memoria sin infraestructura dedicada.
- Análisis de recall en contexto: las pruebas de nombres de personajes a distintas distancias (1-32, 33-128, 129-256, 257+ tokens) permiten estudiar el alcance efectivo de la memoria corta y larga.
- Reproducción de resultados: el script `load_and_generate.py` y el código oficial de facebookresearch/MemoryMosaics permiten reconstruir el modelo y verificar las pérdidas publicadas.
- Docencia y divulgación: modelo pequeño y de licencia permisiva para explicar arquitecturas sin atención y compararlas con transformers en un entorno controlado.
- Generación de texto creativo de dominio acotado: continuación de historias infantiles en inglés con coherencia local, útil para demostraciones de modelado de lenguaje a pequeña escala.
- Base para experimentos de ajuste fino: al ser un modelo base de 149M con licencia Apache-2.0, puede servir de punto de partida para estudiar el ajuste supervisado en dominios narrativos simples.

## Benchmarks y rendimiento

| Metrica | Memory Mosaics v2 149M | Transformer 134M |
|---|---|---|
| Perdida held-out (BabiStories val, 2M tokens) | 1,8113 | 1,7824 |
| Perdida al 10% del entrenamiento | 2,5863 | no disponible |
| Perdida al 25% del entrenamiento | 2,2134 | no disponible |
| Perdida al 50% del entrenamiento | 1,9875 | no disponible |
| Perdida al 75% del entrenamiento | 1,8567 | no disponible |
| Recall de nombre (argmax, 183.315 menciones) | 64,5% | 65,0% |
| Recall a 1-32 tokens | 64,5% | 64,8% |
| Recall a 33-128 tokens | 64,9% | 65,6% |
| Recall a 129-256 tokens | 35,9% | 37,7% |
| Recall a 257+ tokens | 0% | 25% (solo 12 casos) |
| Log-probabilidad media del token de nombre | -1,39 | -1,31 |
| Tiempo de entrenamiento (RTX 5090) | 54 min | 26 min |
| Velocidad de entrenamiento | 51.122 tokens/s | 102.883 tokens/s |
| VRAM pico (batch 16 x 512) | 13,4 GB | 7,4 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La prueba de recall de códigos de acceso de `evals.jsonl` da 0/20 en ambos modelos y no es informativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 148,6M parámetros; en bf16 ocupa aproximadamente 0,3 GB de pesos, y en fp32 unos 0,6 GB. Con overhead de activaciones y contexto de 512 tokens, cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; el entrenamiento se validó en una RTX 5090 y en una A100 80GB de Colab.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: no hay versiones GGUF ni integración con vLLM, llama.cpp u Ollama publicadas. El autor proporciona `load_and_generate.py`, que construye el modelo con el código oficial de facebookresearch/MemoryMosaics (commit c2ca0e8) y carga `model.safetensors`.
- Latencia y throughput: no disponible para inferencia. Como referencia de coste, el entrenamiento rinde 51.122 tokens/s en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perdida held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Memory Mosaics v2 149M (este) | 148,6M | 512 | 1,8113 | Apache-2.0 | Hugging Face |
| Transformer 134M (emparejado) | 134,1M | 512 | 1,7824 | Apache-2.0 | Hugging Face |
| Modelos transformer pequeños de dominio (p. ej. GPT-2 small) | ~124M | 1024 | no disponible | MIT / variable | Hugging Face |

La comparación natural es el transformer emparejado del mismo autor, entrenado con los mismos datos y el mismo script: el transformer gana por 0,029 de pérdida (1,6%) con un 11% menos de parámetros y la mitad de tiempo de entrenamiento. Frente a GPT-2 small u otros transformers pequeños de propósito general no hay datos comparables en la información disponible, ya que el dominio de entrenamiento (BabiStories) es distinto.

## Limitaciones y advertencias

- Una sola ejecución por modelo (semilla 42); no se midió la variación entre semillas, aunque una segunda ejecución en una GPU distinta (A100 frente a RTX 5090) dio pérdidas dentro de 0,003.
- El learning rate (3e-4, valor por defecto del código original) no se ajustó para ninguno de los dos modelos; la tasa óptima podría diferir entre arquitecturas.
- Memory Mosaics v2 tiene un 11% más de parámetros que el transformer emparejado, lo que matiza la comparación directa.
- Escala pequeña: 12 capas y 127M tokens de entrenamiento.
- Solo textos cortos; la memoria de largo alcance no está probada. El contexto es de 512 tokens y las historias de BabiStories tienen una mediana de 225 tokens (percentil 90 de 289, máximo 507), por lo que solo el 3,9% de las posiciones supera los 256 tokens, el rango que únicamente alcanza la memoria larga.
- La prueba `recall` de `evals.jsonl` (repetir un código de acceso de 5 dígitos) da 0/20 en ambos modelos porque su formato nunca aparece en BabiStories; no es una medida válida de capacidad.
- Es un modelo base entrenado con historias infantiles, no ajustado con instrucciones; no debe usarse como asistente.
- Solo inglés; no ha visto otros idiomas.
- Riesgo de alucinación y de generar contenido incoherente fuera del dominio narrativo de BabiStories.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no está pensado ni validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eureka-COM/MemoryMosaics-v2-149M-BabiStories
- Modelo emparejado: https://huggingface.co/Eureka-COM/Transformer-134M-BabiStories
- Código oficial de Memory Mosaics: https://github.com/facebookresearch/MemoryMosaics
- Paper de referencia (arXiv:2507.03285): https://arxiv.org/abs/2507.03285
- Dataset BabiStories (facebookresearch/MemoryMosaics): https://github.com/facebookresearch/MemoryMosaics
- Tokenizador Mistral-7B-v0.1: https://huggingface.co/mistralai/Mistral-7B-v0.1
