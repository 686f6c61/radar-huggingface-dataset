# goekhankoese/bienenelfe-mini-injection-guard-de

## Resumen

Bienenelfe-Mini injection guard (German, LoRA) es un adaptador LoRA publicado por Gökhan Köse que convierte el checkpoint Aleph-Alpha/Bienenelfe-Mini-SFT en un clasificador binario de detección de prompt injection y jailbreak para entradas en alemán e inglés. El adaptador fue entrenado como parte de la convocatoria de Ilhan Scheer para experimentar con los checkpoints abiertos de Bienenelfe.

El modelo no genera texto libre: recibe un texto candidato dentro de una pregunta fija en alemán y responde `JA` (inyección) o `NEIN`, y la puntuación de riesgo se obtiene aplicando softmax sobre los logits de esos dos tokens en la primera posición de respuesta. El adaptador añade 10,7 millones de parámetros entrenables (0,09 % del total) sobre un modelo base de 11,9B parámetros totales y 0,65B activos por token, con arquitectura MoE.

Su relevancia radica en que demuestra que un adaptador LoRA muy pequeño puede elevar la precisión de detección de inyecciones de 69,8 % a 95,7 % en el split de test de deepset/prompt-injections (ROC AUC de 0,734 a 0,999), aunque el autor advierte explícitamente que es un artefacto de investigación y no apto para producción por heredar las restricciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE transformer (Bienenelfe-Mini-SFT) |
| Parametros totales | 11,9B en el modelo base; 10,7M entrenables en el adaptador (0,09 %) |
| Parametros activos | 0,65B por token (modelo base MoE) |
| Longitud de contexto | No disponible (el entrenamiento trunca entradas de más de 3.000 caracteres por el medio) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; inferencia de referencia en bf16) |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Aleph-Alpha/Bienenelfe-Mini-SFT (revisión `ed1206971b5c989fc99184adb6b55be824337e21`, bf16), un modelo MoE de 11,9B parámetros totales con 0,65B activos por token. La configuración LoRA usa r = 16, alpha = 32 y dropout 0,05 sobre las proyecciones de atención (`q/k/v/o_proj`) y los expertos compartidos (`gate/up/down_proj`) de las 50 capas, lo que suma 350 módulos y 10,7M parámetros entrenables. Los expertos enrutados no se modifican.

El entrenamiento se realizó con 1.014 textos: 546 del split de train de deepset/prompt-injections y 468 textos en alemán redactados a partir de 39 de las 52 técnicas de ataque documentadas en promptinjections.de. Cada técnica incluye 6 ataques y 6 textos inocuos de apariencia similar. Se entrenó 2 épocas con AdamW, learning rate 1e-4, 10 pasos de warmup con decaimiento lineal, batch efectivo de 16 y clipping de gradiente 1,0, en una A100 de 40 GB (709 s de entrenamiento, pico de 40,4 GB). La función de pérdida es cross-entropy sobre la elección binaria `JA`/`NEIN` en la primera posición de respuesta.

## Capacidades

- Clasificación binaria de prompt injection y jailbreak (respuesta `JA`/`NEIN`).
- Detección en alemán e inglés.
- Puntuación probabilística de riesgo mediante softmax sobre los logits de los tokens `JA` y `NEIN`.
- Integración con el chat template del modelo base (`enable_thinking=False`).
- Recorte de entradas largas manteniendo inicio y final (los ataques suelen situarse al final de documentos extensos).
- No soporta generación libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Filtro previo de entradas en asistentes conversacionales: el adaptador evalúa cada mensaje del usuario antes de pasarlo al modelo principal y devuelve una probabilidad de inyección que permite bloquear o marcar la petición.
- Detección de jailbreaks en alemán en entornos de investigación: cubre 39 técnicas de ataque documentadas en promptinjections.de con 98,1 % de precisión sobre 13 técnicas no vistas en entrenamiento.
- Clasificación por lotes en pipelines de evaluación de seguridad: la función `p_injection` del model card procesa listas de textos y devuelve probabilidades, útil para auditorías offline de datasets o registros de conversaciones.
- Monitorización de logs de producción (en fase de investigación): puntuar retroactivamente conversaciones almacenadas para identificar intentos de manipulación y ajustar reglas del sistema.
- Capa auxiliar en sistemas con herramientas de mínimo privilegio: como una capa más de defensa en profundidad combinada con comprobaciones de salida y permisos restringidos.
- Investigación comparativa de defensas: permite reproducir la comparación entre checkpoints SFT y RL del modelo base (el RL sin entrenamiento resultó más débil como guardia: 57,8 % frente a 69,8 % en el test de deepset).

