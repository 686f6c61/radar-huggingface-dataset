# fraQtl/Qwen3.5-0.8B-NPU-GGUF

## Resumen

Qwen3.5-0.8B-NPU-GGUF es una cuantización Q4_0 en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario fraQtl. No se trata de un modelo nuevo, sino de una compilación optimizada para ejecutarse en la NPU Hexagon de los SoC Snapdragon (concretamente validada en un Snapdragon 8 Elite Gen 6, SM8975) mediante el backend Hexagon de llama.cpp, manteniendo compatibilidad con CPU y GPU. El modelo base pertenece a la familia Qwen3.5 del equipo Qwen y cuenta con 752.393.024 parámetros reales según los safetensors, aunque se comercializa bajo la etiqueta "0.8B".

La relevancia de esta ficha radica en su método de cuantización: en lugar del redondeo round-to-nearest habitual, aplica redondeo GPTQ ponderado por Hessiano con una importance matrix calibrada con conversaciones de chat y tool use renderizadas con la plantilla de chat de Qwen, además de una corrección de escalas hacia el modelo original. El autor reporta mejoras medibles en el benchmark oficial BFCL v4 live frente a otras cuantizaciones Q4_0 del mismo modelo (unsloth y bartowski), con un tamaño de fichero de 507.154.336 bytes y licencia Apache 2.0.

El modelo está orientado a inferencia en dispositivo (edge), con velocidades de decodificación en torno a 80 tok/s y prefill de aproximadamente 4.500 tok/s en la NPU del Snapdragon 8 Elite Gen 6, y un consumo de memoria pico de unos 348 MB. Es un modelo de texto, sin capacidades multimodales, pensado para asistentes conversacionales y tool calling en móviles y dispositivos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B); cuantizacion GGUF Q4_0 para backend Hexagon de llama.cpp |
| Parametros totales | 752.393.024 (safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE según la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado); tipos de tensor fijados al mapa Q4_0 de unsloth, todos soportados por Hexagon |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Qwen3.5-0.8B-fraQtl-NPU-Q4_0.gguf, 507.154.336 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer de aproximadamente 752 millones de parámetros. Esta publicación no entrena un modelo nuevo: parte de los pesos del modelo base y aplica un proceso de cuantización post-entrenamiento a Q4_0. El método descrito consta de tres pasos: primero, redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) en lugar de round-to-nearest, usando una importance matrix derivada de una mezcla de calibración de conversaciones de chat y tool use renderizadas con la plantilla de chat propia de Qwen; segundo, fijación de todos los tensores al mapa de tipos Q4_0 de unsloth, garantizando que todos los tipos sean soportados por el backend Hexagon; y tercero, una corrección de escalas hacia el modelo original, plegada en las escalas almacenadas sin incrementar el tamaño ni cambiar los tipos.

El autor reporta métricas de fidelidad respecto al modelo original bf16: en 144 ventanas de texto congeladas (tarea = instrucciones y tool calling; general = conocimiento y razonamiento), la divergencia KL de esta cuantización es de 0,03112 frente a 0,06881 de la Q4_0 de unsloth en la tarea (mejora del 54,8 %) y de 0,03365 frente a 0,05460 en general (mejora del 38,4 %), con intervalos de confianza del 95 % mediante bootstrap emparejado. No se dispone de información sobre el dataset de preentrenamiento, el número de tokens ni sobre fases de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato chat, usando la plantilla de chat de Qwen.
- Tool calling y function calling: el autor valida el modelo con el benchmark BFCL v4 live, que cubre llamadas simples, múltiples, paralelas y paralelas múltiples, además de detección de irrelevancia (saber cuándo no llamar a una herramienta).
- Razonamiento de múltiples pasos orientado a agentes, evaluado indirectamente mediante BFCL v4 live.
- Conocimiento y razonamiento general, evaluado con MMLU-Pro (12.032 ítems), GSM8K, IFEval y EvalPlus, con el modo thinking desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la model card menciona evaluaciones con "thinking off"; no se detalla el comportamiento con thinking activado.
- Modelo exclusivamente de texto: no soporta visión ni audio.
- Ejecución en NPU Hexagon de Snapdragon mediante llama.cpp, con compatibilidad adicional con CPU y GPU.

