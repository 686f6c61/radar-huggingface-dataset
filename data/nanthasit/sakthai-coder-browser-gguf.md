# Nanthasit/sakthai-coder-browser-gguf

## Resumen

SakThai Coder Browser GGUF es un repositorio de cuantización en formato GGUF del modelo `Nanthasit/sakthai-coder-browser`, desarrollado por Nanthasit (Nanthasit Burankum, Cork, Irlanda) como parte de la colección "SakThai Model Family". Está orientado a generación de texto con capacidades de automatización de navegador y tool calling, y aparece etiquetado explícitamente como "broken" en el propio repositorio. No es un modelo entrenado desde cero: deriva del modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct` mediante un adaptador LoRA re-fusionado.

El repositorio fue convertido del modelo base `sakthai-coder-browser` y contiene un único archivo de pesos (`sakthai-coder-browser-f16.gguf`, 7,11 GB) y un `Modelfile` de Ollama. La model card documenta dos defectos confirmados: un GGUF mal formado (todos los tensores en F32 en lugar de F16, metadatos de tokenizador y RoPE incorrectos, vocabulario incompleto y ausencia de `chat_template` y `merges`) y un defecto en el adaptador LoRA subyacente que provoca un token EOS vacío en un caso de benchmark y doble serialización de los argumentos JSON en las llamadas a herramientas.

El modelo es relevante únicamente como caso de estudio de fallos en pipelines de cuantización y de integración LoRA, no como modelo utilizable en producción. El propio autor recomienda no usarlo y remite a SakThai 3B v8.1 y su versión GGUF como alternativa funcional verificada. El repositorio acumula 1566 descargas y 0 likes, con licencia Apache 2.0 y 1.777.088.000 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2.5 (según tags y metadatos del GGUF) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el único archivo publicado son 339 tensores en F32 pese al sufijo `-f16` en el nombre |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`sakthai-coder-browser-f16.gguf`, 7,11 GB) y `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen2.5-Coder de 1.5B parámetros. Según la model card, la cadena real de derivación es: modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`, sobre el que se entrenaría el adaptador `Nanthasit/sakthai-coder-browser-lora`, del que resulta `Nanthasit/sakthai-coder-browser`, y de este la cuantización GGUF de este repositorio. No se detalla en la información disponible el volumen de tokens de entrenamiento del adaptador, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El autor documenta dos problemas técnicos verificados. En primer lugar, el exportador GGUF produjo un archivo etiquetado como F16 pero con los 339 tensores en F32 (7.111.560.032 bytes), y con metadatos rotos: `qwen2.rope.freq_base = 10000.0` en lugar de `1000000.0`, `tokenizer.ggml.pre = "default"` en lugar de `"qwen2"`, un vocabulario de 151.665 tokens en lugar de 151.936, y ausencia de `tokenizer.ggml.merges` y de `tokenizer.chat_template`. Este fallo explica las salidas en blanco o en bucle de espacios observadas en julio de 2026. En segundo lugar, pruebas en PyTorch con `transformers` en bfloat16 sobre una Tesla T4 el 30 de diciembre de 2026, tanto sobre el modelo publicado como sobre una re-fusión limpia del adaptador, dieron resultados idénticos: 0 tensores NaN/Inf, 6 de 7 casos superados (4 de 5 tool calls y 2 de 2 sin tool call), pero un token EOS vacío en `bench_nav_click_extract_s42` (seed 42, temperatura 0.2) y argumentos JSON doblemente serializados. El autor concluye que el adaptador de origen es defectuoso y que la solución pasaría por un reentrenamiento desde el modelo base limpio.

Como nota técnica relevante, el repositorio corrigió el 25 de diciembre de 2026 una afirmación anterior sobre sesgos de atención no nulos: `Qwen2.5-Coder-1.5B-Instruct` presenta nativamente sesgos de atención no nulos (`layer0.k_proj.bias absmean = 27.7`), por lo que no son un indicio de fallo.

## Capacidades

- Generación de texto en inglés y generación de código, heredadas del backbon Qwen2.5-Coder-1.5B-Instruct.
- Tool calling y function calling: el adaptador se orienta a este caso de uso, con 4 de 5 casos superados en la batería de pruebas documentada.
- Automatización de navegador: el tag `browser-automation` y el caso `bench_nav_click_extract_s42` indican tareas de click y extracción de datos web mediante llamadas a herramientas.
- Razonamiento multi-turno y en varios pasos: no documentado de forma explícita en la información disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles.
- Estado funcional: el autor recomienda no usar el modelo; las salidas pueden ser vacías o en bucle de espacios, y los argumentos de herramientas pueden llegar con el JSON serializado dos veces.

## Casos de uso

- Estudio post-mortem de pipelines de cuantización: reproducir la conversión fallida Qwen2.5-Coder-1.5B-Instruct a GGUF para validar herramientas de conversión y detectar metadatos de RoPE y tokenizador incorrectos antes de publicar artefactos.
- Auditoría de integraciones LoRA: usar este repositorio como referencia de cómo un adaptador defectuoso sobrevive a la fusión y se propaga a toda la cadena de exportación, útil para diseñar pruebas de regresión sobre tool calling.
- Validación de parsers de `tool_call` en aplicaciones de agentes: el fallo de doble serialización de `arguments` sirve como caso de prueba adversarial para que un cliente robustezca la deserialización de JSON antes de invocar funciones.
- Detección de tokenizadores incompletos: el vocabulario de 151.665 fueras de 151.936 y la ausencia de `merges` y `chat_template` son un test realista para sistemas que verifican procedencia de archivos GGUF en modelos de codificación.
- Demostración educativa de reproducibilidad: el repositorio documenta con fechas, métricas y comandos los pasos de diagnóstico, y resulta útil como ejemplo de model card honesta cuando un artefacto no cumple los requisitos.
- Investigación sobre evaluación de modelos con presupuesto cero: el autor describe un entorno de entrenamiento y pruebas sobre una Tesla T4 gratuita en Colab, replicable como caso de estudio de evaluación en recursos limtados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el resultado de una batería propia de 7 casos de tool calling (4/5 con herramienta y 2/2 sin herramienta superados, con un EOS vacío y argumentos JSON doblemente serializados), sin comparación con modelos de referencia.

## Requisitos de hardware

- El único artefacto publicado ocupa 7,11 GB en disco porque contiene 339 tensores en F32, no por el tamaño real del modelo de 1,5B parámetros.
- VRAM estimada: alrededor de 8 GB únicamente para cargar los pesos en memoria en F32; no hay cuantizaciones funcionales que reduzcan este requisito.
- GPU recomendadas: las pruebas del autor se ejecutaron en una Tesla T4 de 16 GB en Google Colab con PyTorch bfloat16.
- Inferencia en GPU de consumo: no viable en tarjetas de 8 GB o menos con el archivo publicado; una cuantización Q4_K_M del mismo backbone ocuparía aproximadamente 0,9-1,0 GB y una Q6_K alrededor de 1,3-1,5 GB, pero no están publicadas para este modelo concreto.
- Despliegue: llama.cpp, Ollama (`Modelfile` incluido pero apuntando al GGUF roto), vLLM y TGI. Dado el estado del archivo, no se recomienda ninguno de ellos para uso productivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SakThai Coder Browser GGUF | 1,78 B (metadatos Hub) | No disponible | Apache 2.0 | Roto, no usable |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Funcional, modelo base limpio |
| SakThai 3B v8.1 | 3 B aprox. | No disponible | Apache 2.0 | Funcional, recomendado por el autor |
| SakThai 3B v8.1 GGUF | 3 B aprox. | No disponible | Apache 2.0 | Archivos verificados de 1,9 GB (Q4_K_M) y 2,5 GB (Q6_K) |

## Limitaciones y advertencias

- El repositorio está declarado explícitamente como roto por el autor: no debe usarse en producción ni en desarrollos que dependan de salidas estables.
- El archivo GGUF tiene metadatos incorrectos de RoPE, tokenizador y vocabulario, lo que provoca salidas en blanco o bucles de espacios.
- El adaptador original presenta defectos confirmados en PyTorch, independientemente de la cuantización: EOS vacío en un caso de prueba y argumentos JSON doblemente serializados.
- Riesgo alto de alucinación en tool calling y de fallo al invocar funciones reales, motivado por la doble serialización de los argumentos.
- Idioma limitado al inglés; sin `chat_template` en el archivo GGUF, el formateo de conversaciones debe reconstruirse externamente si se intenta usar.
- Los sesgos específicos del adaptador no se han medido ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero el estado defectuoso del artefacto hace que cualquier despliegue comercial implique asumir los fallos documentados.
- Se recomienda usar `Qwen/Qwen2.5-Coder-1.5B-Instruct` o SakThai 3B v8.1 GGUF como alternativas y verificar siempre la integridad de los metadatos GGUF antes de desplegar.

## Enlaces

- [Repositorio Nanthasit/sakthai-coder-browser-gguf](https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf)
- [Modelo base Nanthasit/sakthai-coder-browser](https://huggingface.co/Nanthasit/sakthai-coder-browser)
- [Adaptador Nanthasit/sakthai-coder-browser-lora](https://huggingface.co/Nanthasit/sakthai-coder-browser-lora)
- [Modelo base original Qwen/Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct)
- [Alternativa recomendada Nanthasit/sakthai-context-3b-merged-v8.1](https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1)
- [Alternativa recomendada Nanthasit/sakthai-context-3b-merged-v8.1-GGUF](https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1-GGUF)
- [Colección SakThai Model Family](https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02)
- [SakThai Leaderboard](https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard)
