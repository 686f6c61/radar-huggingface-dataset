# ibyteohdear/qwen3_32b_bnb_nf4-heretic-v2

## Resumen

qwen3_32b_bnb_nf4-heretic-v2 es una cuantizacion de 4 bits del modelo multimodal llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic, un derivado "abliterated" y sin censura del Qwen3-VL-32B-Instruct de Alibaba. El autor, el usuario de Hugging Face ibyteohdear, aplica cuantizacion bitsandbytes NF4 con doble cuantizacion para reducir el peso del modelo de aproximadamente 66 GB en bf16 a unos 20,4 GB en el repositorio publicado, manteniendo en bf16 las capas mas sensibles (torre visual, embeddings, normalizacion final y cabeza de salida).

El modelo resuelve el problema de desplegar un modelo vision-lenguaje de 32.000 millones de parametros en hardware mas modesto sin renunciar al pipeline image-text-to-text. Al estar basado en Qwen3-VL, hereda la arquitectura transformer multimodal de Qwen con torre visual y modelo de lenguaje, y conserva las capacidades de instruccion del modelo original, aunque con las capas de rechazo eliminadas mediante tecnicas de abliteration/heretic.

Es relevante para investigadores que necesitan evaluar comportamientos de modelos sin alineacion de seguridad en tareas de vision-lenguaje, y para desarrolladores que quieren experimentar con un VLM de 32B en una sola GPU de 24-48 GB. El modelo tiene 33.357.390.064 parametros totales segun los safetensors y se distribuye exclusivamente en formato transformers con pesos cuantizados, sin versiones GGUF publicadas en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL): torre visual + modelo de lenguaje |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bitsandbytes 4-bit NF4 con doble cuantizacion (absmax anidado), compute dtype bfloat16, almacenamiento uint8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuantizados, cargables con transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-32B-Instruct, un transformer multimodal de la familia Qwen3-VL que combina una torre visual (model.visual) con un modelo de lenguaje de 32B. La cuantizacion aplicada es bitsandbytes 4-bit con quant_type="nf4" y doble cuantizacion activada, lo que reduce el almacenamiento de los pesos lineales a uint8 con escalas cuantizadas de forma anidada. Se mantienen en bfloat16 la torre visual completa, los embeddings de tokens, la normalizacion final del modelo de lenguaje y la cabeza lm_head, practica habitual para preservar la calidad de las representaciones visuales y de la proyeccion de salida.

Sobre el entrenamiento original no hay informacion en la model card: no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El linaje indica que el modelo base de llmfan46 es una variante "ultra-uncensored-heretic", es decir, un ajuste del Qwen3-VL-32B-Instruct con las capas de rechazo suprimidas mediante tecnicas de abliteration. No se documenta en esta ficha el proceso exacto de abliteration ni los datos usados para el ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text): respuesta a preguntas sobre imagenes, descripcion de contenido visual y razonamiento sobre entradas multimodales.
- Razonamiento y matematicas heredados del modelo Instruct original, sujetos a la degradacion propia de la cuantizacion 4-bit.
- Generacion de codigo y asistencia tecnica, en la medida en que el modelo base lo soporta.
- Comportamiento sin censura: el ajuste heretic elimina las capas de rechazo, por lo que responde a peticiones que el modelo original declinaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no documentadas en esta ficha.
- Modo thinking explicito: no documentado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un VLM de 32B cuando se eliminan las capas de rechazo, comparando respuestas con el Qwen3-VL-32B-Instruct original en el mismo conjunto de prompts.
- Analisis de imagenes en entornos controlados: descripcion de capturas, diagramas o fotografias medicas anonimizadas para tareas de etiquetado asistido, aprovechando la torre visual mantenida en bf16.
- Despliegue en una sola GPU de consumo: con unos 20,4 GB de pesos cuantizados, cabe en GPUs de 24 GB (RTX 4090, A10G, L4) con margen limitado para el contexto, lo que permite prototipar aplicaciones multimodales sin clúster.
- Generacion de codigo y documentacion tecnica: uso como asistente local en pipelines de desarrollo donde no se quiere enviar codigo a APIs externas, cargando el modelo con transformers y device_map="auto".
- Evaluacion de cuantizacion: sirve como caso de estudio para medir la perdida de calidad de NF4 con doble cuantizacion frente a bf16 en un VLM de 32B, comparando respuestas sobre el mismo benchmark.
- Experimentacion con contenido sensible en investigación: generacion de texto sin filtros para estudiar sesgos, toxicidad y robustez en entornos de laboratorio aislados, nunca en produccion orientada al publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,4 GB solo para los pesos cuantizados; con cache KV, activaciones y overhead de bitsandbytes, el consumo realista se situa en torno a 22-26 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para margen amplio de contexto; RTX 4090 (24 GB) o L4 (24 GB) para contextos cortos y batch pequeno.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB y potencialmente en RTX 3090 de 24 GB, con limitaciones de longitud de contexto y tamano de batch. No cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: transformers con bitsandbytes y accelerate (unico camino documentado); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este repositorio, y al no haber GGUF publicado, llama.cpp y Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles. La cuantizacion 4-bit reduce el uso de memoria pero anade overhead de descompresion en cada paso, por lo que la velocidad suele ser inferior a la de un despliegue en bf16 sobre hardware con VRAM suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ibyteohdear/qwen3_32b_bnb_nf4-heretic-v2 | 33,36B | no disponible | NF4 4-bit + doble quant | no disponible | Hugging Face, transformers |
| llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic (base) | 32B (aproximado) | no disponible | bf16 | no disponible | Hugging Face |
| Qwen3-VL-32B-Instruct (original) | 32B (aproximado) | no disponible en esta ficha | bf16 y otras | licencia Qwen (consultar) | Hugging Face, ecosistema amplio |

La comparativa se limita al linaje directo porque no se dispone de datos de rendimiento ni de contexto de los modelos alternativos en la informacion proporcionada. La diferencia principal frente al base es el tamano en disco (20,4 GB frente a aproximadamente 66 GB en bf16) y la presencia de cuantizacion, con la consiguiente perdida potencial de calidad.

## Limitaciones y advertencias

- Modelo sin censura: las capas de rechazo han sido suprimidas, por lo que puede generar contenido danino, ilegal o sexualmente explicito. La etiqueta not-for-all-anchored audiences y el aviso de contenido lo confirman; no debe desplegarse en aplicaciones orientadas al publico sin filtros externos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Al derivar de Qwen3-VL, habria que verificar la licencia del modelo original y del ajuste de llmfan46 antes de cualquier uso productivo.
- Degradacion por cuantizacion: NF4 con doble cuantizacion introduce perdida de precision frente a bf16, especialmente en tareas de razonamiento matematico y en la fidelidad de la comprension visual. No se han publicado evaluaciones que cuantifiquen esta perdida.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y agravado por la cuantizacion y por la falta de alineacion; las respuestas sobre imagenes pueden describir elementos inexistentes.
- Idiomas y contexto no documentados: no se especifican los idiomas soportados ni la longitud de contexto efectiva, lo que dificulta planificar despliegues multilingues o con ventanas largas.
- Requiere transformers>=4.57, bitsandbytes y accelerate; la carga sin quantization_config depende de que la configuracion quede embebida en el repositorio, lo que puede fallar en versiones antiguas de la libreria.
- Sin datos de benchmarks ni de throughput: no es posible estimar su calidad relativa frente al modelo original sin evaluacion propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ibyteohdear/qwen3_32b_bnb_nf4-heretic-v2
- Modelo base: https://huggingface.co/llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