## Casos de uso

- Asistentes conversacionales en móvil: el modelo cabe en unos 348 MB de memoria pico y decodifica a unos 80 tok/s en la NPU de un Snapdragon 8 Elite Gen 6, lo que permite mantener conversaciones multi-turno fluidas sin conexión a la nube.
- Tool calling en aplicaciones móviles: con una puntuación de 1.367 en BFCL v4 live (2.251 prompts) y 760 llamadas correctas, es adecuado para que una app decida cuándo invocar APIs del sistema (calendario, contactos, clima) y cuándo responder directamente.
- Agentes locales de automatización: la capacidad de llamadas paralelas y múltiples permite orquestar varias herramientas en un solo turno, por ejemplo consultar el tiempo y crear un recordatorio de forma simultánea.
- Asistencia a la programación en el dispositivo: el modelo se evalúa con EvalPlus, por lo que puede emplearse para autocompletado o generación de fragmentos de código en editores móviles o entornos sin conectividad.
- Procesamiento de instrucciones estructuradas: con IFEval como referencia, sirve para tareas de extracción de datos y formateo de salida según instrucciones estrictas en pipelines ligeros.
- Despliegue en dispositivos embebidos y wearables: al ejecutarse con llama.cpp y el backend Hexagon, puede integrarse en dispositivos con SoC Snapdragon y memoria limitada, con rechazo cero de operaciones por parte de la NPU según las pruebas del autor.
- Evaluación y comparación de cuantizaciones: útil como referencia para equipos que necesiten medir el impacto de distintas Q4_0 en tareas de tool calling antes de fijar una build de producción.

## Benchmarks y rendimiento

Resultados reportados por el autor en BFCL v4 live (2.251 prompts, greedy, thinking off, todos los ficheros verificados por sha256 y puntuados en la misma ejecución):

| Fichero | Bytes | Total | Llamadas a herramientas | Sabe cuándo no llamar | Respuestas correctas del original rotas |
|---|---|---|---|---|---|
| Original bf16 (Qwen/Qwen3.5-0.8B) | no disponible | 1.457 | 769 | 676 | no aplica |
| unsloth Q4_0 | 507.154.688 | 1.250 | 669 | 574 | 336 |
| bartowski Q4_0 | 537.517.152 | 1.193 | 738 | 442 | 395 |
| fraQtl NPU Q4_0 (este repo) | 507.154.336 | 1.367 | 760 | 596 | 201 |

Diferencias emparejadas frente a unsloth Q4_0 (cota inferior unilateral del 95 % entre corchetes): total +117 [+82,1], llamadas +91 [+63,9], rechazos +22 [+0,3]. El autor advierte que la cota de rechazos (+0,3) es frágil: en la mitad par de los prompts (1.126), la cota de rechazos (−11,1) incumple el guard del −2 %.

Fidelidad respecto al original (KL, 144 ventanas congeladas):

| Fichero | KL tarea (vs comparado) | Cambio KL tarea | KL general (vs comparado) | Cambio KL general | Ventanas con menor KL |
|---|---|---|---|---|---|
| NPU Q4_0 fraQtl | 0,03112 vs 0,06881 | −54,8 % [−56,4; −52,7] | 0,03365 vs 0,05460 | −38,4 % [−40,4; −36,3] | 80/80 · 64/64 |

Rendimiento en dispositivo (Snapdragon 8 Elite Gen 6, SM8975, backend Hexagon de llama.cpp, media de dos ejecuciones por fichero):

| Fichero | Decode tok/s (tg128) | Prefill tok/s (pp512) | Operaciones rechazadas por la NPU |
|---|---|---|---|
| unsloth Q4_0 | 79,5 | 4.416 | 0 |
| bartowski Q4_0 | 81,6 | 4.365 | 0 |
| fraQtl NPU Q4_0 | 80,0 | 4.521 | 0 |

