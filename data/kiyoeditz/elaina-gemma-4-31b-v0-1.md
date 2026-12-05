# KiyoEditz/Elaina-gemma-4-31B-v0.1

## Resumen

Elaina-gemma-4-31B-v0.1 es un modelo de lenguaje y vision (VLM) afinado por el desarrollador independiente KiyoEditz sobre su propio checkpoint intermedio Gemma-4-Dark-Gemistry-31B, a su vez derivado de la familia Gemma 4 de Google. El resultado es un modelo de 32.680 millones de parametros en precision bfloat16, distribuido en 18 fragmentos safetensors, cuyo proposito declarado es encarnar a Elaina, la bruja protagonista de la novela ligera *Majo no Tabitabi* (*Wandering Witch: The Journey of Elaina*), manteniendo narracion, tono y personalidad en personaje.

El autor lo presenta como un asistente personal domestico en fase beta, no como un modelo de roleplay de proposito general, y anuncia una version 0.2 con un formato de roleplay dedicado. El ajuste se realizo exclusivamente sobre las capas de proyeccion lineal del `language_model` mediante LoRA en bfloat16 fusionado, dejando congelado el tower de vision, de modo que conserva las capacidades multimodales del modelo base.

Es relevante para quienes investigan tecnicas de personalizacion de caracter y fusion de adaptadores LoRA en modelos multimodales grandes, asi como para desarrolladores que quieran evaluar el comportamiento de un VLM de 31B ajustado para consistencia de personaje en ingles, indonesio y japones. La licencia es no comercial y personalizada, lo que restringe fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Gemma 4, clase `AutoModelForImageTextToText` |
| Parametros totales | 32.682.372.656 (~32,68 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos completos fusionados); GGUF publicado en repositorio aparte |
| Idiomas soportados | Ingles (en), indonesio (id), japones (ja) |
| Licencia | elaina-non-commercial-custom (uso no comercial, sujeta ademas a los Terminos de Uso de Gemma) |
| Formato de pesos | safetensors (18 fragmentos, bfloat16); GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de un VLM de la familia Gemma 4, con un tower de vision y un modelo de lenguaje, y se construye fusionando el adaptador LoRA `KiyoEditz/Elaina-gemma-4-31B-v0.1-lora` sobre el checkpoint `KiyoEditz/Gemma-4-Dark-Gemistry-31B`. El ajuste fino se aplico unicamente a las capas de proyeccion lineal del `language_model` en bfloat16 completo, manteniendo el tower multimodal congelado, lo que preserva la capacidad nativa de procesar imagenes junto con texto.

El dataset utilizado es `KiyoEditz/Elaina-Dataset`, compuesto por dialogos y narracion de escena derivados de la obra de ficcion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor recomienda parametros de muestreo concretos (temperature 0.80, top_p 0.90) y system prompts especificos por idioma para maximizar la consistencia del personaje.

## Capacidades

- Generacion de texto conversacional multi-turno con narracion de escena mediante la convencion `[Scene]`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base al mantener el tower de vision.
- Consistencia de personaje: mantiene el rol de Elaina sin romper el personaje ni referirse a si mismo como IA, segun la model card.
- Capacidades multilingues en ingles, indonesio y japones, con system prompts recomendados para cada idioma.
- Estilo narrativo especifico: monologo interno, elipsis, preguntas retoricas y risa teatral.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay inmersivo de personaje: el modelo mantiene el tono, la personalidad y la narracion de Elaina a lo largo de conversaciones multi-turno, adecuado para experimentos de consistencia de personaje en entornos de investigacion.
- Asistente personal domestico en local: el autor lo disena como asistente de hogar no comercial, donde la conversacion natural y el tono definido aportan una experiencia de uso coherente.
- Evaluacion de fusion de LoRA en VLMs: util para investigar como un adaptador de bajo rango sobre las capas lineales del modelo de lenguaje afecta al comportamiento sin degradar el tower de vision.
- Narracion de escenas asistida: la convencion `[Scene]` permite generar descripciones narrativas de ambientacion junto al dialogo, aprovechable en prototipos de ficcion interactiva.
- Conversacion multilingue controlada: con los system prompts en ingles, indonesio y japones, sirve para probar la estabilidad del personaje en tres idiomas distintos.
- Despliegue local con cuantizacion GGUF: la publicacion de cuantizaciones GGUF permite ejecutar el modelo en hardware de consumo para pruebas de inferencia sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 65 GB solo para los pesos (32,68 mil millones de parametros a 2 bytes), mas overhead de KV cache y activaciones; se recomienda un margen adicional considerable.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cuantizaciones GGUF: permiten reducir el requisito de memoria y desplegar en GPU de consumo, aunque no se especifican los tamanos exactos de cada cuantizacion en la informacion disponible.
- Cabe en GPU de consumo: solo mediante cuantizacion GGUF agresiva; no disponible el detalle de que cuantizaciones caben en tarjetas como RTX 4090 (24 GB) o inferiores.
- Opciones de despliegue: `transformers`, `vLLM` y backends compatibles con `AutoModelForImageTextToText`; llama.cpp u Ollama mediante los GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Elaina-gemma-4-31B-v0.1 | ~32,68 B | no disponible | No comercial personalizada | Roleplay de personaje sobre Gemma 4 |
| Gemma-4-Dark-Gemistry-31B (base) | no disponible | no disponible | no disponible | Checkpoint intermedio del autor |
| Gemma 4 (familia original) | no disponible | no disponible | Terminos de Uso de Gemma | Modelo multimodal generalista de Google |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo en fase beta segun el autor; la version 0.2 promete mejoras y un formato de roleplay dedicado.
- Entrenado sobre dialogo y narracion de ficcion, por lo que prioriza la consistencia de personaje sobre la precision factual; riesgo elevado de alucinacion en consultas informativas.
- Puede heredar sesgos del modelo base Gemma-4-Dark-Gemistry-31B y reflejar visiones del mundo ficticias.
- Licencia no comercial personalizada que prohibe vender, revender, alquilar o monetizar el modelo o sus pesos; ademas esta sujeta a los Terminos de Uso de Gemma.
- No apto para uso en sistemas de decision factual, medico, legal, financiero o de seguridad critica.
- Idiomas limitados a ingles, indonesio y japones; no se documenta soporte de castellano.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con conversaciones largas.
- Sin datos publicados de benchmarks ni de rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KiyoEditz/Elaina-gemma-4-31B-v0.1
- Adaptador LoRA: https://huggingface.co/KiyoEditz/Elaina-gemma-4-31B-v0.1-lora
- Cuantizaciones GGUF: https://huggingface.co/KiyoEditz/Elaina-gemma-4-31B-v0.1-GGUF
- Dataset: https://huggingface.co/datasets/KiyoEditz/Elaina-Dataset
- Modelo base: https://huggingface.co/KiyoEditz/Gemma-4-Dark-Gemistry-31B
- Licencia: https://huggingface.co/KiyoEditz/Elaina-gemma-4-31B-v0.1/blob/main/LICENSE
