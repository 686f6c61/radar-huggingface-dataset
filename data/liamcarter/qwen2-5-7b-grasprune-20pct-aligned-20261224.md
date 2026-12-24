# LiamCarter/Qwen2.5-7B-GRASPrune-20pct-aligned-20261224

## Resumen

Qwen2.5-7B-GRASPrune-20pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen2.5-7B al que se le ha aplicado una poda estructurada del 20 % de los parametros totales mediante la tecnica GRASPrune. Lo publica el usuario LiamCarter en Hugging Face con fecha 24 de diciembre de 2026, y se presenta como una linea base (baseline) del metodo, sin ajuste posterior con datos de calibracion adicionales.

El modelo parte de los 7.615.616.512 parametros del Qwen2.5-7B original y conserva 6.083.524.608, lo que supone una reduccion medida del 20,11777 % frente al total, incluyendo embeddings de tokens y proyeccion de salida. La configuracion nativa de poda usa `keep_ratio = 0.766`.

Es relevante porque demuestra una poda estructurada variable por capa (ancho de FFN, numero de cabezas de consulta, numero de cabezas KV y dimension de cabeza) que reduce el coste de inferencia sin recurrir a cuantizacion. El checkpoint se distribuye en safetensors BF16 (12,2 GB de repositorio) bajo licencia Apache 2.0, pero no es cargable directamente en un modelo denso de Transformers: requiere reconstruir cada capa con `GRASPrune rebuild_from_meta` y las dimensiones de `meta.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion por cabezas; anchos de capa variables tras poda estructurada |
| Parametros totales | 6.083.524.608 (base original: 7.615.616.512) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en BF16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16 (pruned_state_dict.safetensors) |

Otros datos tecnicos del checkpoint: reduccion objetivo 20 %, reduccion medida 20,11777 %, keep_ratio nativo 0,766, checkpoint guardado el 2026-12-18T12:33:42+00:00, tamano de repositorio 12,2 GB.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-7B (Transformer decoder-only) y le aplica una poda estructurada de tipo GRASPrune. Cada capa se reconstruye con dimensiones ajustadas: ancho de FFN, numero de cabezas de consulta (query heads), numero de cabezas KV y dimension de cabeza. Los tensores ya contienen las proyecciones materializadas, por lo que no basta con cargar el estado en un modelo denso de Transformers de anchos uniformes.

Esta exportacion conserva los sesgos originales de las proyecciones K y V; el autor indica explicitamente que el parche posterior de reescalado de sesgos queda excluido. Los pesos fuente de Qwen2.5-7B no se modifican. No hay informacion en la model card sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni proceso de calibracion: la publicacion se limita a los metadatos de poda y al procedimiento de carga.

## Capacidades

- Generacion de texto autoregresiva: hereda las capacidades del Qwen2.5-7B base, aunque la card no las declara de forma especifica.
- Razonamiento y matematicas: no disponible como capacidad verificada en la informacion proporcionada.
- Generacion de codigo: no disponible como capacidad verificada en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de investigacion en poda estructurada: el checkpoint sirve como linea base GRASPrune al 20 % para comparar técnicas de poda sobre Qwen2.5-7B con el mismo presupuesto de parametros.
- Reproduccion de experimentos de GRASPrune: el repositorio incluye `pruning_metrics.json`, `provenance.json` y `SHA256SUMS`, lo que permite reproducir la reduccion medida y verificar la integridad del export.
- Despliegue con menor huella de memoria que el modelo base: al conservar 6,08 mil millones de parametros frente a 7,61 mil millones, reduce el peso en BF16 y facilita ejecutarlo en GPU con menos VRAM, siempre que se implemente el cargador con anchos variables.
- Investigacion sobre tecnicas de reescalado de sesgos: como esta exportacion excluye el parche de reescalado de sesgos K/V, es util como control para medir el efecto de dicho parche.
- Estudio de degradacion por capa: al aplicar poda con diferente ancho por capa, permite analizar que capas son mas sensibles a la reduccion de FFN, cabezas y dimension de cabeza.
- Base para fine-tuning experimental: puede servir como punto de partida para ajuste tras la poda, si se adapta el pipeline de carga a las dimensiones de `meta.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,2 GB en BF16 (6,08 mil millones de parametros a 2 bytes por parametro). No se proporcionan datos de cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado en la card; el tamano BF16 (~12,2 GB) supera la VRAM tipica de una GPU de 12 GB y requiere al menos una unidad de 16 GB o superior para ajustarse, aunque no se especifica en la documentacion.
- Opciones de despliegue: no se indican (vLLM, llama.cpp, Ollama, TGI no mencionados). La carga requiere reconstruir el modelo con `GRASPrune rebuild_from_meta`, `meta.json` y `pruned_state_dict.safetensors` con coincidencia estricta de claves; un modelo denso de Transformers no puede cargarlo por los anchos variables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-GRASPrune-20pct-aligned (este) | 6.083.524.608 | No disponible | No disponible | Apache 2.0 | Hugging Face (LiamCarter) |
| Qwen/Qwen2.5-7B (base) | 7.615.616.512 | No disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| Otras variantes podadas de Qwen2.5-7B | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- No es cargable de forma directa en un modelo denso de Transformers: requiere el procedimiento de reconstruccion de GRASPrune con anchos por capa.
- La exportacion no incluye el parche de reescalado de sesgos K/V; el propio autor lo advierte, lo que puede afectar al comportamiento numerico del modelo.
- No hay evaluacion publicada de calidad ni benchmarks en la informacion disponible; el impacto de la poda en tareas concretas es desconocido.
- Idiomas soportados no declarados; no se puede asumir el perfil multilingue del modelo base sin verificación.
- No se proporcionan datos sobre datos de calibracion, sesgos o riesgo de alucinacion.
- Descargas y likes a 0 en el momento de la consulta; el checkpoint es nuevo (creado y actualizado el 2026-12-24) y no tiene validacion comunitaria.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero conviene revisar las condiciones de Qwen2.5-7B base, que es la fuente de los pesos.
- No se indica pipeline de inferencia ni tarea declarada, por lo que el uso en produccion exigiria pruebas propias.

## Enlaces

- [Hugging Face: LiamCarter/Qwen2.5-7B-GRASPrune-20pct-aligned-20261224](https://huggingface.co/LiamCarter/Qwen2.5-7B-GRASPrune-20pct-aligned-20261224)
- [Modelo base Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B/tree/d149729398750b98c0af14eb82c78cfe92750796)
- [Licencia Apache 2.0](./LICENSE) (archivo en el repositorio)
- Metadatos y artefactos en el repositorio: `pruning_metrics.json`, `provenance.json`, `meta.json`, `SHA256SUMS`, `pruned_state_dict.safetensors`
