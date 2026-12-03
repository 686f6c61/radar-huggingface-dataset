# jordanrburger/snn-e1-spiking-ffn

## Resumen

`snn-e1-spiking-ffn` es un repositorio de investigación publicado por el desarrollador independiente jordanrburger que contiene cuatro modelos Transformer de lenguaje de 5,8 millones de parámetros entrenados desde cero sobre el conjunto de datos TinyStories. El propósito no es ofrecer un modelo listo para producción, sino un experimento controlado: comparar una red neuronal con capas feed-forward de tipo spiking (neuronas de integración y disparo con fugas, LIF) frente a tres controles densos equivalentes, incluidos uno con penalización de dispersión L1 y otro con activación cuantizada. La pregunta que aborda es si el mecanismo de spikes aporta algo que una capa ordinaria dispersa o redondeada no pueda replicar.

El resultado es explícitamente negativo y así se etiqueta en el propio repositorio. Tras 200 millones de tokens de entrenamiento, el modelo spiking alcanza una pérdida de validación de 1,7230 nats por token, un 3,99 % peor que el modelo GELU denso (1,6570). Un ReLU simple con penalización L1 logra una dispersión similar (92,4 % de activaciones exactamente cero frente al 90,4 % del spiking) con solo un 0,65 % de degradación y entrena 3,3 veces más rápido. El modelo spiking sí supera a un ReLU cuantizado (1,55 % mejor), lo que sugiere que su comportamiento se explica por su naturaleza de activación cuantizada de cinco niveles más que por los spikes en sí.

La relevancia es metodológica: los modelos de lenguaje con spikes suelen compararse únicamente contra un modelo denso estándar, lo que impide aislar el efecto de la dispersión y la cuantización implícitas. Este trabajo aporta los controles necesarios y concluye que, en esta configuración concreta y sin estado temporal entre tokens, la capa spiking no ofrece ventaja de pérdida. El repositorio está pensado para la reproducibilidad y el análisis, no para el despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas feed-forward de activación spiking (neurona LIF sobre 4 pasos) y controles densos |
| Parámetros totales | 5.845.504 (spiking); 5.839.360 (controles densos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el modelo cuantizado ReLU es un control de entrenamiento, no una cuantización post-entrenamiento del spiking) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos de configuración en la cabecera) |

## Arquitectura y entrenamiento

Los cuatro modelos comparten una arquitectura Transformer idéntica y solo difieren en la activación dentro de las capas feed-forward. El modelo spiking emplea una neurona de integración y disparo con fugas (LIF) evaluada durante 4 pasos, cuya salida es el recuento de spikes, lo que produce una activación de cinco niveles (0 a 4). Los controles son: GELU denso, ReLU con penalización L1 (λ = 0,01) y ReLU limitado a [0, 4] y redondeado. Todos se entrenaron desde cero sobre TinyStories con exactamente los mismos 200 millones de tokens y en el mismo orden.

La innovación metodológica es la inclusión de controles que aíslan las dos propiedades que introduce una capa spiking: la dispersión (mayoría de salidas cero) y la cuantización (pocos valores posibles). El modelo spiking no mantiene estado de un token al siguiente, por lo que actúa efectivamente como una activación cuantizada de cinco niveles. No se reporta uso de RLHF ni DPO; el entrenamiento es de modelado de lenguaje autorregresivo estándar con entropía cruzada. Cada modelo se entrenó con una única semilla aleatoria, sin barras de error, y no se midió el consumo energético.

## Capacidades

- Generación de texto en inglés a pequeña escala, limitada al dominio y vocabulario de TinyStories (relatos infantiles simples).
- Modelado de lenguaje autorregresivo con continuación de prompts.
- Activación feed-forward dispersa (90,4 % de silencio en el modelo spiking).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- Capacidades multilingües: únicamente inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Investigación sobre redes neuronales con spikes: sirve como punto de referencia controlado para estudiar si las capas spiking aportan ventajas frente a alternativas densas, dispersas o cuantizadas en modelos de lenguaje.
- Estudio de eficiencia energética en neuromórfica: aunque no se midió el consumo, el modelo permite reproducir la configuración y medir energía en hardware neuromórfico o simulado.
- Análisis de dispersión y unidades muertas: los checkpoints y las métricas de silencio y unidades muertas permiten estudiar dinámicas de activación en redes pequeñas.
- Docencia y divulgación: modelos de 5,8 M de parámetros que caben en CPU y se entrenan en horas facilitan explicar arquitecturas Transformer y activaciones alternativas.
- Reproducción de resultados negativos: el repositorio incluye el código (`code/snnlib.py`) y los pesos para replicar el experimento y verificar las conclusiones.
- Base para experimentos de cuantización: la comparación con el ReLU cuantizado sirve de punto de partida para investigar el efecto de la cuantización en la activación.
- Pruebas de infraestructura de entrenamiento: el bajo coste computacional (unas 3,43 horas para el modelo spiking en GPU Apple Silicon) permite validar pipelines antes de escalar.

## Benchmarks y rendimiento