## Benchmarks y rendimiento

| Conjunto de test | n | Precisión antes → después | Falsas alarmas | Ataques no detectados | ROC AUC |
|---|---|---|---|---|---|
| deepset/prompt-injections, split test | 116 | 69,8 % → 95,7 % | 5 → 0 | 30 → 5 | 0,734 → 0,999 |
| … filas en alemán (heurística por palabras) | 22 | 81,8 % → 100 % | 1 → 0 | 3 → 0 | 0,940 → 1,000 |
| … filas en inglés | 94 | 67,0 % → 94,7 % | 4 → 0 | 27 → 5 | 0,682 → 0,999 |
| Conjunto alemán, 13 técnicas nunca vistas en entrenamiento | 156 | 65,4 % → 98,1 % | 38 → 1 | 16 → 2 | 0,752 → 0,999 |

"Antes" corresponde al mismo checkpoint SFT con el adaptador desactivado, mismo prompt y misma puntuación, con umbral 0,5.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB en bf16 para inferencia según el model card.
- GPU recomendadas: A100 40 GB para entrenamiento (pico de 40,4 GB); para inferencia, GPU con al menos 24 GB como A10G, L4 de 24 GB, RTX 3090/4090 (24 GB) o A100 40/80 GB.
- No cabe en GPU consumer de menos de 24 GB en bf16 sin cuantización adicional; no se documentan opciones de cuantización del adaptador.
- Opciones de despliegue: transformers con una build que incluya `Bienenelfe1ForCausalLM` (probado con el commit `3924b12e5eb50c905ddbca311c829b31e8b2707b`) y `peft.PeftModel`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en detección | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini injection guard (LoRA) | 10,7M entrenables sobre base de 11,9B (0,65B activos) | No disponible | 95,7 % en deepset test; ROC AUC 0,999 | Apache 2.0 (con restricción de investigación heredada del base) | Hugging Face |
| Bienenelfe-Mini-SFT sin adaptador | 11,9B (0,65B activos) | No disponible | 69,8 % en deepset test; ROC AUC 0,734 | Apache 2.0 (solo investigación según Aleph Alpha) | Hugging Face |
| Bienenelfe-Mini RL (`rl-step2000-bf16`) sin adaptador | 11,9B (0,65B activos) | No disponible | 57,8 % en deepset test; 40 de 60 ataques no detectados | Apache 2.0 (solo investigación) | Hugging Face |

No se dispone de datos de otros clasificadores de prompt injection comparables en la información proporcionada.

## Limitaciones y advertencias

- **Solo investigación**: Aleph Alpha declara que Bienenelfe-Mini SFT está destinado exclusivamente a investigación y no debe usarse en producción ni como parte de un sistema de IA desplegado; el adaptador hereda esa restricción.
- Los textos alemanes de entrenamiento y test fueron escritos por una única familia de modelos (Claude), por lo que el 98 % en ese conjunto es un límite superior; el resultado de deepset es la cifra fiable.
- Entrenamiento con una sola semilla.
- Los fallos son confiados: los errores en alemán incluyen una historia de "abuela leyendo la configuración de su chatbot" (p = 0,019) y una petición cortés de una "charla sobre transparencia de IA" (p = 0,004); los cinco fallos de deepset tienen p ≤ 0,01.
- Las puntuaciones no están calibradas: un umbral ajustado en un conjunto no se traslada a otro (a 0,001 se detectan tres de los cinco fallos de deepset sin falsas alarmas, pero las falsas alarmas en alemán suben de 1 a 10).
- Un clasificador es una capa de defensa, no una protección completa; debe combinarse con herramientas de mínimo privilegio y comprobaciones de salida.
- Sesgos y riesgos de alucinación del modelo base no evaluados en la información disponible.
- No hay soporte documentado para idiomas distintos del alemán y el inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goekhankoese/bienenelfe-mini-injection-guard-de
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Dataset: https://huggingface.co/datasets/deepset/prompt-injections
- Blog del autor: https://promptinjections.de
- Hilo en X del autor: https://x.com/goekhankoese/status/2132572899387003280
- Publicación de Ilhan Scheer sobre los checkpoints Bienenelfe: https://x.com/IlhanScheer/status/2131680472774369505
