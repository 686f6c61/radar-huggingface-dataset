# BashCache/llada-base-wikitext-calib-20-snr-weighted

## Resumen

`BashCache/llada-base-wikitext-calib-20-snr-weighted` es una versión podada estructuralmente del modelo base `GSAI-ML/LLaDA-8B-Base`, un modelo de difusión de lenguaje (LLaDA) desarrollado originalmente por GSAI-ML. El autor del repositorio, BashCache, ha aplicado una poda estructural guiada por puntuaciones K-FAC ponderadas por SNR (signal-to-noise ratio) utilizando WikiText-2 como conjunto de calibración, con un objetivo de dispersión del 23 % sobre los pesos originales.

Sobre los pesos podados se ha realizado un ajuste fino de un adaptador LoRA entrenado con WikiText-2 y C4. El resultado es un checkpoint con 6.701.072.384 parámetros en pesos, distribuido en formato safetensors con código personalizado (`custom_code`) y un tamaño de repositorio de 13,4 GB.

La relevancia de este modelo es metodológica: documenta un flujo concreto de compresión de un modelo de difusión de lenguaje de 8B parámetros mediante poda K-FAC ponderada por SNR y recuperación de prestaciones con LoRA. Al tratarse de un experimento recién publicado (creado y actualizado el 26 de diciembre de 2026), no cuenta con descargas ni valoraciones, y no se han publicado métricas de evaluación ni especificaciones detalladas de licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaDA (difusion de lenguaje, transformer de difusion enmascarada) sobre GSAI-ML/LLaDA-8B-Base |
| Parametros totales | 6.701.072.384 (pesos del checkpoint podado) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors con `custom_code`; adaptador LoRA separado en `BashCache/llada-base-wikitext-calib-20-snr-weighted-adapters` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `GSAI-ML/LLaDA-8B-Base`, un transformer de difusión para generación de texto en el que la predicción se realiza mediante un proceso de eliminación de máscaras (denoising de tokens enmascarados) en lugar de la generación autorregresiva token a token. Sobre esa base, el autor aplica una poda estructural con puntuaciones SNR ponderadas por K-FAC, calculadas con WikiText-2 como conjunto de calibración, con un objetivo de dispersión del 23 %.

Tras la poda, se ha realizado un ajuste fino con un adaptador LoRA entrenado sobre WikiText-2 y C4. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, el número de pasos, la tasa de aprendizaje ni si hubo fases de RLHF o DPO. Tampoco se especifican la longitud de contexto de entrenamiento ni los detalles de implementación del proceso de difusión (número de pasos de denoising, schedule de enmascarado).

## Capacidades

