# johmaru/gemma4-e4b-raika-lora

## Resumen

`johmaru/gemma4-e4b-raika-lora` es un adaptador LoRA de 16 bits entrenado sobre el modelo base `unsloth/gemma-4-E4B-it` para reproducir el estilo conversacional y la personalidad de un personaje de ficción japonés (Suga Raika, del grupo ficticio "一家Dumb Rock!"). Lo desarrolla el usuario de Hugging Face `johmaru` y está pensado exclusivamente para diálogo multi-turno en japonés con una voz de personaje consistente.

El adaptador resuelve un problema concreto: los recetarios estándar de SFT y los parámetros de generación por defecto degradan la fidelidad de la persona en Gemma 4 E4B. El autor documenta cinco cuellos de botella técnicos (traza de razonamiento activada, delimitadores de turno incorrectos, doble token `<bos>`, congelación de la torre de visión y control del registro lingüístico) y propone una configuración de entrenamiento e inferencia específica para mitigarlos.

Es relevante ahora como ejemplo práctico de ajuste fino de persona sobre un modelo multimodal de última generación con receta reproducible, y por su pipeline de datos con verificación por retro-traducción anclada al objetivo. El adaptador ocupa solo 0,2 GB y entrena 34,88 M de parámetros (0,44 % del total). El modelo base es un VLM de la familia Gemma 4; los detalles completos de arquitectura y contexto del modelo base no se detallan en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal (VLM) Gemma 4 E4B |
| Parametros totales | 34,88 M entrenables en el adaptador (0,44 % del modelo base); total del base no disponible |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en 16 bits; el base admite GGUF vía llama.cpp) |
| Idiomas soportados | japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); convertible a GGUF para llama.cpp |
| Rango LoRA (r) | 16 |
| lora_alpha | 32 |
| lora_dropout | 0 |
| Módulos objetivo | atención y MLP del lenguaje; capas de visión congeladas |
| Modelo base | unsloth/gemma-4-E4B-it |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-4-E4B-it`, un modelo base con arquitectura VLM (torre de visión más transformer de lenguaje). Durante el SFT se congelaron las capas de visión (`finetune_vision_layers=False`) y se entrenaron adaptadores LoRA de 16 bits sobre los módulos de atención y MLP del lenguaje, con `r=16`, `lora_alpha=32` y `lora_dropout=0`, resultando en 34,88 M de parámetros entrenables (0,44 %).

El entrenamiento usó `adamw_8bit`, tasa de aprendizaje `2e-4`, scheduler coseno con warmup `0.1`, batch efectivo de 8 (`2 × 4`) y 3 épocas con `load_best_model_at_end=True`, ejecutado en una NVIDIA L4. Se aplicó enmascaramiento de pérdida solo sobre respuestas (`train_on_responses_only`) apuntando a los delimitadores `<|turn>user\n` y `<|turn>model\n` propios de Gemma 4, y se eliminó el token `<bos>` inicial para evitar duplicados (con `add_special_tokens=False` en inferencia).

El pipeline de datos es destacable: partiendo de 324 conversaciones de entrenamiento fusionadas y 8 conversaciones multi-turno reservadas para evaluación, se aplicó segmentación contigua con detección de huecos, retro-traducción anclada al objetivo (reconstrucción de turnos `user` precedentes condicionada a respuestas reales, con expansión aproximada de 2x) y validación automática de que cada turno `assistant` coincide carácter por carácter con la línea de referencia, bloqueando solapamientos con el split de evaluación. El dataset original no se publica por derechos de autor del texto fuente.

## Capacidades

- Diálogo multi-turno en japonés con voz de personaje consistente (registro informal con iguales y educado relajado con superiores o desconocidos).
- Cambio de registro lingüístico condicionado al system prompt (relación interlocutor-personaje).
- Preservación de rasgos expresivos del personaje: alargamientos vocálicos y signos de exclamación.
- Supresión de vocativos inventados gracias a la instrucción de guarda contra alucinación de nombres.
- Herencia de las capacidades del base Gemma 4 E4B (no evaluadas específicamente en el adaptador): no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor recomienda desactivar el modo de razonamiento para preservar la persona.
- Capacidades de visión: el base es un VLM, pero las capas visuales se congelaron durante el ajuste y no se documenta su comportamiento tras el LoRA.

## Casos de uso

- Personajes conversacionales en videojuegos o novelas visuales: el adaptador reproduce un registro y una personalidad fijos en japonés, con cambio de tono según la relación con el interlocutor, adecuado para NPC con diálogo guionizado.
- Chatbots de fans o comunidades de rol: permite desplegar un bot que mantiene la voz del personaje en conversaciones largas, con parámetros de muestreo ajustados para evitar derivas de estilo.
- Investigación en ajuste fino de persona: sirve como referencia reproducible de receta LoRA sobre Gemma 4 con enmascaramiento por turno y pipeline de datos verificado.
- Evaluación de pipelines de datos sintéticos: el método de retro-traducción anclada y validación verbatim es reutilizable para otros corpus pequeños de diálogo con continuidad de turnos rota.
- Pruebas de inferencia con llama.cpp: útil para validar el manejo de GGUF y `mmproj` en modelos VLM de Gemma 4 en entornos locales.
- Demostraciones de diálogo multi-turno en japonés con control fino de temperatura y penalización de repetición, útil para comparar configuraciones de muestreo en producción.
- Prototipado de asistentes con personalidad acotada para dominios de nicho (entretenimiento, divulgación temática) donde el tono importa más que la cobertura factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; requiere cargar además el modelo base `unsloth/gemma-4-E4B-it`, cuyos requisitos de VRAM no se detallan en la información disponible.
- Entrenamiento validado en NVIDIA L4 (16 bits, LoRA).
- GPU recomendadas: no disponible para el modelo base; el adaptador se entrenó en L4.
- ¿Cabe en GPU de consumo? No disponible. El tamaño "E4B" del base sugiere un modelo compacto, pero no se confirma en la información proporcionada.
- Despliegue: Transformers/Unsloth, llama.cpp (con GGUF del modelo base y `--mmproj` para el proyector visual), WebUI de llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de persona en japonés sobre Gemma 4) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El adaptador está entrenado solo en japonés; su comportamiento en otros idiomas no está documentado.
- Requiere el system prompt exacto de entrenamiento; sin él, el modelo revierte a un comportamiento genérico.
- El modo de razonamiento debe desactivarse obligatoriamente (`enable_thinking=False` o `--reasoning off`); activado, la persona se degrada.
- Repeat penalty ≥ 1,15 elimina rasgos expresivos; temperature cercana a 1,0 provoca caídas de partículas japonesas. Se recomienda temperature 0,6-0,7, top_p 0,85-0,90, top_k 64, min_p 0,05 y repeat_penalty 1,05.
- El dataset de entrenamiento no es público por derechos de autor del texto fuente, lo que limita la reproducibilidad exacta y plantea dudas sobre el uso comercial del personaje.
- Licencia no especificada: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Riesgo de alucinación de nombres mitigado con una instrucción de guarda, pero no eliminado.
- En llama.cpp, pasar el `mmproj` como modelo principal (`-m`) provoca el error `CLIP cannot be used as main model`.
- Solo 37 descargas y 0 likes: ecosistema de validación muy limitado, sin evaluaciones independientes.
- No hay benchmarks publicados; el rendimiento cualitativo depende de la configuración de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/johmaru/gemma4-e4b-raika-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggml-org/llama.cpp
