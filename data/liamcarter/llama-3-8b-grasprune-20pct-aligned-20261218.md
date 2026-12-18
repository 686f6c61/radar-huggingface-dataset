# LiamCarter/Llama-3-8B-GRASPrune-20pct-aligned-20261218

## Resumen

Llama-3-8B-GRASPrune-20pct-aligned-20261218 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructurada del 20 % mediante el metodo GRASPrune, en su variante "original baseline" con un objetivo de poda del 20 %. El autor del repositorio es el usuario LiamCarter y el checkpoint se publico en diciembre de 2026 como lote de evaluacion.

El modelo conserva 6.418.026.496 parametros tras la poda (una reduccion del 20,0770 % respecto al modelo base de 8.030 millones de parametros), con un ajuste nativo `keep_ratio=0.769`. La poda es estructurada por capas: se eliminan dimensiones de atencion y anchuras de FFN, por lo que el checkpoint no es un simple estado de pesos estandar de Llama 3, sino un layout que requiere reconstruir cada capa con las dimensiones indicadas en `meta.json` antes de cargar `pruned_state_dict.safetensors`.

Su relevancia es de investigacion: permite estudiar el compromiso entre reduccion de parametros y calidad en Llama 3 8B, y comparar la variante "original baseline" de GRASPrune frente a otros metodos de poda estructurada. El repositorio no incluye pipeline declarado, no documenta idiomas soportados y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), con poda estructurada por capas |
| Parametros totales | 6.418.026.496 (tras poda del 20,0770 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors, checkpoint estructurado por capas (`pruned_state_dict.safetensors`) con metadatos en `meta.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B: un transformer decoder-only denso con atencion por grupos (GQA) y FFN con activacion SwiGLU. Sobre ese modelo base se aplica GRASPrune, un metodo de poda estructurada que reduce dimensiones completas de atencion y anchuras de FFN en lugar de eliminar pesos individuales. La variante publicada es "original baseline" con objetivo del 20 % y `keep_ratio=0.769`, lo que da lugar a un modelo de 6.418.026.496 parametros.

No se documenta en la model card el proceso de recuperacion o ajuste fino posterior a la poda, ni el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF/DPO. El checkpoint se guarda como estado estructurado por capas y debe reconstruirse capa a capa usando las dimensiones de atencion y anchuras de FFN de `meta.json` antes de cargar los pesos; el cargador `rebuild_from_meta` de GRASPrune soporta este layout. Las marcas de tiempo del checkpoint (pesos y evaluacion CS5) usan UTC+08:00.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama 3 8B.
- Razonamiento y respuesta a instrucciones en la medida en que lo permita el modelo base, aunque el checkpoint no documenta ajuste de instrucciones.
- Generacion de codigo y matematicas como capacidades heredadas del modelo base, sin datos de evaluacion especificos de este checkpoint.
- Capacidades multilingues no documentadas en la informacion proporcionada.
- Soporte de tool calling / function calling no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso no documentado en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre poda estructurada: usar el checkpoint como punto de comparacion frente al modelo base Llama 3 8B para medir la degradacion de calidad con un 20 % de parametros eliminados en tareas de generacion y comprension.
- Evaluacion de metodos de compresion: servir como variante "original baseline" de GRASPrune para comparar con variantes alineadas u otros metodos de poda con el mismo objetivo del 20 %.
- Despliegue con restricciones de memoria: al reducir los parametros a 6.418 millones, el modelo permite probar inferencia en GPU con menos VRAM que el Llama 3 8B completo, siempre que se reconstruya el layout por capas.
- Estudio de transferencia de conocimiento: analizar como afecta la poda estructurada a capacidades concretas (codigo, matematicas, multilingue) mediante evaluaciones controladas frente al modelo base.
- Prototipado de pipelines de poda: validar el flujo de carga con `rebuild_from_meta` y `meta.json` antes de aplicar GRASPrune a otros modelos o a otros ratios de poda.
- Analisis de robustez y alucinacion: comparar la tasa de alucinacion y la coherencia de este checkpoint podado con la del modelo base en tareas de generacion abierta.
- Base para ajuste fino posterior: partir de un modelo mas pequeno para experimentos de fine-tuning con presupuesto de computo reducido, asumiendo la perdida de calidad de la poda.

## Benchmarks y rendimiento

La model card menciona una evaluacion CS5 (resultados guardados el 2026-12-18T01:01:19+08:00), pero no se incluyen los valores numericos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; con 6.418 millones de parametros, en fp16 el peso ocupa aproximadamente 12,8 GB (coherente con el tamano del repo de 12,8 GB), y en cuantizacion de 8 bits o 4 bits se reduciria a la mitad o a un cuarto, aunque el checkpoint no documenta cuantizaciones soportadas.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo completo en fp16 requiere GPU con al menos 16 GB de VRAM.
- Cabe en GPU de consumo: no confirmado; en fp16 no cabe en GPU de 8-12 GB sin cuantizacion, y no se documentan versiones cuantizadas.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama o TGI; la carga requiere reconstruir el layout por capas con `meta.json` y el cargador `rebuild_from_meta` de GRASPrune.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3-8B-GRASPrune-20pct-aligned-20261218 | 6.418.026.496 (poda 20,0770 %) | No disponible (base: 8.192) | llama3 | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B | 8.030 millones | 8.192 | llama3 | Hugging Face, modelo base oficial |
| Otras variantes de poda de Llama 3 8B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre este checkpoint y el modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- La poda estructurada del 20 % puede degradar capacidades del modelo base; no se publican metricas que cuantifiquen esa perdida.
- El checkpoint no es directamente cargable con un pipeline estandar: requiere reconstruir cada capa con las dimensiones de `meta.json` y usar el cargador `rebuild_from_meta` de GRASPrune.
- No se documentan idiomas soportados ni capacidades multilingues especificas.
- No se documenta ajuste de instrucciones, tool calling ni soporte de agentes; el uso en produccion como asistente no esta validado.
- Riesgo de alucinacion no evaluado en la informacion proporcionada.
- La licencia llama3 (Llama 3 Community License) impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable; revisar `LICENSE`, `Notice` y `USE_POLICY.md` antes de cualquier despliegue.
- El repositorio registra 0 descargas y 0 likes, y no incluye pipeline declarado; se trata de un checkpoint de investigacion sin validacion comunitaria.
- Las marcas de tiempo del checkpoint y de la evaluacion usan UTC+08:00, lo que puede generar confusion al comparar con otros repositorios.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-GRASPrune-20pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Metadatos del checkpoint: `provenance.json` (en el repositorio)
- Checksums: `SHA256SUMS` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
- Aviso: `Notice` (en el repositorio)
- Politica de uso aceptable: `USE_POLICY.md` (en el repositorio)