La dispersión entre ejecuciones es de hasta ±3,9 tok/s en decodificación, por lo que los tres ficheros decodifican a la misma velocidad. Memoria pico igual en los tres casos: aproximadamente 348 MB.

Pruebas de precisión (MMLU-Pro 12.032, GSM8K, IFEval, EvalPlus; thinking off): sin diferencias significativas frente a unsloth Q4_0 en ningún benchmark. En MMLU-Pro, las respuestas cambiadas respecto al modelo original son 4.584 frente a 6.777 de unsloth Q4_0 (excluyendo ítems sin respuesta), y las respuestas correctas rotas son 793 frente a 1.149.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 348 MB de memoria pico en inferencia con el fichero Q4_0 de 507 MB.
- GPU recomendadas: no se especifican; el objetivo principal es la NPU Hexagon de Snapdragon 8 Elite Gen 6 (SM8975). El fichero también funciona en CPU y GPU mediante llama.cpp.
- ¿Cabe en GPU de consumo? Sí, por tamaño (menos de 1 GB), en cualquier GPU de consumo con soporte llama.cpp; no se proporcionan cifras de rendimiento para esas plataformas.
- Opciones de despliegue: llama.cpp con backend Hexagon (validado por el autor); compatible con CPU y GPU a través de llama.cpp. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 80,0 tok/s de decodificación (tg128) y 4.521 tok/s de prefill (pp512) en la NPU del Snapdragon 8 Elite Gen 6, con dispersión de ±3,9 tok/s.
- Almacenamiento: fichero GGUF de 507.154.336 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 live (total) | Licencia | Formato |
|---|---|---|---|---|---|
| fraQtl NPU Q4_0 (este repo) | 752.393.024 (base) | no disponible | 1.367 | Apache 2.0 | GGUF Q4_0, 507.154.336 B |
| unsloth Q4_0 | 752.393.024 (base) | no disponible | 1.250 | Apache 2.0 | GGUF Q4_0, 507.154.688 B |
| bartowski Q4_0 | 752.393.024 (base) | no disponible | 1.193 | Apache 2.0 | GGUF Q4_0, 537.517.152 B |
| Qwen3.5-0.8B original (bf16) | 752.393.024 | no disponible | 1.457 | Apache 2.0 | safetensors bf16 |

Los tres ficheros comparados son cuantizaciones del mismo modelo base, por lo que la comparación mide el impacto del método de cuantización, no diferencias de arquitectura o entrenamiento. No se dispone de datos de otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización Q4_0: introduce pérdida de precisión respecto al original bf16. El autor reporta 201 respuestas correctas del original rotas en BFCL v4 live y 793 en MMLU-Pro, aunque en ambos casos menos que las alternativas comparadas.
- La cota inferior de la mejora en rechazos frente a unsloth Q4_0 es muy ajustada (+0,3) y falla el guard del −2 % en la mitad par de los prompts, por lo que la ventaja en "saber cuándo no llamar" no es concluyente.
- Los benchmarks de precisión (MMLU-Pro, GSM8K, IFEval, EvalPlus) se ejecutaron con thinking off; no hay datos con thinking activado.
- Modelo exclusivamente de texto: no admite visión, audio ni otras modalidades.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base en la documentación proporcionada.
- Riesgo de alucinación inherente a un modelo de 752 millones de parámetros; el autor no publica evaluaciones específicas de factualidad.
- El rendimiento en dispositivo está validado únicamente en Snapdragon 8 Elite Gen 6 (SM8975) con el backend Hexagon de llama.cpp; en otros SoC o plataformas no hay cifras publicadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B por si añaden restricciones adicionales.
- El repositorio tiene 275 descargas y 0 likes en el momento de la consulta, y una única build del fichero evaluada; se recomienda validar en el caso de uso concreto antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen3.5-0.8B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantización de referencia unsloth: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
- llama.cpp (formato GGUF y backend Hexagon): https://github.com/ggml-org/llama.cpp
- Benchmark BFCL v4: https://gorilla.cs.berkeley.edu/leaderboard.html
