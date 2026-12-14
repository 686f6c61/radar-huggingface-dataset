# empiriolabsai/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es un checkpoint cuantificado en precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicado originalmente por local-inference-lab y replicado aquí como espejo inalterado por empiriolabsai. La cuantización se ha generado con NVIDIA Model Optimizer y combina pesos NVFP4 y MXFP8/FP8, lo que reduce el peso de los pesos de GPU a 23,4 GiB frente a los que tendría el modelo en alta precisión. El repositorio incluye además una tabla n-gram PLE en FP8 de 19,1 GiB, con un total de 42,5 GiB.

El modelo base es un MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos por token (según la nomenclatura A3B), orientado a tareas image-text-to-text, es decir, con capacidades multimodales de entrada imagen y texto. Esta versión cuantificada está pensada para servir el modelo con vLLM en GPUs con soporte de FP4/FP8, reduciendo los requisitos de memoria respecto al checkpoint original.

La relevancia de esta ficha radica en que permite desplegar un MoE multimodal de 35B en una sola GPU de 80 GB con vLLM, usando decodificación especulativa MTP y caché KV en FP8. La licencia Apache-2.0 facilita su uso comercial, aunque conviene verificar el modelo base original para confirmar condiciones y datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8, FP8 (precision mixta con Model Optimizer) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Model Optimizer) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del modelo base Qwen/Qwen4-35B-A3B, generada con NVIDIA Model Optimizer. La nomenclatura del modelo base indica una arquitectura MoE con 35B de parámetros totales y 3B activos, y la pipeline image-text-to-text confirma que acepta entradas de imagen y texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica principal de este checkpoint es la cuantización mixta: los pesos de GPU ocupan 23,4 GiB y se complementan con una tabla n-gram PLE en FP8 de 19,1 GiB, lo que sugiere el uso de una técnica de predicción de tokens basada en n-gramas (PLE) para acelerar la decodificación. El README de vLLM indica soporte para decodificación especulativa con método MTP y 3 tokens especulativos, además de caché KV en FP8 y un parser de razonamiento y tool calling específico de Qwen4.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de entradas image-text-to-text (comprensión de imágenes combinadas con texto).
- Tool calling y function calling, con soporte de parser `qwen4` en vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso con parser de razonamiento dedicado (`--reasoning-parser qwen4`).
- Decodificación especulativa MTP para reducir latencia en inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistente multimodal en producción: el modelo puede recibir imágenes junto a texto y responder en conversaciones multi-turno, adecuado para soporte técnico con capturas de pantalla o documentación visual.
- Automatización de atención al cliente: con tool calling y parser de razonamiento, puede integrarse en flujos que consulten APIs internas y mantengan contexto conversacional.
- Análisis de documentos con imágenes: extracción de información de facturas, tickets o formularios escaneados combinando entrada visual y texto.
- Agente de razonamiento multi-paso: el parser de razonamiento y la decodificación especulativa permiten cadenas de razonamiento con menor latencia, útil en asistentes de investigación.
- Generación asistida en pipelines de CI/CD: el soporte de tool calling y el despliegue con vLLM permiten integrarlo como servicio OpenAI-compatible para tareas de generación y revisión de código.
- Despliegue en una sola GPU de 80 GB: gracias a la cuantización NVFP4/FP8, puede servirse con vLLM en una A100/H100 de 80 GB, lo que facilita entornos de inferencia con presupuesto de memoria limitado.
- Prototipado de aplicaciones multimodales: al ser un espejo con licencia Apache-2.0, sirve para experimentar con modelos MoE multimodales sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso de los pesos de GPU: 23,4 GiB; tabla PLE n-gram en FP8: 19,1 GiB; total del checkpoint: 42,5 GiB.
- VRAM estimada para inferencia: no disponible con precisión; el checkpoint completo requiere al menos 42,5 GiB solo para pesos, más caché KV en FP8 y overhead de vLLM.
- GPU recomendadas: A100 80 GB o H100 80 GB para servir con vLLM en tensor-parallel-size 1, según la configuración del README.
- GPU consumer: no confirmado; el tamaño del checkpoint y la necesidad de soporte NVFP4/FP8 hacen improbable su ejecución en GPUs consumer convencionales.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`) con `--quantization modelopt_mixed`, `--trust-remote-code`, `--kv-cache-dtype fp8` y decodificación especulativa MTP. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors cuantizado | Cuantización mixta NVFP4/FP8 con Model Optimizer |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Modelo original sin cuantizar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un espejo no modificado de otro repositorio; el crédito y el mantenimiento corresponden al autor original, local-inference-lab.
- La cuantización NVFP4/FP8 puede introducir degradación de precisión respecto al modelo base; no se han publicado evaluaciones comparativas.
- No se dispone de información sobre sesgos, alucinación o comportamiento en idiomas distintos del inglés.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar aplicaciones con ventanas largas.
- El despliegue requiere vLLM con soporte de `modelopt_mixed` y `--trust-remote-code`, lo que implica ejecutar código del repositorio y limita la portabilidad a otros motores.
- Aunque la licencia es Apache-2.0, conviene revisar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El tamaño del checkpoint (42,5 GiB) y la tabla PLE adicional condicionan el hardware disponible; no es apto para GPUs con menos de 48 GB de VRAM de forma holgada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/empiriolabsai/Qwen4-35B-A3B-NVFP4
- Repositorio original (referenciado): https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Documentación de tokenizer del checkpoint: `README-tokenizer.md` en el repositorio
