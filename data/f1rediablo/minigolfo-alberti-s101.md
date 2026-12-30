# f1rediablo/minigolfo-alberti-s101

## Resumen

alberti es un modelo de lenguaje causal de tipo híbrido denso/MoE desarrollado por el usuario f1rediablo dentro de la familia "minigolfo" (etiqueta `parametro-golfo`). Con 136,07 M de parámetros totales y 96,53 M activos, el modelo apunta a entornos de investigación y despliegue en hardware modesto, empleando una arquitectura de 16 capas con dimensión oculta 640, GQA 10/5, mezcla de 8 capas densas y 8 capas MoE fino con enrutamiento top-2 y balanceo aux-loss-free.

Su rasgo diferencial es la incorporación de mecanismos poco convencionales en modelos de este tamaño: splines KAN cuadráticas por canal, un lector causal de trigramas ROSA en la primera capa, Value Residual, skips estilo U-Net, XSA, Gated Attention, tablas coprimas de bigramas y un puntero neuronal de dos cabezas con temperaturas aprendidas. El entrenamiento se realizó sobre 500 M de tokens estrictos, con una ventana máxima de 1000 tokens, y reporta un BPB ponderado de 1,0108, con resultados separados por idioma (ES 0,9178 · CA 1,0032 · GL 1,0626 · EU 1,1525), lo que sugiere una orientación a lenguas peninsulares.

El modelo se publica bajo licencia Apache 2.0 con pesos en safetensors (2,7 GB de repositorio). Su relevancia radica en la combinación de eficiencia del MoE fino con técnicas experimentales de atención y modelado léxico, que lo sitúan como una pieza interesante para investigación en arquitecturas compactas más que como un modelo listo para producción general. No obstante, la información pública disponible es escasa: no hay pipeline declarado, ni idiomas especificados en metadatos, ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido denso/MoE (16 capas, d=640, GQA 10/5) con técnicas adicionales: Spline-KAN, ROSA, Canon-A/C, Value Residual, U-Net skips, XSA, Gated Attention, puntero neuronal y mezcla adaptativa de salida |
| Parametros totales | 136,07 M |
| Parametros activos | 96,53 M |
| Longitud de contexto | 1000 tokens (`max_length=1000`) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible en metadatos; el modelo reporta BPB por idioma para ES, CA, GL y EU |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 16 capas con dimensión 640 y atención con GQA 10/5. Ocho capas son densas con anchura de feed-forward 2432; las otras ocho son capas MoE fino con una rama compartida de 1280 y ocho expertos de 640 activando los dos mejores (top-2), con balanceo de carga *aux-loss-free*. Sobre esa base se añaden componentes experimentales: splines KAN cuadráticas C1 de cinco nudos por canal, un lector causal de trigramas ROSA en la capa 0, mecanismos Canon-A/C y Value Residual v0, conexiones skip tipo U-Net, XSA, Gated Attention, doble tabla coprima de bigramas y un puntero neuronal de dos cabezas con temperaturas aprendidas, 32 buckets de distancia, frecuencia causal y null-key. La salida se produce mediante una mezcla adaptativa de siete ramas con recencia aprendida.

El entrenamiento se llevó a cabo con el optimizador NorMuon V4 (`NS=5` en capas densas, `NS=3` en expertos), Cautious Weight Decay con `wd=0` en las tablas léxicas y una rampa progresiva suave de idioma/dominio, sobre aproximadamente 500 M de tokens estrictos. El cómputo acumulado reportado es de `2,976e17` FLOPs incluyendo atención causal completa, puntero, ROSA, Canon, pasos de NorMuon y EMA. No se menciona RLHF, DPO ni etapas de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de texto causal en contextos de hasta 1000 tokens.
- Modelado de lenguaje multilingüe orientado a lenguas peninsulares, con métricas reportadas para español (ES), catalán (CA), gallego (GL) y euskera (EU).
- Mecanismos léxicos y de bigramas integrados en la arquitectura (tablas coprimas y puntero neuronal) que refuerzan el modelado de secuencias locales.
- Mezcla adaptativa de siete ramas de salida con recencia aprendida.
- No hay evidencia publicada de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay evidencia publicada de capacidades de visión, audio ni modo de razonamiento explícito.
- No se documenta una plantilla de chat ni un formato de prompt propietario.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como banco de pruebas reproducible de un transformer híbrido denso/MoE con técnicas como Spline-KAN, ROSA o Value Residual, sobre un preset de 500 M de tokens estrictos y métricas BPB por idioma.
- Evaluación comparativa de lenguas peninsulares: dado que publica BPB separados para ES, CA, GL y EU, es útil en estudios de equidad lingüística o como baseline de modelos compactos en esos idiomas.
- Modelado de contexto corto en entornos muy limitados: con 95,53 M de parámetros activos y pesos en safetensors dentro de un repo de 2,7 GB, cabe en GPU consumer para inferencia y en CPU razonablemente en entornos de investigación.
- Prototipado de técnicas de enrutamiento MoE fino: las ocho capas MoE con top-2 y balanceo aux-loss-free permiten experimentar con extracción y análisis de routing sin coste de un MoE grande.
- Comprobaciones de pipeline de evaluación de lenguaje: sus métricas BPB por idioma facilitan la integración en pipelines reproducible de validación de modelos de lenguaje cortos.
- Exploración de feedback léxico con punteros y bigramas: útil para estudiar cómo modelos pequeños aprovechan información léxica explícita frente a modelos puramente neuronales.
- No se recomienda para atención al cliente, generación de código en producción, agentes ni RAG empresarial, ya que no hay evidencia de rendimiento en esas tareas y el contexto es de 1000 tokens.

