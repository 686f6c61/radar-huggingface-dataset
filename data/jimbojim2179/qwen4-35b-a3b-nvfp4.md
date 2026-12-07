# Jimbojim2179/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de precisión reducida del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Jimbojim2179. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con capacidad de entrada imagen-texto (pipeline image-text-to-text) y orientado a razonamiento, código y extracción de información de documentos. Esta versión aplica la receta de cuantización NVFP4 por capas que NVIDIA publicó para su propio Qwen3.6-35B-A3B-NVFP4, trasladándola capa por capa a la arquitectura de Qwen4.

El resultado es un checkpoint de 43 GB en disco (frente a unos 114 GB del BF16 original) que mantiene los expertos en NVFP4 con activaciones de 16 bits (W4A16), la atención en FP8 con escalas estáticas por tensor y el codificador visual en BF16 completo, de modo que la entrada de imágenes sigue funcionando. El repositorio declara 56.823.261.843 parámetros totales en los safetensors, un dato que no coincide con la nomenclatura "35B-A3B" del nombre y que conviene tratar con cautela.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización concreta (ModelOpt con receta de NVIDIA) aplicada a un modelo MoE multimodal; por otro, advierte de que se trata de una publicación de terceros con cero descargas, un único like y validación limitada a una máquina GB10 con vLLM. No es un lanzamiento oficial de Qwen ni de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atención lineal y atención dispersa, hyper-connections y cabecera MTP; tag de arquitectura `qwen4_moe` |
| Parámetros totales | 56.823.261.843 (según safetensors); el nombre del modelo indica 35B-A3B |
| Parámetros activos | No disponible con cifra verificada; el sufijo A3B del nombre sugiere del orden de 3B activos |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de ejemplo de vLLM (`--max-model-len 65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantización | NVFP4 W4A16 en expertos enrutados (256 por capa), experto compartido y `lm_head`; FP8 por tensor estático en proyecciones de atención lineal y dispersa; FP8 en tabla de embeddings n-gram; KV cache FP8; BF16 en router, gates, convoluciones, normas, embeddings, indexador de atención dispersa, hyper-connections, proyecciones PLE, codificador visual y cabecera MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, cuantización ModelOpt, compatible con `--quantization modelopt` en vLLM; también declarado como 8-bit en los tags |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, un experto compartido y mecanismos propios de la generación Qwen4: atención lineal combinada con atención dispersa (con un indexador dedicado), hyper-connections, proyecciones PLE con tabla de embeddings n-gram y una cabecera MTP (multi-token prediction) que habilita decodificación especulativa. El pipeline es image-text-to-text, con un codificador visual que en esta cuantización se conserva íntegro en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. Respecto a esta cuantización concreta, la model card detalla el proceso: se usó NVIDIA Model Optimizer 0.48.0 con transformers 5.26.0 sobre la revisión `849378c8db0d4537b7c6731738147378729d8920` del modelo base; la calibración empleó 512 muestras de `abisee/cnn_dailymail` (no se usó Nemotron-Post-Training-Dataset-v2 por estar restringido); los 160 niveles MLP se reetiquetaron como W4A16_NVFP4 para replicar las etiquetas por capa de NVIDIA, y la tabla n-gram se convirtió a FP8 en un paso final. La innovación técnica destacable es la combinación de activaciones de 16 bits en los expertos (para preservar precisión) con atención en FP8 (para reducir tamaño y latencia), además del mantenimiento de la cabecera MTP para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento general, con modo de razonamiento configurable mediante `--reasoning-parser qwen4`.
- Generación de código: la model card reporta 37/37 en una suite privada de tareas de programación.
- Entrada de imágenes: el codificador visual en BF16 permite procesar fotos, capturas de pantalla, recibos y facturas.
- Extracción estructurada de documentos: la model card reporta 117/173 campos correctos en su prueba privada de extracción de documentos.
- Tool calling / function calling: soportado mediante `--tool-call-parser qwen4 --enable-auto-tool-choice`.
- Decodificación especulativa con MTP: la cabecera MTP se conserva en BF16 y se activa con `--speculative-config '{"method":"mtp",...}'`.
- Capacidades multilingües: no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explícita más allá del soporte de tool calling.

## Casos de uso

- Extracción de datos de recibos y facturas: el modelo acepta imágenes y devuelve campos estructurados; la model card lo valida con 173 campos sobre documentos reales, lo que lo hace adecuado para digitalización de gastos y contabilidad.
- Asistencia de programación en pipelines de CI/CD: con tool calling y un rendimiento de 37/37 en la suite privada de código, puede integrarse como revisor o generador de parches dentro de flujos automatizados.
- Despliegue en estaciones de trabajo con memoria unificada: al ocupar 43 GB en disco y cargar en unos 130 s en una GB10 de 128 GB, encaja en entornos de desarrollo locales con GPU Blackwell sin necesidad de clúster.
- Procesamiento de documentos largos: con 65.536 tokens de contexto configurados y KV cache en FP8, puede resumir o consultar contratos e informes extensos; la model card reporta recuperación fiable de hechos en un documento realista de 48k tokens.
- Agentes con llamadas a herramientas: el parser de tool calling de Qwen4 y la latencia reducida (1,9 s de media en 10 llamadas) permiten construir asistentes que consulten APIs externas en varios pasos.
- Servicio de chat multimodal de baja concurrencia: con `--max-num-seqs 4` y decodificación especulativa a 55-57 tok/s en batch 1, es viable para prototipos y equipos pequeños, no para alta concurrencia.
- Investigación sobre cuantización: sirve como referencia reproducible de la receta NVFP4 de NVIDIA aplicada a una arquitectura Qwen4, útil para comparar W4A16 frente a W4A4 en calidad y velocidad.

## Benchmarks y rendimiento

Los datos proceden de suites privadas del autor (no son benchmarks estándar) ejecutadas en una única GB10 con vLLM y batch 1. Se comparan con la versión FP8 oficial de Qwen.

| Suite | Qwen4 FP8 (release de Qwen) | Este modelo |
|---|---|---|
| General (28 tareas) | 27/28 | 26-28/28 en 3 ejecuciones |
| Código (37 tareas) | 37/37 | 37/37 |
| Redacción (12 tareas con límites de longitud/formato) | 12/12 | 11/12, sin alucinaciones |
| Tool calls (10) | 10/10, 3,8 s de media | 10/10, 1,9 s de media |
| Extracción de documentos desde imagen (173 campos) | 119/173 | 117/173 |
| Velocidad de decodificación, 500 tokens | 35-40 tok/s | 55-57 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 43 GB en disco; con KV cache FP8 y contexto de 65.536 tokens, la model card usa `--gpu-memory-utilization 0.62` sobre 128 GB de memoria unificada, lo que sugiere un consumo efectivo en torno a 75-80 GB en esa configuración.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es la única plataforma probada. Por tamaño, requiere GPUs con 80 GB o más de memoria (H100, H200, A100 80GB, B200) o configuraciones multi-GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en esta cuantización; no se han probado variantes GGUF ni llama.cpp.
- Opciones de despliegue: vLLM con `--quantization modelopt` (probado con la imagen `vllm/vllm-openai:qwen4` de diciembre de 2026). SGLang y TensorRT-LLM no están probados según la model card.
- Latencia y throughput: 55-57 tok/s de decodificación en batch 1 sobre GB10; carga en unos 130 s. No hay datos de throughput con concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jimbojim2179/Qwen4-35B-A3B-NVFP4 | 56,8B totales (según safetensors) | 65.536 configurados | NVFP4 W4A16 + atención FP8 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (FP8 oficial) | 35B-A3B según nombre | No disponible | FP8 | Apache 2.0 | Hugging Face, release oficial |
| Otras builds NVFP4 de Qwen4-35B-A3B (RadixArk, local-inference-lab, cfkydev) | 35B-A3B | No disponible | W4A4 NVFP4 con atención FP8/MXFP8/BF16 | Apache 2.0 | Hugging Face |
| Builds NVFP4A16 (primitive-ai, philbert440, kadiraltan) | 35B-A3B | No disponible | W4A16 con atención BF16, vía compressed-tensors | Apache 2.0 | Hugging Face |

La diferencia de esta build frente a las demás es la combinación W4A16 en expertos con atención FP8 por tensor estático, siguiendo la receta de NVIDIA, y la conservación del codificador visual y la cabecera MTP en BF16.

## Limitaciones y advertencias

- Solo se ha probado en una GB10 con vLLM; otras GPUs y motores (SGLang, TensorRT-LLM) no están validados.
- Model Optimizer 0.48.0 soporta oficialmente transformers < 5.19 y se ejecutó con 5.26.0, lo que genera un aviso de "no probado".
- La calibración usó únicamente texto de noticias (cnn_dailymail), por lo que dominios distintos pueden perder algo más de precisión.
- Los benchmarks presentados son suites privadas pequeñas del autor, no leaderboards; no deben citarse como rendimiento estándar.
- Existe una discrepancia entre el nombre del modelo (35B-A3B) y los parámetros totales de los safetensors (56,8B) que no se aclara en la model card.
- Riesgo de alucinación: la model card reporta una tarea de redacción fallida de 12 y fallos en una prueba sintética de tipo "needle" con 50k tokens; la recuperación en documentos realistas fue correcta, pero el comportamiento en contextos sintéticos extremos es frágil.
- Sesgos conocidos: no documentados; se heredan los del modelo base, sobre los que no hay información.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se aplican los términos del modelo base y el repositorio solo contiene pesos modificados (cuantizados).
- Repositorio de terceros con 0 descargas y 1 like: no hay garantía de mantenimiento, soporte ni reproducibilidad más allá de lo descrito.
- El uso de `--trust-remote-code` es necesario según la configuración de ejemplo, lo que implica ejecutar código del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jimbojim2179/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/abisee/cnn_dailymail
- NVIDIA Model Optimizer: no disponible en la información proporcionada
- Paper o blog de Qwen4: no disponible en la información proporcionada
- Repositorios NVFP4 comparados (RadixArk, local-inference-lab, cfkydev, primitive-ai, philbert440, kadiraltan): no disponibles como enlaces en la información proporcionada
