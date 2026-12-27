# 60k41p/muse-glimmer-1.5-30b-iq8r-dflash

## Resumen

Muse Glimmer 1.5 30B IQ8R + DFlash2 es una cuantización en formato `.rad` del modelo multimodal Muse Glimmer 1.5 30B de meta-models, preparada por el usuario 60k41p para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. El contenedor empaqueta el tronco del modelo en int8 (W8A8) cuantizado con GPTQ en el dominio de Hadamard, junto con el codificador de percepción visual ViT-G/14 en bf16 y un drafter DFlash2 de difusión por bloques para decodificación especulativa.

El modelo resuelve el problema de servir un modelo de 30B con capacidades de visión y tool calling en hardware consumer AMD de gama alta (R9700) con una pérdida de calidad muy baja (≈0,7 % de error de cuantización frente al modelo bf16). Su ventana de contexto nativa es de 1.048.576 tokens sin escalado RoPE, lo que lo hace adecuado para sesiones agénticas largas.

Es relevante ahora porque demuestra un flujo completo de cuantización int8 + decodificación especulativa optimizado para ROCm y porque documenta un fallo real de plantilla Jinja en sesiones largas de tool calling, aportando una plantilla corregida (`chat_template-fixed.jinja`) que evita el límite de 4 millones de pasos de ejecución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Muse Glimmer 1.5 30B) con encoder visual ViT-G/14 y drafter DFlash2 de difusión por bloques |
| Parametros totales | 30B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa, sin rope scaling) |
| Tipos de cuantizacion | Tronco int8 (W8A8) con GPTQ en dominio Hadamard; lm_head int8 con escala bf16; drafter DFlash2 int8 (grupo 128) y cabeza de vocabulario en 2 bits; encoder visual bf16; KV cache bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor radiance, 34,06 GiB) |

## Arquitectura y entrenamiento

Sobre el modelo base Muse Glimmer 1.5 30B (arquitectura transformer multimodal con encoder ViT-G/14 para imagen y vídeo), esta versión aplica una cuantización int8 de tipo W8A8 en el tronco: cada capa lineal del tronco usa códigos int8 (−127..127) con escala u8 por fila y 256 elementos de K bajo una escala bf16 por fila. Cada bloque de 128 de K se rota mediante una transformación de Hadamard no normalizada antes del redondeo, y los códigos se eligen con GPTQ frente a las Hessianas de cada capa. El `lm_head` también es int8 con escala bf16 por fila y grupos de 128.

La decodificación especulativa se implementa con DFlash2, un drafter de difusión por bloques con bloques de borrador de 16 posiciones (1 ancla + hasta 15 borradores). Sus capas lineales están en int8 (grupo 128, rotación Hadamard) y su cabeza de vocabulario usa códigos de 2 bits cuyos candidatos principales se re-puntúan contra la cabeza del propio modelo. El error de cuantización del tronco se estima en ≈0,7 % frente al modelo bf16. No se dispone de datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y vídeo en peticiones de chat mediante el encoder ViT-G/14 en bf16.
- Entrada de texto e imagen (`image-text-to-text`).
- Soporte de tool calling / function calling mediante plantilla de chat Jinja.
- Sesiones agénticas largas de múltiples pasos, con la plantilla corregida `chat_template-fixed.jinja`.
- Decodificación especulativa automática mediante drafter DFlash2 integrado.
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- Sesiones agénticas largas con tool calling: el modelo soporta hasta 1.048.576 tokens de contexto; con `chat_template-fixed.jinja` evita el fallo de presupuesto de 4M de pasos en historiales de hasta ~400K tokens de herramientas.
- Atención al cliente multimodal multi-turno: puede integrar imágenes del usuario junto a texto conversacional gracias al codificador ViT-G/14 y al contexto largo.
- Análisis de vídeo e imagen en flujos de chat: el encoder visual procesa vídeo junto a instrucciones textuales dentro de la misma petición.
- Servicio de inferencia en GPUs AMD RDNA4: el formato `.rad` y el motor radiance permiten desplegar en R9700 con ROCm 10.2, ~32.240 MB de VRAM por tarjeta con tensor parallel 2.
- Evaluación comparativa de cuantización: el ~0,7 % de error frente a bf16 permite usar el contenedor como referencia reproducible de calidad int8 + GPTQ-Hadamard.
- Generación de código asistida con herramientas: integrable en pipelines con tool calling y decodificación especulativa para reducir latencia en generación de código.
- Investigación sobre decodificación especulativa: DFlash2 con borradores de 16 posiciones y re-puntuación de candidatos sirve para estudiar throughput de sd en motores ROCm.
- Procesamiento de documentos extensos con imágenes: combinación de contexto de 1M tokens y visión para análisis de documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento disponible es el error de cuantización estimado (~0,7 % del tronco frente al modelo bf16) y consumo de VRAM (~32.240 MB por tarjeta con 2× R9700, ~99 % de utilización, ROCm 10.2 y driver AMDGPU v31.70).

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 34,06 GiB; con KV cache bf16 y contexto máximo de 1.048.576 tokens se observa ~32.240 MB de VRAM asignada por tarjeta en configuración tp=2.
- Configuración de referencia: 2× AMD Radeon R9700 (RDNA4) con ROCm 10.2 y driver AMDGPU v31.70, tensor parallelism 2, `placement: all_vram`, `kv-cache-dtype: bf16`.
- No cabe en una única GPU consumer de 24 GB; es necesaria al menos la configuración de 2 tarjetas indicada o GPU con ≥34 GiB efectivos.
- Motor de despliegue: radiance 2.11.0 o superior (formato `.rad` exclusivo); no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Decodificación especulativa: activable con `num-speculative-tokens: auto` y `draft-window: adaptive`.
- Latencia y throughput: no disponible (solo se documenta la utilización de VRAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B (bf16 original) | 30B | 1.048.576 | apache-2.0 | safetensors de meta-models; inferencia en múltiples motores |
| Esta cuantización IQ8R + DFlash2 | 30B | 1.048.576 | apache-2.0 | `.rad` para radiance sobre ROCm/RDNA4 |
| Otros modelos de 30B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada, más allá del modelo base bf16 del que deriva esta cuantización.

## Limitaciones y advertencias

- Dependencia estricta del motor radiance 2.11.0 o superior; no es portable a vLLM, llama.cpp ni Ollama.
- Orientado exclusivamente a GPUs AMD RDNA4 con ROCm; no está pensado para CUDA.
- La plantilla de chat incluida originalmente resuelve nombres de funciones de forma cuadrática y agota el presupuesto de 4M de pasos Jinja de radiance alrededor de ~300K-400K tokens de historial de herramientas: es obligatorio usar `chat_template-fixed.jinja` en sesiones agénticas largas.
- La cuantización int8 introduce un error aproximado del 0,7 % frente al modelo bf16; puede afectar a tareas sensibles a precisión.
- La cabeza de vocabulario del drafter usa códigos de 2 bits con re-puntuación de candidatos, lo que podría degradar la aceptación de borradores en dominios léxicos raros.
- Riesgo de alucinación del modelo base: no evaluado ni documentado en la información disponible.
- Idiomas admitidos: no disponible; no verificable.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: apache-2.0, permitida para uso comercial con atribución según licencia; verificar siempre los términos exactos.
- La inferencia del KV cache en bf16 con contexto máximo de 1.048.576 tokens requiere presión de memoria significativa; con tp=2 a ~99 % de VRAM la configuración está en su límite.

## Enlaces

- Hugging Face: https://huggingface.co/60k41p/muse-glimmer-1.5-30b-iq8r-dflash
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo assistant / drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
