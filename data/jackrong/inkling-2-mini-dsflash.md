# Jackrong/Inkling-2-Mini-DSFlash

## Resumen

Inkling-2-Mini-DSFlash es un ajuste fino (fine-tune) experimental del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por el usuario Jackrong. El modelo parte de la arquitectura propietaria `inkling2_loop` de Thinking Machines Lab —un transformer con pesos compartidos y bucle de capas— y se ha entrenado mediante destilación de trazas de razonamiento (chain-of-thought) procedentes de modelos docentes DeepSeek-Flash-1017 y DeepSeek-V4-Pro. El objetivo del experimento es doble: validar la compatibilidad de Unsloth con la arquitectura looped MoE de Inkling 2 Mini y ejercitar el pipeline completo de fine-tuning CoT, desde la preparación de datos hasta la fusión del adaptador LoRA en el checkpoint BF16 y su exportación a NVFP4.

El modelo conserva las capacidades multimodales del base (pipeline image-text-to-text) y añade un formato de razonamiento nativo potenciado por la destilación. Cuenta con 26.388.646.440 parámetros totales según los safetensors, organizados en 24 capas físicas con 3,4B activos por pasada y 5,4B efectivos en cómputo a lo largo de las tres pasadas del bucle. El contexto declarado alcanza 1M de tokens gracias a un esquema de atención híbrida 5:1.

Es relevante ahora porque explora dos frentes de actualidad: las arquitecturas looped con pesos compartidos como alternativa eficiente a escalar profundidad, y la destilación de razonamiento desde modelos docentes de gran tamaño a modelos compactos. La licencia Apache 2.0 y el formato NVFP4 lo hacen atractivo para despliegue en vLLM, aunque su carácter experimental y su escasa adopción (19 descargas) exigen cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucle de pesos compartidos (`inkling2_loop`), MoE híbrido con atención 5:1 |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | 3,4B por pasada; 5,4B efectivos en cómputo (3 pasadas) |
| Longitud de contexto | 1M tokens (declarado en la model card) |
| Tipos de cuantizacion | NVFP4 (exportado); el base admite otras cuantizaciones vía Unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, 8-bit/modelopt) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura looped transformer de Inkling 2 Mini. Frente a un decoder-only estándar donde cada capa se ejecuta una vez por token, aquí se almacenan 24 capas físicas pero se ejecutan 48 visitas lógicas por token. Las capas 0–5 (preludio) se ejecutan una vez, las capas 6–17 se repiten tres veces con pesos compartidos y las capas 18–23 (cola) se ejecutan una vez, sumando 6 + 3×12 + 6 = 48 visitas. Cada pasada por el núcleo arranca desde la salida guardada del preludio (anchor reset) y las capas del núcleo consultan dos bloques residuales de 6 capas de la pasada anterior mediante depth-wise attention con 4 queries aprendidas, mezclando mensajes Q, K, V y MoE dedicados a través de controladores de gating de rango 64.

