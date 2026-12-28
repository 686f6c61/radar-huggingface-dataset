# ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF

## Resumen
Repositorio de pesos cuantizados en formato GGUF del modelo Qwen3-TTS-12Hz-1.7B-VoiceDesign, un modelo de síntesis de voz (text-to-speech) desarrollado por el equipo Qwen (Alibaba) y cuantizado por el usuario ggufvault. El modelo base está orientado a la generación de voz a partir de texto, con capacidades de diseño de voz ("VoiceDesign") y una frecuencia de operación de 12 Hz, lo que indica la tasa de generación de tokens de audio del códec asociado. El repositorio ofrece cuatro niveles de cuantización estática K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) generados con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

El modelo base cuenta con aproximadamente 1,73 mil millones de parámetros (los metadatos del Hub reportan 1.733.157.888; la model card cita 1,92B), y la arquitectura declarada es `Qwen3TTSForConditionalGeneration` con tipo `qwen3_tts`. La licencia Apache-2.0 permite uso comercial y modificación sin restricciones relevantes. El repositorio tiene 5,9 GB de tamaño total y registra 1.836 descargas desde su creación el 14 de diciembre de 2026.

La relevancia actual reside en que permite ejecutar un modelo de TTS multilingüe de calidad en hardware de consumo mediante cuantización GGUF, sin depender de servicios en la nube ni de GPU de centros de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts) |
| Parámetros totales | 1.733.157.888 (metadatos Hub); 1,92B según la model card |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estático vía llama.cpp) |
| Idiomas soportados | multilingüe (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base utiliza la arquitectura `Qwen3TTSForConditionalGeneration`, una variante de la familia Qwen3 adaptada a síntesis de voz ("qwen3_tts"), con 1,73 mil millones de parámetros. El sufijo "12Hz" indica la tasa de generación de tokens de audio del códec, un enfoque propio de los modelos TTS modernos basados en transformers que discretizan el audio en tokens y lo generan autoregresivamente. La variante "VoiceDesign" sugiere capacidad para diseñar o controlar características de la voz (timbre, estilo, identidad) a partir de la descripción o el prompt.

No se dispone de información detallada sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas. La model card del repositorio es una ficha de cuantización generada por ggufvault y no incluye datos de entrenamiento. El proceso de cuantización emplea K-Quant estático de llama.cpp con los cuatro niveles indicados, y la conversión se realizó desde el modelo original `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign`.

## Capacidades
- Síntesis de voz (text-to-speech) con diseño de voz ("VoiceDesign").
- Generación de audio a partir de texto mediante tokens discretos a 12 Hz.
- Capacidad multilingüe (el repositorio está etiquetado como `multilingual`; no se detallan los idiomas concretos).
- Formato de prompt ChatML con tokens de parada `<|im_start|>` y `<|im_end|>`.
- Soporte declarado de tool calling / function calling mediante la plantilla de prompt con `<tools>` y `<tool_call>` en el README del repositorio.
- Compatible con endpoints de la API de OpenAI a través de llama-server.
- Modo thinking: no disponible.
- Capacidades de visión o audio de entrada: no disponible.

## Casos de uso
- Generación de audiolibros o narraciones: el modelo puede convertir textos largos en voz sintetizada por lotes en local, evitando costes de API y manteniendo los datos dentro de la infraestructura del usuario gracias a los formatos GGUF de 1,20 a 1,85 GB.
- Asistentes de voz embebidos en aplicaciones de escritorio: integrable mediante Ollama o llama.cpp en aplicaciones de escritorio que requieran TTS local sin conexión, con latencia y consumo de RAM de entre 1,8 y 2,5 GB.
- Accesibilidad y lectores de pantalla: generación de voz natural para interfaces de accesibilidad en sistemas operativos o navegadores, ejecutable en GPU de consumo.
- Diseño de voces personalizadas: la variante VoiceDesign permite experimentar con identidades vocales descriptivas para proyectos de audio, videojuegos o prototipos de locución.
- Prototipado de agentes conversacionales: combinado con un LLM que siga el formato ChatML y tool calling, se puede construir un pipeline de diálogo con respuesta hablada en local.
- Generación de avisos y notificaciones habladas: integración en sistemas de alarma, domótica o atención telefónica automatizada para mensajes predefinidos o dinámicos.
- Educación y aprendizaje de idiomas: producción de audio de práctica con voces variadas, aprovechando la capacidad multilingüe del modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Q4_K_M (1,20 GB): requiere ~1,8 GB de RAM/VRAM; la opción más ligera y popular.
- Q5_K_M (1,35 GB): requiere ~2,0 GB de RAM/VRAM.
- Q6_K (1,51 GB): requiere ~2,1 GB de RAM/VRAM.
- Q8_0 (1,85 GB): requiere ~2,5 GB de RAM/VRAM; máxima calidad GGUF.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM (RTX 3060, RTX 4060, GTX 1660 y superiores); también funciona en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Parámetros de muestreo recomendados en la model card: temperature 0,9, top_p 1,0, top_k 50, repetition_penalty 1,05; uso de `-ngl 99 -fa auto` y `-c 8192` en los ejemplos de llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización GGUF | Licencia | Disponibilidad local |
|---|---|---|---|---|---|
| ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF | 1,73B | no disponible | Sí (Q4_K_M a Q8_0) | Apache-2.0 | Sí (Ollama, llama.cpp, LM Studio) |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1,73B | no disponible | No (pesos originales) | Apache-2.0 | Requiere transformers |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos cerrados o de código abierto de la misma categoría (por ejemplo, Coqui XTTS, Kokoro o Bark) no puede elaborarse con los datos disponibles, ya que la información proporcionada no incluye sus especificaciones.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos de voz, género, acento o idioma.
- Riesgo de alucinación: no documentado para TTS; la generación de audio puede degradarse en textos muy largos o con caracteres no latinos si el modelo base no los cubre.
- Limitaciones de contexto e idioma: la lista concreta de idiomas y la longitud máxima de texto no están documentadas. El pipeline declarado es `text-generation`, lo que puede generar confusión en herramientas que asuman un modelo de chat estándar; las etiquetas `text-to-speech` y `audio` son las relevantes para su uso real.
- Discrepancia en el recuento de parámetros: los metadatos del Hub reportan 1.733.157.888 parámetros y la model card cita 1,92B; conviene verificar la cifra exacta antes de fijar presupuestos de memoria.
- El repositorio está cuantizado por un tercero (ggufvault) y no es una publicación oficial de Alibaba/Qwen; la calidad de la cuantización debe validarse contra el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe cumplir las condiciones de atribución de la licencia original del modelo base.
- En producción, evaluar la calidad del audio tras cuantización Q4_K_M frente a Q8_0, ya que las pérdidas de calidad son más sensibles en modelos TTS que en modelos de texto.
- La model card mostrada está orientada a un modelo de chat (menciona "razonamiento y código" en las notas de cuantización), lo que sugiere una ficha genérica reutilizada; las capacidades reales de TTS deben contrastarse con la documentación oficial del modelo base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q4_K_M.gguf
