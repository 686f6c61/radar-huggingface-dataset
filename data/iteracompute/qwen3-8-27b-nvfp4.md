# IteraCompute/Qwen3.8-27B-NVFP4

## Resumen

Qwen3.8-27B-NVFP4 es una cuantización NVFP4 del modelo Qwen3.8-27B original de Qwen, publicada y mantenida por IteraCompute para ejecución eficiente sobre GPUs NVIDIA Blackwell. El checkpoint emplea el cuantizador NVIDIA Model Optimizer (ModelOpt) en formato FP4 y se distribuye con una configuración de despliegue optimizada para vLLM 0.31.0 sobre una única RTX 5090 de 32 GB, incluyendo caché KV en FP8, chunked prefill y prefix caching.

El modelo base es multimodal (pipeline image-text-to-text) y utiliza la arquitectura Qwen3_5ForConditionalGeneration, con una ventana de contexto configurada de 262.144 tokens de entrada y salida combinados. El repositorio pesa 17,92 GB en dos shards de safetensors, y el recuento real de parámetros en safetensors es de 15.193.246.960, aunque la nomenclatura comercial del modelo lo etiqueta como "27B".

La relevancia de esta edición es operativa: permite servir un modelo de gran contexto y capacidades multimodales en hardware de consumo de gama alta (RTX 5090), algo que el checkpoint BF16 original no permite. IteraCompute aclara explícitamente que no ha realizado un nuevo entrenamiento ni una nueva evaluación de calidad: los tensores y la configuración del modelo original permanecen sin cambios, y esta edición documenta únicamente el trabajo de despliegue y cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), transformer multimodal image-text-to-text |
| Parametros totales | 15.193.246.960 (recuento real en safetensors); nomenclatura comercial 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (entrada y salida combinadas) |
| Tipos de cuantizacion | NVFP4 (NVIDIA ModelOpt), pesos de 4 bits; caché KV en FP8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards, 17.916.112.584 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de imagen y texto. Esta edición concreta no introduce cambios arquitectónicos: IteraCompute mantiene los tensores y la configuración del checkpoint original y aplica cuantización NVFP4 mediante NVIDIA Model Optimizer, con cobertura de capas definida en `config.json` y `hf_quant_config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base dentro de la información proporcionada. La innovación técnica de esta release es de despliegue, no de entrenamiento: combina pesos NVFP4 con caché KV en FP8, chunked prefill, prefix caching, planificación de secuencias y parsers de razonamiento y tool calling integrados en vLLM. La ejecución NVFP4 requiere hardware Blackwell compatible y soporte del motor de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo entrada visual junto a instrucciones textuales.
- Modo de razonamiento configurable mediante `enable_thinking` en los argumentos de la plantilla de chat, con parser de razonamiento `qwen3` en vLLM.
- Tool calling y function calling, con parser `qwen3_xml` y soporte de auto tool choice en vLLM.
- Razonamiento multi-paso y flujos de agente apoyados en contexto largo de hasta 262.144 tokens.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Integración con endpoints compatibles con la API de OpenAI (`/v1/chat/completions`).

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana configurada, puede mantener conversaciones extensas o procesar documentos completos sin truncamiento, adecuado para atención al cliente con historial prolongado.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, permite extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Agente con tool calling en producción: el soporte de `--enable-auto-tool-choice` y el parser `qwen3_xml` permiten integrarlo en pipelines que invocan APIs externas, bases de datos o servicios internos de forma automatizada.
- Razonamiento asistido con modo thinking: activando `enable_thinking` se obtienen cadenas de razonamiento para tareas de análisis, planificación o resolución de problemas complejos, con la posibilidad de desactivarlo para respuestas de baja latencia.
- Despliegue en estación de trabajo con una RTX 5090: el checkpoint de 17,92 GB y la configuración vLLM incluida permiten servir el modelo en local con una sola GPU consumer de gama alta, útil para desarrollo, prototipado e inferencia privada.
- Procesamiento de texto en inglés y chino: adecuado para aplicaciones bilingües en esos dos idiomas, como localización de contenidos o soporte a usuarios de ambas comunidades.
- Evaluación e investigación de cuantización FP4: sirve como referencia reproducible para estudiar el impacto de NVFP4 frente a BF16 en tareas multimodales y de razonamiento sobre Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que esta release no añade una nueva evaluación de calidad ni benchmarks, y que las cifras que aparezcan en la model card original pertenecen a sus autores y a sus condiciones de prueba declaradas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,92 GB solo para pesos; con caché KV en FP8 y overhead del motor, la configuración de referencia cabe en 32 GB.
- GPU recomendadas: NVIDIA Blackwell, en particular RTX 5090 de 32 GB para la configuración documentada; otras GPUs Blackwell con suficiente VRAM podrían servir según el motor.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) con la configuración de vLLM 0.31.0 incluida (`--gpu-memory-utilization 0.97`, `--max-num-seqs 16`, `--max-num-batched-tokens 2048`).
- Opciones de despliegue: vLLM 0.31.0 con `--quantization modelopt`, backend de atención FLASHINFER, chunked prefill y prefix caching. No se documentan opciones para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Dependen de la longitud de contexto, el número de secuencias concurrentes y la configuración del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| IteraCompute/Qwen3.8-27B-NVFP4 | 15.193.246.960 (recuento real) | 262.144 | NVFP4 (ModelOpt) | Apache 2.0 | 1x RTX 5090 32 GB (Blackwell) |
| Qwen/Qwen3.8-27B (base) | no disponible en la informacion | 262.144 (heredado) | BF16 (presumible, no confirmado) | Apache 2.0 | Requiere mas VRAM que la version FP4 |
| IteraCompute/Qwen4-35B-A3B-NVFP4 | no disponible (MoE, 35B-A3B por nomenclatura) | no disponible | NVFP4 | no disponible en la informacion | 1x RTX 5090 32 GB (24,58 GiB de pesos) |
| IteraCompute/Qwen4-35B-A3B-MXFP4 | no disponible (MoE, 35B-A3B por nomenclatura) | no disponible | MXFP4 | no disponible en la informacion | 1x 32 GB Blackwell, Hopper/Ampere Marlin, ROCm (23,64 GiB de pesos) |

## Limitaciones y advertencias

- La cuantización NVFP4 requiere hardware Blackwell compatible y soporte del motor de inferencia; no funcionará en GPUs Ampere o Hopper sin una ruta alternativa.
- IteraCompute no ha realizado una nueva evaluación de calidad; el impacto de la cuantización FP4 en precisión, razonamiento y tareas multimodales no está cuantificado en la información disponible.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos generativos, no mitigado de forma específica en esta release.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El contexto efectivo y la concurrencia dependen de la configuración del motor y de la memoria disponible; los 262.144 tokens son un máximo configurado, no una garantía de rendimiento sostenido.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse el archivo LICENSE y los avisos del modelo original.
- El repositorio incluye un aviso de que la compatibilidad de motor y drivers debe verificarse en cada entorno; la configuración de referencia se limita a vLLM 0.31.0.
- El ejemplo de servicio se enlaza a localhost por defecto; para exposición en red deben añadirse controles de acceso adecuados.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de IteraCompute: https://iteracompute.com/
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Qwen4-35B-A3B-NVFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-NVFP4
- Qwen4-35B-A3B-MXFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-MXFP4
