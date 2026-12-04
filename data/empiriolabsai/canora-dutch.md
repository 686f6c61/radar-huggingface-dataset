# empiriolabsai/canora-dutch

## Resumen

Canora Dutch es un modelo de síntesis de voz (text-to-speech) en neerlandés desarrollado por EmpirioLabs. Se trata de un fine-tuning de Kokoro-82M, el conocido modelo TTS de código abierto de hexgrad, adaptado específicamente al idioma neerlandés con dos voces integradas: `noor` (femenina) y `daan` (masculina). Con 82 millones de parámetros, mantiene el tamaño y la velocidad del modelo base, lo que lo hace adecuado para despliegue en entornos con recursos limitados, incluidos navegadores mediante transformers.js.

El modelo resuelve el problema de la síntesis de voz natural en neerlandés, un idioma con menos opciones de calidad que el inglés. Según las mediciones del autor, supera a todas las voces de Piper probadas en inteligibilidad (menor tasa de error de palabras) y naturalidad (mayor puntuación UTMOS). Incluye pesos ONNX en precisión completa, media precisión e int8, lo que facilita su integración en pipelines de producción y en aplicaciones web.

La relevancia actual del modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones, y en su capacidad para leer correctamente números, fechas, horas y precios tal como los pronuncia un hablante nativo de neerlandés. Esto lo convierte en una opción práctica para aplicaciones de accesibilidad, asistentes de voz y generación de audio en neerlandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (basada en StyleTTS 2, con decoder basado en iSTFTNet y encoder de estilo) |
| Parametros totales | 82 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no procesa contexto textual extenso) |
| Tipos de cuantizacion | ONNX full precision, ONNX half precision, ONNX int8; pesos PyTorch (.pth) |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (.onnx) |

## Arquitectura y entrenamiento

Canora Dutch hereda la arquitectura de Kokoro-82M, un modelo TTS basado en StyleTTS 2 que combina un encoder de texto, un encoder de estilo y un decoder generativo con iSTFTNet para producir formas de onda de audio. El modelo base fue entrenado originalmente por hexgrad con un enfoque en eficiencia computacional y calidad de síntesis. EmpirioLabs realizó un fine-tuning sobre este modelo para adaptarlo al neerlandés, aunque la model card no especifica el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal del fine-tuning es la inclusión de un módulo de conversión de texto a fonemas específico para neerlandés (`g2p_nl.py`), que se apoya en espeak-ng para manejar correctamente números, fechas, horas y precios. El modelo se distribuye con pesos en formato PyTorch y ONNX, lo que permite su uso tanto en Python como en entornos JavaScript mediante transformers.js. No se mencionan técnicas de decodificación especulativa ni atención lineal en la información disponible.

## Capacidades

- Síntesis de voz en neerlandés con dos voces: `noor` (femenina) y `daan` (masculina).
- Lectura correcta de números, fechas, horas y precios según la convención neerlandesa.
- Generación de audio en formato de onda (WAV) a partir de texto.
- Integración con el paquete estándar `kokoro` de Python.
- Soporte de ONNX Runtime para inferencia en CPU y GPU.
- Compatibilidad con transformers.js para ejecución en navegador.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- Capacidad multilingüe limitada al neerlandés.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- **Atención al cliente automatizada en neerlandés**: el modelo puede generar respuestas de voz naturales para sistemas IVR (respuesta de voz interactiva) y asistentes telefónicos, gracias a su capacidad para leer números de pedido, fechas y precios de forma inteligible.
- **Accesibilidad web**: integración mediante transformers.js para leer contenido de páginas web en neerlandés directamente en el navegador, sin necesidad de servidor, usando los pesos ONNX int8 de 115 MB.
- **Generación de audiolibros y podcasts**: conversión de texto largo a audio con dos voces disponibles, adecuado para narración de contenido editorial en neerlandés.
- **Sistemas de navegación y transporte**: lectura de indicaciones de viaje, horarios de trenes y direcciones, con soporte específico para horas y números (por ejemplo, "De trein naar Amsterdam vertrekt om 14:35 van spoor 5").
- **Publicidad y marketing personalizado**: generación de locuciones para anuncios en neerlandés con voces masculina y femenina, gracias a la licencia Apache 2.0 que permite uso comercial.
- **Educación y aprendizaje de idiomas**: creación de material auditivo para estudiantes de neerlandés, con pronunciación natural y manejo correcto de expresiones numéricas y monetarias.
- **Integración en pipelines de CI/CD para pruebas de audio**: validación automatizada de sistemas de respuesta de voz mediante la generación de clips de referencia en neerlandés.

## Benchmarks y rendimiento

