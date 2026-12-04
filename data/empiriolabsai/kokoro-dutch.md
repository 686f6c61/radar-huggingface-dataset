# empiriolabsai/kokoro-dutch

## Resumen

Canora Dutch es un modelo de síntesis de voz (text-to-speech) especializado en neerlandés, desarrollado por EmpirioLabs. Se trata de un finetune de Kokoro-82M, un modelo TTS de 82 millones de parámetros conocido por su ligereza y velocidad, adaptado específicamente para el idioma neerlandés con dos voces integradas: `noor` (femenina) y `daan` (masculina). El modelo resuelve el problema de disponer de TTS de calidad en neerlandés con licencia permisiva, un nicho tradicionalmente dominado por las voces Piper, de menor naturalidad.

La relevancia del modelo radica en su combinación de tamano reducido (82M de parámetros), licencia Apache 2.0 que permite uso comercial sin restricciones, y un rendimiento medido que supera a todas las voces Piper neerlandesas evaluadas en inteligibilidad (WER) y naturalidad (UTMOS). Incluye pesos ONNX en precisión completa, media e int8, lo que facilita el despliegue tanto en servidor como en navegador mediante transformers.js.

El modelo se publica como un finetune del Kokoro original, mantenendo la arquitectura y el flujo de inferencia del paquete `kokoro` estándar, con un módulo adicional de conversión texto-a-fonema específico para neerlandés. Esto lo hace directamente sustituible en pipelines existentes de Kokoro sin cambios arquitectónicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (TTS basado en StyleTTS2, segun tag `style_text_to_speech_2`) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX full precision, ONNX half precision, ONNX int8 (115 MB el int8) |
| Idiomas soportados | Neerlandes (`nl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`), ONNX, voces en `.pt` |

## Arquitectura y entrenamiento

Canora Dutch hereda la arquitectura de Kokoro-82M, un modelo TTS basado en StyleTTS2 segun la etiqueta del repositorio. Se trata de un modelo de síntesis de voz de 82 millones de parámetros que opera sobre fonemas, no sobre texto directo: el pipeline incluye un módulo de conversión texto-a-fonema (`g2p_nl.py`) que transforma el texto neerlandés en fonemas antes de la síntesis. El modelo se carga con el paquete estándar `kokoro` mediante la clase `KModel`, lo que indica compatibilidad directa con el ecosistema existente.

El modelo es un finetune de `hexgrad/Kokoro-82M` sobre datos neerlandeses, aunque la model card no especifica el volumen ni la composición del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (poco habituales en TTS). La innovación principal es la adaptación del modelo base a un idioma concreto con dos voces diferenciadas, manteniendo el tamano y la velocidad del original. El módulo G2P propio gestiona correctamente números, fechas, horas y precios en neerlandés, un aspecto crítico para la naturalidad en aplicaciones reales. Se incluyen pesos ONNX para ONNX Runtime y transformers.js, lo que permite inferencia tanto en servidor como en navegador.

## Capacidades

- Síntesis de voz en neerlandés con dos voces: `noor` (femenina) y `daan` (masculina).
- Lectura correcta de números, fechas, horas y precios segun la convención neerlandesa (por ejemplo, "€ 3,50" y "14:35").
- Conversión texto-a-fonema específica para neerlandés mediante el módulo `g2p_nl.py`, que depende de `espeak-ng`.
- Inferencia en PyTorch y en ONNX Runtime (precisión completa, media e int8).
- Compatibilidad con transformers.js para ejecución en navegador.
- Integración directa con el paquete Python estándar `kokoro` (clase `KModel`).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- Capacidad multilingüe limitada al neerlandés; no se documentan otros idiomas.

## Casos de uso

- Audiolibros y contenido editorial en neerlandés: el modelo genera voz natural con dos timbres disponibles, adecuado para narración de textos largos donde la inteligibilidad (WER 0.93% en `noor`) y la naturalidad (UTMOS 4.21) son críticas.
- Atención al cliente automatizada en neerlandés: integrable en sistemas de respuesta de voz interactiva (IVR) para leer confirmaciones, importes y fechas con pronunciación correcta de precios y horas.
- Accesibilidad web: mediante transformers.js y los pesos ONNX int8 (115 MB), puede ejecutarse en el navegador para leer contenido de páginas a usuarios con discapacidad visual sin enviar texto a un servidor.
- Locución de anuncios y avisos en transporte público: la lectura correcta de horas y números de vía ("14:35, spoor 5") lo hace adecuado para sistemas de megafonía automatizada.
- Generación de audio para aplicaciones de aprendizaje de idiomas: dos voces permiten crear ejercicios de escucha con timbres masculino y femenino en neerlandés.
- Prototipado rápido de interfaces de voz: al cargarse con el paquete `kokoro` estándar y ejecutarse a 3.4x-3.8x tiempo real en CPU, permite iterar en desarrollo sin GPU.
- Síntesis por lotes en servidor: el throughput en CPU (AMD EPYC 7402P, 4 hilos) de 3.4x-3.8x tiempo real permite generar grandes volúmenes de audio sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados medidos por EmpirioLabs el 2026-11-20 sobre 200 frases neerlandesas no vistas, con transcripción mediante `openai/whisper-large-v3` para el cálculo de WER y UTMOS como estimación de naturalidad (escala 1-5):

