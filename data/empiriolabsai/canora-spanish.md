# empiriolabsai/canora-spanish

## Resumen

Canora Spanish es un modelo de síntesis de voz (text-to-speech) especializado en español, desarrollado por EmpirioLabs. Se trata de un ajuste fino (finetune) del conocido Kokoro-82M de hexgrad, del que hereda su arquitectura ligera de 82 millones de parámetros y su velocidad de inferencia. El modelo incorpora dos voces: `lucia` (femenina) y `mateo` (masculina), y se distribuye bajo licencia Apache 2.0, lo que permite su uso comercial sin restricciones.

El problema que resuelve es la falta de voces TTS en español de alta calidad y bajo coste computacional dentro del ecosistema Kokoro. Frente a las voces en español del propio Kokoro-82M y frente a las voces de Piper, Canora Spanish declara una mayor naturalidad (UTMOS) y una inteligibilidad competitiva, manteniendo un tamaño reducido que permite su despliegue en entornos con recursos limitados, incluido el navegador mediante transformers.js.

Su relevancia actual radica en que ofrece una alternativa libre, pequeña (el fichero ONNX int8 ocupa 115 MB) y con licencia permisiva para aplicaciones de voz en español, un nicho tradicionalmente dominado por soluciones propietarias o modelos mucho más pesados. Incluye pesos ONNX en precisión completa, media precisión e int8, además de un módulo de conversión de texto a fonemas en un solo fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS basado en StyleTTS 2, según el tag `style_text_to_speech_2`) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión completa, media precisión (half) e int8 (ONNX) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (precisión completa, half e int8); pesos compatibles con el paquete `kokoro` de Python |

## Arquitectura y entrenamiento

Canora Spanish es un ajuste fino de hexgrad/Kokoro-82M, un modelo TTS de 82 millones de parámetros etiquetado con `style_text_to_speech_2`, lo que lo vincula a la familia de arquitecturas StyleTTS 2. Conserva la arquitectura del modelo base, por lo que su velocidad y comportamiento computacional coinciden con los de Kokoro-82M en la misma máquina. El modelo se carga con el paquete estándar `kokoro` de Python y requiere el programa `espeak-ng` para la conversión de texto a fonemas, complementado por un módulo de texto a fonemas de un solo fichero incluido en el repositorio.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO. La model card indica que el modelo ha sido evaluado sobre 200 frases en español que nunca vio durante el entrenamiento, y que maneja correctamente la lectura de números, fechas, horas y precios tal como los pronuncia un hablante nativo de español. Se ofrecen pesos ONNX en tres precisiones para ONNX Runtime y transformers.js.

## Capacidades

- Síntesis de voz en español con dos voces: `lucia` (femenina) y `mateo` (masculina).
- Lectura natural de números, fechas, horas y precios con formato propio del español (por ejemplo, "14:35" o "1,50 €").
- Generación de audio a partir de texto con el paquete estándar `kokoro` de Python.
- Inferencia en navegador mediante transformers.js gracias a los pesos ONNX.
- Despliegue con ONNX Runtime en precisión completa, media precisión e int8.
- Identificación de idioma fiable: Whisper large-v3 clasifica ambas voces como español con probabilidad media de 1,00.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Audiolibros y lectura asistida: el modelo convierte texto largo en voz con dos timbres disponibles, y su reducido tamaño permite generar audio en servidores modestos o incluso en el cliente sin depender de APIs externas.
- Asistentes de voz para atención al cliente: las voces `lucia` y `mateo` permiten construir respuestas habladas en español con una latencia baja (hasta 3,8 veces tiempo real en ONNX int8), adecuada para interacciones conversacionales.
- Sistemas de anuncios y megafonía: la lectura correcta de horas, precios y fechas lo hace apto para anuncios de transporte ("El tren a Sevilla sale a las 14:35 del andén 5") o avisos comerciales.
- Accesibilidad web: integración mediante transformers.js para leer contenido de páginas en el navegador sin instalar nada, útil para usuarios con discapacidad visual.
- Generación de contenido para vídeo y pódcast: producción de narraciones en español con dos voces y licencia Apache 2.0, sin costes de licencia para uso comercial.
- Aplicaciones embebidas y de borde: el fichero ONNX int8 de 115 MB cabe en dispositivos con recursos limitados, lo que permite síntesis de voz local en sistemas empotrados o aplicaciones móviles.
- Prototipado rápido de interfaces de voz: al cargarse con el paquete `kokoro` estándar, se integra en pipelines de Python existentes con cambios mínimos.

## Benchmarks y rendimiento

Resultados medidos por EmpirioLabs el 2026-11-23 sobre 200 frases en español no vistas, transcritas con openai/whisper-large-v3. WER más bajo es mejor; UTMOS (1 a 5) más alto es mejor.

