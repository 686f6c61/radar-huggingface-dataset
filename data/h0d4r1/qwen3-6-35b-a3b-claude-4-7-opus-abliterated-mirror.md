# h0d4r1/qwen3.6-35b-a3b-claude-4.7-opus-abliterated-mirror

## Resumen

`h0d4r1/qwen3.6-35b-a3b-claude-4.7-opus-abliterated-mirror` es un espejo alojado por el usuario h0d4r1 de la variante abliterada Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated, publicada originalmente por huihui-ai. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos, derivado de `lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled`, que a su vez parte de la familia Qwen3.6 y ha sido destilado con trazas de razonamiento estilo Claude 4.7 Opus.

El modelo combina el checkpoint base con LoRA, segun las etiquetas de la model card, y ha sido adaptado al español/ingles mediante tecnicas de *abliteration* para reducir los rechazos (refusals) del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen3_5_moe`), multimodal image-text-to-text |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar en la model card) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo 71.9 GB; se menciona Ollama como opcion de despliegue) |
| Idiomas soportados | Ingles (`en` declarado; no se declara soporte multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo en `transformers`) |

## Arquitectura y entrenamiento

Se trata de un modelo MoE de 35B parametros con 3B activos, con capacidad multimodal image-text-to-text (etiqueta `image-text-to-text`). El checkpoint base es `lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled`, al que se le aplico una tecnica de *abliteration* para reducir los rechazos. La model card no detalla el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni el uso de RLHF/DPO.

La adaptacion al modelo final se realizo mediante LoRA y herramientas de Unsloth (etiquetas `lora` y `unsloth`). La model card menciona que el proceso de abliteration se basa en `remove-refusals-with-transformers` y advierte que es una implementacion "cruda" de prueba de concepto sin usar TransformerLens.

## Capacidades

- Generacion de texto y conversacion multi-turno (`conversational`).
- Razonamiento y cadena de pensamiento (`reasoning`, `chain-of-thought`), con posiblemente uso de etiquetas think en las respuestas.
- Destilacion de razonamiento estilo Claude 4.7 Opus (en la model card no se detalla el formato exacto).
- Capacidad multimodal de entrada imagen-texto (`image-text-to-text`), segun la etiqueta del pipeline, aunque la model card no la describe.
- Modelo "uncensored"/abliterado: sin filtros de rechazo o con ellos reducidos.
- No se documentan tool calling, function calling ni capacidades de agentes en la informacion proporcionada.

## Casos de uso

- **Investigacion de alineacion y seguridad**: analizar el efecto de la abliteration sobre la tasa de rechazos y sobre la calidad de las respuestas en tareas sensibles, comparando con el modelo base.
- **Entornos controlados de generacion creativa**: redaccion de ficcion o guiones sin las restricciones de rechazo de modelos comerciales, siempre con revision humana.
- **Analisis de contenido sensible**: evaluacion de textos que podem provocar rechazos en modelos convencionales (ciberseguridad defensiva, investigacion academica sobre discurso de odio, etc.).
- **Pruebas de robustez de clasificadores**: usar las salidas del modelo como fuente de casos adversarios para evaluar filtros de moderacion.
- **Despliegue local experimental via Ollama**: el autor facilita la ejecucion con `ollama run huihui_ai/Qwen3.6-abliterated:35b-Claude-4.7`, lo que permite prototipar en hardware local.
- **Destilacion de razonamiento en dominios abiertos**: aprovechar el modelo para generar trazas de reasoning en tareas creativas o abiertas, con fines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 71.9 GB, sin embargo, el peso final en memoria depende de la cuantizacion elegida (no verificada).
- Al ser un MoE de 35B parametros totales y 3B activos, es posible cuantizar a 4 bits o 8 bits para reducir el footprint; las VRAM estimadas no estan disponibles en la informacion.
- El autor sugiere Ollama como opcion de despliegue; tambien es compatible con `transformers` y `endpoints_compatible`.
- No hay datos de latencia ni throughput.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `h0d4r1/qwen3.6-35b-a3b-claude-4.7-opus-abliterated-mirror` | 35B / 3B activos | No disponible | Apache 2.0 | Abliterado, mirror |
| `lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled` | 35B / 3B activos | No disponible | Apache 2.0 (heredada) | Modelo base; con filtros de seguridad |
| `huihui-ai/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated` | 35B / 3B activos | No disponible | Apache 2.0 | Fuente original del espejo |

No se dispone de datos de benchmark para establecer una comparativa cuantitativa con otras alternativas.

## Limitaciones y advertencias

- **Filtros de seguridad reducidos**: el proceso de abliteration reduce significativamente los rechazos, por lo que el modelo puede generar contenido sensible, controvertido o inapropiado.
- **Riesgo de alucinacion**: sin datos de evaluacion publicados en la model card.
- **Idioma**: solo declara `en`; el soporte real multilingue no esta documentado.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor advierte sobre la responsabilidad legal y etica del uso.
- **Uso no recomendado en produccion**: el propio autor recomienda uso experimental y en entornos controlados, con monitorizacion y revision humana.
- **Checkpoint espejo**: este repo (h0d4r1) es un mirror con 0 descargas y 0 likes; la fuente original es huihui-ai; las garantias de mantenimiento y trazabilidad son limitadas.
- **Sin documentacion de contexto**: no se declara la longitud de contexto, dato clave para pipelines de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/h0d4r1/qwen3.6-35b-a3b-claude-4.7-opus-abliterated-mirror
- Modelo base: https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled
- Fuente original (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated
- Repo de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama (modelo): https://ollama.com/huihui_ai/qwen3.6-abliterated:35b-Claude-4.7
- Ollama (releases): https://github.com/ollama/ollama/releases
