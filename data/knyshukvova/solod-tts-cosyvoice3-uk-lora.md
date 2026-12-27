# knyshukvova/Solod-TTS-CosyVoice3-UK-lora

## Resumen

Solod-TTS-CosyVoice3-UK-lora es un adaptador LoRA de tipo PEFT (rango 16, alpha 32) para el modelo oficial CosyVoice3 de 0,5B parámetros, desarrollado por Volodymyr Knyshuk (usuario knyshukvova) para la síntesis de voz en ucraniano con etiquetas emocionales y ejecución local. En lugar de publicar una versión generalista, el autor ajusta el bloque LLM del modelo base (Qwen2) y además reemplaza la cabeza de decodificación de habla (`llm_decoder.weight`) mediante el fichero `speech_head.safetensors`, que acompaña al adaptador.

El adaptador se distribuye como la versión Beta 1 de la línea Solod-TTS y su relevancia radica en dos factores: por un lado, ofrece TTS ucraniano de calidad ajustable con once estilos emocionales (`neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering`, `shouting`) sin depender de APIs en la nube; por otro, el repo del adaptador ocupa apenas 0,1 GB, lo que facilita su aplicación sobre el modelo base por parte de la comunidad. La licencia Apache-2.0 del modelo base y del adaptador permite uso comercial y modificación, aunque el autor impone restricciones éticas explícitas sobre clonación de voces sin consentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre CosyVoice3 (LLM Qwen2 con cabeza de decodificación de habla) |
| Parametros totales | No disponible para el adaptador; el modelo base Fun-CosyVoice3-0.5B-2512 tiene 0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona una variante MLX fusionada en otro repo) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA y `speech_head.safetensors`); el modelo base en PyTorch (`llm.pt`) y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el módulo LLM de CosyVoice3, que internamente usa bloques Qwen2 en las capas `llm.model.model.layers.*` con las proyecciones `q, k, v, o, gate, up, down_proj`. El LoRA entrenado es de rango 16 con alpha 32 y, adicionalmente, se ha ajustado `llm_decoder.weight`, almacenado aparte en `speech_head.safetensors`, que debe sustituirse al cargar el modelo base. El modelo base (`FunAudioLLM/Fun-CosyVoice3-0.5B-2512`) es un sistema TTS de CosyVoice3 que combina un LLM de Qwen2 con módulos de habla (tokenizer acústico y flujo/decoder) para generar audio condicionado por una referencia de voz y una instrucción de estilo.

El entrenamiento se realizó sobre 39.868 clips (51,43 horas) que cubren 28 voces, repartidos en dos mitades: 19.934 clips emocionales (30,78 horas) y 19.934 clips de estudio (20,65 horas). Las fuentes son tres: `Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces, 8.000 clips emocionales, 8,06 h), `Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sintéticas, 14.880 clips emocionales, 26,75 h, de los cuales 12.158 clips / 23,10 h entraron en el pool emocional) y lecturas de estudio de Lada, Mykyta, Oleksa y Tetiana de `Yehor/opentts-uk` (17.870 clips únicos, 18,38 h). No se indica en la información disponible si hubo etapas de RLHF o DPO; el autor describe el proceso como "trained by hand" con atención a la fonética ucraniana y la emoción. No se reportan innovaciones técnicas propias más allá del ajuste del LoRA y de la cabeza de decodificación.

## Capacidades

