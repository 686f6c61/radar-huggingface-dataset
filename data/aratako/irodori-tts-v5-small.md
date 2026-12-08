# Aratako/Irodori-TTS-v5-Small

## Resumen

Irodori-TTS-v5-Small es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por Aratako, publicado en Hugging Face bajo licencia MIT. Se trata de la versión Small de la quinta iteración de la familia Irodori-TTS, con aproximadamente 1.190 millones de parámetros (1.187.037.745 según los pesos en safetensors) y un tamaño de repositorio de 4,8 GB. El modelo parte de Aratako/Irodori-TTS-v4.1-Small como base y supone una reescritura profunda de la arquitectura, los datos de entrenamiento y la interfaz de control respecto a esa versión.

El modelo resuelve el problema de la generación de voz expresiva y controlable en japonés a partir de múltiples condiciones simultáneas: texto con etiquetas, audio de referencia, una caption de voz (quién habla), una caption de estilo (cómo se habla) y audio precedente para continuación. Esto permite clonación de voz zero-shot, diseño de voz sin referencia, control de estilo por descripción textual y continuación de una grabación existente, todo con un único modelo.

La relevancia actual radica en su enfoque de control fino mediante etiquetas libres y etiquetas con ámbito insertadas en el propio texto, junto con escalas de guía independientes para voz, estilo y etiquetas. Emplea una arquitectura Rectified Flow Diffusion Transformer (RF-DiT) sobre latentes continuos de un códec DACVAE japonés de 32 dimensiones, lo que permite reconstrucción de forma de onda a 48 kHz y generaciones de hasta 60 segundos por pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified Flow Diffusion Transformer (RF-DiT) con codificadores ModernBERT, sobre latentes DACVAE |
| Parametros totales | 1.187.037.745 (aprox. 1,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; generacion de hasta 60 segundos de audio por pasada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (las captions de voz y estilo admiten japones e ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se compone de seis bloques principales. Un codificador de texto basado en un backbone Japanese ModernBERT afinado, seguido de un proyector aprendido, donde las etiquetas con ámbito se incorporan como tokens de control añadidos al vocabulario. Un codificador de captions es un segundo backbone ModernBERT con pesos propios; las captions de voz y de estilo se codifican por separado con proyectores distintos, de modo que cada una puede descartarse o guiarse de forma independiente. Un codificador de referencia de hablante procesa los latentes de audio de referencia parcheados para condicionar la identidad del hablante, admitiendo hasta 120 segundos de audio de referencia combinado. Un codificador de prefijo codifica los latentes del audio precedente para la continuación, en el mismo eje temporal que el audio generado.

El núcleo generativo es un Diffusion Transformer con bloques de atención conjunta que atienden a los fotogramas objetivo y a las cinco condiciones simultáneamente, con Low-Rank AdaLN, half-RoPE y MLP SwiGLU. Un predictor de duración estima la longitud de salida como suma de duraciones por token a partir del texto codificado y las condiciones de hablante, voz y estilo; una etiqueta libre cuenta como un evento y una etiqueta con ámbito modifica la tasa del texto que encierra. El audio se representa como secuencias de latentes continuos mediante el códec Aratako/Semantic-DACVAE-Japanese-32dim (32 dimensiones, 25 fotogramas por segundo), que permite reconstrucción de forma de onda a 48 kHz. El modelo integra SilentCipher de Sony para aplicar marcas de agua de audio invisibles y robustas sobre las salidas generadas. No se detalla en la información disponible el número de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Diseño de voz (voice design): genera una voz a partir de una caption libre en japonés o inglés, sin audio de referencia.
- Clonación de voz zero-shot: condiciona la generación con uno o varios clips de referencia, hasta 120 segundos combinados.
- Captions de estilo: describe emoción, ritmo y manera de la locución completa mediante texto; funciona tanto con voz diseñada como clonada.
- Control por etiquetas: etiquetas libres como `[soft breathy giggle]` o `[calm, matter-of-fact]` y etiquetas con ámbito como `<whisper>...</whisper>` insertadas en el texto, con una escala de guía propia para su intensidad.
- Continuación: dada una grabación y su transcripción, genera la locución que la sigue manteniendo la voz y las condiciones de grabación.
- Generación de hasta 60 segundos de audio por pasada; textos más largos se generan por fragmentos con continuación.
- Síntesis de voz en japonés con reconstrucción a 48 kHz.
- Marcado de agua de audio integrado mediante SilentCipher.
- No se documenta soporte de tool calling ni de razonamiento multi-paso; el modelo es específicamente de síntesis de voz.

## Casos de uso

- Doblaje y localización de contenido al japonés: dado un guion con etiquetas de estilo y emoción, el modelo genera locuciones expresivas de hasta 60 segundos por fragmento, con control fino de la entrega mediante etiquetas insertadas en el texto.
- Audiolibros y narración: la continuación permite encadenar fragmentos manteniendo la misma voz y condiciones de grabación, y las captions de estilo permiten ajustar el tono narrativo por capítulo.
- Clonación de voz para asistentes personalizados: con hasta 120 segundos de referencia se puede condicionar la identidad del hablante y, combinando con una caption de estilo, modificar la entrega sin cambiar de voz.
- Diseño de voces para personajes: la caption de voz permite generar voces nuevas sin referencia, útil en videojuegos, animación o prototipado rápido de personajes.
- Accesibilidad y lectura de textos: síntesis de contenido japonés con control de ritmo y énfasis mediante etiquetas con ámbito, por ejemplo para marcar secciones susurradas o pausas.
- Generación de contenido para redes y pódcast: fragmentos cortos con estilos como `[calm, matter-of-fact]` o sonidos no verbales como risas, integrables en pipelines de producción de audio.
- Investigación en TTS expresivo: el marcado de agua con SilentCipher y la interfaz de control por captions lo hacen adecuado para experimentos sobre control de estilo y atribución de audio generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,19B parámetros y pesos en safetensors (4,8 GB de repositorio), la inferencia en precisión completa requiere del orden de varios GB de VRAM, aunque no se confirma la cifra exacta.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; los 4,8 GB de pesos sugieren que podría caber en GPU de consumo con suficiente VRAM, pero no se dispone de datos verificados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el autor referencia un repositorio de código en GitHub y un Space de demostración en Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small | 1,19B | hasta 60 s por generacion | ja (captions ja/en) | MIT | RF-DiT con control por captions y etiquetas, clonacion y continuacion |
| Irodori-TTS-v4.1-Small | no disponible | no disponible | ja | MIT | Version base; control unico por caption y emojis en lugar de etiquetas |
| fishaudio/drama-3 | no disponible | no disponible | no disponible | no disponible | Referencia de formato de etiquetas adoptado por v5; datos no disponibles |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo está orientado al japonés; aunque las captions admiten inglés, la síntesis de voz está entrenada para japonés.
- Una petición toma la voz de una única fuente: el audio de referencia y la caption de voz no pueden combinarse. Para modificar la entrega de una voz clonada hay que usar audio de referencia junto con caption de estilo y etiquetas.
- Los emojis ya no son tokens de control en v5; deben sustituirse por etiquetas, lo que rompe la compatibilidad con flujos de trabajo de v4.
- Riesgo de alucinación y artefactos en la generación de audio, especialmente en textos largos o condiciones poco representadas; no se documentan tasas de error.
- Sesgos de hablante y estilo heredados del dataset de entrenamiento japonés; no se detalla su composición ni cobertura de acentos o dialectos.
- La generación se limita a 60 segundos por pasada; textos más largos requieren continuación por fragmentos, lo que puede introducir inconsistencias entre segmentos.
- Uso comercial permitido por la licencia MIT, pero el marcado de agua SilentCipher está integrado en las salidas y debe tenerse en cuenta en producción.
- No se documentan requisitos de atribución ni restricciones adicionales más allá de la licencia MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Repositorio de código: https://github.com/Aratako/Irodori-TTS
- Documentación de arquitectura: https://github.com/Aratako/Irodori-TTS/blob/main/docs/architecture.md
- Demo Space: https://huggingface.co/spaces/Aratako/Irodori-TTS-v5-Small-Demo
- Códec de audio: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- SilentCipher (marcado de agua): https://github.com/sony/silentcipher
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Referencia de formato de etiquetas: https://huggingface.co/fishaudio/drama-3
