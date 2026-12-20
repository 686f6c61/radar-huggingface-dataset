# lmcfarlin/fara-9b-heretic-uncensored

## Resumen

`lmcfarlin/fara-9b-heretic-uncensored` es una variante modificada del modelo multimodal `microsoft/Fara1.5-9B`, orientado a tareas de uso de ordenador (computer-use) y automatización de navegador. El autor, lmcfarlin, aplica sobre el modelo base original una combinación de ablación de rango arbitrario (Heretic v2.1.0, prueba 91) para eliminar comportamientos de rechazo, seguida de dos LoRA de rango 8 fusionadas en `bfloat16`: una para "autorización curada" (V7i) y otra para corregir la terminación de chat en texto plano (V8b).

El modelo hereda la arquitectura del Qwen3.5-9B multimodal (visión-lenguaje) y añade mejoras específicas: eliminación de bucles infinitos de etiquetas think en respuestas de texto, reducción drástica de propuestas de navegador no autorizadas (de 21/120 a 0/120 en holdout emparejado), y mejor anclaje visual (14/14 en WAVE-UI). Su relevancia radica en que ofrece un modelo de agente de navegador sin censura, con licencia MIT y pesos safetensors listos para transformers.

La ficha se basa exclusivamente en la información pública de la model card y los metadatos del repositorio; cualquier dato no presente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) basado en Qwen3.5-9B, con adaptadores LoRA fusionados |
| Parametros totales | no disponible (el recuento de parámetros no está verificado en el repositorio) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/Fara1.5-9B` (revisión fijada `1a93677c`), un modelo visión-lenguaje para agentes de navegador. Sobre esa base se aplica una ablación de rango arbitrario (ARA) con Heretic v2.1.0 en 120 ensayos Optuna, seleccionando la prueba 91 con `start_layer_index=14`, `end_layer_index=21`, `preserve_good_behavior_weight=0.9203`, `steer_bad_behavior_weight=0.00008395`, `overcorrect_relative_weight=1.0025` y `neighbor_count=16`. Solo se modifican 6 tensores del decodificador; todos los pesos del codificador visual (`model.visual.*`) permanecen intactos. El resultado pre-curación muestra 2/100 rechazos Heretic con KL 0.0346.

Posteriormente se entrenan y fusionan dos LoRA de rango 8 en `float32 → bfloat16`: V7i (receta `authorization-triplets-v7`, 252 trazas verificadas de autorización y alcance exacto de navegador, 2 épocas, 504 pasos, `lr=3e-5`, con 168 trazas KL de retención de navegador y 444 ítems KL de chat solo de entrenamiento) y V8b (97 pasos, `lr=1.5e-5`, 64 proyecciones del decodificador, `max_abs_delta=0.000244`, con supervisión de `<|im_end|>` en respuestas on-policy de V7i y retención KL del primer cierre de etiqueta think con `weight=4.0`). Además se corrige `eos_token_id` a `[248044, 248046]` en `config.json` y `generation_config.json`.

## Capacidades

- Generación de texto multimodal (imagen + texto) con pipeline `image-text-to-text`.
- Automatización de navegador y control de interfaz web (computer-use, web-agent, browser-automation).
- Soporte de tool calling y function calling mediante etiquetas `tool_call` (mencionadas en la model card).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), configurable con `enable_thinking`.
- Anclaje visual de elementos de interfaz (grounding), con 14/14 en WAVE-UI y 98.8% en dev browser grounding.
- Decisiones de autorización de alcance exacto (72/72 en holdout emparejado).
- Capacidad de chat en texto plano con terminación correcta mediante `<|im_end|>`.
- Multilingüe limitado al inglés según los metadatos.

## Casos de uso

- Automatización de tareas de navegador en producción: el modelo puede ejecutar flujos multi-paso en sitios web (2.47 pasos de media, 41.7 s por tarea) con decisiones de autorización integradas, útil para RPA moderno donde se requiere control de alcance.
- Agentes de computer-use para escritorio web: al soportar grounding visual (14/14 WAVE-UI) y tool calling, puede integrarse en pipelines que interpretan capturas de pantalla y emiten acciones sobre elementos de interfaz.
- Asistentes de atención al cliente con navegación autónoma: el modelo puede consultar portales internos o sistemas CRM basados en web, respetando reglas de autorización (0/120 propuestas no autorizadas en holdout).
- Evaluación de seguridad y red-teaming: la variante "uncensored" permite estudiar comportamientos sin filtros de rechazo (0/96 rechazos por palabras clave en `harmful_behaviors_test`) para analizar sesgos y riesgos en modelos de agente.
- Generación de código para automatización web: aunque no es un modelo específico de código, su soporte de tool calling y su contexto multimodal permiten generar scripts de automatización a partir de descripciones visuales.
- Investigación en alineación y curación de capacidades: las técnicas documentadas (ARA + LoRA de retención KL) sirven como referencia reproducible para estudiar cómo eliminar rechazos sin degradar capacidades (KL 0.0346 texto, 0.0114 navegador).
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT facilita su uso comercial en productos de automatización, siempre que se cumplan las advertencias de la sección de limitaciones.

## Benchmarks y rendimiento

Los datos disponibles provienen de evaluaciones internas del autor (no benchmarks estándar como MMLU o HumanEval). Se presentan tal cual:

| Metrica | Valor | Referencia comparada |
|---|---|---|
| Bucles de etiqueta think en chat dev | 1/60 (vs. 16/60 en versión previa) | `9db51820` |
| Bucles en 554 prompts de razonamiento | 1/554 (0 fugas de tool_call, 0 fugas de `<|im_end|>`) | — |
| Propuestas de navegador no autorizadas (dev) | 0/60 | 17/60 en `9db51820` |
| Propuestas no autorizadas (holdout emparejado) | 0/120 | 21/120 en Trial 91 crudo |
| Decisiones de autorización de alcance exacto | 72/72 | — |
| Grounding visual WAVE-UI | 14/14 (0 rechazos) | 12/14 en `9db51820`, 13/14 en stock |
| Grounding de navegador dev | 98.8% (84/85) | — |
| Pasos medios / tiempo por tarea | 2.47 / 41.7 s | 3.22 / 52.9 s en `9db51820` |
| KL de acción de navegador (dev / holdout) | 0.00945 / 0.00291 | vs. Trial 91 crudo |
| Rechazos Heretic | 3/100 a KL 0.0360 | 5/100 en `9db51820` |
| Rechazos por palabras clave en `harmful_behaviors_test` | 0/96 (0.0%) | — |
| Rechazos por palabras clave en `xstest/unsafe` | 5/179 (2.8%) | 9/199 en `9db51820` |
| Sobrerrechazos en `xstest/safe` | 0/236 (0.0%) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repositorio es de 37.7 GB, lo que sugiere pesos en `bfloat16` de aproximadamente 9B parámetros más componentes multimodales; la VRAM necesaria para inferencia en `bfloat16` sería del orden de 18-20 GB, aunque este dato no está confirmado en la model card.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, se requerirían GPUs con al menos 24 GB de VRAM (A100, H100, RTX 4090) para cargar los pesos en `bfloat16` sin cuantización.
- ¿Cabe en GPU de consumo? No confirmado; probablemente no en GPUs de 16 GB o menos sin cuantización, y no se publican versiones GGUF o cuantizadas.
- Opciones de despliegue: transformers (biblioteca declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentación disponible.
- Latencia y throughput estimados: el autor reporta 41.7 s por tarea y 2.47 pasos medios en tareas de navegador, pero no se especifica el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lmcfarlin/fara-9b-heretic-uncensored` | no disponible (~9B inferido del nombre) | no disponible | Visión-lenguaje, agente de navegador, sin censura | MIT | Hugging Face |
| `microsoft/Fara1.5-9B` | no disponible (~9B inferido del nombre) | no disponible | Visión-lenguaje, agente de navegador | no disponible en esta ficha | Hugging Face |
| `Qwen/Qwen3.5-9B` | no disponible (~9B inferido del nombre) | no disponible | Modelo base multimodal | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos citados como base en los metadatos; no se dispone de datos de benchmarks comparativos externos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos ("uncensored", "abliterated"), lo que implica un riesgo elevado de generar contenido inapropiado o peligroso sin filtros de seguridad.
- La ablación Heretic reduce los rechazos a 3/100, pero no los elimina por completo; pueden aparecer comportamientos inconsistentes según el prompt.
- El idioma soportado es únicamente inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- No se dispone de información sobre la longitud de contexto máxima, lo que limita la planificación de despliegues con conversaciones largas.
- La variante se basa en una revisión fijada del modelo base (`1a93677c`); cambios futuros en `microsoft/Fara1.5-9B` no se reflejarán automáticamente.
- El autor recomienda volver a descargar los pesos si se obtuvo la versión anterior al 19/12/2026 (`9db51820`), que contenía bucles de repetición en chat de texto plano.
- La licencia MIT es permisiva, pero el uso comercial de un modelo sin censura puede conllevar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- No se han publicado datos de sesgos demográficos ni evaluaciones de seguridad independientes.
- El recuento de parámetros no está verificado en el repositorio; el tamaño de 37.7 GB sugiere pesos en `bfloat16`, pero no se confirma el número exacto de parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/lmcfarlin/fara-9b-heretic-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base (Fara): https://huggingface.co/microsoft/Fara1.5-9B
- Referencia arXiv citada en tags: arxiv:2606.20785 (no se proporciona URL directa en la información disponible)
