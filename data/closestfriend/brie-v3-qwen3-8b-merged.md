# closestfriend/brie-v3-qwen3-8b-merged

## Resumen

brie-v3-qwen3-8b-merged es un modelo de generacion de texto obtenido al fusionar (merge) los pesos de Qwen/Qwen3-8B con el adaptador LoRA closestfriend/brie-v3-qwen3-8b, entrenado mediante SFT con la libreria TRL. Lo publica el usuario closestfriend en Hugging Face y se distribuye en formato safetensors en bfloat16, con un total de 8.190.735.360 parametros y un repositorio de 16,4 GB. El pipeline declarado es text-generation y la libreria es transformers.

El modelo hereda la arquitectura de Qwen3-8B, un transformer denso de la familia Qwen3, y anade un ajuste fino conversacional sobre el modelo base mediante un adaptador LoRA posteriormente fusionado en los pesos. La model card es minima: se limita a indicar el modelo base, el adaptador de origen y los tags (qwen3, lora, sft, trl, merged, conversational), sin detallar dataset de entrenamiento, hiperparametros ni evaluaciones.

Su relevancia es limitada y practica: sirve como ejemplo de flujo de trabajo SFT + merge sobre Qwen3-8B y como checkpoint listo para usar con transformers y text-generation-inference. No obstante, al carecer de licencia explicita, de idiomas declarados y de benchmarks publicados, debe tratarse como un modelo experimental que requiere validacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajustado con LoRA y fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Tamano del repositorio | 16,4 GB |
| Modelo base | Qwen/Qwen3-8B |
| Adaptador de origen | closestfriend/brie-v3-qwen3-8b |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso de aproximadamente 8,2 mil millones de parametros. Sobre ese modelo base se entreno un adaptador LoRA (tag lora) mediante supervised fine-tuning con TRL (tags sft y trl), orientado a uso conversacional (tag conversational). Posteriormente, los pesos del adaptador se fusionaron en los pesos base en bfloat16, dando lugar a un checkpoint unico sin dependencia del adaptador en tiempo de inferencia.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros del SFT (rango del LoRA, alpha, learning rate, epocas). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio merge. Cualquier afirmacion sobre datos o proceso de alineacion mas alla de lo indicado seria especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste SFT sobre Qwen3-8B.
- Razonamiento y generacion de codigo: capacidades propias del modelo base Qwen3-8B, no verificadas especificamente en este merge.
- Soporte de etiquetas think: el modelo base Qwen3 incorpora modo de razonamiento con etiquetas think; la model card de este merge no confirma si el adaptador preserva o modifica dicho comportamiento.
- Tool calling / function calling: no documentado en la model card; depende del comportamiento del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas (idiomas no declarados).
- Vision o audio: no soportados (pipeline text-generation).

## Casos de uso

- Prototipado de asistentes conversacionales: el checkpoint fusionado puede cargarse directamente con transformers para experimentar con respuestas conversacionales ajustadas, sin necesidad de gestionar un adaptador LoRA aparte.
- Evaluacion de pipelines SFT + merge: sirve como referencia practica para equipos que quieran reproducir el flujo de entrenamiento con TRL y fusion de LoRA sobre Qwen3-8B.
- Base para ajuste adicional: al estar en bfloat16 y en formato transformers estandar, puede emplearse como punto de partida para nuevos fine-tunings o para aplicar DPO/RLHF.
- Despliegue con text-generation-inference: los tags endpoints_compatible y text-generation-inference sugieren compatibilidad con TGI para servir el modelo via API.
- Generacion de texto en tareas internas de baja criticidad: borradores, resumenes o respuestas conversacionales en entornos controlados donde se valide la calidad de salida.
- Comparacion de variantes: util para contrastar el efecto del ajuste conversacional frente a Qwen3-8B original en tareas de dialogo, siempre con evaluacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 16,4 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 24 GB de VRAM para inferencia comoda.
- En cuantizacion de 8 bits: aproximadamente 8-9 GB de pesos, viable en GPUs de 12-16 GB.
- En cuantizacion de 4 bits: aproximadamente 4-5 GB de pesos, viable en GPUs consumer de 8 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPUs recomendadas: A100 40/80 GB, H100 para serving a gran escala; RTX 4090 (24 GB) para bfloat16 en single-GPU; RTX 3090/4080 para cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 en bfloat16 y en GPUs de 8-16 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan artefactos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| brie-v3-qwen3-8b-merged | 8,19 B | no disponible | no disponible | Hugging Face (0 descargas) | Merge LoRA + SFT, sin benchmarks |
| Qwen/Qwen3-8B | ~8,2 B | no disponible en esta ficha | licencia Qwen (consultar model card) | Hugging Face, ampliamente usado | Modelo base oficial, con evaluaciones publicadas por el autor |
| closestfriend/brie-v3-qwen3-8b | ~8,2 B (adaptador) | no disponible | no disponible | Hugging Face | Adaptador LoRA original antes del merge |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se especifica termino de uso, lo que impide determinar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de calidad, seguridad o alineacion del merge.
- Idiomas no declarados: se desconoce el soporte multilingue real y el equilibrio entre idiomas.
- Riesgo de alucinacion: inherente a los modelos de 8 B ajustados con SFT; no hay evaluaciones de fidelidad.
- Sesgos: no documentados; el SFT sobre un dataset no especificado puede introducir sesgos adicionales respecto al modelo base.
- Comportamiento del modo de razonamiento incierto: no se confirma si las etiquetas think de Qwen3 siguen funcionando tras el ajuste.
- Modelo con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Repositorio de 16,4 GB en bfloat16: requiere hardware con VRAM suficiente o cuantizacion propia.
- No se distribuyen pesos cuantizados ni artefactos GGUF: la conversion corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/closestfriend/brie-v3-qwen3-8b-merged
- Adaptador LoRA de origen: https://huggingface.co/closestfriend/brie-v3-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
