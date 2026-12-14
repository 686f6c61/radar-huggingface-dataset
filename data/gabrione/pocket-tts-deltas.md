# gabrione/pocket-tts-deltas

## Resumen

Pocket TTS deltas es un repositorio de deltas de pesos (weight deltas) para Pocket TTS, el modelo de síntesis de voz (text-to-speech) de Kyutai. Lo publica el usuario gabrione como complemento del proyecto mynah-s2s, un pipeline de speech-to-speech, y contiene los paquetes de idioma que extienden el modelo base en inglés a otros idiomas mediante diferencias de pesos de pequeño tamaño en lugar de checkpoints completos.

El repositorio no es un modelo autónomo: es una colección de deltas que se aplican sobre un backbone transformer en inglés disponible en dos familias de profundidad, 24 capas y 6 capas. Cada delta se ofrece en tres precisiones (int4, int8 y bf16) y está pensado para que el usuario reconstruya los pesos del transformer del idioma objetivo sumando el delta al modelo base. El códec Mimi y el encoder de clonación de voz no se incluyen y deben obtenerse del checkpoint original de Kyutai, que está sujeto a aceptación de sus términos.

El interés del repositorio radica en su enfoque de distribución: en lugar de publicar un checkpoint completo por idioma (cientos de MB), se publican deltas de entre 67 MB y 632 MB según familia y precisión, con un error relativo de reconstrucción del backbone documentado explícitamente. Esto facilita el despliegue multilingüe de TTS en entornos con recursos limitados y permite auditar la fidelidad de cada delta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familias de 24 capas y 6 capas) sobre códec Mimi; deltas de pesos respecto a un backbone en inglés |
| Parámetros totales | no disponible (solo se documenta el tamaño en disco por delta) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4, int8, bf16 |
| Idiomas soportados | en (base), it, fr, cs, de, es, et (parcial en la información disponible) |
| Licencia | other / per-package; los deltas derivados de Kyutai son CC-BY-4.0, el código del códec Mimi depende de los términos de Kyutai |
| Formato de pesos | no disponible explícitamente (deltas de pesos; el repo ocupa 14,7 GB) |

## Arquitectura y entrenamiento

Pocket TTS es un sistema de síntesis de voz de Kyutai construido sobre un transformer (talker) que genera representaciones acústicas que después decodifica el códec neuronal Mimi. Este repositorio distribuye únicamente los pesos del transformer como deltas respecto a un modelo base en inglés, en dos variantes de profundidad: 24 capas (base de 660,4 MB en bf16) y 6 capas (base de 179,2 MB en bf16). El códec Mimi y el encoder de clonación de voz no forman parte del repositorio y se toman del checkpoint `kyutai/pocket-tts`.

Cada delta se publica en int4, int8 y bf16, y la model card documenta el error relativo de reconstrucción del backbone (`backbone_rel_err`). Este error es muy bajo en bf16 (en torno a 0,0013–0,0021), bajo en int8 (aproximadamente 0,006–0,008) y notablemente mayor en int4 (aproximadamente 0,10–0,15), lo que permite elegir la precisión en función del compromiso entre tamaño y fidelidad. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe mediante deltas de idioma sobre un backbone inglés.
- Idiomas cubiertos en la información disponible: inglés (base), italiano, francés, checo, alemán, español y estonio (este último parcialmente documentado).
- Tres niveles de precisión por delta (int4, int8, bf16) para ajustar tamaño y fidelidad.
- Integración con el pipeline mynah-s2s en el perfil hybrid-multi, como talker por defecto.
- Alternativa de entrada por fonemas para 14 idiomas mediante el repositorio complementario pocket-tts-phonemes-multilang.
- Clonación de voz disponible a través del encoder de Kyutai (no incluido en este repositorio).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes, al tratarse de un modelo de voz.

## Casos de uso

