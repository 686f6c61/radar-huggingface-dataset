# knyshukvova/Solod-TTS-CosyVoice3-UK-lora

## Resumen

Solod-TTS-CosyVoice3-UK-lora es un adaptador LoRA (PEFT) sobre el modelo base FunAudioLLM/Fun-CosyVoice3-0.5B-2512 para sintesis de voz en ucraino con etiquetas de emocion. Lo desarrolla Volodymyr Knyshuk (usuario knyshukvova) y constituye la version Beta 2 de la linea Solod-TTS, un proyecto destinado a ejecutar sintesis de voz en local, sin APIs en la nube ni envio de datos a terceros. El adaptador tiene rango 16 y alpha 32, y se complementa con cabezales y ficheros de tokenizer adicionales incluidos en el mismo repositorio.

El modelo sobrescribe parcialmente el LLM de CosyVoice3 (basado en Qwen2, 0,5B de parametros) para incorporar once etiquetas de estilo insertables en el texto, como `[happy]` o `[whispering]`, que pueden cambiar dinamicamente a lo largo de una misma locucion. La relevancia actual radica en que cubre un nicho de TTS ucraino con control emocional y despliegue local, con licencia Apache-2.0 y un conjunto de datos de entrenamiento documentado de 51,43 horas y 39.868 clips repartidos entre 28 voces.