- Síntesis de voz en ucraniano con once estilos emocionales seleccionables mediante instrucción natural: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering`, `shouting`.
- Clonación de voz condicionada por un clip de referencia corto (el propio autor advierte que un clip corto o ruidoso degrada la identidad del hablante).
- Control de estilo mediante prompt de sistema en el formato `You are a helpful assistant. Speak Ukrainian, style happy.<|endofprompt|>`.
- Ejecución local sin APIs remotas ni envío de datos fuera del dispositivo.
- Compatibilidad con flujos PyTorch/Windows/Linux (aplicando el LoRA sobre `llm.pt`) y con una variante MLX fusionada para Apple Silicon (repo distinto del autor).
- Soporte de marcas de acentuación ucranianas (U+0301) para mejorar la lectura de nombres raros y estrés léxico.
- No se menciona soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Locuciones y audiolibros en ucraniano: el modelo puede narrar texto largo con distintos estilos emocionales seleccionables por instrucción, útil para editoriales o creadores que necesitan una voz consistente sin recurrir a TTS en la nube.
- Asistentes de voz locales en sistemas Windows/Linux: al ejecutarse íntegramente en local y sin APIs remotas, es adecuado para aplicaciones de escritorio donde la privacidad o la ausencia de red son requisitos.
- Audiodescripción y accesibilidad: generación de narraciones con matices (`calm`, `excited`, `whispering`) para contenidos educativos o interfaces para personas con discapacidad visual.
- Prototipado de personajes en videojuegos y multimedia: los once estilos permiten asignar emociones distintas a un mismo personaje con un único clip de referencia, sin necesidad de grabar cada variante.
- Anuncios y avisos dinámicos con control de tono: por ejemplo, mensajes de alerta en estilo `shouting` o avisos informativos en `neutral`, integrables en sistemas de megafonía o notificaciones.
- Evaluación de fonética y datos sintéticos en ucraniano: el propio dataset de entrenamiento combina voces sintéticas, lo que permite usar el adaptador para generar corpus de audio etiquetado por emoción destinado a entrenar o evaluar otros sistemas TTS/ASR.
- Integración con la variante MLX en Apple Silicon: demos y prototipos locales en equipos Mac donde no se desea depender de CUDA ni de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas objetivas (MOS, WER, UTMOS, etc.) ni comparaciones numéricas con otros TTS ucranianos; únicamente menciona clips de ejemplo en el repositorio MLX fusionado.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El modelo base tiene 0,5B parámetros y el adaptador ocupa 0,1 GB; en FP16 el bloque LLM de 0,5B rondaría el orden de 1 GB, pero no hay datos oficiales del autor sobre consumo total (incluyendo el decoder y el vocoder de CosyVoice3).
- GPU recomendadas: no disponibles; el autor menciona explícitamente Windows y Linux con PyTorch, y una variante MLX para Apple Silicon, sin listar GPUs concretas.
- ¿Cabe en GPU de consumo? No confirmado por el autor; por el tamaño del modelo base (0,5B) es esperable que sí, pero no hay medición oficial.
- Opciones de despliegue: aplicación manual del LoRA sobre `FunAudioLLM/Fun-CosyVoice3-0.5B-2512` en PyTorch (reemplazando `llm_decoder.weight` con `speech_head.safetensors`), o uso de las versiones fusionadas `knyshukvova/Solod-TTS-CosyVoice3-UK` (PyTorch) y `knyshukvova/Solod-TTS-CosyVoice3-UK-mlx` (MLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solod-TTS-CosyVoice3-UK-lora (este) | Adaptador LoRA sobre 0,5B; adaptador 0,1 GB | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (base) | 0,5B | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo oficial de referencia) |
| knyshukvova/Solod-TTS-CosyVoice3-UK (fusión PyTorch) | 0,5B fusionado | No disponible | No disponible | Apache-2.0 | Hugging Face (variante del mismo autor) |
| knyshukvova/Solod-TTS-CosyVoice3-UK-mlx (fusión MLX) | 0,5B fusionado | No disponible | No disponible | Apache-2.0 | Hugging Face (variante del mismo autor) |

No se identifican en la información disponible otros modelos TTS ucranianos comparables con datos de benchmarks; la referencia natural es el modelo base CosyVoice3 y las variantes fusionadas del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; caben sesgos derivados de las cuatro voces humanas de estudio y de las 24 voces sintéticas del dataset emocional.
- Riesgo de alucinación acústica: no documentado, pero el propio autor advierte que nombres raros o estrés no marcado pueden pronunciarse mal; recomienda mantener las marcas de acento ucraniano (U+0301).
- Degradación con referencias de voz: un clip de referencia corto o ruidoso debilita la identidad del hablante.
- Idioma: solo ucraniano (`uk`); no se anuncia soporte multilingüe.
- Licencia: Apache-2.0 en el adaptador y en el modelo base, pero el autor impone restricciones de uso prohibido que no son condiciones de licencia formal: no clonar voces sin consentimiento, no suplantar personas reales, no generar audio fraudulento, de acoso o ilegal.
- Estado de producto: es una release "Beta 1", sin benchmarks, sin métricas de calidad y con 0 descargas en el momento de la consulta, por lo que su madurez en producción no está verificada.
- Atribución obligatoria a las fuentes de datos de voz (`Yehor/opentts-uk`, Apache-2.0, copyright 2022 Yehor Smoliakov) según el apartado de atribución de la model card.
- Requiere reemplazar manualmente `llm_decoder.weight` al aplicar el LoRA sobre el modelo base; una incorrecta integración produce salida degradada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-lora
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Fusión PyTorch: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK
- Fusión MLX: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx
- Dataset `knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions`: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset `knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions`: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset `Yehor/opentts-uk`: https://huggingface.co/datasets/Yehor/opentts-uk
