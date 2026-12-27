# knyshukvova/Solod-TTS-CosyVoice3-UK-mlx

## Resumen

Solod-TTS-CosyVoice3-UK-mlx es un modelo de síntesis de voz (text-to-speech) en ucraniano, desarrollado por Volodymyr Knyshuk (usuario knyshukvova), publicado como Beta 1 de la línea Solod-TTS. Es un ajuste fino (fine-tune) del modelo Fun-CosyVoice3-0.5B-2512 en su conversión a MLX, con los adaptadores LoRA y la cabeza de síntesis ya fusionados en los pesos, de modo que se carga como un snapshot MLX convencional. El objetivo es generar voz ucraniana local con etiquetas de emoción y clonación de voz a partir de una referencia corta, sin APIs en la nube ni envío de datos fuera del dispositivo.

La relevancia práctica del modelo está en ejecutarse sobre hardware de Apple Silicon mediante la librería MLX, con un peso de 866.101.917 parámetros en el Hub y un tamaño de repositorio de 1,8 GB. Soporta once estilos emocionales (`neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering`, `shouting`) y clonación con una referencia de unos 3 segundos. La licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CosyVoice3 (modelo base Fun-CosyVoice3-0.5B-2512), ajustado mediante LoRA con fusión de adaptadores y cabeza de habla; no se detalla la arquitectura interna en la información disponible |
| Parámetros totales | 866.101.917 (metadatos del Hub) |
| Parámetros activos | no aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos MLX en fp16 (base MLX fp16); no se listan otros formatos |
| Idiomas soportados | ucraniano (uk); las referencias de demostración incluyen clips de Voice Design en inglés y español, pero la salida hablada es ucraniana |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX con safetensors (repositorio de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base MLX `mlx-community/Fun-CosyVoice3-0.5B-2512-fp16`, que a su vez deriva de FunAudioLLM/Fun-CosyVoice3-0.5B-2512. El ajuste se realizó con adaptadores LoRA y una cabeza de habla que ya aparecen fusionados en los pesos publicados; el pipeline declarado es text-to-speech y la librería de ejecución es MLX.

Los datos de entrenamiento proceden de tres fuentes ucranianas: `knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces: Lada, Mykyta, Oleksa y Tetiana; 8.000 clips emocionales; 8,06 horas), `knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sintéticas; 14.880 clips emocionales; 26,75 horas, de las que el pool emocional usó 12.158 clips y 23,10 horas) y lecturas de estudio de Lada, Mykyta, Oleksa y Tetiana de `Yehor/opentts-uk` (17.870 clips únicos; 18,38 horas). En total, la mezcla comprende 28 voces y una lista de entrenamiento de 39.868 clips y 51,43 horas (19.934 clips emocionales, 30,78 horas, y 19.934 clips de estudio, 20,65 horas). No se han publicado en la información disponible datos sobre el proceso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa.

## Capacidades

- Síntesis de voz en ucraniano a partir de texto, con control de estilo emocional entre once opciones.
- Clonación de voz con una referencia corta: según la model card, unos 3 segundos bastan.
- Control emocional mediante texto de instrucción (`instruct_text`) con la etiqueta `<|endofprompt|>`.
- Soporte de marcas de estrés ucranianas (U+0301) para mejorar la pronunciación de nombres raros y estrés no marcado.
- Ejecución local en Apple Silicon mediante `mlx_audio.tts.generate.generate_audio`.
- Voz de salida ucraniana independientemente del idioma de la referencia (las demos incluyen referencias en inglés y español).
- No se documenta soporte de tool calling, agentes ni capacidades de visión o audio de entrada más allá de la referencia de voz.

## Casos de uso

- Locución y audiolibros en ucraniano con cambios de emoción: el modelo permite alternar estilos (`neutral`, `happy`, `sad`, `calm`, `whispering`, etc.) por segmento, útil para narrativa con diálogo dramático.
- Asistentes de voz locales en macOS: al ejecutarse sobre Apple Silicon vía MLX, puede integrarse en aplicaciones de escritorio sin enviar texto ni audio a la nube.
- Sistemas de accesibilidad: lectura en voz alta de contenidos en ucraniano en dispositivos del usuario, con control de ritmo emocional para contenido informativo o de alerta.
- Prototipos de doblaje y locución para vídeo: clonación con referencias de 3 segundos permite generar pistas de voz consistentes para múltiples personajes usando 28 voces de la mezcla de entrenamiento.
- Pruebas de interfaz de voz en aplicaciones ucranianas: generación de clips de demostración con distintos estilos sin depender de servicios de TTS en la nube.
- Investigación en fonética ucraniana y emoción: el modelo y sus datasets (51,43 horas, 39.868 clips) sirven para estudiar prosodia y modelado emocional en ucraniano.
- Generación de contenido educativo o de entretenimiento con marcas de estrés explícitas para nombres propios y términos técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 1,8 GB en fp16 con 866.101.917 parámetros; se requiere memoria unificada de Apple Silicon suficiente para el modelo más los buffers de inferencia (cifra exacta no disponible).
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M); no se documentan GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon (Mac con chip M); no aplica a RTX 4090 u otras GPU de consumo por el backend MLX.
- Opciones de despliegue: librería MLX y `mlx_audio.tts.generate.generate_audio`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solod-TTS-CosyVoice3-UK-mlx | 866.101.917 | no disponible | ucraniano | Apache-2.0 | Hugging Face, MLX |
| Fun-CosyVoice3-0.5B-2512 (base) | 0,5B (según nombre) | no disponible | multilingüe (según base) | Apache-2.0 | FunAudioLLM / mlx-community |
| Otros TTS ucranianos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base; no se han identificado alternativas ucranianas concretas con datos en esta ficha.

## Limitaciones y advertencias

- No clonar la voz de otra persona sin consentimiento; no usar el modelo para suplantar a personas reales ni para discursos que engañen sobre quién habla.
- Prohibido su uso para fraude, acoso o grabaciones ilícitas.
- Una referencia corta o con ruido puede debilitar la identidad del hablante.
- Los nombres raros y el estrés no marcado pueden pronunciarse mal; se recomienda mantener las marcas de estrés ucranianas (U+0301).
- La salida está orientada exclusivamente al ucraniano; las referencias en inglés o español (Oliver, Emily, Martina, Hugo) se usan solo como Voice Design y producen voz ucraniana.
- Es una versión Beta 1; el autor no documenta benchmarks ni métricas de calidad objetivas.
- Los clips de demostración de las tarjetas MLX fusionadas son voz sintética generada por este fine-tune, no grabaciones reales.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse el `LICENSE` y el `NOTICE` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx
- Modelo base MLX: https://huggingface.co/mlx-community/Fun-CosyVoice3-0.5B-2512-fp16
- Modelo base original: FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Dataset emocional OpenTTS: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset emocional sintético: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset de voces de estudio: https://huggingface.co/datasets/Yehor/opentts-uk
