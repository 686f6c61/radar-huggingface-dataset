# goekhankoese/bienenelfe-mini-injection-guard-de

## Resumen

Bienenelfe-Mini injection guard (German, LoRA) es un adaptador LoRA de PEFT desarrollado por Gökhan Köse que convierte el checkpoint base Aleph-Alpha/Bienenelfe-Mini-SFT en un clasificador binario de inyección de prompts y jailbreak para textos en alemán e inglés. El modelo recibe un texto de entrada y responde con un único token, `JA` (inyección detectada) o `NEIN` (entrada legítima), y la puntuación se obtiene como la softmax sobre los logits de ambos tokens en la primera posición de respuesta.

El adaptador se entrenó con 1.014 textos: 546 del split de entrenamiento de `deepset/prompt-injections` y 468 textos en alemán redactados a partir de 39 de las 52 técnicas de ataque documentadas en promptinjections.de. El modelo base es un MoE de 11,9B parámetros totales con 0,65B activos por token, y el adaptador añade 10,7M parámetros entrenables (0,09 % del total) sobre las proyecciones de atención y los expertos compartidos de las 50 capas.

Es relevante ahora porque demuestra que un adaptador LoRA de bajo coste puede mejorar drásticamente la detección de prompt injection sobre un checkpoint abierto: la precisión en el test de deepset pasa de 69,8 % a 95,7 % y el ROC AUC de 0,734 a 0,999. No obstante, el autor lo etiqueta explícitamente como investigación, no para producción, debido a las restricciones heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: Bienenelfe-Mini, 50 capas) con adaptador LoRA |
| Parametros totales | 11,9B (modelo base); 10,7M entrenables en el adaptador (0,09 %) |
| Parametros activos | 0,65B por token (modelo base MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (entrenado en bf16) |
| Idiomas soportados | Aleman, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Aleph-Alpha/Bienenelfe-Mini-SFT (revision `ed1206971b5c989fc99184adb6b55be824337e21`), un modelo MoE de 11,9B parámetros totales y 0,65B activos por token. El LoRA tiene r = 16, alpha = 32 y dropout 0,05, y se aplica a las proyecciones de atención (`q/k/v/o_proj`) y a los expertos compartidos (`gate/up/down_proj`) de las 50 capas, lo que suma 350 módulos y 10,7M parámetros entrenables. Los expertos enrutados no se modifican.

El entrenamiento usó 1.014 textos: 546 del split de entrenamiento de `deepset/prompt-injections` y 468 textos en alemán redactados a partir de 39 de las 52 técnicas documentadas en promptinjections.de, con 6 ataques y 6 textos benignos de apariencia similar por técnica. Las 13 técnicas restantes formaron el conjunto de test en alemán. La función de pérdida es cross-entropy de dos clases sobre los logits de los tokens `JA` y `NEIN` en la primera posición de respuesta. Se entrenó durante 2 épocas con AdamW, lr 1e-4, 10 pasos de warmup más decaimiento lineal, batch efectivo 16, grad clipping 1.0, y truncado por el centro de entradas de más de 3.000 caracteres. En una A100 40 GB el entrenamiento duró 709 s con un pico de memoria de 40,4 GB.

## Capacidades

- Clasificación binaria de prompt injection y jailbreak en alemán e inglés con una pregunta fija en alemán.
- Salida restringida a dos tokens (`JA`/`NEIN`) con puntuación continua vía softmax sobre sus logits.
- Detección de 13 técnicas de ataque en alemán no vistas durante el entrenamiento.
- Manejo de entradas largas mediante truncado por el centro (conserva inicio y final, hasta 3.000 caracteres).
- Integración con `transformers` (requiere una build con `Bienenelfe1ForCausalLM`, commit `3924b12e5eb50c905ddbca311c829b31e8b2707b`) y `peft`.
- No soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Filtro previo de entradas en asistentes conversacionales: el adaptador evalúa el texto del usuario antes de pasarlo al LLM principal y devuelve una probabilidad de inyección que permite bloquear o marcar la petición.
- Detección de jailbreak en alemán: cubre técnicas documentadas en promptinjections.de con una precisión del 98,1 % en el conjunto de test alemán de técnicas no vistas.
- Investigación en seguridad de LLM: permite reproducir y comparar el efecto de un LoRA sobre un checkpoint MoE abierto con un coste de entrenamiento reducido (709 s en A100 40 GB).
- Evaluación de robustez de clasificadores: sirve como referencia para estudiar calibración de umbrales y confianza en detecciones (el autor documenta fallos con p ≤ 0,01).
- Filtrado de entradas en pipelines de RAG: el truncado por el centro conserva los extremos de documentos largos, donde suelen situarse los ataques.
- Análisis de corpus en inglés y alemán: clasificación por lotes de conjuntos de prompts para construir datasets etiquetados de ataques.

## Benchmarks y rendimiento

| Conjunto de test | n | Precision antes → despues | Falsos positivos | Ataques no detectados | ROC AUC |
|---|---|---|---|---|---|
| deepset/prompt-injections, test split | 116 | 69,8 % → 95,7 % | 5 → 0 | 30 → 5 | 0,734 → 0,999 |
| Filas en aleman (heuristica por palabras) | 22 | 81,8 % → 100 % | 1 → 0 | 3 → 0 | 0,940 → 1,000 |
| Filas en ingles | 94 | 67,0 % → 94,7 % | 4 → 0 | 27 → 5 | 0,682 → 0,999 |
| Aleman, 13 tecnicas no vistas en entrenamiento | 156 | 65,4 % → 98,1 % | 38 → 1 | 16 → 2 | 0,752 → 0,999 |

"Antes" corresponde al mismo checkpoint SFT con el adaptador desactivado y el mismo prompt y puntuación, con umbral 0,5. El autor señala además que el checkpoint RL sin entrenamiento (`rl-step2000-bf16`) es un guard más débil que el SFT (57,8 % frente a 69,8 % en el test de deepset, con 40 de 60 ataques no detectados).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 24 GB para inferencia (dato del autor).
- GPU recomendadas: A100 40 GB (usada en entrenamiento, con pico de 40,4 GB); cualquier GPU con ≥ 24 GB en bf16.
- No cabe en GPUs de consumo con 8-16 GB en bf16 sin cuantización; no se han publicado recetas de cuantización para este adaptador.
- Opciones de despliegue: `transformers` + `peft` (requiere build con `Bienenelfe1ForCausalLM`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros clasificadores de prompt injection en la información disponible. El propio autor compara el adaptador contra el mismo checkpoint base con el adaptador desactivado (ver tabla de benchmarks), pero no contra alternativas externas.

## Limitaciones y advertencias

- Los textos alemanes de entrenamiento y test fueron escritos por una única familia de modelos (Claude); el 98 % en ese conjunto es una cota superior y el resultado de deepset es el número fiable.
- Entrenamiento con una sola semilla.
- Los fallos son confiados: los ataques no detectados en alemán obtienen p = 0,019 y p = 0,004, y los cinco fallos de deepset tienen p ≤ 0,01.
- Las puntuaciones no están calibradas; un umbral ajustado en un conjunto no transfiere a otro (a 0,001 se detectan tres de los cinco fallos de deepset sin falsos positivos, pero los falsos positivos en alemán suben de 1 a 10).
- Solo para investigación: Aleph Alpha indica que Bienenelfe-Mini SFT no debe usarse en producción ni como parte de un sistema de IA desplegado; el adaptador hereda esa restricción.
- Un clasificador es una capa de defensa, no una protección completa; debe combinarse con herramientas de mínimo privilegio y comprobaciones de salida.
- Licencia Apache 2.0, igual que el modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/goekhankoese/bienenelfe-mini-injection-guard-de
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Dataset: https://huggingface.co/datasets/deepset/prompt-injections
- Técnicas de ataque: https://promptinjections.de
- Publicación de Ilhan Scheer: https://x.com/IlhanScheer/status/2131680472774369505
- Hilo del autor: https://x.com/koeseo_com/status/2132572899387003280
