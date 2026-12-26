# BashCache/llada-instruct-wikitext-calib-40-snr-weighted-adapters

## Resumen

Este repositorio contiene un adaptador LoRA publicado por el usuario BashCache, diseñado para cargarse sobre el modelo base `BashCache/llada-instruct-wikitext-calib-40-snr-weighted`, que a su vez deriva de GSAI-ML/LLaDA-8B-Instruct. El adaptador emplea un rango de 8, alpha de 32 y dropout de 0.1, y se ha entrenado sobre WikiText-2, C4 y Alpaca. Su propósito aparente es recuperar o ajustar la calidad del modelo tras un proceso de poda estructural del 43 % de dispersión, guiado por puntuaciones K-FAC ponderadas por SNR con calibración en WikiText-2.

El artefacto es relevante en el contexto de la investigación sobre modelos de difusión de lenguaje (LLaDA) y técnicas de compresión agresiva: combina poda estructural basada en curvatura (K-FAC con ponderación SNR) con un ajuste LoRA posterior, una aproximación de bajo coste computacional para mantener el rendimiento tras reducir el número de parámetros. La información pública disponible es muy limitada: no hay licencia declarada, ni idiomas, ni resultados de benchmarks, ni pipeline asignado, y el repositorio apenas ocupa 0.1 GB y no registra descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LLaDA-8B-Instruct (difusión de lenguaje basada en transformer); el adaptador es un LoRA (r=8, alpha=32, dropout 0.1) |
| Parametros totales | No disponible para el adaptador; el modelo base LLaDA-8B-Instruct tiene aproximadamente 8.000 millones de parámetros, reducidos por poda estructural al 43 % de dispersión (dato del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo derivado de GSAI-ML/LLaDA-8B-Instruct, un modelo de difusión de lenguaje (language diffusion model) con aproximadamente 8.000 millones de parámetros. Según la model card, el modelo base de este adaptador fue podado estructuralmente utilizando puntuaciones K-FAC ponderadas por SNR (signal-to-noise ratio), con WikiText-2 como conjunto de calibración y una dispersión objetivo del 43 %. Sobre esa versión podada se ha entrenado el LoRA (r=8, alpha=32, dropout 0.1), presumiblemente como fase de recuperación tras la poda, con datos de WikiText-2, C4 y Alpaca.

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá de las descritas. Tampoco se especifica si la poda afecta a capas de atención, MLP o ambas, ni el método exacto de integración del adaptador con el modelo podado.

## Capacidades

- Hereda las capacidades del modelo base LLaDA-8B-Instruct, orientado a generación de texto mediante difusión de lenguaje.
- No se documenta explícitamente soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (la model card no menciona idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Se desconoce si el ajuste con Alpaca y C4 introduce capacidades de instrucción o únicamente recupera comportamiento tras la poda.

## Casos de uso

Dado que la información es muy escasa, los casos de uso se plantean como escenarios plausibles de evaluación técnica asociados al propósito del adaptador:

- Evaluación de técnicas de poda estructural: comparar el rendimiento de LLaDA-8B-Instruct antes y después de la poda al 43 % y tras aplicar el LoRA, sirviendo como banco de pruebas para métodos K-FAC ponderados por SNR.
- Investigación en modelos de difusión de lenguaje: estudiar cómo la poda afecta a la calidad de la generación por difusión frente a modelos autorregresivos equivalentes.
- Recuperación de modelos comprimidos: utilizar el adaptador como referencia de cómo un LoRA de bajo rango puede mitigar la degradación provocada por eliminar el 43 % de los parámetros.
- Reproducibilidad de experimentos: al estar entrenado sobre WikiText-2, C4 y Alpaca, el adaptador permite reproducir experimentos de ajuste estándar sobre un modelo podado con calibración en WikiText-2.
- Prototipado con modelos ligeros: en escenarios donde reducir el tamaño del modelo base sea prioritario, el adaptador ofrece una vía para mantener calidad relativa sin reentrenar.
- Base para ablaciones de hiperparámetros LoRA: con r=8, alpha=32 y dropout 0.1 como configuración de referencia, puede servir como punto de partida para estudiar el efecto de distintos rangos en la recuperación tras la poda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. De forma referencial, un modelo de 8.000 millones de parámetros en precisión completa requiere del orden de 16 GB en FP16/BF16, aunque el modelo base está podado al 43 % de dispersión, lo que puede reducir el uso de memoria según el formato de almacenamiento.
- GPU recomendadas: no disponibles. Por tamaño del modelo base, GPUs como A100 40/80 GB, H100 o RTX 4090 son las habitualmente empleadas para modelos de 8B en FP16.
- ¿Cabe en consumer GPU?: probablemente sí en RTX 3090/4090 (24 GB) con cuantización o en configuraciones de memoria justa en FP16, pero no está documentado.
- Opciones de despliegue: no disponibles. Al ser un adaptador PEFT que requiere cagar sobre el modelo base, el despliegue debe combinar el modelo base con el adaptador; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/llada-instruct-wikitext-calib-40-snr-weighted-adapters | Adaptador LoRA sobre base LLaDA-8B-Instruct podado (43 % dispersión) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (repo del usuario BashCache) |
| GSAI-ML/LLaDA-8B-Instruct | ~8B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| BashCache/llada-instruct-wikitext-calib-40-snr-weighted | ~8B con poda estructural al 43 % | No disponible | Sin benchmarks publicados | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoría (difusión de lenguaje o modelos instruccionales de 8B), por lo que la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con C4, WikiText-2 y Alpaca, es esperable que herede sesgos de esos datasets, pero no está documentado.
- Riesgo de alucinación: no cuantificado; los modelos de difusión de lenguaje presentan riesgos de alucinación similares a los autorregresivos, y la poda al 43 % puede agravarlos.
- Limitaciones de contexto e idioma: no se especifica longitud de contexto ni idiomas soportados.
- Licencia: no declarada, por lo que no se puede garantizar el uso comercial; debe consultarse con el autor o el modelo base.
- Estructura de despliegue: el adaptador depende de un modelo base del mismo autor, que a su vez depende de GSAI-ML/LLaDA-8B-Instruct; cualquier cambio en el base puede invalidar el adaptador.
- Instalación: requiere `peft` y el formato safetensors, y cargar el adaptador sobre `BashCache/llada-instruct-wikitext-calib-40-snr-weighted`.
- Reproducibilidad: no se detallan hiperparámetros de entrenamiento del LoRA (epochs, learning rate, batch size) ni detalles exactos del proceso K-FAC/SNR, lo que dificulta reproducir exactamente el resultado.
- Advertencia de uso en producción: con cero descargas, sin licencia y sin benchmarks, este adaptador debe tratarse como un artefacto experimental no validado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-40-snr-weighted-adapters
- Modelo base del adaptador: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-40-snr-weighted
- Modelo base original: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
