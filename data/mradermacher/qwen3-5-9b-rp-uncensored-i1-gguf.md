# mradermacher/Qwen3.5-9B-RP-Uncensored-i1-GGUF

## Resumen

Qwen3.5-9B-RP-Uncensored-i1-GGUF es una cuantizacion en formato GGUF realizada por el usuario mradermacher sobre el modelo base Qwen3.5-9B-RP-Uncensored, publicado por master-is-six. Se trata, por tanto, de un artefacto de distribucion y no de un modelo entrenado desde cero: el repositorio contiene unicamente pesos cuantizados (generados con el metodo i1, basado en imatrix) pensados para su ejecucion en llama.cpp y entornos compatibles, no los pesos originales en safetensors.

El modelo subyacente pertenece a la familia Qwen3.5, con 9.197.093.888 parametros totales segun los metadatos del repositorio (aproximadamente 9,2 mil millones). El sufijo "RP-Uncensored" indica un ajuste orientado a roleplay y a la eliminacion de restricciones de rechazo, un tipo de fine-tuning habitual en la comunidad. No se dispone de informacion publicada sobre la arquitectura interna, el contexto nativo ni los datos de entrenamiento del modelo base.

La relevancia de esta ficha es practica: permite saber que variantes de cuantizacion existen, que rango de VRAM ocupan y que limitaciones tiene un artefacto de este tipo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia no esta declarada, lo que condiciona seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5, transformer presumiblemente; no confirmado en la informacion) |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen3.5-9B-RP-Uncensored en los datos proporcionados. Por el nombre y el tamano (9,2 B parametros) se trata presumiblemente de un transformer decoder-only de la familia Qwen3.5, pero la model card no confirma tipo de atencion, uso de MoE, atencion lineal ni estrategias de decodificacion. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO o fine-tuning supervisado para el ajuste de roleplay.

Lo unico verificable es el proceso de cuantizacion: el autor aplica cuantizacion de tipo i1 (imatrix) sobre los pesos del modelo base, un metodo que usa una matriz de importancia calculada con datos de calibracion para reducir el error en las capas mas sensibles. Los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, la conversion se hizo desde pesos en formato Hugging Face. El repositorio ocupa 14,1 GB, coherente con un conjunto completo de cuantizaciones que van desde IQ1_S hasta Q6_K.

## Capacidades

- Generacion de texto conversacional: el ajuste RP (roleplay) esta orientado a dialogos multi-turno con personajes y narrativa.
- Roleplay y escritura creativa: el sufijo "Uncensored" indica que el fine-tuning busca reducir rechazos y filtros de contenido, aunque no se documenta el alcance exacto.
- Conversacion general: al derivar de Qwen3.5, se espera capacidad de dialogo general, pero no esta verificado en la informacion disponible.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo esta ajustado especificamente para este fin y las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutarlo en una GPU de consumo con 24 GB o menos, manteniendo coherencia de personaje en conversaciones largas.
- Generacion creativa de ficcion: escritura de relatos y dialogos sin las restricciones de rechazo tipicas de los modelos alineados, util para autores que necesitan explorar tonos o temas que otros modelos filtran.
- Prototipado de chatbots de personaje: integrable en llama.cpp u Ollama para construir demos de asistentes con personalidad definida por system prompt.
- Experimentacion con cuantizaciones extremas: el repositorio incluye variantes IQ1 e IQ2 que permiten estudiar la degradacion de calidad en modelos de 9 B bajo compresion agresiva, util para investigacion sobre cuantizacion.
- Inferencia en hardware modesto: las variantes Q2_K o IQ3_XXS caben en GPUs de 6-8 GB o incluso en CPU con RAM suficiente, lo que permite desplegar un modelo de 9 B en equipos de gama baja.
- Evaluacion comparativa de fine-tunes de roleplay: sirve como punto de comparacion frente a otros ajustes RP de la misma familia para medir coherencia, creatividad y adherencia al personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia, aproximada segun cuantizacion y 9,2 B parametros):
  - IQ1_S / IQ1_M: en torno a 3-4 GB.
  - Q2_K / IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: en torno a 4-5 GB.
  - Q3_K_S / IQ3_XXS / IQ3_XS: en torno a 5-6 GB.
  - Q3_K_M / IQ3_S / IQ3_M / Q3_K_L: en torno a 6-8 GB.
  - Q4_0 / Q4_1 / Q4_K_S / IQ4_XS / IQ4_NL / Q4_K_M: en torno a 7-9 GB.
  - Q5_K_S / Q5_K_M: en torno a 9-11 GB.
  - Q6_K: en torno a 11-13 GB.
  - Nota: son estimaciones por regla general de bits por parametro; el autor no publica cifras exactas por archivo.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4-Q5; RTX 4090 24 GB o A100/H100 para Q6_K y contexto largo; GPUs de 8 GB (RTX 3070, RTX 4060) suficientes para Q2-Q3.
- Cabe en GPU de consumo: si, desde 6-8 GB con cuantizaciones bajas y desde 12-16 GB con Q4-Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-i1-GGUF (este) | 9,2 B | no disponible | GGUF (multiples quants) | no disponible | Hugging Face, 0 descargas |
| Qwen3.5-9B-RP-Uncensored (base) | 9,2 B | no disponible | safetensors | no disponible | Hugging Face (master-is-six) |
| Otros fine-tunes RP de ~8-9 B (p. ej. familias Llama o Mistral) | 7-9 B | variable | safetensors, GGUF | variable | amplia disponibilidad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no hay permiso claro para uso comercial; debe contactarse con el autor o asumir uso estrictamente personal/investigacion.
- Modelo "uncensored": el ajuste elimina filtros de rechazo, lo que aumenta el riesgo de generar contenido ofensivo, ilegal o danino sin advertencia; requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: inherente a los modelos de 9 B y agravado por cuantizaciones bajas (IQ1, IQ2), que degradan la coherencia y la fidelidad factual.
- Sin datos de entrenamiento ni evaluacion: no hay benchmarks, por lo que no puede afirmarse su calidad relativa frente a otros modelos.
- Idiomas no declarados: se desconoce el soporte real de castellano y de otros idiomas distintos del ingles.
- Artefacto de cuantizacion, no modelo original: los errores introducidos por la cuantizacion i1 no estan medidos por el autor.
- Repositorio sin traccion (0 descargas, 0 likes): no hay evidencia de uso comunitario ni validacion independiente.
- Contexto nativo desconocido: no puede planificarse su uso en tareas de contexto largo sin verificar el limite real en el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-RP-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