La atención es híbrida 5:1: cada bloque de 6 capas combina 5 capas de atención local con ventana deslizante de 1.024 tokens y 1 capa de atención causal completa con convoluciones cortas dinámicas de clave/valor (kernel = 4), 24 cabezas de query y 8 de KV (GQA), logits de posición relativa aprendidos y output gate con attention sink. El enrutamiento MoE es Top-8 sobre 128 expertos SwiGLU. El entrenamiento consistió en preparar trazas de razonamiento destiladas de DeepSeek-Flash-1017 y DeepSeek-V4-Pro, renderizarlas con la plantilla de chat nativa de Inkling y aplicar pérdida solo sobre el pensamiento y la respuesta final del asistente, mediante LoRA con Unsloth y posterior fusión en BF16 antes de exportar a NVFP4.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking nativo (chain-of-thought explícito).
- Comprensión de imagen y texto (pipeline image-text-to-text, multimodal).
- Razonamiento reforzado por destilación de trazas de DeepSeek-Flash-1017 y DeepSeek-V4-Pro.
- Generación de código y tareas de resolución de problemas (demostrado en el ejemplo de animación generada en Claude Code).
- Capacidades conversacionales multi-turno con contexto de hasta 1M tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: implícito en el formato CoT, sin confirmación explícita de framework de agentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento con trazas auditables: el formato CoT nativo permite desplegar el modelo en entornos donde se requiere inspeccionar el proceso de pensamiento antes de la respuesta final, útil en validación de pipelines de razonamiento.
- Generación de código asistida: el modelo puede integrarse en asistentes de programación que necesitan contexto largo (1M tokens) para analizar repositorios completos y razonar sobre dependencias entre ficheros.
- Prototipado multimodal: al aceptar imagen y texto, sirve para experimentos de descripción de capturas, extracción de información de diagramas o asistencia sobre documentación técnica visual.
- Investigación en destilación de razonamiento: es un caso de referencia para estudiar cómo se transfieren trazas CoT de modelos docentes grandes a arquitecturas looped compactas, con notebook reproducible incluido.
- Despliegue de alto throughput en vLLM: el formato NVFP4 y la librería vLLM permiten servir el modelo con latencias bajas; el autor reporta 295 tokens/s de media y picos de 504 tokens/s en su demo.
- Evaluación de arquitecturas looped: útil para comparar el rendimiento de un transformer con pesos compartidos frente a arquitecturas densas de tamaño similar en tareas de razonamiento y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es de inferencia: 295 tokens/s de media y 504 tokens/s de pico con NVFP4 en vLLM, durante la generación de una animación en Claude Code en 6,4 minutos.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 20,2 GB en NVFP4; la inferencia en esa cuantización requiere aproximadamente 20–24 GB de VRAM, mientras que una carga en BF16 del checkpoint fusionado (26,4B parámetros) requeriría del orden de 52–56 GB.
- GPU recomendadas: A100 80GB o H100 para BF16; L40S, RTX 6000 Ada o A100 40GB para NVFP4.
- Cabe en GPU de consumo: sí, en NVFP4 cabe en RTX 4090 (24 GB) y RTX 5090; en BF16 no cabe en GPU de consumo.
- Opciones de despliegue: vLLM (librería declarada, con soporte NVFP4), llama.cpp/Ollama no confirmados para esta arquitectura looped, TGI no confirmado.
- Latencia y throughput: 295 tokens/s de media y 504 tokens/s de pico reportados por el autor en NVFP4 con vLLM; sin datos de latencia por token publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-DSFlash | 26,4B totales / 3,4B activos por pasada | 1M | Apache 2.0 | safetensors NVFP4 | Fine-tune CoT experimental sobre Inkling-2-Mini |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | 1M | no disponible | safetensors | Modelo original sin destilación CoT |
| DeepSeek-V4.1-Flash-1017 (docente) | no disponible | no disponible | no disponible | no disponible | Modelo docente usado para destilar trazas |
| Modelos densos de ~27B (referencia genérica) | ~27B | variable | variable | variable | Mayor coste de cómputo por token al no tener pesos compartidos ni MoE |

La comparación directa con alternativas concretas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental por el autor; no recomendado para producción sin validación previa.
- Escasa adopción (19 descargas, 2 likes) y creado en diciembre de 2026: sin ecosistema de validación independiente.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a los modelos destilados con CoT; las trazas de razonamiento pueden contener pasos plausibles pero incorrectos.
- Sesgos no documentados en la model card.
- La arquitectura looped (`inkling2_loop`) es poco común; el soporte en herramientas distintas de vLLM (llama.cpp, Ollama, TGI) no está confirmado.
- El formato NVFP4 requiere hardware compatible (GPU Blackwell o Ada con soporte FP4); en GPUs anteriores puede degradarse o no funcionar.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del modelo docente por si imponen restricciones adicionales sobre los datos de destilación.
- El contexto de 1M tokens es una declaración del autor; no se han publicado evaluaciones de recuperación en ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo docente: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Blog de Inkling 2 Mini: https://huggingface.co/blog/inkling2mini
- Notebook de fine-tuning: https://github.com/R6410418/Jackrong-llm-finetuning-guide/blob/main/train_code/Inkling_2_Min_Thinking.ipynb
- Guía complementaria: https://github.com/R6410418/Jackrong-llm-finetuning-guide/blob/main/train_code/guides/inkling-2-min-thinking.md
- Guía general de fine-tuning: https://github.com/R6410418/Jackrong-llm-finetuning-guide
- Unsloth: https://github.com/unslothai/unsloth
- Perfil del autor en X: https://x.com/JackrongAI
- Perfil de Kyle Hessling en X: https://x.com/KyleHessling1