| Sistema | WER | UTMOS |
|---|---:|---:|
| Canora Dutch `noor` | 0.93% | 4.21 |
| Canora Dutch `daan` | 0.98% | 4.15 |
| Piper `nl_NL-pim-medium` | 1.49% | 3.69 |
| Piper `nl_BE-flemishguy-medium` | 2.21% | 3.19 |
| Piper `nl_NL-ronnie-medium` | 2.21% | 3.39 |
| Piper `nl_BE-nathalie-medium` | 2.42% | 3.60 |
| Piper `nl_BE-rdh-medium` | 3.35% | 3.26 |
| Piper `nl_NL-alex-medium` | 3.76% | 3.71 |
| Piper `nl_NL-mls-medium` | 22.59% | 2.62 |
| Piper `nl_NL-mls_5809-low` | 24.55% | 2.83 |
| Piper `nl_NL-mls_7432-low` | 44.26% | 2.59 |

Rendimiento con cuantización int8 (mismas frases): `noor` 1.03% WER y UTMOS 3.56; `daan` 1.13% WER y UTMOS 3.60.

Velocidad medida sobre 60 frases en 4 hilos de un AMD EPYC 7402P (segundos de audio por segundo de cómputo): PyTorch 3.4x tiempo real, ONNX precisión completa 3.8x, ONNX int8 3.5x.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 82M de parámetros, el modelo en precisión completa ocupa del orden de cientos de MB, y el archivo ONNX int8 pesa 115 MB.
- GPU recomendadas: no se especifican; el modelo está disenado para funcionar en CPU. Cualquier GPU consumer moderna (RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer por su tamano reducido; también funciona en CPU.
- Opciones de despliegue: paquete Python `kokoro` (PyTorch), ONNX Runtime (precisión completa, media e int8), transformers.js en navegador. Requiere `espeak-ng` instalado para el módulo G2P.
- Latencia y throughput: en CPU AMD EPYC 7402P con 4 hilos, 3.4x-3.8x tiempo real segun backend; el rendimiento depende del procesador y del número de hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | WER (mejor voz) | UTMOS (mejor voz) | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Canora Dutch | 82M | Neerlandes | 0.93% | 4.21 | Apache 2.0 | PyTorch, ONNX |
| Piper `nl_NL-pim-medium` | no disponible | Neerlandes | 1.49% | 3.69 | no disponible en la informacion | no disponible en la informacion |
| Piper `nl_NL-alex-medium` | no disponible | Neerlandes | 3.76% | 3.71 | no disponible en la informacion | no disponible en la informacion |
| Kokoro-82M (base) | 82M | Multilingue | no disponible para neerlandes | no disponible para neerlandes | Apache 2.0 | PyTorch, ONNX |

Canora Dutch supera a todas las voces Piper neerlandesas evaluadas tanto en WER como en UTMOS, con una ventaja de al menos 0.56 puntos porcentuales de WER y 0.50 puntos de UTMOS sobre la mejor alternativa Piper. Frente a su modelo base Kokoro-82M, la comparación directa en neerlandes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta neerlandés; no se documentan otros idiomas ni variantes regionales (nl-NL frente a nl-BE).
- Solo dispone de dos voces (`noor` y `daan`); no hay voces adicionales ni clonación de voz documentada.
- La cuantización int8 reduce la naturalidad de forma notable: UTMOS baja de 4.21 a 3.56 en `noor` y de 4.15 a 3.60 en `daan`, con un aumento de WER de aproximadamente 0.10-0.15 puntos porcentuales.
- Requiere `espeak-ng` instalado en el sistema para el módulo de conversión texto-a-fonema, lo que anade una dependencia externa al despliegue.
- No se documentan sesgos especificos del modelo ni evaluación de sesgos de género o acento.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí puede haber errores de pronunciación en palabras no cubiertas por el G2P o en nombres propios.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero conviene verificar las licencias de las dependencias (`espeak-ng`, `kokoro`, `whisper-large-v3` usado en la evaluación).
- Los benchmarks son mediciones del propio autor sobre 200 frases; no hay evaluación independiente publicada.
- No se especifican los datos de entrenamiento ni el volumen del dataset de finetune, lo que limita la evaluación de posibles sesgos o coberturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/kokoro-dutch
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech
- Web de EmpirioLabs: https://empiriolabs.ai
- Plataforma de EmpirioLabs: https://platform.empiriolabs.ai
- Todos los modelos de EmpirioLabs: https://huggingface.co/empiriolabsai
- Discord de EmpirioLabs: https://discord.gg/bM52azW4ZD
