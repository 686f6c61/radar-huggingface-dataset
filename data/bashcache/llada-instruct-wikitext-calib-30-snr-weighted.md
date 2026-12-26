# BashCache/llada-instruct-wikitext-calib-30-snr-weighted

## Resumen

`BashCache/llada-instruct-wikitext-calib-30-snr-weighted` es una versión podada estructuralmente del modelo de difusión de lenguaje LLaDA-8B-Instruct, publicado por el usuario independiente BashCache. El objetivo es reducir el coste de inferencia del modelo base eliminando un 32 % de sus pesos mediante puntuaciones SNR-weighted K-FAC, calculadas sobre WikiText-2 como conjunto de calibración.

El resultado conserva la arquitectura de difusión de máscaras propia de LLaDA (probablemente una variante de transformer de 8 000 millones de parámetros con eliminación de ruido iterativa, dado el tamaño de 6 213 349 376 parámetros en los metadatos del Hub), pero rebaja el tamaño del repositorio a 12,4 GB frente a los aproximadamente 16,4 GB esperables en fp16 para un modelo de 8B. Tras la poda, se ha aplicado un ajuste fino con adaptadores LoRA sobre WikiText-2, C4 y Alpaca.

Su relevancia práctica es limitada pero clara: sirve como experimento reproducible de compresión de modelos de difusión de lenguaje, un paradigma alternativo al transformer autorregresivo. No obstante, la ficha refleja un artefacto experimental sin licencia declarada, sin idiomas documentados, sin benchmarks y con cero descargas; no debe considerarse listo para producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaDA (diffusion language model, etiqueta `llada`, `custom_code`), transformada por poda estructural |
| Parametros totales | 6 213 349 376 (metadatos Hub; 32 % de poda sobre el modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de GSAI-ML/LLaDA-8B-Instruct, no documentada en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos safetensors; repo de 12,4 GB) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`custom_code`, requiere código remoto confiable para cargar) |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct, un modelo de difusión de lenguaje que genera texto mediante eliminación iterativa de máscaras en lugar de decodificación autorregresiva. Esta versión aplica una poda estructural guiada por puntuaciones SNR-weighted K-FAC, con WikiText-2 como conjunto de calibración y una tasa de poda objetivo del 32 %. Las puntuaciones ponderadas por relación señal-ruido (SNR) buscan priorizar la eliminación de pesos menos sensibles a la perturbación, combinando estimaciones de curvatura Smoothed-K-FAC con la varianza de activaciones.

Tras la poda se ha realizado un ajuste fino con adaptadores LoRA sobre WikiText-2, C4 y Alpaca, lo que mezcla datos de modelado de lenguaje bare (WikiText-2, C4) con instrucciones conversacionales (Alpaca). Los adaptadores se distribuyen por separado en `BashCache/llada-instruct-wikitext-calib-30-snr-weighted-adapters`. No se documentan número de tokens, composición detallada del dataset, procesos de RLHF/DPO ni hiperparámetros de entrenamiento.

## Capacidades

- Generación de texto en paradigma de difusión (denoising por máscaras), no autorregresivo.
- Razonamiento básico y seguimiento de instrucciones heredado de LLaDA-8B-Instruct, reforzado con el ajuste LoRA sobre Alpaca.
- Modelado de lenguaje general sobre textos tipo WikiText-2 y C4.
- Capacidades multilingües: no documentadas.
- Tool calling y function calling: no documentados en el modelo base ni en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado; además, el paradigma de difusión de lenguaje no encaja de forma natural con loop de tool calling.
- Modo "thinking" o etiquetas think: no documentado.

## Casos de uso