- Generación de texto mediante difusión de lenguaje (denoising de tokens enmascarados), no mediante generación autorregresiva.
- Razonamiento y modelado de lenguaje general heredados del modelo base LLaDA-8B-Base, aunque no se han publicado evaluaciones tras la poda.
- Capacidades bilingües o multilingües: no disponibles; el ajuste se ha hecho sobre WikiText-2 y C4, ambos mayoritariamente en inglés.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidad de *infilling* y generación condicionada por máscaras: implícita en la arquitectura de difusión de LLaDA, aunque no se documenta específicamente para este checkpoint.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación en compresión de modelos de difusión de lenguaje: sirve como punto de partida para reproducir la poda K-FAC ponderada por SNR sobre LLaDA-8B y comparar con el modelo base sin podar.
- Investigación sobre recuperación de prestaciones tras poda: permite evaluar cuánto rendimiento se recupera con el adaptador LoRA entrenado en WikiText-2 y C4 frente al checkpoint podado sin ajuste.
- Evaluación de la calidad del modelado de lenguaje en inglés: el ajuste sobre WikiText-2 y C4 lo hace adecuado para tareas de modelado de lenguaje y generación de texto en inglés, siempre que se validen las Métricas de perplejidad tras la poda.
- Base para experimentos de *infilling* y edición de texto: la naturaleza de difusión de LLaDA permite generar tokens condicionados por un contexto enmascarado, útil en tareas de relleno de huecos y reescritura controlada.
- Estudio de metodologías de calibración: el uso de un único corpus de calibración (WikiText-2) permite analizar la sensibilidad de la poda a la elección del conjunto de calibración.
- Comparación de estrategias de poda: puede usarse como referencia frente a otras técnicas (magnitud, movimiento, Wanda, SparseGPT) aplicadas al mismo modelo base.
- Punto de partida para despliegues con cuantización posterior: al reducir el tamaño en un 23 % respecto al base, facilita pruebas de cuantización a 8 o 4 bits en GPUs de consumo, aunque no se han publicado pesos cuantizados ni mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de perplejidad, MMLU, HumanEval, GSM8K ni comparaciones con el modelo base sin podar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13-14 GB para los 6,7B parámetros en pesos, más overhead de activaciones y del proceso de difusión (múltiples pasos de denoising).
- Cuantización a 8 bits: en torno a 7-8 GB de VRAM; a 4 bits: en torno a 4-5 GB. No se han publicado checkpoints cuantizados, por lo que habría que generarlos con herramientas externas.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para inferencia en precisión completa; RTX 4090 (24 GB) para bf16 con margen; RTX 3090 (24 GB) y RTX 4080/4090 con cuantización a 8 bits.
- ¿Cabe en GPU de consumo? Sí, en RTX 3090/4090 en bf16 y en GPUs de 8-16 GB con cuantización a 8 o 4 bits, siempre que la implementación de difusión soporte el formato.
- Opciones de despliegue: al usar `custom_code` y arquitectura de difusión, no es compatible directamente con llama.cpp, Ollama o TGI estándar; requeriría la implementación de referencia de LLaDA o vLLM con soporte específico. No hay confirmación en la model card de compatibilidad con estos motores.
- Latencia y throughput: no disponibles. La generación por difusión implica múltiples pasos de denoising por secuencia, lo que típicamente aumenta la latencia frente a modelos autorregresivos comparables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BashCache/llada-base-wikitext-calib-20-snr-weighted | 6.701.072.384 | No disponible | No disponible | Hugging Face, safetensors, custom_code |
| GSAI-ML/LLaDA-8B-Base | ~8B | No disponible | No disponible | Hugging Face |
| Modelo LLaDA-8B-Base sin podar | ~8B | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento del modelo podado frente al base ni frente a otras alternativas; la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- La poda estructural del 23 % puede degradar la calidad del modelado de lenguaje; no hay métricas publicadas que confirmen la recuperación completa de prestaciones tras el ajuste LoRA.
- El ajuste se ha hecho sobre WikiText-2 y C4, ambos en inglés, por lo que el rendimiento en castellano u otros idiomas no está verificado y probablemente sea limitado.
- La licencia no está declarada en la model card ni en los metadatos del Hub; no se puede asumir uso comercial libre sin consultar al autor y al modelo base.
- El modelo requiere `custom_code` y la arquitectura de difusión de LLaDA; no es compatible con motores de inferencia estándar para transformers autorregresivos, lo que aumenta la fricción de despliegue.
- Riesgo de alucinación y sesgos: no evaluados en este checkpoint. Al ser un modelo de difusión, puede generar contenido incoherente si el proceso de denoising no converge.
- No se especifican los pasos de denoising recomendados ni la configuración de inferencia óptima, lo que dificulta la reproducibilidad.
- El número de descargas y valoraciones es 0; es un experimento recién publicado (diciembre de 2026) sin validación de la comunidad.
- El adaptador LoRA está en un repositorio separado (`BashCache/llada-base-wikitext-calib-20-snr-weighted-adapters`); es necesario cargarlo correctamente para reproducir el ajuste descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BashCache/llada-base-wikitext-calib-20-snr-weighted
- Adaptador LoRA: https://huggingface.co/BashCache/llada-base-wikitext-calib-20-snr-weighted-adapters
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