El repositorio ocupa 0,1 GB y no contiene los pesos completos del modelo base, sino el adaptador LoRA, el tensor `speech_head.safetensors`, los embeddings de etiquetas (`tag_embeddings.safetensors`) y los ficheros del tokenizer. Existe tambien una version fusionada en PyTorch (`knyshukvova/Solod-TTS-CosyVoice3-UK`) y otra en MLX (`knyshukvova/Solod-TTS-CosyVoice3-UK-mlx`) para simplificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el LLM Qwen2 de CosyVoice3; pipeline TTS basado en Matcha-TTS |
| Parametros totales | No disponible (el adaptador LoRA es de rango 16 sobre un modelo base de 0,5B de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ucraino (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), mas `llm_decoder.weight` y `tag_embeddings.safetensors` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de las capas del LLM Qwen2 de CosyVoice3 (0,5B). Ademas del adaptador, el repositorio incluye el tensor `llm_decoder.weight` en `speech_head.safetensors`, once filas de embeddings de etiquetas de estilo en `tag_embeddings.safetensors` y los ficheros de tokenizer que registran esas etiquetas como tokens unicos. La arquitectura completa sigue el diseño de CosyVoice3, con runtime basado en Matcha-TTS (MIT).

El entrenamiento uso tres fuentes de audio en ucraino. La primera, `knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions`, con 4 voces (Lada, Mykyta, Oleksa y Tetiana), 8.000 fragmentos emocionales y 8,06 horas. La segunda, `knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions`, con 24 voces sinteticas, 14.880 fragmentos emocionales y 26,75 horas (de las que se usaron 12.158 fragmentos y 23,10 horas). La tercera, `Yehor/opentts-uk`, con lecturas de estudio de las cuatro voces mencionadas: 17.870 fragmentos y 18,38 horas. El conjunto final contiene 28 voces, 39.868 fragmentos y 51,43 horas, con 19.934 fragmentos emocionales (30,78 horas) y 19.934 fragmentos de estudio (20,65 horas). No se documenta el uso de RLHF, DPO ni fases de alineacion adicionales.

## Capacidades

- Sintesis de voz en ucraino a partir de texto con una breve grabacion de referencia (clonacion de voz).
- Control emocional mediante once etiquetas de estilo insertables en el texto: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering` y `shouting`.
- Composicion de varias etiquetas en una misma solicitud, permitiendo cambios de emocion durante la locucion.
- Ejecucion local sin dependencias de API en la nube ni envio de datos fuera del dispositivo.
- Soporte de instrucciones en texto (por ejemplo, "You are a helpful assistant. Speak Ukrainian.").
- Compatibilidad con cargas de referencia breves y preservacion de marcas de acento del ucraino (U+0301).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni vision.

## Casos de uso

- Narracion de audiolibros en ucraino con cambios de emocion por parrafo: el modelo permite insertar etiquetas de estilo en el texto de entrada para ajustar el tono a la trama, con una grabacion de referencia que define el timbre del narrador.
- Asistentes de voz locales para aplicaciones de escritorio en Windows: al ejecutarse sin conexion y sin API, encaja en aplicaciones que deben funcionar sin red y respetar la privacidad del usuario.
- Accesibilidad: generacion de voz en ucraino para personas con dificultades de lectura, empleando voces autorizadas y etiquetas para adaptar el ritmo o el volumen percibido (por ejemplo, `[whispering]` o `[calm]`).
- Produccion de contenido para medios y educacion: sintesis de locuciones para videos, cursos o notas de prensa en ucraino con control de emocion, siempre con voces propias o autorizadas.
- Prototipado de interfaces conversacionales en ucraino: integracion en asistentes de atencion al cliente o sistemas de IVR donde se requiere una voz coherente por personaje y variacion emocional segun el contexto.
- Investigacion en TTS multilingue y control prosodico: el adaptador y los conjuntos emocionales permiten estudiar el efecto de etiquetas de estilo en la prosodia del ucraino, comparandolo con el modelo base CosyVoice3.
- Generacion de doblajes y audiodescripciones locales: el funcionamiento en el dispositivo facilita el procesado de guiones sin subir material sensible a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 0,5B de parametros, por lo que se espera un consumo bajo en GPU, pero la model card no publica mediciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; existe una variante MLX (`knyshukvova/Solod-TTS-CosyVoice3-UK-mlx`) orientada a hardware Apple, lo que sugiere ejecucion local en equipos de consumo.
- Opciones de despliegue: ejecucion local con el runtime oficial de CosyVoice y las instrucciones manuales para Windows/Linux; version fusionada en PyTorch (`knyshukvova/Solod-TTS-CosyVoice3-UK`); version MLX (`knyshukvova/Solod-TTS-CosyVoice3-UK-mlx`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Solod-TTS-CosyVoice3-UK-lora | Adaptador LoRA sobre base de 0,5B | No disponible | Apache-2.0 | Hugging Face (repo 0,1 GB) | TTS ucraino con 11 etiquetas de emocion; requiere modelo base |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 | 0,5B | No disponible | Apache-2.0 | Hugging Face | Modelo base multilingue; sin las etiquetas de emocion especificas en ucraino |
| knyshukvova/Solod-TTS-CosyVoice3-UK | No disponible (fusionado) | No disponible | Apache-2.0 | Hugging Face | Version fusionada en PyTorch del mismo proyecto; despliegue mas sencillo en Windows |
| knyshukvova/Solod-TTS-CosyVoice3-UK-mlx | No disponible (fusionado) | No disponible | Apache-2.0 | Hugging Face | Version MLX con ejemplos de audio; orientada a Apple Silicon |

## Limitaciones y advertencias

- Uso etico de la clonacion: la model card prohibe clonar voces de terceros sin consentimiento, suplantar personas reales o generar discursos que induzcan a error sobre quien habla, asi como el uso para fraude, acoso o grabaciones ilicitas.
- Identidad del hablante: una referencia breve o ruidosa puede debilitar la identidad de la voz.
- Pronunciacion: los nombres raros y los acentos no marcados pueden leerse de forma incorrecta; se recomienda conservar las marcas de acento del ucraino (U+0301).
- Cobertura linguistica: solo ucraino (uk); no se documentan otros idiomas.
- Contexto y longitud: no se documenta la longitud maxima de texto por peticion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datos de terceros mantienen sus propias atribuciones (por ejemplo, `Yehor/opentts-uk` y Matcha-TTS, MIT).
- Version Beta 2: se trata de una version beta, por lo que la estabilidad en produccion no esta garantizada.
- Requiere el modelo base CosyVoice3 para aplicar el adaptador; el repositorio no incluye los pesos completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-lora
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Version fusionada en PyTorch: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK
- Version MLX: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx
- Dataset de voces emocionales: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset de voces sinteticas: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset OpenTTS ucraino: https://huggingface.co/datasets/Yehor/opentts-uk
