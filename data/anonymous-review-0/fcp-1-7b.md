# anonymous-review-0/FCP-1.7B

## Resumen

FCP-1.7B es el checkpoint final de preentrenamiento (paso 97.560) de un modelo de lenguaje causal de 1.711.386.624 parámetros publicado por el usuario anonymous-review-0, sin afiliación institucional declarada. Implementa Fact-Conditional Pretraining (FCP), una técnica que introduce explícitamente información factual durante el preentrenamiento condicionando la predicción del texto original sobre tripletas extraídas de cada documento, con el objetivo de reducir la presión de memorizar asociaciones factuales en los parámetros del modelo.

El modelo se inicializó desde cero con la arquitectura y el tokenizador de SmolLM2-1.7B y se entrenó sobre un corpus procesado de 20B de tokens (dataset anonymous-review-0/FCP-pretrained-20B). Es relevante para la investigación en atribución factual y reducción de memorización en LLMs: la generación condicionada a evidencia permite consultar hechos sin que estos residan necesariamente en los pesos. No es un modelo listo para producción conversacional: se trata de un checkpoint intermedio de preentrenamiento, antes de fine-tuning de tareas downstream, y únicamente soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama-style, inicializado con SmolLM2-1.7B) |
| Parametros totales | 1.711.386.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | no disponible (el código auxiliar se cubre con `LICENSE-code` del repo; la licencia de los pesos no está indicada) |
| Formato de pesos | safetensors (BF16), tamaño del repo 6,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only equivalente en configuración a SmolLM2-1.7B, con tokenizador propio extendido para incluir marcadores de tripletas factuales y la plantilla ChatML de entrenamiento. El modelo parte de inicialización aleatoria (no es un fine-tune de SmolLM2) y se entrenó durante al menos 97.560 pasos sobre el corpus FCP-pretrained-20B, un dataset de aproximadamente 20B de tokens. No se publican detalles del optimizador (los estados de optimizador se excluyen del repo) ni la composición exacta del dataset.

La innovación central es el condicionamiento factual (FCP): a cada documento se le extraen tripletas y el objetivo de entrenamiento predice el texto original dado ese conjunto de tripletas, de modo que el modelo aprende a integrar hechos aportados en contexto en lugar de almacenarlos. No consta si hubo RLHF, DPO o preferencias posteriores; el checkpoint es directamente el final del preentrenamiento, sin fase de instrucción. La inferencia condicionada a evidencia requiere un modelo extractor separado (Qwen/Qwen3-8B por defecto) que convierte un pasaje y una pregunta en tripletas, con el coste de memoria adicional que ello implica.

## Capacidades