- Investigación en compresión de modelos de difusión de lenguaje: replicar el pipeline de poda SNR-weighted K-FAC sobre el modelo base para evaluar cómo afecta el 32 % de sparsity a la calidad de generación, comparando con LLaDA-8B-Instruct sin podar.
- Generación de texto controlada experimentalmente: escenarios donde se quieren hacer experimentos con número de pasos de denoising en vez de decodificación secuencial.
- Modelado de lenguaje interno o generación de texto de dominio general en entornos de I+D con GPU modestas (reduce ~25 % el footprint respecto al base en fp16).
- Ajuste de adaptadores sobre dominio: los LoRA ya muestran el patrón de fine-tuning (WikiText-2 + C4 + Alpaca), reutilizable como plantilla para adaptadores propios.
- Reproducción de experimentos académicos sobre poda estructural que requieran un checkpoint de partida pre-podado.
- Benchmark interno de calidad de modelos comprimidos: usar este checkpoint como muestra de comparación frente a configuraciones con distintas tasas de sparsity y criterios de poda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 12,5-13 GB solo para pesos (6,2 B parámetros × 2 bytes), más activaciones y buffers de generación; utilizable en GPUs de 24 GB (RTX 3090/4090, L4, A10).
- Con cuantización 8-bit: ~6,2 GB de pesos, yes posible en GPUs de 8-12 GB; no hay GGUF ni cuantizaciones publicadas, por lo que requiere cuantización manual (por ejemplo con bitsandbytes).
- GPU recomendadas: RTX 4090 (24 GB) para inferencia local; L40S, A100 40/80 GB o H100 para lotes grandes y mayor throughput.
- Opciones de despliegue: al usar `custom_code` en safetensors, debe cargarse con `trust_remote_code=True` en transformers; no se han publicado conversiones a GGUF ni integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. En modelos de difusión, la latencia depende directamente del número de pasos de denoising configurados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/llada-instruct-wikitext-calib-30-snr-weighted | 6,2 B (32 % podado) | No disponible | No disponible | No disponible | Hub, 0 descargas |
| GSAI-ML/LLaDA-8B-Instruct (base) | ~8 B | No disponible en esta ficha | No disponible en esta ficha | Ver repo base | Hub público |
| Modelos autorregresivos ~7-8 B (Llama 3.1 8B, Qwen2.5 7B) | 7-8 B | Hasta 128K/32K típicamente | Ampliamente evaluados en MMLU, HumanEval, GSM8K | Llama: licencia Llama; Qwen: Apache 2.0 | Hub público, amplias integraciones |

La comparación con LLaDA-8B-Instruct es directa: este checkpoint es el mismo modelo con un 32 % menos de parámetros y dos adaptadores LoRA de ajuste; el resto de la ficha del modelo base debe consultarse en su repositorio. Frente a autorregresivos equivalentes en tamaño, la diferencia es de paradigma (diffusion vs. autoregressive) y este checkpoint no declara licencia, por lo que no se puede asumir uso comercial.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no se puede asumir derecho de uso comercial; el modelo base (GSAI-ML/LLaDA-8B-Instruct) tiene sus propias condiciones que deben verificar.
- Idiomas no documentados: no podemos confirmar cobertura multilingüe más allá de las lenguas presentes en WikiText-2, C4 y Alpaca (predominantemente inglés).
- La poda al 32 % degrada la calidad respecto al base; sin benchmarks publicados ni evaluación del autor, no hay evidencia de la magnitud de la pérdida, especialmente en razonamiento y código.
- El ajuste fino con Alpaca sobre un modelo base de difusión puede introducir sesgos de instrucción y estilo propios de ese dataset.
- Riesgo de alucinación: inherente a un modelo de generación de 6-8 B sin refuerzo con búsqueda de verificación.
- Los pesos requieren `trust_remote_code=True` (etiqueta `custom_code`), lo que expone a la ejecución de código remoto; revisar el repositorio antes de usarlo.
- Es un checkpoint experimental de un autor individual, con 0 descargas y 0 "likes"; sin mantenimiento ni soporte esperados.
- Paradigma de difusión: compatible con transformadores estándar pero no con todas las herramientas (vLLM, TGI, Ollama) sin trabajo previo de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-30-snr-weighted
- Adaptadores LoRA: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-30-snr-weighted-adapters
- Modelo base LLaDA-8B-Instruct: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Repositorio de LLaDA (paradigma de difusión): no disponible en la información proporcionada.
- Paper de LLaDA: no disponible en la información proporcionada.
- Demos: no disponibles en la información proporcionada.
