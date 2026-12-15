# mouthful/wav2vec2-large-lv60-korean-phone

## Resumen

`mouthful/wav2vec2-large-lv60-korean-phone` es un modelo de reconocimiento de fonemas (phone recognition) para coreano, desarrollado por el usuario mouthful como componente del juego de pronunciación Mouthful. Se trata de un ajuste fino del modelo base `facebook/wav2vec2-lv-60-espeak-cv-ft`, un wav2vec2-large preentrenado por Meta sobre Libri-Light y afinado en Common Voice, que el autor adapta al dominio fonético del coreano mediante unas 90 horas de audio con licencias abiertas.

El modelo resuelve la tarea de transcripción fonética automática (no ASR de texto, sino salida de tokens telefónicos estilo MFA): recibe audio en coreano y devuelve una secuencia de fonemas con convenciones específicas para el coreano (por ejemplo, distinción entre consonantes tensas `G`/`GG`/`Kh`, vocales `A`/`EO`/`EU`, y codas `k`/`t`/`p` separadas de las onsets). Es relevante porque permite evaluar la pronunciación de un hablante a nivel de sonido, algo necesario en aplicaciones de aprendizaje de idiomas, corrección de acento o juegos educativos.

Con 315 millones de parámetros y un repositorio de 1,3 GB en formato safetensors, el modelo está orientado a investigación y aplicaciones de nicho más que a despliegue masivo. Su licencia Apache-2.0 permite uso comercial, aunque el autor exige mantener los créditos y avisos de atribución al redistribuir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio); base `facebook/wav2vec2-lv-60-espeak-cv-ft` |
| Parametros totales | 315.482.795 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de wav2vec2, típicamente limitada a clips cortos; no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `facebook/wav2vec2-lv-60-espeak-cv-ft`, un wav2vec2-large con 315 millones de parámetros. La arquitectura wav2vec2 combina un extractor de características convolucional con un encoder transformer que procesa representaciones de audio auto-supervisadas; en este caso, el cabezal de salida se reentrena para predecir tokens fonéticos del coreano en lugar de caracteres o palabras.

El ajuste fino se realizó sobre aproximadamente 90 horas de audio con licencias abiertas: Zeroth-Korean (CC BY 4.0), FLEURS Korean (CC BY 4.0), Common Voice Korean (CC0) y YODAS Korean en fragmentos con subtítulos manuales (CC BY 4.0). Las etiquetas no son transcripciones ortográficas, sino transcripciones de pronunciación derivadas con las reglas de g2pK y segmentadas en el conjunto de tokens fonéticos del modelo. El autor declara que no se entrenó con corpus privados ni de solo investigación. No se indica en la información disponible si hubo fases de RLHF, DPO ni detalles sobre la composición exacta por dataset.

## Capacidades

- Reconocimiento de fonemas en coreano a partir de audio, con salida de tokens telefónicos estilo MFA.
- Distinción de consonantes tensas (`G`/`GG`/`Kh`), vocales (`A`/`EO`/`EU`) y codas (`k`/`t`/`p`) separadas de onsets.
- Evaluación de pronunciación a nivel de sonido, pensada para detectar qué fonemas ha emitido un hablante.
- Integración en aplicaciones de juego o práctica de pronunciación (caso de uso declarado por el autor).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.
- No se documenta soporte multilingüe: solo coreano.
- No se documentan modos especiales (thinking, audio adicional, etc.).

## Casos de uso

- Juegos y aplicaciones de aprendizaje de coreano: el modelo permite comprobar si el jugador ha pronunciado los fonemas objetivo, comparando la secuencia de tokens emitida con la esperada. Es adecuado porque trabaja directamente a nivel de fonema y no depende de un ASR de texto intermedio.
- Corrección de pronunciación para estudiantes de coreano: al recibir la secuencia de fonemas, la aplicación puede señalar qué sonido concreto se ha confundido (por ejemplo, una tensa por una lax) y dar retroalimentación específica.
- Evaluación automática de acento y articulación: en investigación fonética, sirve para medir la tasa de error de fonemas de hablantes no nativos frente a nativos, usando la salida de tokens como métrica objetiva.
- Herramientas de anotación fonética: el modelo puede preetiquetar audios coreanos en corpus de investigación y acelerar el trabajo manual de transcripción telefónica.
- Análisis de calidad de grabaciones y TTS: permite comparar la pronunciación de un sistema de síntesis de voz con la de referencia a nivel de fonema, detectando errores de articulación.
- Integración en pipelines de práctica oral para plataformas educativas: al ser un modelo de 315 M de parámetros y licencia Apache-2.0, puede desplegarse en infraestructura propia sin restricciones comerciales, siempre que se mantengan los créditos.

## Benchmarks y rendimiento

El único dato publicado en la información disponible es la tasa de error de fonemas (phone error rate) en los clips de desarrollo de Zeroth/FLEURS: 9,06 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Valor | Conjunto |
|---|---|---|
| Phone error rate | 9,06 % | Zeroth/FLEURS dev |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 315 M de parámetros, en fp32 ocuparía aproximadamente 1,3 GB de pesos, y en fp16 alrededor de 0,65 GB, más el overhead de activaciones y del extractor convolucional.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y también en GPUs de datacenter (A100, H100) si se necesita procesar lotes grandes.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre, aunque el dato no está confirmado en la ficha.
- Opciones de despliegue: no documentadas en la información disponible; al ser un modelo de la familia wav2vec2 con pesos safetensors, es compatible con bibliotecas estándar de Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base `facebook/wav2vec2-lv-60-espeak-cv-ft` comparte arquitectura y tamaño (315 M de parámetros) pero está orientado a fonemas multilingües en convención espeak, no específicamente al coreano. No se han encontrado en la información disponible otros reconocedores de fonemas coreanos comparables con métricas publicadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-korean-phone | 315 M | no disponible | 9,06 % PER (Zeroth/FLEURS dev) | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft | 315 M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros reconocedores de fonemas coreanos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con corpus abiertos (Zeroth, FLEURS, Common Voice, YODAS), puede heredar sesgos de dominio, acento y calidad de grabación de esas fuentes.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir secuencias de fonemas incorrectas en audio ruidoso, con solapamiento de hablantes o fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: solo coreano; no se documenta soporte para otros idiomas ni para audio de larga duración (wav2vec2 suele procesar clips cortos).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor exige mantener el aviso de licencia y los créditos de los datasets y del modelo base al redistribuir.
- Caveats para producción: el modelo tiene 50 descargas y 0 likes en el momento de la ficha, lo que sugiere poca validación comunitaria; no hay pipeline declarado en el Hub ni documentación de cuantizaciones o despliegue; conviene validar el PER en el dominio concreto de producción antes de integrarlo.
- El modelo está pensado para reconocimiento de fonemas, no para transcripción de texto: no debe usarse como ASR de palabras sin un paso adicional de decodificación.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-korean-phone
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset Zeroth-Korean: https://huggingface.co/datasets/Bingsu/zeroth-korean
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset YODAS: https://huggingface.co/datasets/espnet/yodas