- Generación de texto en inglés autogresiva en formato estándar de lenguaje causal.
- Generación condicionada a evidencia: dado un contexto/pasaje, la pipeline auxiliar extrae tripletas y el modelo responde condicionado a ellas.
- Conversación básica gracias al tokenizador con plantilla ChatML, aunque al ser un checkpoint de preentrenamiento no se garantiza seguimiento de instrucciones fiable.
- Soporte de `device_map="auto"` y `torch_dtype="auto"` vía Hugging Face Transformers para checkpoints de tamaño 1.7B.
- Compatible con Text Generation Inference (tag `text-generation-inference`) y inferencia vía endpoints estándar.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Investigación reproducible sobre memorización y atribución factual: comparar la tasa de respuestas correctas de FCP-1.7B frente a baselines de igual tamaño entrenados sin condicionamiento, midiendo cuánto conocimiento reside en los pesos frente al ofrecido en evidencia.
- Generación aumentada por recuperación (RAG) en prototipo: el pipeline `FCPPipeline` ya acepta pasaje + pregunta y devuelve respuesta condicionada, útil para validar si el condicionamiento factual reduce necesidad de memorización en el modelo.
- Evaluación de pipelines de extracción de tripletas: el repositorio incluye `triple_extraction.py` y `requirements.txt`, por lo que sirve para probar y depurar extractores con Qwen3-8B reutilizando el mismo punto de entrada.
- Estudio de la deriva de idioma y del impacto de marcadores especiales: el tokenizador incluye marcadores de tripletas y ChatML, útil para analizar cómo afectan los tokens especiales al comportamiento del modelo.
- Base para fine-tuning posterior: al tratarse del checkpoint final de preentrenamiento, investigadores pueden aplicarlo como inicialización de tareas downstream (clasificación, QA extractivo) y comparar con inicializaciones SmolLM2 estándar.
- Experimentos docentes o de benchmarking en entornos con una única GPU consumer (por los 1,7B de parámetros y BF16) para demostrar el papel de la evidencia explícita en tareas factuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 3,4 GB en BF16 para los pesos (1,71B × 2 bytes) más activaciones y KV-cache; en cuantización de 8 bits ~1,8-2 GB y en 4 bits ~1-1,2 GB (estimaciones orientativas, no publicadas por el autor).
- Pipeline condicionada a evidencia: requiere además cargar el extractor Qwen3-8B, que añade ~16 GB en BF16, por lo que en la práctica no cabe dentro de una GPU consumer de 8-12 GB.
- GPU recomendadas: cualquier GPU con ≥4-6 GB de VRAM para uso estándar sin extractor (RTX 3050 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, A100, H100); para la pipeline completa se recomienda una GPU con ≥24 GB (A10G, L4 24 GB, A100 40/80 GB).
- Despliegue: Hugging Face Transformers, Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles; no se publican variantes GGUF ni configuración de llama.cpp/Ollama.
- Latencia y throughput: no disponibles; dependen del hardware y no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FCP-1.7B | 1,71B | no disponible | no disponible | Preentrenamiento con condicionamiento factual, inglés |
| SmolLM2-1.7B (HuggingFaceTB) | 1,71B | 8.192 tokens | Apache 2.0 | Misma arquitectura/tokenizador base; incluye post-entrenamiento (SFT/DPO) y benchmarks públicos |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens | Apache 2.0 | Modelo instructivo multilingüe con soporte de tool calling |
| Llama 3.2 1B | 1,2B | 128K tokens (en config. Instruct) | Licencia Llama 3.2 | Modelo instructivo, licencia con restricciones de uso |

FCP-1.7B se sitúa en el mismo escalón de tamaño que los anteriores, pero es un checkpoint de preentrenamiento experimental, sin benchmarks ni licencia publicados, mientras que los comparables ofrecen licencias permisivas o conocidas y evaluaciones detalladas.

## Limitaciones y advertencias

- Checkpoint de preentrenamiento: no ha pasado por SFT ni RLHF, por lo que no se garantiza seguimiento de instrucciones, formato ChatML correcto ni calidad conversacional.
- Solo inglés: el tokenizador y los datos son en inglés; cualquier uso en otros idiomas tendrá un rendimiento deficiente no medido.
- Dependencia del extractor: la generación condicionada a evidencia necesita un segundo modelo (Qwen3-8B) y memoria adicional; la calidad de las tripletas condiciona la respuesta final.
- Riesgo de alucinación no cuantificado: pese a la motivación de reducir la memorización, el autor no reporta tasas de alucinación ni evaluación factual.
- Licencia no disponible: no se puede asumir uso comercial libre; el código auxiliar tiene `LICENSE-code` en el repo, pero los pesos no tienen licencia explícita.
- Repo con 11 descargas y 0 likes; creado en octubre de 2026, es un artefacto de revisión anónima (nombre `anonymous-review-0`), sin garantías de mantenimiento.
- Tamaño del repo 6,8 GB frente a los ~3,4 GB esperados en BF16, probablemente por artefactos auxiliares y ficheros múltiples; conviene revisar `manifest.json` para las hashes publicadas.
- No se publican estados de optimizador, logs de entrenamiento ni procedencia; la reproducibilidad del entrenamiento es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/anonymous-review-0/FCP-1.7B
- Dataset de preentrenamiento: https://huggingface.co/datasets/anonymous-review-0/FCP-pretrained-20B
- Arquitectura/tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Extractor de tripletas: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio Hub del dataset: https://huggingface.co/datasets/anonymous-review-0/FCP-pretrained-20B
