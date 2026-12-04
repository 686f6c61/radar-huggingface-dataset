# JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound

## Resumen

Gemma 4 E4B Instruct W4A16 AutoRound es una versión cuantizada a 4 bits (INT4) del modelo multimodal `google/gemma-4-E4B-it` de Google, publicada por el usuario JW-Hubs. Se trata de un modelo de mezcla de expertos (MoE) que acepta entradas de texto, imagen y audio, y cuya arquitectura combina un backbone de texto de 42 capas con una torre de visión de 16 capas y una torre de audio de 12 capas de estilo conformer. La cuantización se aplica exclusivamente a las capas lineales del modelo de lenguaje, manteniendo las torres multimodales y los proyectores en precisión completa (BF16/FP32) para preservar la calidad de visión y audio.

El modelo base cuenta con 4.523.667.274 parámetros totales y un vocabulario de 262.144 tokens. Esta variante emplea el esquema W4A16 (pesos INT4, activaciones BF16) con tamaño de grupo 128, calibración simétrica sobre 256 muestras y una longitud de secuencia de 2048, generada mediante la herramienta AutoRound de Intel con 800 iteraciones. El resultado es un checkpoint de aproximadamente 20,1 GB en formato safetensors, pensado para servir mediante vLLM con soporte para tool calling, decodificación especulativa (MTP) y API compatible con OpenAI.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal MoE de Google en hardware más modesto que el que exigiría el checkpoint original en BF16, manteniendo las capacidades de visión y audio intactas gracias a la decisión de no cuantizar esas torres. Es una opción práctica para desarrolladores que quieran experimentar con Gemma 4 en entornos con VRAM limitada sin renunciar a la funcionalidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma4ForConditionalGeneration): backbone de texto de 42 capas, torre de visión de 16 capas, torre de audio de 12 capas |
| Parametros totales | 4.523.667.274 |
| Parametros activos | no disponible |
| Longitud de contexto | 18.432 tokens (configurado en `--max-model-len` en los ejemplos de vLLM) |
| Tipos de cuantizacion | W4A16 (INT4 en pesos, BF16 en activaciones), grupo 128, simétrico; variantes AutoRound y GPTQ |
| Idiomas soportados | en, multilingual |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Dimension oculta (texto) | 2560 |
| Vocabulario | 262.144 tokens |
| Capas cuantizadas | Capas lineales del LM (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `per_layer_input_gate`, `per_layer_projection`) |
| Modulos no cuantizados | Torre de visión, torre de audio y proyectores multimodales (BF16/FP32) |
| Tamano del repo | 20,1 GB |
| Descargas | 31 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un modelo de mezcla de expertos (MoE) multimodal con arquitectura `Gemma4ForConditionalGeneration`. El backbone de texto es un `Gemma4TextModel` de 42 capas con dimensión oculta de 2560 y atención mixta local/global, lo que permite alternar ventanas de atención cortas con atención global para gestionar contextos largos de forma eficiente. La torre de visión consta de 16 capas con dimensión 768, y la torre de audio tiene 12 capas con estructura de conformer. El vocabulario es de 262.144 tokens.

Esta variante cuantizada no modifica el entrenamiento del modelo base: se limita a aplicar cuantización post-entrenamiento con AutoRound (Intel) sobre las capas lineales del LM, usando 256 muestras de calibración, longitud de secuencia 2048, grupo 128 y modo simétrico, con 800 iteraciones de optimización. Las capas cuyas formas no son divisibles por 32 se omiten durante la cuantización, con un impacto menor en precisión. Las torres de visión y audio, así como los proyectores, se mantienen en precisión completa para conservar la calidad multimodal. El proceso se ejecutó en una NVIDIA A100 80GB PCIe con PyTorch 2.10.0 y CUDA 12.8.

Como innovación destacable, el modelo base soporta decodificación especulativa mediante un modelo asistente oficial (`google/gemma-4-E4B-it-assistant`) y modo de razonamiento (thinking mode) configurable a través de `enable_thinking` en la plantilla de chat. La cuantización INT4 puede reducir la tasa de aceptación del modelo asistente en comparación con el checkpoint sin cuantizar.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat instructiva.
- Razonamiento y modo thinking configurable mediante `enable_thinking` en los kwargs de la plantilla de chat.
- Comprensión de imágenes (image-text-to-text) con presupuesto de tokens visuales ajustable (`max_soft_tokens` entre 70 y 1120).
- Comprensión de audio gracias a la torre de audio de estilo conformer, mantenida en precisión completa.
- Soporte de tool calling / function calling, con parser específico `gemma4` en vLLM y `--enable-auto-tool-choice`.
- Capacidades multilingües (etiquetas `en` y `multilingual`).
- Compatibilidad con decodificación especulativa (MTP) mediante el modelo asistente oficial.
- Servido mediante API compatible con OpenAI a través de vLLM.

