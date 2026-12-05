# IteraCompute/Qwen3.8-27B-NVFP4

## Resumen

IteraCompute/Qwen3.8-27B-NVFP4 es una distribución de despliegue del modelo Qwen3.8-27B de Qwen, cuantizado en formato NVFP4 (FP4 de NVIDIA) mediante NVIDIA Model Optimizer. El repositorio lo mantiene IteraCompute, que publica los pesos verificados junto con una guía de servicio optimizada para una única GPU RTX 5090 de 32 GB con vLLM 0.31.0, caché KV en FP8, prefill por fragmentos y caché de prefijos. No se trata de un nuevo entrenamiento ni de una nueva cuantización propia: los tensores y la configuración provienen del checkpoint original y de la cuantización de Gittensor Model Hub.

El modelo base es multimodal (pipeline image-text-to-text) con arquitectura `Qwen3_5ForConditionalGeneration`, configuración de contexto máximo de 262.144 tokens combinados de entrada y salida, y licencia Apache 2.0. Los safetensors declaran 15.193.246.960 parámetros reales, aunque el nombre comercial del modelo base haga referencia a 27B; el repositorio ocupa 17,9 GB en dos shards.

Su relevancia actual reside en la combinación de contexto muy largo (256K), capacidades multimodales y tool calling servidas en hardware de consumo Blackwell (RTX 5090) gracias a la cuantización FP4. Es una pieza útil para quienes quieren desplegar un modelo de gran contexto en una sola GPU sin recurrir a clústeres multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (familia qwen3_5) |
| Parametros totales | 15.193.246.960 (según safetensors); nombre comercial 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (entrada y salida combinadas) |
| Tipos de cuantizacion | NVFP4 (NVIDIA Model Optimizer); caché KV en FP8 en el despliegue de referencia |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 17.916.112.584 bytes; ~17,92 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con pipeline image-text-to-text, lo que implica que acepta entradas de imagen y texto y genera texto. El checkpoint incluido en este repositorio es una cuantización NVFP4 del modelo original Qwen3.8-27B, realizada por Gittensor Model Hub con NVIDIA Model Optimizer; la cobertura de capas cuantizadas se detalla en `config.json` y `hf_quant_config.json`. IteraCompute no ha realizado un nuevo entrenamiento ni una nueva cuantización: publica los pesos verificados y añade documentación de despliegue.

