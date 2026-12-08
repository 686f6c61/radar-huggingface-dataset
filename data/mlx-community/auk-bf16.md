# mlx-community/AuK-bf16

## Resumen

AuK es un modelo unificado de generacion y edicion de voz desarrollado por Tencent Hunyuan. A diferencia de los sistemas TTS clasicos, AuK acepta una instruccion en lenguaje natural que puede abarcar tanto sintesis de voz zero-shot (clonacion a partir de una referencia) como edicion de contenido (reemplazar, insertar o borrar palabras), edicion acustica (tono, velocidad, volumen), edicion paralinguistica (emocion, timbre, eliminacion de acento, susurro, sonidos no verbales) y tareas de mejora y separacion de fuentes. El repositorio aqui descrito es la conversion a MLX (bf16) realizada por la comunidad mlx-community, pensada para su uso desde Swift a traves de xocialize/mlx-auk-swift.

La arquitectura combina un DiT de estilo Flux2Edit (10 bloques MMDiT y 20 bloques single-stream, dimension 1536, con 36 capas de fusion) que opera sobre latentes de un VAE BigVGAN-Flow a 24 kHz (hop 480, latentes de 64 dimensiones). El modelo base es tencent/AuK y su informe tecnico es arXiv:2609.08936. El muestreo por defecto emplea 32 pasos Euler con CFG 2.0 y sway -1, lo que supone 64 pasadas por el DiT.