- Asistentes de voz en castellano: aplicar el delta `es` sobre el backbone de 24 capas en bf16 (632,3 MB, error relativo 0,00134) para obtener una voz sintética en español con alta fidelidad dentro de un pipeline de speech-to-speech.
- Despliegue en dispositivos con poca memoria: usar el delta `es` de 6 capas en int4 (67,1 MB) cuando el espacio es crítico, asumiendo un error relativo de reconstrucción de 0,12795.
- Sistemas de atención al cliente multilingües: combinar varios deltas de idioma sobre un mismo backbone para atender consultas en italiano, francés, alemán o español sin duplicar el modelo base.
- Integración en mynah-s2s: configurar `make hybrid-multi-setup && make hybrid-multi` para usar estos deltas como talker por defecto en un pipeline de conversación por voz.
- Prototipado de voces para aplicaciones de lectura o accesibilidad: emplear la familia de 6 capas en int8 (104,8 MB, error relativo en torno a 0,0073) para iterar rápidamente con un coste de almacenamiento reducido.
- Investigación en compresión de modelos de voz: estudiar el impacto del error relativo de reconstrucción (de 0,0013 en bf16 a 0,15 en int4) sobre la calidad percibida de la síntesis.
- Localización de contenidos: generar audio en checo o estonio usando los deltas correspondientes, con la salvedad de que el checo solo está disponible en la familia de 6 capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta el error relativo de reconstrucción del backbone (`backbone_rel_err`) por delta y precisión, que se recoge en la tabla siguiente a modo de indicador de fidelidad de los pesos, no de calidad de síntesis.

| Idioma | Familia | Precisión | Tamaño | backbone_rel_err |
|---|---|---|---|---|
| en | 24l | base | 660,4 MB | 0,0 |
| en | 6l | base | 179,2 MB | 0,0 |
| es | 24l | int4 | 184,1 MB | 0,10394 |
| es | 24l | int8 | 335,0 MB | 0,00597 |
| es | 24l | bf16 | 632,3 MB | 0,00134 |
| es | 6l | int4 | 67,1 MB | 0,12795 |
| es | 6l | int8 | 104,8 MB | 0,00735 |
| es | 6l | bf16 | 179,2 MB | 0,00158 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los deltas más pequeños (67,1 MB en int4, familia de 6 capas) permiten inferencia en entornos con muy poca memoria, mientras que los deltas bf16 de 24 capas (632,3 MB) requieren más espacio, además del códec Mimi y el encoder de voz.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente sí para las variantes de 6 capas en int4 e int8, dado su reducido tamaño, aunque no se confirma en la documentación.
- Opciones de despliegue: librería `pocket-tts`; integración con el pipeline mynah-s2s. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS deltas (este repo) | Deltas sobre backbone TTS | en, it, fr, cs, de, es, et | int4, int8, bf16 | other / per-package (deltas CC-BY-4.0) | Hugging Face |
| kyutai/pocket-tts | Checkpoint TTS completo de Kyutai | no disponible | no disponible | gated, términos de Kyutai | Hugging Face (gated) |
| pocket-tts-phonemes-multilang | Modelo TTS con entrada por fonemas | 14 idiomas | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de síntesis con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: requiere el backbone base en inglés y el códec Mimi de Kyutai para funcionar.
- El códec Mimi y el encoder de clonación de voz están sujetos a los términos de Kyutai y su checkpoint está restringido (gated).
- La licencia es `other` con esquema per-package; es necesario revisar `LICENSE.md` antes de un uso comercial.
- La cuantización int4 introduce un error relativo de reconstrucción alto (en torno a 0,10–0,15), lo que puede degradar la calidad de la síntesis.
- El checo solo está disponible en la familia de 6 capas; el estonio aparece parcialmente documentado en la información disponible.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto o idioma más allá de las indicadas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se han publicado benchmarks de calidad de voz (MOS u otros) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gabrione/pocket-tts-deltas
- Modelo base de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Checkpoint sin clonación de voz: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Modelo alternativo por fonemas: https://huggingface.co/gabrione/pocket-tts-phonemes-multilang
- Modelo checo: https://huggingface.co/vvolhejn/pocket-tts-czech
- Proyecto mynah-s2s: https://github.com/mynah-org/mynah-s2s
