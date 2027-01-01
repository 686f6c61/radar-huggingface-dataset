# Nadie-7/Wukong-9B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic

## Resumen

Wukong 9B es un modelo de lenguaje de la familia Qwen3.5 obtenido mediante fusión de pesos por interpolación esférica lineal (SLERP, con t = 0,4) entre dos ajustes finos "heretic" de Qwen/Qwen3.5-9B: Qwopus3.5-9B-Coder-UNCENSORED-heretic (orientado a código y agentes) y DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (razonamiento matemático y científico destilado de DeepSeek-V4-Pro). El objetivo de la fusión es combinar razonamiento estructurado, matemáticas y conocimiento STEM con generación de código, depuración, llamada a herramientas y flujos agénticos, todo en una única comprobación 9.653.104.368 de 9.653.104.368 de parámetros (aproximadamente 9.653.104.368 de parámetros, 19,3 GB en safetensors a precisión completa).

El modelo se publica bajo licencia Apache 2.0, admite cinco idiomas (inglés, chino, español, ruso y japonés) y usa la etiqueta de pipeline `image-text-to-text`, por lo que hereda la arquitectura multimodal de texto e imagen de la familia Qwen3.5. Es relevante para desarrolladores que quieren un modelo de tamaño compacto (clase 9B) desplegable en local con capacidades de razonamiento y agentes, sin capas de rechazo fuertes, aunque con las advertencias propias de un merge experimental sin etapa de alineación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, pipeline image-text-to-text); no se detalla en la ficha si es denso o MoE |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo safetensors a precisión completa en el repositorio) |
| Idiomas soportados | inglés (en), chino (zh), español (es), ruso (ru), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 19,3 GB) |

## Arquitectura y entrenamiento

Wukong 9B no se entrena desde cero: es un merge en el espacio de pesos mediante SLERP con parámetro t = 0,4, dando mayor peso al primer progenitor (Qwopus3.5-9B-Coder-UNCENSORED-heretic) y menor al segundo (DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic). Ambos derivan de Qwen/Qwen3.5-9B y han sido decensurados con la técnica Heretic (abliterated); la ficha confirma que el comportamiento abliterado se conserva tras la fusión.

Los datos de entrenamiento de los progenitores provienen de tres fuentes: aproximadamente 250 000 muestras de matemáticas y STEM destiladas de DeepSeek-V4-Pro en modo Max Effect (progenitor DeepSeek); trazas de razonamiento reconstruidas con Trace Inversion a partir de Claude Opus 4.6 y 4.7 (`Jackrong/Claude-opus-4.6-TraceInversion-9000x` y `Jackrong/Claude-opus-4.7-TraceInversion-5000x`), referenciadas al artículo arXiv:2603.07267; y trayectorias agénticas multiturno de `lambda/hermes-agent-reasoning-traces` (procedentes de Kimi-K2.5 y GLM-5.1-FP8) que cubren llamada a herramientas, operaciones de terminal, trabajo sobre repositorios y automatización de navegador. La ficha no indica número total de tokens ni si hubo RLHF o DPO en alguna etapa.

## Capacidades

- Generación de texto conversacional en cinco idiomas (en, zh, es, ru, ja).
- Razonamiento multi-paso con etiquetas think (el modelo hereda el modo de razonamiento estructurado de la familia Qwen3.5 y de las trazas de Claude).
- Matemáticas y conocimiento STEM: derivaciones estructuradas, descomposición de problemas y preguntas científicas.
- Generación de código, depuración, localización de errores y propuesta de parches.
- Llamada a herramientas y function calling, con enrutado de herramientas en flujos de agente.
- Flujos agénticos multiturno: operaciones de terminal, edición de repositorios y automatización de navegador (herencia del dataset de Hermes).
- Procesamiento de entrada de imagen y texto (pipeline `image-text-to-text`), aunque la ficha no detalla tareas visuales concretas.
- Comportamiento decensurado (abliterated) con menos rechazos innecesarios.

## Casos de uso

