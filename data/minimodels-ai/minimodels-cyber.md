# minimodels-ai/minimodels-cyber

## Resumen

Minimodels Cyber es un modelo de decisión multimodal en BF16 desarrollado por minimodels-ai, especializado en seguridad para agentes y ciberseguridad. Se construye como un fine-tuning fusionado de minimodels-fusion mediante un LoRA de seguridad y un cabezal de lectura de decisiones en FP32, sin cuantización de 4 bits.

El modelo resuelve la evaluación y toma de decisiones en entornos de ciberseguridad orientados a agentes, con una ventana de contexto de 65.536 tokens que evita el truncamiento en el conjunto de pruebas público de 13.477 elementos. Su relevancia radica en combinar una torre de visión nativa (Gemma 4, con lado máximo de imagen de 1024) con una salida determinista calibrada (argmax y distribución completa de probabilidades con temperatura 1,5 y softcap 30).

Incluye un binario precompilado para Linux over Hopper (sm_90) y un runtime MLX con CUDA 12.8, lo que permite despliegue offline mediante un servidor HTTP `POST /v1/systemone`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision Gemma 4 y cabezal de decision (no se especifica tipo exacto) |
| Parametros totales | No disponible (pesos BF16 ~65 GiB) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (64k) |
| Tipos de cuantizacion | BF16, sin cuantizacion (no 4-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 (shards fusionados), binario precompilado, runtime MLX con CUDA 12.8 |

## Arquitectura y entrenamiento

El modelo parte de minimodels-fusion (commit `d15eac05b2ca1b23d99a9a56aed04293a77989e5`) y se obtiene mediante un LoRA de seguridad fusionado en BF16 junto con un cabezal de decisión en FP32. Mantiene una torre de visión nativa Gemma 4 con `--image-max-side 1024` y `bos_sink=true`.

La salida de decisión aplica logits con softcap (`T=1.5`, `softcap=30`) y produce un argmax determinista junto con una distribución de probabilidad calibrada. El entrenamiento se orienta al benchmark AgentCyberDecisionIndex con un conjunto público de 13.477 elementos, sin truncamiento gracias a la ventana de 64k. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Toma de decisiones de seguridad para agentes (decision model) con distribución de probabilidad calibrada.
- Procesamiento multimodal con entrada de imágenes mediante la torre de visión Gemma 4.
- Evaluación de ciberseguridad y agent-safety en contextos de hasta 65.536 tokens.
- Elaboración de decisiones con argmax determinista y probabilidades completas.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso más allá de lo implicado por el benchmark de decisión.
- Idiomas soportados no disponibles.

## Casos de uso

- Evaluación de decisiones de agentes de seguridad: el modelo sirve como árbitro determinista para clasificar acciones de agentes en entornos controlados, aprovechando su salida argmax y su distribución calibrada.
- Auditoría de incidentes con contexto largo: analizar trazas de 64k tokens de logs y eventos sin truncamiento para determinar la clasificación de riesgo.
- Análisis de capturas y paneles visuales: emplear la torre de visión para interpretar imágenes (interfaces de alerta, capturas de tráfico) en flujos de triaje de seguridad.
- Investigación replicable en benchmarks: evaluación independiente permitida para benchmarking y reporting en leaderboards públicos.
- Despliegue offline en infraestructura aislada: el paquete incluye binario Hopper y servidor HTTP `POST /v1/systemone`, adecuado para entornos air-gapped.
- Verificación de paridad y reproducibilidad: chequeos de paridad Skyfall (`bos_sink`, `T=1.5`, `softcap=30`) contra el runner de PyTorch fijado para validar despliegues en producción.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. Se menciona el benchmark AgentCyberDecisionIndex con un conjunto público de 13.477 elementos y la realización de una evaluación independiente, pero sin cifras.

## Requisitos de hardware

- VRAM estimada: mínimo recomendado un único NVIDIA Hopper con al menos 80 GB; probado en H200 de 141 GB (~65 GiB de pesos BF16 más KV cache para hasta 65.536 tokens).
- GPU recomendadas: H200 (probada), Hopper ≥80 GB (H100/H200). El binario está compilado para Linux Hopper sm_90, lo que limita su ejecución a esa familia.
- Consumer GPU: no cabe en GPU de consumo; los pesos BF16 (~65 GiB) exceden la VRAM de cualquier GPU consumer.
- Opciones de despliegue: binario precompilado `bin/skyfall-linux-sm90-1.1.44` dentro de un contenedor `nvidia/cuda:12.8.1-runtime-ubuntu24.04`, runtime MLX con CUDA 12.8 (`mlx[cuda12]==0.32.4`) y servidor HTTP `POST /v1/systemone` con endpoint `/health`. No se documentan soporte para vLLM, llama.cpp ni Ollama.
- Disco: ~65 GiB para los shards fusionados y ~5 GiB para la imagen del contenedor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo.
- Riesgo de alucinación: no evaluado; al ser un modelo de decisión, la calibración de probabilidades debe validarse en el dominio de uso.
- Contexto e idiomas: ventana de 64k verificada para el conjunto de pruebas, pero los idiomas soportados no están documentados.
- Licencia: Apache 2.0 permite uso comercial; se señala la evaluación independiente permitida para benchmarking y leaderboards.
- Despliegue: el binario precompilado está restringido a Linux Hopper sm_90, lo que impone hardware específico y limita la portabilidad.
- Estado de publicación: el repositorio aparece con 0 descargas, 0 likes y tamaño 0,0 GB; la model card indica que antes de la entrega final deben sustituirse los placeholders por el manifiesto SHA256SUMS definitivo de los shards BF16 fusionados.
- Advertencia operativa: es necesario ejecutar `cyber-decision-index check-model --model minimodels-ai/minimodels-cyber --revision <40-char-sha>` y el chequeo de paridad Skyfall contra el runner de PyTorch antes de usar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minimodels-ai/minimodels-cyber
- Modelo base: https://huggingface.co/minimodels-ai/minimodels-fusion
- Repositorio del modelo base (commit): `d15eac05b2ca1b23d99a9a56aed04293a77989e5`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
