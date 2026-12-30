# knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK

## Resumen

Solod-TTS-Chatterbox-Multilingual-UK es un ajuste fino (fine-tune) del modelo Chatterbox Multilingual v3 de Resemble AI, desarrollado por Volodymyr Knyshuk (usuario knyshukvova) para síntesis de voz en ucraniano con clonación de voz y control emocional mediante etiquetas de estilo. Se trata de la versión Beta 1 de la línea Solod-TTS, pensada para ejecutarse localmente en Windows y Linux sin depender de APIs en la nube.

El modelo resuelve la necesidad de TTS ucraniano de calidad con emociones controlables: incorpora once etiquetas de estilo (neutral, happy, sad, angry, fearful, surprised, calm, excited, sarcastic, whispering y shouting) que pueden combinarse dentro de una misma petición para cambiar la emoción a lo largo de una frase. Requiere un clip de referencia corto para la clonación de voz y se apoya en el runtime oficial de Chatterbox.

El repositorio ocupa 3,2 GB y contiene pesos en formato safetensors (`t3_mtl23ls_v3.safetensors` con LoRA fusionado y tabla de texto ampliada a 2466 filas), junto con tokenizadores modificados. La licencia es Apache-2.0 para el trabajo derivado, mientras que los pesos base de Chatterbox permanecen bajo MIT. El proyecto tiene una adopción muy incipiente (18 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox Multilingual v3 (T3 + voice encoder + S3Gen), fine-tune con LoRA fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors; existen variantes MLX y PEFT LoRA) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache-2.0 (work derivado); pesos base Chatterbox bajo MIT |
| Formato de pesos | safetensors (`t3_mtl23ls_v3.safetensors`), tokenizer.json, `grapheme_mtl_merged_expanded_v1.json` |

## Arquitectura y entrenamiento

El modelo parte de Chatterbox Multilingual v3 de Resemble AI. El componente principal es el módulo T3, que en este fine-tune incorpora actualizaciones LoRA fusionadas en `t3_mtl23ls_v3.safetensors` y una tabla de texto ampliada de 2466 filas (frente a las 2454 del modelo base) para acomodar el token de idioma `[uk]` y las once etiquetas de estilo. El voice encoder y S3Gen se mantienen en los pesos originales de ResembleAI. La carga requiere ampliar `T3Config` antes de `from_local` y forzar que el tokenizador no convierta a minúsculas, preservando las mayúsculas ucranianas y las marcas de acento (U+0301).

El entrenamiento empleó tres fuentes de audio en ucraniano, con un total de 28 voces, 39 868 clips y 51,43 horas: `Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces: Lada, Mykyta, Oleksa y Tetiana; 8000 clips emocionales; 8,06 horas), `Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sintéticas; 14 880 clips; 26,75 horas, de las que 12 158 clips / 23,10 horas entraron en el pool emocional) y las lecturas de estudio de las cuatro voces citadas procedentes de `Yehor/opentts-uk` (17 870 clips únicos; 18,38 horas). La lista final de entrenamiento quedó equilibrada: 19 934 clips emocionales (30,78 horas) y 19 934 clips de estudio (20,65 horas). No se especifica el uso de RLHF o DPO en la información disponibles.

## Capacidades

- Generación de voz (text-to-speech) en ucraniano con timbre natural y soporte de clonación mediante un clip de referencia (`audio_prompt_path`).
- Control emocional mediante etiquetas de estilo: neutral, happy, sad, angry, fearful, surprised, calm, excited, sarcastic, whispering y shouting; pueden combinarse varias etiquetas en una misma petición para transiciones emocionales dentro de una línea.
- Ejecución completamente local sin llamadas a APIs externas ni envío de datos fuera del dispositivo.
- Compatible con Windows y Linux a través del runtime oficial de Chatterbox.
- Disponibilidad en otros formatos: MLX fusionado (para Apple Silicon), MLX LoRA y PEFT LoRA.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales distintas de TTS.

## Casos de uso