- Asistente de razonamiento científico en local: para resolver problemas de física, química o matemáticas con derivaciones paso a paso, aprovechando las 250 000 muestras STEM de su progenitor DeepSeek y el modo de razonamiento con etiquetas think.
- Agente de programación sobre repositorios: el modelo puede localizar errores, proponer parches y ejecutar comandos de terminal, gracias a las trayectorias agénticas de Hermes y a la base de código del progenitor Qwopus Coder.
- Integración en pipelines de CI/CD para revisión automatizada de código: soporta function calling y puede invocarse como paso de análisis que devuelva parches estructurados.
- Chatbot técnico multilingüe para soporte interno: cubre inglés, chino, español, ruso y japonés, lo que permite atender equipos distribuidos con un único modelo desplegado.
- Automatización de navegador y tareas repetitivas de oficina: hereda la capacidad de browser automation del dataset de Hermes, útil para extracción de datos y relleno de formularios en entornos de prueba.
- Análisis de documentos con componente visual: al ser un pipeline image-text-to-text, puede procesar capturas de pantalla o diagramas junto a texto, aunque conviene validar su calidad visual antes de producción.
- Evaluación comparativa de merges en investigación: por su licencia Apache 2.0 y su tamaño de 9,6B, sirve como base para experimentos de SLERP, abliteración y destilación de trazas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo de 9B en la información disponible. La ficha del autor indica que, por restricciones de recursos, solo se evaluó preliminarmente la variante de 4B frente a sus progenitores, con resultados que sugieren que el merge conserva el rendimiento general, con ligeras variaciones en tareas como ARC-Easy. No hay métricas publicadas para MMLU, HumanEval, GSM8K u otras pruebas en el checkpoint de 9B.

## Requisitos de hardware

- VRAM estimada a precisión completa (bfloat16/float16, 9,65B parámetros): aproximadamente 19-20 GB de pesos, más memoria para activaciones y KV cache; con contexto largo se recomienda reservar 24-32 GB.
- En cuantización de 8 bits: aproximadamente 10-11 GB; en 4 bits (GGUF Q4_K_M, GPTQ o AWQ): aproximadamente 6-7 GB.
- GPU recomendadas: H100 o A100 (80 GB) para contexto largo y lotes grandes; L40S, RTX A6000 o RTX 4090 (24 GB) para uso individual a precisión completa o cuantización de 8 bits.
- En GPU de consumo: cabe en RTX 4090 o RTX 3090 a 8 bits y 4 bits; también en tarjetas de 12-16 GB (RTX 4070 Ti, RTX 4080) solo en 4 bits y con contexto moderado.
- Opciones de despliegue: vLLM y TGI para inferencia de servidor; llama.cpp y Ollama para local tras convertir a GGUF (no se distribuye GGUF en el repositorio); Transformers como librería de referencia.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Wukong 9B (este modelo) | 9,65B | no disponible | Apache 2.0 | Merge SLERP de dos heretic Qwen3.5-9B; multimodal (image-text-to-text); pipeline experimental sin benchmark publicado |
| Qwen/Qwen3.5-9B | 9B (según la ficha del progenitor) | no disponible | no disponible en la información | Modelo base original de la familia Qwen3.5, sin decensurar |
| xtools-at/Qwopus3.5-9B-Coder-UNCENSORED-heretic | 9B | no disponible | no disponible en la información | Progenitor orientado a código y agentes; base del merge |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9B | no disponible | no disponible en la información | Progenitor de razonamiento STEM destilado de DeepSeek-V4-Pro |

No se han identificado en la información disponible otros modelos comparables fuera de la propia familia de progenitores.

## Limitaciones y advertencias

- El modelo está decensurado (abliterated): es previsible que reduzca sus rechazos ante peticiones sensibles, lo que exige filtros de contenido propios en despliegues comerciales o expuestos a usuarios finales.
- Riesgo de alucinación: no ha pasado por una etapa de alineación adicional tras el merge, y las trazas de razonamiento de sus progenitores son reconstruidas sintéticamente (Trace Inversion), no trazas internas reales de Claude.
- El autor no publica evaluación del checkpoint de 9B; las conclusiones de rendimiento se basan en la variante de 4B y no son extrapolables.
- La longitud de contexto no está documentada en la ficha; conviene verificarla empíricamente antes de diseñar flujos que dependan de ventanas largas.
- Idiomas: la cobertura multilingüe se declara para cinco idiomas, pero no se especifica calidad por idioma; el español solo aparece como idioma listado, sin métricas.
- Capacidad visual declarada por el pipeline `image-text-to-text`, pero sin descripción de tareas ni evaluación de errores en imágenes.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte y el modelo se presenta como experimental para uso local.
- El repositorio no incluye versiones cuantizadas; el despliegue en hardware consumer requiere conversión previa a GGUF o GPTQ/AWQ.

## Enlaces

- Hugging Face: https://huggingface.co/Nadie-7/Wukong-9B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Progenitor Qwopus Coder: https://huggingface.co/xtools-at/Qwopus3.5-9B-Coder-UNCENSORED-heretic
- Progenitor DeepSeek-V4-Pro Qwen3.5 9B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Variante 4B: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Ajuste original Jackrong Qwopus Coder: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- Ajuste original Jackrong DeepSeek-V4-Pro Qwen3.5 9B: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Dataset Claude Opus 4.6 TraceInversion: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset Claude Opus 4.7 TraceInversion: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset Hermes agent reasoning traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Artículo Trace Inversion: https://arxiv.org/abs/2603.07267
