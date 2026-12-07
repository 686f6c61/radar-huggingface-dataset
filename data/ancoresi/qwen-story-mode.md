# ancoreSI/qwen-story-mode

## Resumen

qwen-story-mode es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario ancoreSI sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por Alibaba Qwen. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de bajo rango que se cargan junto al modelo base mediante la libreria PEFT. Su proposito declarado, segun el nombre, es el modo narrativo o de escritura de historias ("story mode"), aunque la model card no detalla el dataset ni el objetivo exacto del ajuste.

El adaptador fue entrenado con la herramienta Ancore (run `c27e44bd`, step 10) durante aproximadamente 5,9 minutos, alcanzando una perdida final de 3,7136. Estos valores indican un entrenamiento muy corto (10 pasos), lo que sugiere un ajuste ligero y probablemente experimental mas que un adaptador maduro para produccion.

Por su naturaleza (LoRA sobre un modelo de 0,6 mil millones de parametros), es relevante para quienes quieran experimentar con personalizacion barata de modelos pequenos en hardware de consumo, pero carece de documentacion sobre datos de entrenamiento, licencia o evaluacion. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3-0.6B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 0,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que modifica los pesos del transformer Qwen3-0.6B mediante matrices de bajo rango. La model card no especifica el rango (r), el alpha, las capas objetivo ni el dropout del adaptador. El entrenamiento se realizo con la herramienta Ancore, run `c27e44bd`, y consta de solo 10 pasos, con una duracion de 5,9 minutos y una perdida final de 3,7136.

No se documenta el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se indica si se congelaron todas las capas del modelo base (comportamiento estandar en LoRA) ni que modulos se adaptaron. La ausencia de estos datos impide reproducir el entrenamiento o evaluar su calidad de forma rigurosa.

## Capacidades

- Generacion de texto narrativo: el adaptador esta orientado, por su nombre, a la escritura de historias, aunque no hay evaluacion que lo confirme.
- Hereda las capacidades del modelo base Qwen3-0.6B: generacion de texto, respuesta a instrucciones basicas y razonamiento limitado propio de un modelo de 0,6B.
- Soporte de tool calling: no confirmado para este adaptador; depende del modelo base y de si el ajuste lo preserva.
- Soporte de agentes y razonamiento multi-paso: no documentado; la capacidad del modelo base de 0,6B en este terreno es limitada.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo thinking: no documentado en la model card de este adaptador.

## Casos de uso

- Prototipado de escritura creativa: cargar el adaptador sobre Qwen3-0.6B con PEFT para generar borradores de relatos cortos en entornos de bajo recursos, aprovechando el bajo coste de un modelo de 0,6B.
- Experimentacion academica con LoRA: servir como ejemplo de adaptador minimo (10 pasos) para estudiar el efecto de ajustes muy ligeros sobre un modelo pequeno.
- Generacion de texto en local: desplegar el par base+adaptador en una GPU de consumo para tareas de generacion narrativa sin conexion.
- Base para fine-tuning posterior: usar este adaptador como punto de partida y continuar el entrenamiento con un dataset propio de narrativa.
- Pruebas de pipeline PEFT: validar flujos de carga, merge y exportacion de adaptadores LoRA en herramientas como transformers o vLLM.
- Demostraciones educativas: ilustrar el flujo completo de entrenamiento con Ancore y publicacion en Hugging Face con un caso real y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en fp16 requiere aproximadamente 1,2 GB de VRAM; en cuantizacion de 4 bits, alrededor de 0,4-0,5 GB, mas el overhead del adaptador (despreciable, repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU con llama.cpp u Ollama, aunque con mayor latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en iGPU con cuantizacion agresiva.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), vLLM (soporte de adaptadores LoRA), TGI.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion. Para un modelo de 0,6B en una RTX 4090 se espera un throughput alto, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ancoreSI/qwen-story-mode (LoRA sobre Qwen3-0.6B) | 0,6B (base) + adaptador | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen3-0.6B | 0,6B (base) + adaptador | depende del base | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador. La comparacion se limita a parametros y disponibilidad, ya que no hay benchmarks publicados.

## Limitaciones y advertencias

- Entrenamiento extremadamente corto (10 pasos, 5,9 minutos): es improbable que el adaptador haya aprendido un estilo narrativo robusto; la perdida final de 3,7136 es alta y sugiere ajuste insuficiente.
- Sin documentacion de dataset: se desconoce con que datos se entreno, lo que impide evaluar sesgos, calidad o riesgo de contaminacion.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la licencia del modelo base Qwen3-0.6B debe respetarse por separado.
- Riesgo de alucinacion: inherente a los modelos de 0,6B, agravado por un ajuste ligero que puede degradar capacidades del base.
- Capacidad limitada del modelo base: 0,6B es un modelo pequeno con razonamiento y conocimiento factual restringidos.
- Idiomas no documentados: no se garantiza un buen comportamiento multilingue.
- Sin evaluacion: no hay benchmarks ni pruebas de calidad publicadas; no se recomienda su uso en produccion sin validacion previa.
- Cero descargas y likes: no hay evidencia de uso comunitario ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ancoreSI/qwen-story-mode
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Libreria PEFT: https://github.com/huggingface/peft
- Herramienta Ancore: no disponible
