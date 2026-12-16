# atzbabypluto/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated

## Resumen

Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled, subida al Hub de Hugging Face por el usuario atzbabypluto. Se trata de una arquitectura de mezcla de expertos (MoE) de la familia Qwen3.6, con un total de 35B parametros y 3B activos por token segun la nomenclatura del identificador, y con soporte declarado para entrada imagen-texto y generacion de texto.

El modelo base es un destilado de razonamiento (distillation, chain-of-thought) de la familia Claude 4.7 Opus sobre Qwen3.6, y esta version aplica una tecnica de abliteracion para eliminar las negativas del modelo, orientandolo a usos de investigacion y entornos controlados. La ficha del autor incluye advertencias explicitas sobre la reduccion de filtros de seguridad y recomienda no usarlo en produccion ni en aplicaciones comerciales publicas.

Su relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, la model card es practicamente un boilerplate de huihui-ai sin detalles tecnicos propios, y el autor del repositorio (atzbabypluto) no coincide con el proyecto huihui-ai referenciado en el texto. Debe tratarse como un artefacto experimental de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo qwen3_5_moe segun tags |
| Parametros totales | 35B (segun nomenclatura del identificador; no verificado) |
| Parametros activos | 3B (segun nomenclatura del identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; el autor referencia una variante Ollama externa |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de la familia Qwen3.6, con 35B parametros totales y 3B activos por token segun la nomenclatura del identificador. El pipeline declarado en el Hub es text-generation, aunque los tags incluyen image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

El entrenamiento del modelo base (lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled) consistio en destilacion de razonamiento con cadenas de pensamiento (chain-of-thought) a partir de trazas de un modelo tipo Claude 4.7 Opus, segun los tags del repositorio. Sobre ese modelo, el autor aplica abliteracion (eliminacion de direcciones de rechazo) mediante la herramienta remove-refusals-with-transformers de Sumandora, que el propio texto describe como una implementacion "cruda" de prueba de concepto sin TransformerLens. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con cadenas de pensamiento (tags de razonamiento heredados del modelo destilado; la model card no detalla el formato exacto).
- Capacidad multimodal imagen-texto declarada en los tags (image-text-to-text), aunque no documentada en la model card.
- Ausencia de mecanismos de rechazo (abliterated), lo que permite respuestas a peticiones que modelos alineados rechazarian.
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision, audio o thinking mode explicitas: no disponibles en la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin direcciones de rechazo, comparando sus respuestas con las del modelo base alineado en experimentos controlados.
- Evaluacion de tecnicas de abliteracion: util para medir el impacto de remove-refusals-with-transformers sobre calidad, coherencia y tasas de rechazo en un MoE de 35B.
- Red teaming interno: generacion de prompts adversarios y analisis de respuestas en entornos aislados de laboratorio, con revision humana obligatoria.
- Experimentos de destilacion de razonamiento: comparar las trazas de chain-of-thought del modelo abliterado frente al destilado original para estudiar si la abliteracion degrada el razonamiento.
- Pruebas de despliegue con Ollama: el autor publica una variante externa (huihui_ai/qwen3.6-abliterated:35b-Claude-4.7) para validar latencia y consumo de VRAM en infraestructura propia.
- Benchmarking academico de modelos sin censura: uso como punto de comparacion en estudios sobre utilidad frente a seguridad en modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del Hub no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el. Como referencia orientativa no oficial, un MoE de 35B en BF16 requiere del orden de 70 GB de VRAM, y el repositorio ocupa 71,9 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; con cuantizaciones de 4 bits un MoE de 35B suele requerir mas de 24 GB, pero no hay datos verificados en la ficha.
- Opciones de despliegue: transformers (libreria declarada); Ollama mediante la variante externa huihui_ai/qwen3.6-abliterated:35b-Claude-4.7. vLLM, llama.cpp o TGI no estan documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Apache 2.0 | Hub (0 descargas) |
| lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled | 35B totales / 3B activos (segun identificador) | no disponible | no disponible | no disponible | Hub (modelo base) |
| huihui_ai/qwen3.6-abliterated:35b-Claude-4.7 (Ollama) | 35B (segun identificador) | no disponible | no disponible | no disponible | Ollama |

No se dispone de datos de rendimiento ni de contexto para ninguna de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Filtros de seguridad reducidos: la abliteracion elimina los mecanismos de rechazo, con riesgo de generar contenido sensible, controvertido o inapropiado.
- No apto para todos los publicos: el propio autor desaconseja su uso en entornos publicos, con menores o en aplicaciones que exijan alta seguridad.
- Uso recomendado solo en investigacion, pruebas o entornos controlados; se desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Sin garantias de seguridad por defecto: el modelo no ha pasado optimizacion de seguridad rigurosa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base es un destilado de razonamiento y la abliteracion puede degradar la coherencia.
- Idioma: solo ingles declarado; no hay soporte multilingue documentado.
- Trazabilidad dudosa: el repositorio lo sube atzbabypluto pero la model card corresponde a huihui-ai, con 0 descargas y 0 likes; no hay verificacion independiente del proceso de abliteracion.
- Licencia Apache 2.0 declarada, pero las obligaciones de atribucion y las condiciones de uso del modelo base no estan detalladas en la ficha.
- Contexto maximo no documentado: no se puede planificar el uso en tareas de contexto largo sin verificarlo experimentalmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/atzbabypluto/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated
- Modelo base: https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled
- Herramienta de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Variante Ollama: https://ollama.com/huihui_ai/qwen3.6-abliterated:35b-Claude-4.7
- Repositorio Ollama: https://github.com/ollama/ollama/releases
- Ko-fi del proyecto huihui-ai: https://ko-fi.com/huihuiai
