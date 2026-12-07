# balllvin/LFM3-Omni-2B-abliterated

## Resumen

LFM3-Omni-2B-abliterated es un modelo multimodal any-to-any derivado del modelo base LiquidAI/LFM3-Omni-2B mediante una tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) combinada con task arithmetic sobre el checkpoint orcarouter/LFM3-1.7B-abliterated. Lo publica el usuario independiente balllvin en Hugging Face, no Liquid AI, y su objetivo es ofrecer un modelo omni capaz de procesar y generar texto e imagen sin los filtros de rechazo del modelo original.

El modelo conserva la arquitectura LFM3 Omni de Liquid AI (familia LFM3, disenada para inferencia eficiente en dispositivo) con 2.166.928.384 parametros totales en precision bf16. El repositorio ocupa 4,5 GB y se distribuye con codigo personalizado (`custom_code`), por lo que requiere `trust_remote_code=True` en transformers. El pipeline declarado es any-to-any (image-text-to-text).

Es relevante para investigadores que estudian el comportamiento de modelos "abliterated" en modalidades no textuales y para quienes necesitan un modelo omni pequeno y desplegable en hardware modesto. Conviene senalar que el acceso esta restringido (gated), la licencia es lfm1.0 (no una licencia permisiva estandar) y el modelo no cuenta con datos publicados de benchmarks ni de composicion del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 Omni (familia Liquid AI LFM3), multimodal any-to-any; detalles internos no disponibles |
| Parametros totales | 2.166.928.384 (2,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (tag de idioma: en) |
| Licencia | lfm1.0 (licencia propia de Liquid AI, "other") |
| Formato de pesos | safetensors (bf16), requiere custom_code |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo de la familia LFM3 de Liquid AI orientada a inferencia eficiente, con capacidad any-to-any (entrada y salida de texto e imagen). Sobre esa base se aplica abliteration, una tecnica que identifica la direccion de activacion asociada al rechazo y la proyecta fuera de los pesos, y se combina mediante task arithmetic con el checkpoint orcarouter/LFM3-1.7B-abliterated. El resultado es un modelo de 2,17 B de parametros que mantiene la arquitectura del original pero con el comportamiento de rechazo atenuado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas especificas del proceso de abliteration aplicado (que capas, que coeficiente de proyeccion, que mezcla exacta de task arithmetic). Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y razonamiento en el marco de un modelo omni (any-to-any).
- Procesamiento de imagen y texto como entrada (image-text-to-text) y generacion multimodal segun el pipeline declarado.
- Comportamiento de rechazo atenuado respecto al modelo base, lo que amplia el rango de prompts que el modelo acepta responder.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el unico tag de idioma es `en`.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar las respuestas del modelo abliterated frente al LFM3-Omni-2B original para estudiar como se manifiesta (o se elimina) el rechazo en modelos multimodales y que coste tiene en calidad.
- Prototipado de asistentes visuales en dispositivo: con 2,17 B de parametros en bf16, el modelo es candidato para demos de descripcion de imagenes y dialogo multimodal en GPUs de consumo, aunque la licencia debe revisarse antes de cualquier uso comercial.
- Evaluacion de tecnicas de task arithmetic: el checkpoint sirve como caso de estudio de como se combinan pesos de un modelo base omni con un modelo abliterated de menor tamano.
- Generacion de descripciones e interaccion imagen-texto en entornos de investigacion controlados, donde el acceso gated y la licencia lfm1.0 son aceptables.
- Experimentos de red teaming: analizar la robustez de filtros de seguridad en modelos omni pequenos y documentar vectores de ataque.
- Base para fine-tuning academico: punto de partida para ajustes especificos en tareas de vision-lenguaje cuando se necesita un modelo compacto y sin rechazo por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,3 GB solo para pesos (2,17 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB segun longitud de contexto.
- Cuantizacion: no se publican pesos GGUF ni cuantizados; habria que generarlos a partir de los safetensors bf16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues con mayor concurrencia; cabe en GPUs de consumo con al menos 8 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM, llama.cpp u Ollama solo si se generan pesos compatibles (no disponibles de forma oficial).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| balllvin/LFM3-Omni-2B-abliterated | 2,17 B | no disponible | any-to-any | lfm1.0 | Gated |
| LiquidAI/LFM3-Omni-2B | ~2 B | no disponible | any-to-any | lfm1.0 | Publico (modelo base) |
| orcarouter/LFM3-1.7B-abliterated | ~1,7 B | no disponible | texto | no disponible | Publico (modelo base) |
| Otros omni pequenos (p. ej. Qwen2-VL-2B) | ~2 B | 32k aprox. | vision-lenguaje | Apache 2.0 | Publico |

La comparativa con alternativas de la misma categoria es limitada porque no hay datos de rendimiento publicados para este checkpoint; las cifras de contexto y licencia de los modelos de referencia deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Modelo derivado no oficial: no lo publica Liquid AI y no cuenta con su validacion ni soporte.
- La abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de contenido danino, sesgado o inapropiado; no debe desplegarse en produccion sin filtros externos.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad, por lo que se asume un riesgo similar o superior al del modelo base.
- Idiomas: solo se declara `en`; el rendimiento en castellano no esta verificado.
- Licencia lfm1.0: no es una licencia permisiva; conviene revisar las condiciones de uso comercial y de redistribucion antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad automatica.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; auditar antes de usar en entornos sensibles.
- Sin datos de contexto, cuantizacion ni benchmarks: dificil justificar su eleccion frente a alternativas documentadas.
- Solo 53 descargas y 2 likes: comunidad muy reducida, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-abliterated
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Modelo base de task arithmetic: https://huggingface.co/orcarouter/LFM3-1.7B-abliterated
- Documentacion de Liquid AI sobre LFM3: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