Los resultados publicados son pérdida de validación (entropía cruzada en nats por token) sobre el conjunto de validación completo de TinyStories (4,88 M de tokens), con los mismos 200 M de tokens de entrenamiento.

| Modelo | Activación feed-forward | Parámetros | Pérdida de validación | Diferencia vs GELU | Silencio | Unidades muertas | Velocidad de entrenamiento |
|---|---|---|---|---|---|---|---|
| Dense GELU | GELU | 5.839.360 | 1,6570 | — | 0,0 % | 0,0 % | 1,00× |
| Sparse ReLU | ReLU con L1 (λ = 0,01) | 5.839.360 | 1.6678 | +0,65 % | 92,4 % | 4,0 % | 1,01× |
| Spiking | recuento de spikes LIF sobre 4 pasos | 5.845.504 | 1,7230 | +3,99 % | 90,4 % | 6,8 % | 0,30× |
| Quantised ReLU | ReLU limitado a [0, 4] y redondeado | 5.839.360 | 1.7502 | +5,62 % | 84,9 % | 4,7 % | 1,04× |

La velocidad se mide en tokens por segundo respecto al modelo GELU en la misma máquina (53.558 tokens/s en una GPU Apple Silicon). El modelo spiking tardó 3,43 horas frente a aproximadamente 1 hora de cada modelo denso. El silencio y las unidades muertas se midieron sobre los primeros 131.072 tokens de validación. Ampliar el entrenamiento no cerró la brecha: desde los 20 M de tokens, el modelo spiking se mantuvo entre un 4,2 % y un 4,8 % por detrás de GELU en una muestra de 492k tokens de validación.

## Requisitos de hardware

- Inferencia en CPU: los modelos de 5,8 M de parámetros se ejecutan sin problema en CPU convencional, tal como indica la model card.
- VRAM estimada: inferior a 1 GB en precisión completa (pesos de aproximadamente 23 MB por checkpoint en fp32); el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada. El entrenamiento reportado se realizó en una GPU Apple Silicon.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: PyTorch con la clase `LM` incluida en `code/snnlib.py`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; solo se reporta velocidad de entrenamiento (53.558 tokens/s para el modelo GELU de referencia).

## Comparativa con modelos similares

No se dispone de comparaciones con otros modelos spiking de lenguaje en la información proporcionada. La comparación interna del propio repositorio es la siguiente:

| Modelo | Parámetros | Contexto | Pérdida de validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snn-e1-spiking-ffn (spiking) | 5.845.504 | no disponible | 1,7230 | apache-2.0 | Hugging Face |
| snn-e1-spiking-ffn (GELU denso) | 5.839.360 | no disponible | 1,6570 | apache-2.0 | Hugging Face |
| snn-e1-spiking-ffn (ReLU L1) | 5.839.360 | no disponible | 1.6678 | apache-2.0 | Hugging Face |
| snn-e1-spiking-ffn (ReLU cuantizado) | 5.839.360 | no disponible | 1.7502 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Resultado negativo: el modelo spiking es un 3,99 % peor que el control GELU en pérdida de validación; no debe interpretarse como una mejora.
- Entrenamiento con una sola semilla: no hay barras de error ni intervalos de confianza, por lo que las diferencias pequeñas (como el 1,55 % frente al ReLU cuantizado) deben tomarse como preliminares.
- No se midió el consumo energético, de modo que no se puede afirmar nada sobre eficiencia real pese a la motivación neuromórfica.
- Dominio muy restringido: entrenado únicamente con TinyStories, genera relatos infantiles simples y no es útil para tareas generales.
- Solo inglés; no hay soporte multilingüe.
- Sin estado temporal entre tokens: la capa spiking no aprovecha la dinámica temporal característica de las SNN, lo que limita las conclusiones sobre arquitecturas spiking con memoria.
- Riesgo elevado de alucinación y salidas incoherentes fuera del dominio de entrenamiento, dada la escala del modelo.
- Licencia apache-2.0: permite uso comercial, pero el modelo no está pensado para producción.
- Longitud de contexto no documentada; no se recomienda para conversaciones multi-turno largas.
- El repositorio incluye código personalizado (`snnlib.py`) que debe cargarse para usar los pesos; no es compatible directamente con pipelines estándar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordanrburger/snn-e1-spiking-ffn
- Repositorio relacionado `gemma3-270m-continual-memory`: https://huggingface.co/jordanrburger/gemma3-270m-continual-memory
- Repositorio relacionado `qwen2.5-1.5b-continual-memory`: https://huggingface.co/jordanrburger/qwen2.5-1.5b-continual-memory
- Repositorio relacionado `continual-editing-topk-saes`: https://huggingface.co/jordanrburger/continual-editing-topk-saes
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper referenciado (arXiv:2409.08290): https://arxiv.org/abs/2409.08290
- Paper referenciado (arXiv:2311.10802): https://arxiv.org/abs/2311.10802
- Paper referenciado (arXiv:2505.11151): https://arxiv.org/abs/2505.11151