| Sistema | WER | UTMOS |
|---|---:|---:|
| **Canora Dutch `noor`** | **0.93%** | **4.21** |
| **Canora Dutch `daan`** | 0.98% | 4.15 |
| Piper `nl_NL-pim-medium` | 1.49% | 3.69 |
| Piper `nl_BE-flemishguy-medium` | 2.21% | 3.19 |
| Piper `nl_NL-ronnie-medium` | 2.21% | 3.39 |
| Piper `nl_BE-nathalie-medium` | 2.42% | 3.60 |
| Piper `nl_BE-rdh-medium` | 3.35% | 3.26 |
| Piper `nl_NL-alex-medium` | 3.76% | 3.71 |
| Piper `nl_NL-mls-medium` | 22.59% | 2.62 |
| Piper `nl_NL-mls_5809-low` | 24.55% | 2.83 |
| Piper `nl_NL-mls_7432-low` | 44.26% | 2.59 |

Mediciones realizadas por EmpirioLabs el 2026-11-20 sobre 200 frases en neerlandés no vistas por el modelo. La transcripción se realizó con `openai/whisper-large-v3`. WER (word error rate) más bajo es mejor; UTMOS (escala 1-5) más alto es mejor. Los pesos int8 obtienen `noor` 1.03% WER y UTMOS 3.56; `daan` 1.13% WER y UTMOS 3.60.

En cuanto a velocidad, sobre 60 frases en 4 hilos de un AMD EPYC 7402P: PyTorch 3.4x tiempo real, ONNX precisión completa 3.8x, ONNX int8 3.5x.

## Requisitos de hardware

- **VRAM estimada**: el modelo es muy ligero; en FP32 requiere aproximadamente 330 MB, en FP16 unos 165 MB y en int8 unos 115 MB (tamaño del archivo ONNX).
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, así como GPUs de servidor A100 o H100 para despliegues de alta concurrencia.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer con al menos 1 GB de VRAM, e incluso puede ejecutarse en CPU.
- **Opciones de despliegue**: paquete `kokoro` de Python, ONNX Runtime, transformers.js (navegador), y potencialmente vLLM no aplica (no es un LLM). También puede integrarse en servidores HTTP personalizados.
- **Latencia y throughput**: en CPU (AMD EPYC 7402P, 4 hilos), 3.4x-3.8x tiempo real, lo que significa que genera audio más rápido de lo que dura la reproducción. En GPU la latencia sería considerablemente menor, aunque no se proporcionan datos específicos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (nl) | UTMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Canora Dutch | 82M | No aplica | 0.93% (noor) | 4.21 | Apache 2.0 | Hugging Face |
| Piper `nl_NL-pim-medium` | No disponible | No aplica | 1.49% | 3.69 | MIT (Piper) | Hugging Face / GitHub |
| Piper `nl_BE-nathalie-medium` | No disponible | No aplica | 2.42% | 3.60 | MIT (Piper) | Hugging Face / GitHub |
| Kokoro-82M (base) | 82M | No aplica | No disponible (inglés) | No disponible | Apache 2.0 | Hugging Face |

Canora Dutch supera a todas las voces de Piper evaluadas en neerlandés tanto en inteligibilidad como en naturalidad. Frente a Kokoro-82M original, la comparación directa no está disponible en la información proporcionada, ya que Kokoro-82M está orientado principalmente al inglés. La principal ventaja competitiva de Canora Dutch es su licencia Apache 2.0 y su integración con el ecosistema Kokoro, mientras que Piper ofrece una licencia MIT y un ecosistema más maduro pero con menor calidad en neerlandés según los datos del autor.

## Limitaciones y advertencias

- **Sesgos**: no se han documentado sesgos específicos en la model card, pero al ser un fine-tuning sobre un modelo base entrenado con datos mayoritariamente en inglés, podría presentar limitaciones en la prosodia o acentuación de variedades regionales del neerlandés (flamenco vs. neerlandés de los Países Bajos).
- **Riesgo de alucinación**: en TTS, el riesgo se manifiesta como pronunciación incorrecta de palabras fuera del vocabulario o nombres propios; el módulo G2P basado en espeak-ng puede fallar en términos técnicos o extranjeros.
- **Limitaciones de contexto o idioma**: el modelo solo soporta neerlandés; no es multilingüe. No procesa contexto textual largo, ya que es un modelo TTS y no un LLM.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial sin restricciones, pero se debe mantener el aviso de licencia y la atribución correspondiente.
- **Caveats para producción**: la dependencia de espeak-ng para la conversión de texto a fonemas añade un paso externo que debe instalarse por separado; la calidad de la síntesis puede degradarse con textos muy largos o con caracteres especiales no contemplados; los benchmarks reportados por el autor no han sido verificados de forma independiente.

## Enlaces

- [Hugging Face - empiriolabsai/canora-dutch](https://huggingface.co/empiriolabsai/canora-dutch)
- [Sitio web de EmpirioLabs](https://empiriolabs.ai)
- [Todos los modelos de EmpirioLabs en Hugging Face](https://huggingface.co/empiriolabsai)
- [Plataforma de EmpirioLabs](https://platform.empiriolabs.ai)
- [Discord de EmpirioLabs](https://discord.gg/bM52azW4ZD)
- [Demo en Hugging Face Spaces - Canora text-to-speech](https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech)
- [Modelo base - hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
