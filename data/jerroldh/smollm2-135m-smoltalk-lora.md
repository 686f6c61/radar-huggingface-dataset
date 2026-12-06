# JerroldH/SmolLM2-135M-SmolTalk-LoRA

## Resumen

SmolLM2-135M-SmolTalk-LoRA es un adaptador LoRA de bajo rango entrenado por el usuario JerroldH sobre el modelo base HuggingFaceTB/SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros desarrollado por Hugging Face. El adaptador se ha afinado sobre el subconjunto de conversaciones cotidianas del dataset SmolTalk y está pensado como material de experimentación más que como un modelo listo para producción. La model card describe el proceso de carga como una secuencia de tres pasos: cargar el modelo base, adjuntar las capas LoRA y cargar el fichero `lora_adapters.pt`.

El modelo hereda la arquitectura y el tamaño del SmolLM2-135M original, pero el adaptador en sí es un delta de pesos de rango 32 con alpha 64, lo que implica unos pocos millones de parámetros entrenables adicionales. La pérdida de validación reportada por el autor en el curso es de 1,022210, un dato que por sí solo no permite evaluar la calidad del modelo en tareas reales. No se han publicado métricas de benchmarks, idiomas soportados ni detalles sobre la composición exacta del dataset de entrenamiento.

La relevancia de esta ficha es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y con un repositorio de 0,0 GB (probablemente porque los pesos del adaptador no están subidos o son de tamaño despreciable). Es útil como referencia para entender cómo se construye y se publica un adaptador LoRA sobre SmolLM2, pero no como modelo candidato para despliegues reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M) con adaptador LoRA de rango 32 y alpha 64 |
| Parametros totales | 135 millones (modelo base) más los parámetros del adaptador LoRA (no disponibles en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base SmolLM2-135M soporta 8192 tokens, pero el adaptador no lo especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `lora_adapters.pt` (PyTorch); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Hugging Face con aproximadamente 2 billones de tokens según la documentación pública de SmolLM2, aunque la model card de este adaptador no aporta detalles sobre el preentrenamiento. El adaptador LoRA en sí es de rango 32 con alpha 64, lo que da un factor de escala de 2,0 en la actualización de pesos.

El entrenamiento del adaptador se realizó sobre el subconjunto de conversaciones cotidianas del dataset SmolTalk, un corpus de diálogos multiturno en inglés publicado por Hugging Face. La model card no especifica el número de pasos, la tasa de aprendizaje, el tamaño de batch ni si se aplicaron técnicas de alineación adicionales como DPO o RLHF. El único dato de entrenamiento reportado es la pérdida de validación de 1,022210, que corresponde al curso o experimento del autor y no a una evaluación estandarizada. No se documenta ninguna innovación técnica destacable más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto conversacional en inglés, limitada al subconjunto de conversaciones cotidianas de SmolTalk sobre el que se entrenó.
- Diálogo multiturno básico, heredado de la capacidad del modelo base SmolLM2-135M.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles: el dataset SmolTalk es mayoritariamente en inglés y la model card no declara idiomas.
- No se documenta modo thinking, visión, audio ni ninguna capacidad especial.
- Razonamiento, código y matemáticas: no evaluados en la información proporcionada.

## Casos de uso

- Experimentación académica con LoRA: el adaptador sirve para estudiar cómo un ajuste de rango 32 sobre un modelo de 135M afecta al comportamiento conversacional, cargando el base y el adaptador en un notebook con `peft`.
- Prototipado de chatbots de juguete en local: al caber en CPU y en GPUs de gama baja, permite montar un demo de conversación cotidiana en inglés sin infraestructura dedicada.
- Pruebas de pipelines de carga de adaptadores: útil para validar flujos de trabajo que cargan el modelo base, adjuntan capas LoRA y luego cargan `lora_adapters.pt`, tal como describe la model card.
- Enseñanza de fine-tuning: sirve como ejemplo mínimo de adaptador publicado en Hugging Face para cursos o talleres sobre PEFT.
- Generación de respuestas cortas en inglés para tareas de clasificación o etiquetado simple, siempre que se valide previamente la calidad.
- Base para nuevos ajustes incrementales: al ser un adaptador pequeño y con licencia Apache 2.0, se puede reutilizar como punto de partida para experimentos propios.
- No se recomienda para atención al cliente, generación de código en producción ni agentes autónomos: no hay evidencia de rendimiento en esas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico es la pérdida de validación de 1,022210 reportada por el autor, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 para el modelo base de 135M, más el adaptador LoRA (de pocos MB). En cuantización de 4 bits, por debajo de 500 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; RTX 3060, RTX 4060, GTX 1660 o incluso CPU son suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en Raspberry Pi con llama.cpp si se convierte el modelo base a GGUF.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador, `llama.cpp` u `Ollama` si se fusiona el adaptador con el base y se convierte a GGUF. vLLM y TGI no están documentados para este adaptador concreto.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 135M en una RTX 4090 se espera un throughput de miles de tokens por segundo, pero no hay medición publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JerroldH/SmolLM2-135M-SmolTalk-LoRA | 135M + LoRA | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Adaptador experimental sin benchmarks |
| HuggingFaceTB/SmolLM2-135M | 135M | 8192 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | 8192 tokens | Apache 2.0 | Hugging Face, muy descargado | Variante instruct oficial, alineada con SFT y DPO |
| Qwen2.5-0.5B-Instruct | 500M | 32768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Alternativa de mayor tamaño con mejores benchmarks |

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- La pérdida de validación de 1,022210 no permite inferir calidad conversacional; es necesario evaluar con métricas propias antes de cualquier uso.
- Riesgo alto de alucinación y respuestas incoherentes, especialmente fuera del dominio de conversaciones cotidianas de SmolTalk.
- Idiomas soportados no declarados: se asume inglés por el dataset, pero no está confirmado; el rendimiento en castellano es previsiblemente bajo.
- Limitación de contexto no documentada para el adaptador; el modelo base soporta 8192 tokens, pero el ajuste LoRA puede degradar el comportamiento en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un adaptador sobre un modelo base también Apache 2.0, conviene revisar los términos del modelo base y del dataset SmolTalk.
- El repositorio ocupa 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar disponibles o ser de tamaño despreciable; verificar antes de intentar cargarlo.
- No apto para tareas de código, matemáticas, agentes o tool calling sin una evaluación previa específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JerroldH/SmolLM2-135M-SmolTalk-LoRA
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Repositorio SmolLM2 (Hugging Face): https://github.com/huggingface/smollm
- Documentación de PEFT: https://huggingface.co/docs/peft
