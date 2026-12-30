# knyshukvova/Solod-TTS-CosyVoice3-UK-mlx-lora

## Resumen

Solod-TTS-CosyVoice3-UK-mlx-lora es un adaptador LoRA para síntesis de voz (text-to-speech) en ucraniano, publicado por el autor knyshukvova (Volodymyr Knyshuk) como Beta 2 de la línea Solod-TTS. Se monta sobre el modelo base Fun-CosyVoice3-0.5B-2512 de FunAudioLLM (conversión MLX fp16 de mlx-community) y añade etiquetas de emoción para controlar el estilo de la locución. El objetivo es ofrecer TTS ucraniano de forma local en Apple Silicon, sin depender de APIs en la nube ni enviar datos fuera del dispositivo.

El adaptador (rank 16, alpha 32) modifica las proyecciones `q/k/v/o/gate/up/down` del LM de voz Qwen2 del modelo base, e incluye además la cabeza de decodificación del habla (`llm_decoder.weight`) y once embeddings de etiquetas de estilo (`llm.model.model.embed_tokens.tag_weight`). El repo ocupa 0,1 GB, lo que corresponde únicamente al adaptador y a los ficheros del tokenizer, no al modelo base completo.

Su relevancia actual reside en que cubre un nicho poco atendido: TTS ucraniano con control emocional y ejecución local optimizada con MLX para chips Apple. Es un proyecto de autor único, en fase beta, con licencia Apache-2.0 que permite uso comercial del adaptador (y del modelo base, también Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en CosyVoice3 (LM de voz Qwen2 + flow matching Matcha-TTS + vocoder), adaptador LoRA sobre el LM |
| Parametros totales | Modelo base de 0,5B (Con los parámetros del adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base MLX se ofrece en fp16 (no se documentan otras cuantizaciones) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador MLX LoRA) |

## Arquitectura y entrenamiento

El modelo base Fun-CosyVoice3-0.5B-2512 combina un LM de lenguaje de voz (basado en Qwen2) con un módulo de flow matching de Matcha-TTS y un vocoder, ambos congelados durante el fine-tuning. El adaptador LoRA, de rank 16 y alpha 32, se aplica a las proyecciones de atención y feed-forward del LM de voz (`q/k/v/o/gate/up/down`). Además del adaptador estándar, el repo incluye pesos entrenados para la cabeza de decodificación del habla (`llm_decoder.weight`) y once embeddings de etiquetas de estilo (`tag_weight`), que permiten inyectar emociones mediante etiquetas como `[happy]`.

El entrenamiento se realizó sobre tres fuentes de audio ucraniano: `Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces, 8.000 clips emocionales, 8,06 horas), `Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sintéticas, 14.880 clips emocionales, 26,75 horas; el pool emocional usó 12.158 clips y 23,10 horas) y lecturas de estudio de las voces Lada, Mykyta, Oleksa y Tetiana de `Yehor/opentts-uk` (17.870 clips únicos, 18,38 horas). En total, 28 voces, 39.868 clips y 51,43 horas: 19.934 clips emocionales (30,78 horas) y 19.934 clips de estudio (20,65 horas). No se documentan cantidades de tokens ni uso de RLHF/DPO.

## Capacidades

- Síntesis de voz en ucraniano con una referencia corta del hablante (clonación de voz con consentimiento).
- Control emocional mediante once etiquetas de estilo: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering` y `shouting`.
- Varias etiquetas pueden coexistir en una misma petición, permitiendo cambiar de emoción durante la locución.
- Ejecución local en Apple Silicon mediante la librería MLX, sin cloud ni latencia de red.
- Soporte de marcas de acento ucraniano (U+0301) para mejorar la pronunciación.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- **Audiolibros y narración en ucraniano**: el modelo puede generar fonemas con control de emoción y ritmo usando lecturas de estudio de las voces incluidas, adecuado para contenido largo donde se necesita consistencia de timbre y cambio de emoción por escenas.
- **Locuciones para vídeo y podcasts**: insertar etiquetas como `[excited]` o `[calm]` en el guion permite variar el tono sin reentrenar ni cambiar de hablante, útil para creadores que trabajan en local con Apple Silicon.
- **Asistentes de voz locales en macOS/iOS**: al ejecutarse con MLX sobre chips Apple, puede integrarse en apps que necesitan privacidad total, sin enviar texto ni audio a servicios remotos.
- **Accesibilidad y lectura de pantalla**: sustituir voces genéricas por una voz ucraniana natural con matices emocionales para usuarios con discapacidad visual o dislexia.
- **Juegos y personajes interactivos**: las once etiquetas de emoción y el cambio de emoción dentro de una misma línea permiten dar vida a NPCs con respuestas habladas dinámicas.
- **Prototipado de interfaces de voz en ucraniano**: evaluar flujos de conversación con voces propias o con permiso antes de invertir en producción, usando la referencia de hablante y las etiquetas de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria**: al tratarse de un modelo base de 0,5B en fp16 más un adaptador LoRA de 0,1 GB, el consumo de memoria unificada estimado es de aproximadamente 1-2 GB en Apple Silicon; no se han publicado mediciones oficiales.
- **GPU recomendadas**: Apple Silicon con soporte MLX (series M1, M2, M3 y M4). No se documenta soporte CUDA.
- **Consumer GPU**: cabe en cualquier Mac con Apple Silicon; no hay información sobre GPUs NVIDIA o AMD.
- **Despliegue**: librería MLX; el repo incluye también la versión fusionada `knyshukvova/Solod-TTS-CosyVoice3-UK-mlx` con ejemplos de escucha. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Ejecucion local | Emocion |
|---|---|---|---|---|---|---|
| Solod-TTS-CosyVoice3-UK-mlx-lora | Base 0,5B + LoRA | No disponible | Ucraniano | Apache-2.0 | Apple Silicon (MLX) | 11 etiquetas |
| Fun-CosyVoice3-0.5B-2512 (base) | 0,5B | No disponible | Multilingue (no documentado aqui) | Apache-2.0 | Si (MLX, otras) | No documentado |
| Alternativas TTS ucraniano open source | No disponible | No disponible | Ucraniano | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificables en la información proporcionada; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- **Riesgo ético de clonación**: no se debe clonar la voz de otra persona sin consentimiento, ni suplantar a personas reales, ni generar fraudes, acoso o grabaciones ilícitas.
- **Calidad con referencia pobre**: una referencia corta o con ruido debilita la identidad del hablante.
- **Pronunciación**: nombres raros o acentos no marcados pueden leerse mal; se recomienda mantener las marcas de acento ucraniano (U+0301).
- **Fase beta**: es una Beta 2 de un proyecto de autor único; la estabilidad y la cobertura pueden ser limitadas.
- **Idioma único**: solo ucraniano; no se documenta soporte multilingüe.
- **Restricciones de licencia**: adaptador y modelo base bajo Apache-2.0, lo que permite uso comercial; el runtime CosyVoice usa Matcha-TTS (MIT). Se deben respetar las atribuciones del NOTICE.
- **Clips de demostración**: los clips del repo fusionado son voz sintética generada por este fine-tune, no grabaciones reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx-lora
- Versión fusionada con ejemplos de escucha: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Conversión MLX base: https://huggingface.co/mlx-community/Fun-CosyVoice3-0.5B-2512-fp16
- Dataset emocional (4 voces): https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset emocional (24 voces sintéticas): https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset de voces de estudio: https://huggingface.co/datasets/Yehor/opentts-uk