## Benchmarks y rendimiento

El autor reporta una métrica BPB ponderada v1.2 (`ck_100`). No se aportan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Metrica | Resultado |
|---|---|
| BPB ponderado v1.2 (`ck_100`) | 1,0108 |
| BPB español (ES) | 0,9178 |
| BPB catalán (CA) | 1,0032 |
| BPB gallego (GL) | 1,0626 |
| BPB euskera (EU) | 1,1525 |
| Tokens de entrenamiento | ~500 M estrictos |
| FLOPs reportados | 2,976e17 |
| Contexto máximo | 1000 tokens |

No se han publicado resultados de otros benchmarks en la información disponible ni comparaciones oficiales con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB de pesos para 136 M de parámetros totales; en la práctica, 1–2 GB contando activaciones, KV cache y overhead para contexto de 1000 tokens.
- VRAM estimada en cuantización int8: del orden de 0,15 GB de pesos; en int4, del orden de 0,08 GB. Hay que tener en cuenta que solo se publican pesos safetensors, no GGUF, por lo que las cuantizaciones mencionadas requerirían convertirlos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es sobrada para el modelo en fp16; también cabe en GPUs de portátil con 6–8 GB.
- Cabe en GPU consumer y es viable en CPU para experimentación puntual, aunque la latencia en CPU no está documentada.
- Opciones de despliegue: los pesos safetensors sugieren uso vía Transformers con el código o configuración del repositorio; vLLM, llama.cpp, Ollama y TGI no están documentados oficialmente para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alberti (minigolfo) | 136,07 M | 96,53 M | 1000 | Apache 2.0 | Hugging Face, repo safetensors |
| GPT-2 small | ~124 M | 124 M (denso) | 1024 | MIT | Amplia, con versiones GGUF |
| SmolLM2-135M | 135 M | 135 M (denso) | 8192 | Apache 2.0 | Amplia, con GGUF |
| Qwen2.5-0.5B | 494 M | 494 M (denso) | 32768 | Apache 2.0 | Amplia, con GGUF |

La comparación de rendimiento frente a esos modelos no está disponible en la información proporcionada. En parámetros, alberti está alineado con GPT-2 small y SmolLM2-135M, y muy por debajo de Qwen2.5-0.5B, pero su ventana de contexto (1000 tokens) es notablemente inferior a la de los modelos publicados desde 2023.

## Limitaciones y advertencias

- Ventana de contexto de solo 1000 tokens: bloquea casos de uso con prompts largos, RAG intensivo o conversaciones multi-turno extensas.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), solo BPB, por lo que su capacidad real en tareas downstream es incierta.
- No se describe pipeline de alineación (RLHF/DPO) en el entrenamiento; es de esperar riesgo elevado de alucinación y baja adherencia a instrucciones.
- El pipeline de Hugging Face no está declarado y no hay plantilla de chat ni documentación de formato de prompt, lo que complica el uso directo con bibliotecas como Transformers o vLLM.
- Solo se publican pesos safetensors; no hay conversiones oficiales a GGUF ni cuantizaciones listas para llama.cpp u Ollama.
- Los metadatos de idiomas supuestamente soportados aparecen como "no disponibles", aunque las métricas BPB cubren ES, CA, GL y EU; no hay evidencia de cobertura real de otros idiomas.
- El uso comercial está permitido por la licencia Apache 2.0, pero la ausencia de evaluación de calidad y de herramientas de moderación desaconseja su uso en producción expuesta a usuarios.
- Los componentes experimentales (ROSA, Canon, NorMuon) no han sido validados de forma independiente; el autor y el repositorio tienen 0 descargas y 0 likes.
- Riesgos de sesgo: no hay informes de evaluación de sesgos ni de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f1rediablo/minigolfo-alberti-s101
- Paper, blog, repositorio o demo oficiales: no disponibles en la información proporcionada.
