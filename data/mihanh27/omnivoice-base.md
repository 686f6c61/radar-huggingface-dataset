# Mihanh27/omnivoice-base

## Resumen

OmniVoice es un modelo de síntesis de voz (text-to-speech, TTS) multilingüe de tipo zero-shot desarrollado por el equipo k2-fsa y publicado en Hugging Face bajo el identificador `Mihanh27/omnivoice-base`. Su objetivo es convertir texto en audio en más de 600 idiomas sin necesidad de entrenamiento específico por idioma, partiendo de un audio de referencia corto para clonar la voz o de atributos de hablante para diseñarla. Se construye sobre el modelo de lenguaje Qwen3-0.6B, al que se añade una cabeza de generación de audio con una arquitectura de estilo modelo de difusión lingüística.

El modelo resuelve el problema de la cobertura lingüística en TTS: la mayoría de sistemas comerciales cubren decenas de idiomas, mientras que OmniVoice declara más de 600 códigos ISO 639-3, incluyendo lenguas de bajos recursos. Incorpora clonación de voz zero-shot, diseño de voz mediante atributos (género, edad, tono, acento, susurro) y control fino con símbolos no verbales como `[laughter]` y corrección de pronunciación mediante pinyin o fonemas.

Con 612 millones de parámetros totales, un repositorio de 3,3 GB y licencia Apache 2.0, es relevante ahora por su relación entre cobertura lingüística, velocidad de inferencia (RTF de hasta 0,025, unas 40 veces más rápido que tiempo real) y apertura de pesos, lo que permite desplegarlo en infraestructura propia sin depender de APIs cerradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de estilo modelo de lenguaje (diffusion language model-style), construido sobre Qwen3-0.6B |
| Parámetros totales | 612.577.288 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Más de 600 idiomas (códigos ISO 639-3, entre ellos es, en, fr, de, zh, ja, ar, hi, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

OmniVoice parte de Qwen/Qwen3-0.6B como modelo base y sustituye la generación de tokens de texto por una cabeza de generación de audio basada en un esquema de difusión de estilo modelo de lenguaje. En lugar de un decoder autorregresivo clásico de TTS, el modelo formula la síntesis como un proceso de denoising iterativo sobre representaciones de audio, lo que según la model card permite una inferencia especialmente rápida (RTF de 0,025). El modelo incorpora además módulos para condicionar la generación en un audio de referencia (clonación zero-shot) y en atributos de hablante (diseño de voz).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona soporte para clonación de voz de alta calidad a partir de una referencia corta, control de atributos como género, edad, tono, dialecto o susurro, y corrección de pronunciación mediante pinyin o fonemas, lo que sugiere un pipeline de entrenamiento multilingüe con datos de habla etiquetados por atributos. Para más detalle sobre el entrenamiento y la formulación matemática, se remite al paper arXiv:2604.00688.

## Capacidades

- Síntesis de voz multilingüe en más de 600 idiomas, con cobertura declarada de lenguas de bajos recursos.
- Clonación de voz zero-shot a partir de un audio de referencia corto.
- Diseño de voz mediante atributos de hablante: género, edad, tono, dialecto o acento, susurro.
- Control fino de la generación con símbolos no verbales, por ejemplo `[laughter]`.
- Corrección de pronunciación mediante pinyin o representaciones fonéticas.
- Inferencia rápida con RTF de hasta 0,025 (aproximadamente 40 veces más rápido que tiempo real).
- Generación de audio condicionada por texto y por referencia de voz o atributos, no por tool calling ni razonamiento multi-paso (no es un modelo de propósito general).

## Casos de uso

- Doblaje y localización de vídeo: el modelo puede generar pistas de voz en cualquiera de los más de 600 idiomas soportados a partir del texto traducido, manteniendo la voz del hablante original mediante clonación zero-shot con un clip de referencia.
- Audiolibros y contenido editorial: síntesis de largas cantidades de texto con una voz consistente, usando diseño de voz para fijar género, tono y edad del narrador y evitando la dependencia de APIs externas.
- Asistentes de voz para lenguas de bajos recursos: al cubrir cientos de códigos ISO 639-3, permite construir interfaces de voz para comunidades que los TTS comerciales no atienden, con pesos abiertos y licencia Apache 2.0.
- Accesibilidad y lectura de pantalla: generación de voz natural y rápida (RTF 0,025) para convertir texto de documentos o interfaces en audio en tiempo real, con control de pronunciación mediante fonemas.
- Contenido para redes y publicidad: creación de voces sintéticas personalizadas mediante diseño de voz (acento, susurro, tono) y efectos no verbales como `[laughter]` para piezas cortas.
- Prototipado de productos de voz: despliegue local del modelo de 612 M de parámetros para iterar en pipelines de TTS sin coste por petición, gracias a su tamaño reducido y a la licencia permisiva.
- Investigación en TTS multilingüe: uso como baseline reproducible para experimentos de clonación zero-shot y evaluación de cobertura lingüística, con paper y código públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara un RTF de hasta 0,025 (aproximadamente 40 veces más rápido que tiempo real) y una calidad de clonación de voz descrita como state-of-the-art, sin cifras numéricas de métricas como MOS, WER o similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 612 M de parámetros en precisión completa (fp32) el modelo ronda los 2,4 GB de pesos, y en fp16 aproximadamente 1,2 GB, a lo que hay que sumar el overhead del pipeline de audio.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con 4-8 GB de VRAM debería ser suficiente, y para producción se puede usar A100, H100 o L40S si se busca máximo throughput.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido número de parámetros.
- Opciones de despliegue: no se especifican en la información disponible; al publicarse en safetensors y estar basado en Qwen3, es esperable soporte mediante la librería de referencia del repositorio de GitHub y potencialmente vLLM o TGI, pero no se confirma.
- Latencia y throughput: RTF de hasta 0,025 según la model card, es decir, unas 40 veces más rápido que tiempo real; no se detallan latencias absolutas ni throughput por GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice (este modelo) | 612 M | Más de 600 | Sí | Apache 2.0 | Pesos en Hugging Face |
| XTTS-v2 (Coqui) | No disponible en la información | 17 | Sí | Coqui Public Model License (no comercial) | Pesos en Hugging Face |
| Bark (Suno) | No disponible en la información | Multilingüe (decenas) | Limitada | MIT | Pesos en Hugging Face |
| VALL-E / variantes | No disponible en la información | No disponible | Sí | Varía | Principalmente investigación |

La comparativa se basa en características públicas generales de la categoría; no se dispone de cifras de benchmarks comparativos en la información proporcionada, por lo que no se pueden contrastar rendimientos numéricos entre estos modelos.

## Limitaciones y advertencias

- No se han publicado evaluaciones objetivas de calidad (MOS, WER, similitud de hablante) en la información disponible; las afirmaciones de calidad son las de la model card del autor.
- Riesgo de alucinación acústica y de pronunciación incorrecta en lenguas de bajos recursos, donde los datos de entrenamiento suelen ser escasos.
- La clonación de voz zero-shot plantea riesgos de suplantación de identidad y deepfakes; es necesario aplicar consentimiento explícito y mecanismos de verificación en producción.
- Sesgos de género, edad y acento en las voces generadas, derivados de la distribución del dataset de entrenamiento, que no se detalla.
- Aunque la licencia es Apache 2.0, el uso comercial de voces clonadas puede estar sujeto a derechos de imagen y voz de las personas de referencia, ajenos a la licencia del modelo.
- No se documentan la longitud de contexto ni los límites de duración del audio de referencia o de salida, lo que dificulta planificar el dimensionamiento en producción.
- El repositorio tiene muy pocas descargas y likes en el momento de la ficha, por lo que la validación comunitaria es aún escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihanh27/omnivoice-base
- Modelo de referencia del equipo: https://huggingface.co/k2-fsa/OmniVoice
- Demo en Hugging Face Space: https://huggingface.co/spaces/k2-fsa/OmniVoice
- Paper (arXiv): https://huggingface.co/papers/2604.00688
- Repositorio GitHub: https://github.com/k2-fsa/OmniVoice
- Página de demo: https://zhu-han.github.io/omnivoice
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