| Sistema | WER | UTMOS |
|---|---:|---:|
| Canora Spanish `lucia` | 2,90% | 4,22 |
| Canora Spanish `mateo` | 1,85% | 3,97 |
| Kokoro-82M `ef_dora` | 2,70% | 3,66 |
| Kokoro-82M `em_alex` | 2,70% | 3,44 |
| Kokoro-82M `em_santa` | 2,80% | 2,94 |
| Piper `es_MX-claude-high` | 4,10% | 3,60 |
| Piper `es_ES-sharvard-medium` | 4,35% | 2,93 |
| Piper `es_ES-davefx-medium` | 5,16% | 2,65 |
| Piper `es_ES-carlfm-x_low` | 6,11% | 3,23 |
| Piper `es_MX-ald-medium` | 6,26% | 3,31 |
| Piper `es_AR-daniela-high` | 11,91% | 3,01 |
| Piper `es_ES-mls_9972-low` | 18,97% | 3,19 |
| Piper `es_ES-mls_10246-low` | 29,73% | 2,03 |

Con los pesos ONNX int8, sobre las mismas frases: `lucia` obtiene 2,70% WER y UTMOS 3,43; `mateo`, 1,90% WER y UTMOS 3,20. En identificación de idioma, Whisper large-v3 asigna probabilidad media 1,00 de español a ambas voces, frente a un rango de 0,97 a 1,00 en las demás voces comparadas.

Velocidad medida sobre 60 frases con 4 hilos de un AMD EPYC 7763 (segundos de audio por segundo de cómputo): PyTorch 2,8x tiempo real; ONNX en precisión completa 3,5x; ONNX int8 3,8x.

## Requisitos de hardware

- Modelo muy ligero: 82 millones de parámetros; el fichero ONNX int8 ocupa 115 MB, por lo que la VRAM necesaria para inferencia es mínima (del orden de cientos de MB, no disponible con precisión en la información proporcionada).
- Cabe en cualquier GPU de consumo moderna (RTX 4090, RTX 3060 o inferiores) y también funciona en CPU, como demuestran las mediciones de velocidad sobre AMD EPYC.
- Despliegue posible con el paquete `kokoro` de Python, ONNX Runtime y transformers.js; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Throughput de referencia: 2,8x tiempo real en PyTorch, 3,5x en ONNX de precisión completa y 3,8x en ONNX int8, medido con 4 hilos de CPU. La velocidad depende del procesador y del número de hilos.
- Requiere el programa `espeak-ng` instalado para la conversión de texto a fonemas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | WER (mejor voz) | UTMOS (mejor voz) |
|---|---|---:|---|---|---:|---:|
| Canora Spanish | 82 M | Español | Apache 2.0 | ONNX, kokoro | 1,85% | 4,22 |
| Kokoro-82M (voces es) | 82 M | Multilingüe | Apache 2.0 | PyTorch, ONNX | 2,70% | 3,66 |
| Piper (voces es) | No disponible | Multilingüe | No disponible en la información | ONNX | 4,10% | 3,60 |

Canora Spanish comparte arquitectura y tamaño con Kokoro-82M, del que es un ajuste fino, y mejora sus voces en español tanto en naturalidad como, para la voz `mateo`, en inteligibilidad. Frente a las voces de Piper en español, supera a todas las evaluadas en naturalidad y a todas salvo en inteligibilidad frente a la mejor voz Piper (`es_MX-claude-high`, 4,10% WER). La comparación con otros modelos TTS en español fuera de estos dos ecosistemas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta español; no es multilingüe.
- Únicamente dos voces (`lucia` y `mateo`); no permite clonación de voz ni control de estilo más allá de lo que ofrezca el modelo base.
- No se han publicado datos sobre sesgos de género, acento o registro en las voces; la evaluación se limita a 200 frases y a métricas automáticas (WER con Whisper y UTMOS), que no sustituyen una evaluación perceptual humana.
- La cuantización int8 reduce la naturalidad (UTMOS de 4,22 a 3,43 en `lucia` y de 3,97 a 3,20 en `mateo`), por lo que en producción conviene valorar el equilibrio entre tamaño y calidad.
- Requiere `espeak-ng` para el pipeline de texto a fonemas, lo que añade una dependencia externa al despliegue.
- No se dispone de información sobre el dataset de entrenamiento ni sobre posibles sesgos heredados del modelo base Kokoro-82M.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las licencias de las dependencias (`espeak-ng`, `kokoro`, ONNX Runtime).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/canora-spanish
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en el navegador (Space): https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech
- Web de EmpirioLabs: https://empiriolabs.ai
- Otros modelos de EmpirioLabs: https://huggingface.co/empiriolabsai
- Plataforma: https://platform.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD
