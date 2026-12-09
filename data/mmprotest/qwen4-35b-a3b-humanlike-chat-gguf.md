# mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF

## Resumen

Qwen4-35B-A3B-Humanlike-Chat es un ajuste fino (finetune) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la arquitectura Qwen4-35B-A3B de Qwen. Lo desarrolla el usuario mmprotest y su objetivo es concreto: reducir el "chatter de asistente" y producir respuestas cortas, coloquiales y naturales para conversación casual, roleplay y charla de personajes. Se distribuye principalmente en formato GGUF cuantizado para llama.cpp, con un LoRA combinado independiente y pesos BF16 como referencia.

El modelo resuelve un problema de estilo más que de capacidad: los modelos alineados tienden a responder con fórmulas de asistente ("¡Hola! Encantado de verte"), mientras que este ajuste busca réplicas breves del tipo "good to see you too". Según la model card, en 432 turnos de conversaciones reservadas las respuestas promedian 4,97 palabras y solo el 10,9% contienen signo de interrogación, frente a 4,07 palabras y 7,2% del modelo de referencia Humanlike Chat 2.0.

La relevancia práctica está en su perfil de despliegue: la cuantización IQ4_XS ocupa 28,31 GB y, según el autor, se carga en una RTX 5090 consumiendo unos 16,5 GiB de VRAM para modelo y contexto de 4096 tokens, con la tabla de n-gramas en memoria de host y disco. La licencia es restrictiva: solo para investigación no comercial, pese a que los componentes upstream son Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen4-35B-A3B (MoE, segun la nomenclatura A3B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 55.518.065.792 (dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 4096 tokens en la configuracion de referencia del autor; maxima nativa no disponible |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | see-license-and-notice (uso solo para investigacion no comercial; upstream Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp), LoRA combinado en GGUF F32, BF16 safetensors del modelo base de chat |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4-35B-A3B, un transformer con mezcla de expertos segun la convencion de nombres del autor, aunque la model card no detalla número de capas, dimensiones ocultas ni ratio de expertos. El modelo parte de OpenUncensored/Qwen4-35B-A3B-Uncensored y se destila a partir de LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0: el ajuste fino utiliza las respuestas del modelo de referencia para enseñar un registro conversacional más casual. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El resultado se publica como un LoRA combinado en GGUF F32 (fuerza 1.0 sobre el base Q4_K_M de OpenUncensored) y como GGUFs ya fusionados. El autor incluye una matriz de importancia (imatrix) para las cuantizaciones y un proyector de visión BF16 (mmproj), lo que indica soporte multimodal en el pipeline de llama.cpp, aunque la model card no describe esa capacidad. El modelo admite un modo de razonamiento ("thinking") que el autor recomienda desactivar para chat casual, ya que produce respuestas más largas y convencionales.

## Capacidades

- Generación de texto conversacional con registro coloquial y respuestas breves (media de 4,97 palabras por turno en la evaluación del autor).
- Roleplay y conversaciones de personaje, con integración documentada en SillyTavern vía API compatible con OpenAI.
- Escritura creativa y banter informal.
- Modo de razonamiento activable (etiquetas think), desaconsejado para charla casual por alargar las respuestas.
- Soporte multimodal mediante proyector de visión BF16 incluido en el repositorio (capacidad no detallada en la model card).
- Compatible con endpoints de llama.cpp y con el servidor `llama-server` con plantilla Jinja.
- Capacidades multilingües limitadas al inglés según el campo `language` de la model card.

## Casos de uso

- Chatbots de acompañamiento y small talk: el ajuste reduce las fórmulas de asistente y produce réplicas cortas, adecuado para asistentes conversacionales donde la naturalidad prima sobre la exhaustividad.
- Roleplay y personajes en SillyTavern: el flujo documentado (llama-server con `--jinja`, temperatura 1, top-p 0,95) permite conectarlo como backend compatible con OpenAI y mantener conversaciones multi-turno dentro de la ventana de 4096 tokens.
- Prototipado de agentes conversacionales con LoRA: el adaptador F32 independiente permite aplicar el estilo sobre el base Q4_K_M sin descargar los GGUFs fusionados, útil para experimentar con distintas bases.
- Investigación sobre estilo conversacional: la metodología de destilación desde Humanlike Chat 2.0 y las métricas de longitud y puntuación sirven como referencia para estudiar el registro coloquial en modelos alineados.
- Generación de diálogos para escritura creativa: respuestas breves y sin interrogaciones forzadas encajan en guiones y narrativa interactiva.
- Evaluación de despliegue en hardware de consumo: con IQ4_XS (28,31 GB) y ~16,5 GiB de VRAM en una RTX 5090, sirve como banco de pruebas de inferencia MoE cuantizada en GPU única.

## Benchmarks y rendimiento

| Metrica | Humanlike Chat | Humanlike Chat 2.0 (referencia) |
|---|---|---|
| Longitud media de respuesta (432 turnos) | 4,97 palabras | 4,07 palabras |
| Turnos con signo de interrogación | 10,9% | 7,2% |
| Distancia de estilo superficial al reference | reducción del 91,8% respecto al base | no aplica |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Las métricas anteriores son medidas nativas del autor sobre estilo conversacional, no sobre capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ4_XS con contexto de 4096 tokens consume unos 16,5 GiB según el autor (modelo y contexto); la tabla de n-gramas usa memoria de host y disco.
- Tamaños en disco: IQ3_XXS 26,80 GB; IQ4_XS 28,31 GB; Q4_K_M 35,52 GB; Q5_K_M 40,39 GB; Q6_K 50,60 GB (dos partes); Q8_0 59,08 GB (dos partes); BF16 111,09 GB (tres partes).
- GPU recomendadas: RTX 5090 validada por el autor para IQ4_XS; para cuantizaciones mayores se requiere más VRAM o reparto entre GPU y CPU.
- GPU de consumo: IQ3_XXS e IQ4_XS son las opciones viables en tarjetas de 24-32 GB; Q4_K_M y superiores probablemente exijan offload parcial.
- Despliegue: llama.cpp build b12973 o superior con soporte Qwen4exp (`llama-server --jinja --reasoning off`); compatible con clientes OpenAI como SillyTavern; vLLM, TGI y Ollama no están documentados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Humanlike-Chat | 55,5B totales | 4096 en config. de referencia | Chat casual destilado, sin censura | Solo investigación no comercial | GGUF, LoRA GGUF, BF16 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 55,5B totales (base) | no disponible | Base sin censura | no disponible | GGUF y safetensors |
| LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0 | ~27B (por nombre) | no disponible | Referencia de estilo conversacional | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B | 55,5B totales (arquitectura) | no disponible | Modelo base original | Apache 2.0 (upstream) | safetensors |

## Limitaciones y advertencias

- Licencia restrictiva: el release es solo para investigación no comercial aunque los componentes upstream sean Apache 2.0; revisar LICENSE y NOTICE antes de cualquier uso en producción.
- Modelo sin censura: el base es explícitamente uncensored, por lo que puede generar contenido inapropiado sin filtros; requiere moderación externa en entornos de usuario final.
- Solo inglés según la model card; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación no cuantificado: no hay benchmarks de factualidad ni de razonamiento en la información disponible.
- Ventana de contexto corta en la configuración recomendada (4096 tokens), insuficiente para documentos largos o historiales extensos.
- El modo de razonamiento activado degrada el estilo buscado y produce respuestas más largas y convencionales.
- Un prompt de sistema genérico de asistente puede reintroducir fórmulas de asistente, según el propio autor.
- Sesgos conocidos: no documentados en la información proporcionada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un release reciente y poco validado por la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF)
- [Modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [GGUF del base OpenUncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF/blob/81a0b3d826fcfb27cdc3a04ee91df94218a451d7/Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf)
- [Referencia de estilo LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0](https://huggingface.co/LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0)
- [Arquitectura Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [BF16 safetensors del modelo de chat](https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat)
- [LICENSE](https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF/blob/main/NOTICE)
- [Configuración de SillyTavern](https://docs.sillytavern.app/usage/api-connections/openai/)