La relevancia de esta ficha esta en la advertencia de licencia: aunque los pesos DiT y VAE son MIT, el pipeline completo requiere un encoder semantico (Qwen2.5-Omni-3B thinker) bajo la Qwen Research License, de uso exclusivamente investigador y no comercial. Por tanto, cualquier despliegue en produccion queda condicionado hasta que Tencent publique un encoder permisivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT Flux2Edit (10 MMDiT + 20 single-stream, dim 1536) con VAE BigVGAN-Flow; encoder semantico externo Qwen2.5-Omni-3B thinker |
| Parametros totales | no disponible (repo de 3,4 GB en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en este repo; encoder disponible en bf16, 8-bit y 4-bit |
| Idiomas soportados | no disponible (la model card menciona pruebas en ingles y mandarin) |
| Licencia | MIT para DiT y VAE; el encoder Qwen2.5-Omni-3B thinker es Qwen Research License (solo investigacion, no comercial) |
| Formato de pesos | safetensors (dit.safetensors, vae.safetensors) + config.json; layout de convoluciones MLX (O, K, I) |

## Arquitectura y entrenamiento

El modelo se estructura en dos etapas. Un encoder semantico externo (Qwen2.5-Omni-3B thinker) procesa la instruccion y el audio de referencia para producir representaciones condicionantes. Sobre ellas opera un DiT de tipo Flux2Edit con 10 bloques MMDiT y 20 bloques single-stream de dimension 1536, mas 36 capas de fusion que integran la informacion del encoder. La salida del DiT se decodifica mediante un VAE BigVGAN-Flow a 24 kHz con hop 480 y latentes de 64 dimensiones. Los pesos de fusion (logits, escala y frecuencias RoPE) se mantienen en fp32 incluso en el checkpoint bf16.

El muestreo por defecto usa 32 pasos Euler con CFG 2.0 y sway -1, equivalentes a 64 pasadas por el DiT, con un RTF aproximado de 0,89 en bf16 sobre un chip M5 Max. La conversion a MLX fue validada contra la implementacion PyTorch de referencia en fp32: el latente generado queda dentro de relL2 ≤ 6,6e-4 y la forma de onda dentro de ≤ 7,5e-3. En bf16 frente a fp32 sobre 36 renders se observa una tasa de error de -1,2 puntos, SIM CAM++ de -0,023 y DNSMOS de -0,01. No se dispone de informacion sobre el volumen de datos de entrenamiento, su composicion ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz zero-shot a partir de una muestra de referencia.
- TTS con instrucciones (instruct TTS) en lenguaje natural.
- Edicion de contenido: reemplazo, insercion y borrado de palabras en un audio existente.
- Edicion acustica: modificacion de tono, velocidad y volumen.
- Edicion paralinguistica: emocion, timbre, eliminacion de acento, susurro y sonidos no verbales.
- Mejora de audio (enhancement) y separacion de fuentes.
- Control mediante instrucciones unificadas: una sola frase en lenguaje natural selecciona la tarea.
- Integracion nativa en Swift mediante AuKCore (AukPipeline, AukRequest, AukInstruction).

## Casos de uso

- Doblaje y localizacion: sustituir el habla de un video por otra lengua o acento manteniendo el timbre original, usando la edicion de contenido y la eliminacion de acento sobre la pista de referencia.
- Postproduccion de podcast: corregir palabras mal pronunciadas insertando o reemplazando fragmentos sin regrabar la locucion completa.
- Prototipado de asistentes de voz: generar muestras zero-shot con distintas voces para evaluar la experiencia conversacional antes de contratar locutores.
- Accesibilidad: convertir texto a voz clonando la voz del propio usuario para personas con perdida de habla, siempre que el uso encaje en el marco de investigacion de la licencia del encoder.
- Edicion emocional de audiolibros: ajustar la emocion y el ritmo de pasajes concretos mediante instrucciones paralinguisticas sin regenerar capitulos enteros.
- Limpieza de grabaciones de campo: aplicar enhancement y separacion para aislar voces de ruido de fondo en entrevistas o notas de voz.
- Investigacion en edicion de habla: banco de pruebas reproducible en MLX para comparar estrategias de edicion acustica y paralinguistica frente a la referencia PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de paridad frente a la implementacion de referencia:

| Metrica | Resultado |
|---|---|
| Error relativo L2 del latente (fp32 vs PyTorch) | ≤ 6,6e-4 |
| Error de forma de onda (fp32 vs PyTorch) | ≤ 7,5e-3 |
| Tasa de error bf16 vs fp32 (36 renders) | -1,2 puntos |
| SIM CAM++ bf16 vs fp32 | -0,023 |
| DNSMOS bf16 vs fp32 | -0,01 |
| CER de de-accent con encoder 4-bit en mandarin | 3,6 % → 17,9 % (falla la puerta de paridad) |
| RTF en bf16 sobre M5 Max | ≈ 0,89 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 3,4 GB en bf16 y hay que sumar el encoder Qwen2.5-Omni-3B (bf16, 8-bit o 4-bit).
- GPU recomendadas: no disponible. La model card solo documenta ejecucion en Apple Silicon (M5 Max) mediante MLX.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas al usar el encoder en 8-bit o 4-bit, aunque no hay cifras oficiales.
- Opciones de despliegue: MLX (Python) y MLX-Swift a traves de xocialize/mlx-auk-swift. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF ≈ 0,89 en bf16 sobre M5 Max con 32 pasos Euler y CFG 2.0 (64 pasadas por el DiT). No hay datos para otras plataformas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (edicion unificada de voz) con parametros, contexto y licencia verificables.

## Limitaciones y advertencias

- Licencia: los pesos DiT y VAE son MIT, pero el pipeline completo requiere el encoder Qwen2.5-Omni-3B bajo Qwen Research License, de uso solo investigador y no comercial. Cualquier despliegue en produccion queda bloqueado hasta que Tencent publique un encoder permisivo.
- El encoder en 4-bit falla la puerta de paridad en mandarin (CER de de-accent de 3,6 % a 17,9 %); para ediciones en mandarin debe usarse el 8-bit.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica oficial.
- La conversion a MLX no esta respaldada por Tencent; los pesos son modificados.
- El rendimiento esta medido unicamente en Apple Silicon; no hay datos de latencia en GPU NVIDIA.
- El muestreo por defecto exige 64 pasadas por el DiT, lo que limita el throughput en hardware modesto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/AuK-bf16
- Modelo base: https://huggingface.co/tencent/AuK
- Informe tecnico: https://arxiv.org/abs/2609.08936
- Port en Swift: https://github.com/xocialize/mlx-auk-swift
- Encoder Qwen2.5-Omni-3B thinker (bf16): https://huggingface.co/mlx-community/Qwen2.5-Omni-3B-Thinker-bf16
- Codigo de referencia PyTorch: https://github.com/Tencent-Hunyuan/AuK
- Issue sobre encoder permisivo: https://github.com/Tencent-Hunyuan/AuK/issues/13
