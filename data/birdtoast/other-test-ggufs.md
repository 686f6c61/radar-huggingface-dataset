# BirdToast/Other-Test-GGUFs

## Resumen

Other-Test-GGUFs es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario BirdToast en Hugging Face. No se trata de un modelo original, sino de una compilación de artefactos de prueba derivados de un ajuste fino (SFT) sobre el modelo base `google/gemma-4-26B-A4B-it`. El autor lo describe explícitamente como "test train for Toasty (Option 1A). Not a release", es decir, un experimento interno de entrenamiento y no una versión destinada a producción.

El artefacto documentado en la model card es `t14-26b-a4b-it-nonfiction-sft-pilot-swa-q5ks.gguf`, una cuantización Q5_K_S generada con `ggml-org/llama.cpp`. El ajuste se realizó sobre un dataset piloto de 1.200 filas de texto de no ficción (`ToastyPigeon/nonfiction-sft-pilot`), con una receta de rsLoRA restringida a capas SWA (sliding window attention) y una sola época de entrenamiento (75 pasos con batch efectivo 16).

El repositorio tiene 207,2 GB de tamaño total y los metadatos del Hub indican 27.320.697.856 parámetros en los pesos completos, lo que es coherente con un modelo de aproximadamente 27B parámetros totales. A pesar de su carácter experimental, acumula 16.818 descargas, probablemente por interés en las técnicas de ajuste empleadas (rsLoRA sobre capas SWA, máscara de subespacio kfacIF4) más que por su calidad como modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-26B-A4B-it` (MoE con attention SWA, segun la receta de ajuste) |
| Parametros totales | 27.320.697.856 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del base sugiere ~4B activos, no confirmado en la informacion) |
| Longitud de contexto | 8192 tokens en entrenamiento (`max_length: 8192`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q5_K_S (unica documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con `ggml-org/llama.cpp` @ `59b7165`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer de tipo mixture-of-experts con atención de ventana deslizante (SWA) en determinadas capas. El ajuste fino se realizó con rsLoRA (r = alpha = 16) aplicado exclusivamente a las capas SWA, saltando las capas globales 5, 11, 17, 23 y 29. Se usó una máscara de subespacio `kfacIF4`, learning rate 3e-5 con scheduler `constant_with_warmup`, gradient clipping de 2.0 y plantilla de chat `gemma4` con bloque de pensamiento vacío enmascarado. La pérdida se calculó únicamente sobre el último turno del asistente.

El dataset de entrenamiento fue `ToastyPigeon/nonfiction-sft-pilot` (revisión `b9935eba`), con 1.200 filas útiles (1.232 brutas menos 32 marcadas con incidencias menores), `max_length` de 8192 y estrategia de truncamiento `drop` (ninguna fila descartada). Se entrenó 1,0 época, equivalente a 75 pasos con batch efectivo de 16. No se documentan fases de RLHF, DPO ni datos de preferencias. El resultado se cuantizó a Q5_K_S con llama.cpp en el commit `59b7165`.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla `gemma4`).
- Ajuste orientado a prosa de no ficcion, segun el dataset piloto empleado.
- Soporte de modo "thinking" en la plantilla de chat, aunque el autor recomienda desactivarlo (`thinking off`).
- Capacidades heredadas del modelo base `gemma-4-26B-A4B-it` (razonamiento, codigo, matematicas, multilingue) no verificadas en este artefacto concreto.
- Tool calling y function calling: no confirmado para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Vision y audio: no disponibles en la informacion.

## Casos de uso

- Evaluacion de recetas de ajuste: el artefacto sirve para reproducir y comparar la tecnica rsLoRA restringida a capas SWA con mascara kfacIF4 frente a ajustes completos, en un entorno controlado de 75 pasos.
- Generacion de prosa de no ficcion: dado el dataset de entrenamiento, puede emplearse para redactar textos expositivos y divulgativos, aunque sin garantias de calidad por su caracter piloto.
- Pruebas de cuantizacion Q5_K_S: util para medir la degradacion de calidad y el rendimiento de esta cuantizacion concreta sobre un modelo de ~27B en llama.cpp.
- Banco de pruebas de plantillas de chat: permite validar el manejo del bloque de pensamiento enmascarado y la perdida sobre el ultimo turno del asistente en pipelines de evaluacion.
- Inferencia local con llama.cpp: al estar en GGUF, puede cargarse en `llama.cpp` u Ollama para experimentos de laboratorio en maquinas con suficiente memoria.
- Referencia para experimentos de SWA: investigadores interesados en el comportamiento de la atencion de ventana deslizante pueden usar este checkpoint como punto de partida documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de ~27B parametros en Q5_K_S ocupa aproximadamente 18-20 GB de pesos; con overhead de contexto de 8192 tokens, se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justa para Q5_K_S con contexto moderado).
- Consumer GPU: cabe en RTX 4090 y RTX 3090 (24 GB) con contexto reducido; en GPUs de 16 GB requeriria cuantizaciones menores no documentadas en el repo.
- Opciones de despliegue: `llama.cpp` (formato nativo), Ollama y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma directa sin conversion.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados por el autor: temperature 0.9, top_p 0.95, min_p 0.0, top_k 0, thinking off.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BirdToast/Other-Test-GGUFs | ~27,3B (MoE) | 8192 (entrenamiento) | no disponible | GGUF Q5_K_S | Ajuste piloto, no release |
| google/gemma-4-26B-A4B-it | ~26B (MoE, ~4B activos) | no disponible | Gemma (terminos de Google) | safetensors | Modelo base oficial |
| Modelos GGUF comunitarios de ~27B | variable | variable | variable | GGUF | Alternativas de cuantizacion no verificadas en esta busqueda |

## Limitaciones y advertencias

- El autor declara explicitamente que no es una release ("Not a release"); no debe usarse en produccion.
- Entrenado solo 75 pasos sobre 1.200 filas: riesgo alto de sobreajuste al dataset piloto y de degradacion de capacidades generales del base.
- Licencia no especificada: no se puede confirmar el uso comercial; ademas hereda las restricciones del modelo base Gemma de Google.
- Riesgo de alucinacion no evaluado; sin benchmarks publicados.
- Idiomas soportados no documentados; el dataset de ajuste parece monolingue (no ficcion, idioma no indicado).
- Contexto de entrenamiento limitado a 8192 tokens; comportamiento mas alla de esa longitud no verificado.
- El bloque de pensamiento enmascarado y la perdida solo en el ultimo turno pueden producir respuestas menos robustas en conversaciones multi-turno.
- Repositorio de 207,2 GB con multiples artefactos de prueba; solo uno esta documentado en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BirdToast/Other-Test-GGUFs
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de ajuste: https://huggingface.co/datasets/ToastyPigeon/nonfiction-sft-pilot
- llama.cpp (herramienta de cuantizacion): https://github.com/ggml-org/llama.cpp
