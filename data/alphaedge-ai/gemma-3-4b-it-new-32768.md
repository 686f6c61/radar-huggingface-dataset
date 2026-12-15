# alphaedge-ai/gemma-3-4b-it-new-32768

## Resumen
`alphaedge-ai/gemma-3-4b-it-new-32768` es una version podada (trimmed) del modelo `google/gemma-3-4b-it`, publicada por el usuario `alphaedge-ai`. La poda se ha realizado reduciendo el vocabulario de 262.144 a 32.768 tokens, lo que elimina el 87,50% de las entradas del vocabulario y reduce el numero total de parametros un 13,66% (de 4.300.079.472 a 3.712.713.072). El objetivo declarado es optimizar el modelo para el idioma newari, manteniendo un comportamiento similar al original pero con una huella de memoria menor.

El modelo conserva la arquitectura y el pipeline de Gemma 3 (transformers, safetensors, image-text-to-text) y se distribuye bajo los terminos de uso de Gemma. Al eliminar los tokens poco frecuentes del newari, el modelo pierde cobertura para otros idiomas, por lo que su uso queda restringido practicamente a newari. El repositorio ocupa 7,4 GB y las cifras de descargas e interacciones son muy bajas (6 descargas, 0 likes), lo que indica que se trata de una publicacion experimental y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 3 |
| Parametros totales | 3.712.713.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | newari (idioma declarado en la model card; el resto de idiomas queda degradado por la poda de vocabulario) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-3-4b-it`, un transformer multimodal de la familia Gemma 3 que procesa texto e imagen (pipeline `image-text-to-text`). La modificacion aplicada es una poda de vocabulario (trimming): se minaron 89.471 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del newari y se recortó el vocabulario de 262.144 a 32.768 entradas. Las filas de la matriz de embeddings correspondientes a los tokens eliminados se descartan, lo que explica la reduccion de 4.300.079.472 a 3.712.713.072 parametros.

No se documenta en la informacion disponible si hubo reentrenamiento, ajuste fino posterior a la poda, ni detalles sobre RLHF o DPO. Tampoco se indica el numero de tokens de entrenamiento originales ni la composicion del dataset de preentrenamiento de Gemma 3. La innovacion tecnica destacable es exclusivamente el procedimiento de trimming descrito en el blog de Hugging Face referenciado.

## Capacidades
- Generacion de texto conversacional en newari, con plantilla de chat (`apply_chat_template`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text` heredado de Gemma 3), aunque la model card no detalla el rendimiento multimodal tras la poda.
- Razonamiento y generacion de codigo: capacidades heredadas de Gemma 3, pero degradadas para idiomas distintos del newari.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas; la model card advierte explicitamente que el modelo puede no funcionar bien en otros idiomas.
- Capacidades especiales (modo thinking, audio): no documentadas.

## Casos de uso
- Generacion de texto en newari: el modelo puede producir respuestas conversacionales en newari usando la plantilla de chat, aprovechando el vocabulario especifico preservado durante la poda.
- Traduccion o asistencia linguistica para newari: util como base para tareas de procesamiento de lenguaje natural en este idioma de bajos recursos, donde el vocabulario reducido reduce el coste de memoria.
- Despliegue en entornos con memoria limitada: al ocupar un 13,66% menos de parametros que el original, es adecuado para inferencia en GPUs de gama media o en servidores con restricciones de VRAM.
- Prototipado de chatbots en newari: la reduccion de vocabulario acelera la carga del modelo y simplifica el tokenizador para un unico idioma.
- Investigacion sobre trimming de vocabularios: sirve como referencia reproducible del metodo de poda aplicado a un modelo multimodal de 4B.
- Fine-tuning especifico en newari: el menor tamano del vocabulario facilita ajustes posteriores sobre corpus en ese idioma.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 3.712.713.072 parametros en safetensors (probablemente bf16/fp16), se estima un uso de aproximadamente 7,4 GB en precision completa, y menos con cuantizacion (no documentada).
- GPU recomendadas: no disponible en la informacion; por tamano, una GPU consumer de 8-12 GB (por ejemplo RTX 3060 12 GB o RTX 4070) podria alojar el modelo en precision reducida.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas en cuantizacion, aunque no se documentan variantes cuantizadas.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-new-32768 | 3.712.713.072 | no disponible | newari | gemma | Hugging Face |
| google/gemma-3-4b-it | 4.300.079.472 | no disponible | multilingue | gemma | Hugging Face |
| Alternativas de 4B para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base `google/gemma-3-4b-it`: el trimmed reduce parametros un 13,66% y vocabulario un 87,50%, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias
- La poda de vocabulario elimina tokens no usados en newari, por lo que el rendimiento en otros idiomas se degrada notablemente; la model card lo advierte explicitamente.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos generativos de 4B.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat para produccion: el modelo tiene muy pocas descargas (6) y 0 likes, sin benchmarks publicados; se recomienda validacion propia antes de usarlo en produccion.
- No se documentan capacidades de tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad.
- El tag de idioma `new` y la ausencia de detalles sobre contexto limitan la evaluacion precisa de su ventana de contexto.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-new-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