## Casos de uso

- **Atención al cliente multimodal**: el modelo puede gestionar conversaciones multi-turno que incluyan capturas de pantalla o fotos de producto, combinando texto e imagen en una ventana de contexto de hasta 18.432 tokens. La cuantización W4A16 reduce los requisitos de VRAM sin sacrificar la calidad de la torre de visión.
- **Análisis de documentos y gráficos**: con `max_soft_tokens` ajustado a 560 o 1120, el modelo procesa documentos densos y diagramas con detalle fino, adecuado para extracción de información de facturas, informes o gráficos técnicos.
- **Transcripción y análisis de audio**: la torre de audio sin cuantizar permite transcribir o resumir contenido de reuniones y notas de voz, integrándose en pipelines de procesamiento de audio mediante la API de vLLM.
- **Agentes con tool calling**: el soporte de function calling y el parser `gemma4` de vLLM permiten construir agentes que invoquen herramientas externas (APIs, bases de datos) en flujos multi-paso, con modo thinking opcional para razonamiento previo.
- **Asistente de código en IDE**: el modelo puede generar y explicar código dentro de un contexto largo, integrándose en extensiones de editor mediante la API compatible con OpenAI que expone vLLM.
- **Prototipado rápido en hardware de consumo**: al ser una variante INT4 de un modelo de 4,5B parámetros, puede desplegarse en GPUs con menos VRAM que el checkpoint BF16, lo que facilita experimentación local con un modelo multimodal MoE.
- **Generación aumentada por recuperación (RAG) multimodal**: combinando contexto largo y capacidad de visión, el modelo puede responder preguntas sobre colecciones de imágenes y documentos recuperados, con citas y razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 20,1 GB en safetensors; en inferencia con vLLM y cuantización W4A16 se requiere espacio adicional para caché KV y activaciones. Como referencia orientativa, un checkpoint INT4 de ~4,5B parámetros suele caber en GPUs de 24 GB, aunque no se dispone de cifras oficiales del autor.
- GPU recomendadas: el proceso de cuantización se realizó en una NVIDIA A100 80GB PCIe. Para inferencia se recomiendan GPUs con al menos 24 GB de VRAM (RTX 4090, A10G, L4) para servir con vLLM; no se dispone de datos oficiales de latencia o throughput.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) con cuantización INT4; no confirmado por el autor.
- Opciones de despliegue: vLLM (recomendado, imagen `vllm/vllm-openai:gemma4` con vLLM v0.19.1 o superior), con soporte de `--quantization autoround`, `--enable-chunked-prefill`, `--enable-prefix-caching` y `--max-model-len 18432`. También existe una variante GPTQ en `JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound-GPTQ`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B it W4A16 AutoRound (esta ficha) | 4.523.667.274 | 18.432 | Texto, imagen, audio | gemma | Hugging Face (JW-Hubs) |
| google/gemma-4-E4B-it (base) | 4.523.667.274 | no disponible | Texto, imagen, audio | gemma | Hugging Face (Google) |
| JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound-GPTQ | 4.523.667.274 | no disponible | Texto, imagen, audio | gemma | Hugging Face (JW-Hubs) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 puede degradar ligeramente la precisión respecto al modelo base en BF16; el autor no publica métricas de degradación.
- Las capas con formas no divisibles por 32 se omiten durante la cuantización, lo que introduce un impacto menor en precisión.
- La tasa de aceptación del modelo asistente de decodificación especulativa puede ser menor que con el checkpoint sin cuantizar.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad para esta variante.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan del modelo base de Google.
- La licencia `gemma` impone restricciones de uso comercial según los términos de Google; es necesario revisar la licencia completa antes de un despliegue en producción.
- El modelo está etiquetado para inglés y multilingüe, pero no se detalla la cobertura real por idioma.
- El repo tiene muy pocas descargas (31) y ningún like, por lo que no cuenta con validación comunitaria extensa.
- El autor recomienda usar imágenes Docker específicas de vLLM con parches para Gemma 4; versiones anteriores de vLLM pueden no funcionar correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante GPTQ: https://huggingface.co/JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound-GPTQ
- AutoRound (Intel): https://github.com/intel/auto-round
- AutoGPTQ: https://github.com/AutoGPTQ/AutoGPTQ
- Modelo asistente para decodificación especulativa: https://huggingface.co/google/gemma-4-E4B-it-assistant