No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO en el modelo base. La model card de esta distribución tampoco aporta detalles de entrenamiento. La innovación técnica destacable de esta release es de despliegue: ejecución NVFP4 en Blackwell, caché KV FP8, prefill por fragmentos, caché de prefijos, parser de razonamiento `qwen3` y parser de tool calls `qwen3_xml` integrados en vLLM, además de plantilla de chat propia para razonamiento y llamadas a herramientas.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (image-text-to-text): descripción, respuesta a preguntas sobre imágenes y tareas combinadas.
- Razonamiento con modo thinking, activable o desactivable mediante `chat_template_kwargs` (`enable_thinking`).
- Tool calling / function calling compatible con OpenAI, con parser `qwen3_xml` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y flujos de agente, apoyados por el parser de razonamiento `qwen3`.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`).

## Casos de uso

- Análisis de documentos largos: con 262.144 tokens de contexto se pueden procesar contratos, informes o expedientes completos en una sola llamada, resumiendo y extrayendo cláusulas sin fragmentar el texto.
- Asistente multimodal de soporte: el modelo recibe capturas de pantalla o fotos junto con texto y responde preguntas sobre ellas, útil en mesas de ayuda técnicas o atención al cliente con evidencia visual.
- Agente con herramientas en local: gracias al tool calling compatible con OpenAI y al parser `qwen3_xml`, se puede integrar en un orquestador que consulte APIs internas, bases de datos o sistemas de ticketing.
- Despliegue en una sola RTX 5090: la configuración de referencia de IteraCompute (vLLM 0.31.0, FP8 KV cache, `--max-num-seqs 16`) permite servir el modelo en 32 GB de VRAM para prototipos, demos o entornos de desarrollo con latencia aceptable.
- Razonamiento con traza explícita: el modo thinking y el parser `qwen3` permiten separar la cadena de razonamiento de la respuesta final, útil en aplicaciones de auditoría o depuración de decisiones.
- Procesamiento por lotes con caché de prefijos: en cargas con system prompt largo y repetido, `--enable-prefix-caching` reduce el coste de prefill y mejora el throughput en tareas de clasificación o extracción masiva.
- Investigación en cuantización FP4: sirve como banco de pruebas para evaluar la calidad de NVFP4 frente al checkpoint original en tareas multimodales y de contexto largo sobre Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta distribución indica explícitamente que esta release no añade una nueva evaluación de calidad ni benchmarks, y que las cifras de la model card de origen pertenecen a sus autores y a sus condiciones de prueba, que no se recogen aquí.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa ~17,92 GB en safetensors; con caché KV FP8 y `--gpu-memory-utilization 0.97` la configuración de referencia cabe en una RTX 5090 de 32 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090 obligatoria para NVFP4 en el despliegue documentado); otras GPU Blackwell compatibles con NVFP4 y con el motor vLLM adecuado.
- GPU de consumo: sí, en RTX 5090 (32 GB). No se documenta compatibilidad con GPUs no Blackwell para NVFP4.
- Opciones de despliegue: vLLM 0.31.0 con `--quantization modelopt`, backend `FLASHINFER`, `--enable-chunked-prefill`, `--enable-prefix-caching`, `--kv-cache-dtype fp8`. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible. La configuración fija `--max-num-seqs 16` y `--max-num-batched-tokens 2048`, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen3.8-27B-NVFP4 | 15.193.246.960 (safetensors) | 262.144 | NVFP4 | Apache 2.0 | Hugging Face, pesos safetensors |
| Qwen/Qwen3.8-27B (base) | no disponible en esta ficha | no disponible | BF16/FP16 (original) | Apache 2.0 | Hugging Face |
| Gittensor Model Hub/Qwen3.8-27B-NVFP4-RTX5090 | mismo checkpoint cuantizado | 262.144 (heredado) | NVFP4 | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato NVFP4 y la guía de servicio en una sola GPU; frente a la cuantización de Gittensor, esta release añade verificación (SHA256SUMS, `release.json`) y documentación de despliegue, sin modificar los pesos.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni evaluado.
- NVFP4 exige hardware Blackwell y soporte del motor; no funciona en GPUs Ampere, Ada u otras arquitecturas sin soporte FP4.
- No se han publicado evaluaciones de calidad de esta cuantización frente al modelo original; la degradación por FP4 en tareas multimodales o de contexto largo es desconocida.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en esta release.
- Sesgos: no se aporta información sobre sesgos conocidos del modelo base ni de la cuantización.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse el fichero LICENSE y los avisos upstream; el repositorio es una distribución comunitaria no afiliada a Qwen ni a NVIDIA.
- El contexto máximo está limitado por la configuración del motor y la memoria disponible; 262.144 tokens es el máximo configurado, no un valor garantizado en todas las configuraciones de servicio.
- La API alojada de Qwen3.8-27B de IteraCompute ha sido retirada; solo quedan disponibles los pesos descargables.
- El repositorio Qwen4-27B-NVFP4 anunciado es una página de preparación sin pesos; no debe confundirse con una release disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización de origen: https://huggingface.co/gittensor-model-hub/Qwen3.8-27B-NVFP4-RTX5090
- Repositorio previsto Qwen4: https://huggingface.co/IteraCompute/Qwen4-27B-NVFP4
- Guía de acceso alojado de IteraCompute: https://iteracompute.com/auto/
- Documentación de API de IteraCompute: https://iteracompute.com/docs.html
- Sitio de IteraCompute: https://iteracompute.com/
