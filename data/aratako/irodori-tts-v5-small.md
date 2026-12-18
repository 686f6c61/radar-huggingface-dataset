# Aratako/Irodori-TTS-v5-Small

## Resumen

Irodori-TTS-v5-Small es un modelo de síntesis de voz (text-to-speech) en japones desarrollado por Aratako, basado en una arquitectura Rectified Flow Diffusion Transformer (RF-DiT). El modelo recibe texto con etiquetas, audio de referencia, una Voice caption, una Style caption y audio precedente, lo que le permite hacer clonación de voz zero-shot, diseño de voz por texto, control de estilo y continuación de grabaciones existentes. Cuenta con aproximadamente 1.187 millones de parámetros y se distribuye bajo licencia MIT.

La versión v5 representa la mayor actualización del proyecto: se han reescrito la arquitectura, los datos de entrenamiento y la interfaz de control. Entre las novedades destacan el control por etiquetas (tags) con etiquetas libres y etiquetas con ámbito, la separación entre Voice caption y Style caption, la capacidad de continuación de audio y una duración máxima de generación de 60 segundos por pasada. El modelo está orientado exclusivamente al idioma japones y se publica con pesos en formato safetensors.

Su relevancia actual radica en que combina en un único modelo de tamaño contenido (1.19B parámetros) cuatro capacidades que habitualmente requieren sistemas separados: clonación de voz, diseño de voz sin referencia, control fino de la entrega mediante etiquetas y continuación coherente de audio. Además, integra marcado de agua invisible mediante SilentCipher.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified Flow Diffusion Transformer (RF-DiT) con codificador de texto ModernBERT japones, codificador de captions, codificador de referencia de hablante, codificador de prefijo y predictor de duración |
| Parametros totales | 1.187.037.745 (aproximadamente 1,19B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en tokens; la generación cubre hasta 60 segundos de audio por pasada y admite hasta 120 segundos de audio de referencia combinado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se compone de seis bloques principales. El codificador de texto es un backbone ModernBERT japones ajustado, seguido de un proyector aprendido, con las etiquetas con ámbito añadidas como tokens de control a su vocabulario. El codificador de captions es un segundo backbone ModernBERT ajustado con pesos propios; las captions de voz y de estilo se codifican por separado con proyectores independientes, de modo que cada una puede descartarse o guiarse de forma individual. El codificador de referencia de hablante codifica latentes de audio de referencia parcheados para condicionar la identidad del hablante, con soporte de hasta 120 segundos de audio de referencia combinado. El codificador de prefijo codifica los latentes del audio precedente para la continuación, sobre el mismo eje temporal que el audio generado.

El núcleo generativo es un Diffusion Transformer con bloques de atención conjunta que atienden a los frames objetivo y a las cinco condiciones, con Low-Rank AdaLN, half-RoPE y MLPs SwiGLU. El predictor de duración estima la longitud de salida como suma de duraciones por token a partir del texto codificado y de las condiciones de hablante, voz y estilo; una etiqueta libre cuenta como un evento y una etiqueta con ámbito modifica la tasa del texto que encierra. El audio se representa como secuencias de latentes continuos mediante el códec Aratako/Semantic-DACVAE-Japanese-32dim (32 dimensiones, 25 frames por segundo), que permite reconstrucción de forma de onda a 48 kHz.

El entrenamiento emplea flow matching sobre latentes DACVAE continuos. La model card indica que v5 se entrenó con un conjunto de datos de voz japonesa más amplio y limpio que v4.1, pero no se especifican el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la separación de condiciones con escalas de guía (guidance scale) independientes para las etiquetas, la caption de estilo y la caption de voz, junto con la integración del marcado de agua SilentCipher en las salidas generadas.

## Capacidades

- Síntesis de voz en japones de alta calidad a partir de texto.
- Diseño de voz (voice design): descripción del hablante en una Voice caption en japones o inglés, sin necesidad de audio de referencia.
- Clonación de voz zero-shot condicionada a uno o varios clips de referencia, con hasta 120 segundos de audio de referencia combinado.
- Control de estilo global mediante Style captions que describen emoción, ritmo y manera de la locución, aplicable tanto a voces diseñadas como clonadas.
- Control local por etiquetas: etiquetas libres tipo `[soft breathy giggle]` o `[calm, matter-of-fact]` para entrega y sonidos no verbales, y etiquetas con ámbito tipo `<whisper>...</whisper>` para tramos exactos.
- Escala de guía (CFG) dedicada para la fuerza de las etiquetas.
- Continuación de audio: dada una grabación y su transcripción, genera la locución que sigue en la misma voz y condiciones de grabación.
- Generación de hasta 60 segundos por pasada; textos más largos se generan por fragmentos encadenando continuaciones.
- Marcado de agua de audio invisible y robusto mediante SilentCipher.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de las referencias y el prefijo de continuación.

## Casos de uso

- Doblaje y localización de contenido al japones: el modelo permite clonar la voz de un actor o personaje con hasta 120 segundos de referencia y ajustar la entrega por escena con Style captions y etiquetas, lo que facilita mantener consistencia de voz entre tomas.
- Audiolibros y narración automatizada: con generaciones de hasta 60 segundos y continuación encadenada, se puede narrar un capítulo completo manteniendo la misma voz y condiciones de grabación entre fragmentos.
- Diseño de voces para videojuegos y personajes: la Voice caption permite crear voces nuevas sin disponer de grabaciones, y las etiquetas con ámbito permiten introducir susurros, risas o respiraciones en puntos concretos del guion.
- Asistentes de voz y atención al cliente en japones: la combinación de clonación de voz y control de estilo permite generar respuestas con un tono consistente y ajustable (calmado, cercano, formal) según el contexto de la conversación.
- Prototipado rápido de contenido de audio para marketing y redes: la generación de hasta 60 segundos por pasada cubre anuncios cortos y piezas promocionales sin necesidad de estudio de grabación.
- Accesibilidad y lectura de textos: conversión de documentos y artículos a audio en japones con control de ritmo mediante etiquetas de estilo, útil para sistemas de lectura asistida.
- Investigación en síntesis de voz: el modelo sirve como base para experimentos de flow matching, control por etiquetas y condicionamiento multi-caption, con pesos abiertos bajo MIT y código publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1,19B parámetros en precisión completa (fp32) se requerirían aproximadamente 4,8 GB solo para pesos; en fp16/bf16 alrededor de 2,4 GB, más el coste del códec DACVAE y de los codificadores ModernBERT. El tamaño del repositorio es de 4,8 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de modelo, cabría esperar ejecución en GPU consumer de gama media-alta (por ejemplo, RTX 3090 o RTX 4090) y en GPU de datacenter (A100, H100), pero el autor no publica requisitos oficiales.
- Cabe en GPU consumer: previsiblemente sí por el tamaño de parámetros, aunque no hay confirmación oficial ni cifras de VRAM medidas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El proyecto publica código en GitHub y un Demo Space en Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small | ~1,19B | Hasta 60 s por generación; hasta 120 s de referencia | Japones | MIT | Pesos safetensors en Hugging Face |
| Irodori-TTS-v4.1-Small | no disponible | no disponible | Japones | MIT (según metadatos del modelo base) | Pesos en Hugging Face |
| fishaudio/drama-3 | no disponible | no disponible | no disponible | no disponible | Referenciado por el formato de etiquetas |

La comparativa con alternativas de la misma categoría (TTS japones con clonación zero-shot y control por captions) no está disponible en la información proporcionada. El único modelo directamente comparable documentado es la versión anterior Irodori-TTS-v4.1-Small, de la que v5 hereda la licencia MIT y sobre la que introduce arquitectura renovada, datos de entrenamiento ampliados, etiquetas en lugar de emojis, separación de Voice y Style captions, continuación y generación de hasta 60 segundos.

## Limitaciones y advertencias

- El modelo solo soporta japones; no se documenta soporte multilingüe en la síntesis, aunque las Voice captions puedan escribirse en inglés.
- No se publican benchmarks objetivos ni evaluaciones comparativas, por lo que el rendimiento real frente a otros TTS no está verificado en la información disponible.
- Riesgo de alucinación y artefactos de audio: al ser un modelo generativo basado en difusión, no se documentan métricas de fidelidad ni tasas de error; conviene validar en producción.
- Restricción de uso de condiciones: una petición toma la voz de una sola fuente, por lo que no se pueden combinar audio de referencia y Voice caption simultáneamente. Para modificar la entrega de una voz clonada hay que combinar audio de referencia con Style caption y etiquetas.
- Cambio incompatible respecto a v4: los emojis ya no son tokens de control; deben usarse etiquetas. Los usuarios de v4 necesitan adaptar sus prompts.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento con datos de voz japonesa puede introducir sesgos de acento, género o estilo no evaluados.
- Restricciones de licencia: MIT permite uso comercial, pero la clonación de voz plantea riesgos de suplantación; el modelo integra marcado de agua SilentCipher para mitigarlo, aunque no se garantiza su robustez frente a todos los ataques.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Paper (arXiv): https://arxiv.org/abs/2612.20156
- Código en GitHub: https://github.com/Aratako/Irodori-TTS
- Documentación de arquitectura: https://github.com/Aratako/Irodori-TTS/blob/main/docs/architecture.md
- Demo Space: https://huggingface.co/spaces/Aratako/Irodori-TTS-v5-Small-Demo
- Códec DACVAE japones: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- SilentCipher (marcado de agua): https://github.com/sony/silentcipher
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Referencia de formato de etiquetas: https://huggingface.co/fishaudio/drama-3