- **Audiolibros y narración local en ucraniano**: el modelo permite generar capítulos completos usando etiquetas de estilo para marcar la emoción del diálogo y un clip de referencia con una voz autorizada, todo ejecutado en la máquina del usuario sin costes por token.
- **Doblaje de contenido multimedia en ucraniano**: con clonación de voz y once estilos emocionales, se puede adaptar un guion doblado manteniendo coherencia de timbre y variar la intención entre escenas.
- **Asistentes por voz en producción sin conectividad**: la inferencia local y la ausencia de latencia de red hacen que el modelo sea adecuado para sistemas embebidos o entornos con requisitos estrictos de privacidad, donde ningún dato debe salir del dispositivo.
- **Locuciones para accesibilidad**: lectura de notificaciones, mensajes o documentos en ucraniano con entonación emocional configurable, útil en aplicaciones de lectura para personas con discapacidad visual.
- **Generación de prototipos de voz para desarrollo de productos**: gracias a las variantes LoRA y MLX, el modelo se puede integrar en pipelines de CI/CD para probar voces y estilos antes de comprometer una voz de producción.
- **Investigación sobre TTS emocional en lenguas de bajos recursos**: el repositorio publica datasets de entrenamiento y pesos, lo que facilita la reproducibilidad de experimentos con etiquetas emocionales en ucraniano.
- **Locuciones para videojuegos o audios interactivos**: la capacidad de cambiar la emoción a mitad de línea permite generar respuestas dinámicas para personajes no jugadores sin grabar sesiones de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repositorio ocupa 3,2 GB en disco y los pesos son safetensors; no se detallan requisitos de VRAM en la model card, pero el tamaño de los pesos sugiere que cabe cómodamente en GPUs de consumo con 8-12 GB, aunque la cifra exacta no está confirmada.
- **GPU recomendadas**: no disponible.
- **Compatibilidad con GPU de consumo**: no confirmada en la información disponible; la documentación indica ejecución en CUDA si está disponible y CPU en su defecto.
- **Opciones de despliegue**: runtime oficial de Chatterbox (Python, con `torch` y `torchaudio`), variantes MLX fusionadas para Apple Silicon (`Solod-TTS-Chatterbox-Multilingual-UK-mlx`), variantes LoRA PEFT y MLX LoRA.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solod-TTS-Chatterbox-Multilingual-UK | Ucraniano | no disponible | no aplica | Apache-2.0 (base MIT) | Hugging Face (Beta 1, 18 descargas) |
| ResembleAI/chatterbox (Multilingual v3) | Multilingüe | no disponible | no aplica | MIT | Hugging Face oficial |
| Alternativas TTS ucranianas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- **Consentimiento para clonación**: no se debe clonar la voz de otra persona sin su consentimiento ni usar el modelo para suplantar a personas reales o generar discurso que engañe sobre la identidad del hablante.
- **Usos prohibidos**: fraude, acoso o cualquier uso ilegal de la grabación sintética.
- **Calidad de la referencia**: un clip de referencia corto o ruidoso degrada la identidad del hablante en la salida.
- **Pronunciación y acentos**: nombres raros y acentos no marcados pueden pronunciarse mal; se recomienda conservar las marcas de acento ucraniano (U+0301).
- **Compatibilidad del tokenizador**: el modelo requiere ampliar `T3Config` a 2466 filas y desactivar el lowercase del tokenizador; el runtime estándar de Chatterbox no lo aplica por defecto, lo que puede causar errores si no se ajusta.
- **Licencia**: el trabajo derivado es Apache-2.0, pero los pesos base de Chatterbox son MIT (Copyright 2025 Resemble AI); es necesario cumplir ambas licencias.
- **Madurez**: se trata de Beta 1, con 18 descargas y 0 likes, sin benchmarks publicados ni comunidad de usuarios significativa.
- **Riesgo de alucinación en TTS**: como en todo modelo generativo de voz, puede producir artefactos, prosodia incorrecta o voces no reconocibles en entradas fuera de distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK
- Variante MLX fusionada: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx
- Variante MLX LoRA: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora
- Variante PEFT LoRA: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-lora
- Dataset `Solod-TTS-UK-OpenTTS-Voices-Emotions`: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset `Solod-TTS-UK-Synthetic-Voices-Emotions`: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset `Yehor/opentts-uk`: https://huggingface.co/datasets/Yehor/opentts-uk
- Modelo base `ResembleAI/chatterbox`: https://huggingface.co/ResembleAI/chatterbox
