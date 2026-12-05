# empiriolabsai/canora-norwegian

## Resumen

Canora Norwegian es un modelo de síntesis de voz (text-to-speech) especializado en noruego, desarrollado por EmpirioLabs. Se trata de un ajuste fino del conocido Kokoro-82M de hexgrad, lo que le permite heredar su arquitectura ligera de 82 millones de parámetros y su velocidad de inferencia, pero adaptada específicamente al idioma noruego en sus variantes bokmål (nb) y noruego genérico (no). El modelo incorpora dos voces diferenciadas, `ingrid` (femenina) y `lars` (masculina).

La relevancia del modelo radica en su relación calidad-tamaño: con solo 82M de parámetros y un archivo ONNX int8 de 115 MB, consigue un error de palabra (WER) de 5,35-5,68% sobre 200 frases no vistas, superando a todas las voces Piper evaluadas por el autor (la mejor, `no_NO-talesyntese-medium`, obtiene 8,47%). Además, incluye pesos ONNX en precisión completa, media e int8, lo que facilita su despliegue tanto en servidor como en navegador mediante transformers.js.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones, y se carga con el paquete estándar `kokoro` de Python junto con un módulo de conversión texto-fonema específico para noruego incluido en el repositorio. Está pensado para integrarse en pipelines de accesibilidad, asistentes de voz o lectura automática de contenido en noruego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (basada en StyleTTS 2, tag `style_text_to_speech_2`) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | ONNX full precision, ONNX half precision, ONNX int8 |
| Idiomas soportados | Noruego (`no`), noruego bokmål (`nb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), ONNX (full, half, int8) |
| Voces incluidas | `ingrid` (femenina), `lars` (masculina) |
| Tamano del repositorio | 0.9 GB |
| Frecuencia de muestreo | no disponible |
| Modelo base | hexgrad/Kokoro-82M (finetune) |

## Arquitectura y entrenamiento

Canora Norwegian es un ajuste fino del modelo Kokoro-82M, que a su vez se basa en la arquitectura StyleTTS 2, un modelo TTS de estilo difusión ligero que combina un encoder de texto, un predictor de prosodia y un decoder basado en estilo. Con 82M de parámetros, la arquitectura está optimizada para inferencia rápida y despliegue en entornos con recursos limitados, manteniendo la velocidad y el tamaño de Kokoro-82M.

El modelo se ha ajustado específicamente sobre datos de voz noruega para producir dos voces nativas. El autor reporta que `openai/whisper-large-v3` identifica ambas voces como noruego con una probabilidad media de 1,00 sobre los clips de evaluación, lo que indica una pronunciación nativa consistente. No se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO; al tratarse de un modelo TTS, estos mecanismos no son de aplicación habitual. La innovación principal es la integración de un módulo de conversión texto-fonema (G2P) para noruego que maneja correctamente números, fechas, horas y precios tal como los pronuncia un hablante nativo.

## Capacidades

- Síntesis de voz en noruego (bokmål y noruego genérico) con dos voces: `ingrid` (femenina) y `lars` (masculina).
- Lectura correcta de números, fechas, horas y precios con formato noruego (por ejemplo, "34,50 kr" o "kl. 14.35").
- Generación de audio de alta inteligibilidad: WER de 5,35% (`lars`) y 5,68% (`ingrid`) sobre 200 frases no vistas.
- Naturalidad estimada por UTMOS de 4,29 (`ingrid`) y 4,12 (`lars`) en escala 1-5.
- Identificación de idioma nativa: probabilidad media de 1,00 de noruego según whisper-large-v3.
- Compatibilidad con el paquete estándar `kokoro` de Python y con ONNX Runtime.
- Soporte para transformers.js, lo que permite ejecución en navegador sin instalación.
- Inferencia rápida: 3,4x tiempo real en PyTorch, 3,9x en ONNX full precision y 4,6x en ONNX int8 sobre 4 hilos de AMD EPYC 7713.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- **Lectura automática de noticias y artículos en noruego**: el modelo convierte texto periodístico en audio con pronunciación nativa, manejando correctamente cifras, fechas y precios habituales en prensa económica y meteorológica. Su WER de ~5,5% garantiza inteligibilidad en producción.
- **Asistentes de voz para atención al cliente**: integrado en un pipeline de IVR o chatbot telefónico, puede generar respuestas habladas en noruego con dos voces seleccionables según el contexto (por ejemplo, `ingrid` para atención general y `lars` para avisos). La velocidad de 4,6x tiempo real en int8 permite responder con baja latencia.
- **Accesibilidad web y aplicaciones móviles**: mediante transformers.js y los pesos ONNX int8 (115 MB), se puede ejecutar la síntesis directamente en el navegador sin enviar texto a un servidor, cumpliendo requisitos de privacidad y reduciendo costes de infraestructura.
- **Audiolibros y contenido educativo**: la naturalidad UTMOS superior a 4,1 y la capacidad de leer números y horas de forma natural lo hacen adecuado para narrar material didáctico, cursos o fragmentos literarios en noruego.
- **Sistemas de navegación y transporte público**: los ejemplos de la model card incluyen anuncios como "Toget til Bergen går kl. 14.35 fra spor 5", lo que demuestra su idoneidad para megafonía y aplicaciones de transporte que requieren lectura precisa de horarios y andenes.
- **Generación de audio para vídeos y pódcast**: creadores de contenido en noruego pueden generar voces en off sin depender de grabaciones humanas, con dos timbres disponibles y licencia Apache 2.0 para uso comercial.
- **Pruebas de accesibilidad y localización**: equipos de QA pueden generar muestras de audio en noruego para validar interfaces de voz, subtítulos o sistemas de respuesta interactiva.

## Benchmarks y rendimiento

Resultados medidos por EmpirioLabs el 2026-11-22 sobre 200 frases noruegas no vistas. WER (word error rate, menor es mejor) calculado con transcripción de `openai/whisper-large-v3`. UTMOS es una estimación automática de naturalidad en escala 1-5 (mayor es mejor).

| Sistema | WER | UTMOS |
|---|---:|---:|
| Canora Norwegian `ingrid` | 5,68% | 4,29 |
| Canora Norwegian `lars` | 5,35% | 4,12 |
| Piper `no_NO-talesyntese-medium` | 8,47% | 3,58 |
| Piper `no_NO-nvcc-medium` | 45,79% | 3,36 |

Rendimiento de la versión int8 sobre las mismas frases:

| Voz (int8) | WER | UTMOS |
|---|---:|---:|
| `ingrid` | 5,91% | 3,87 |
| `lars` | 5,57% | 3,67 |

Velocidad medida sobre 60 frases en 4 hilos de AMD EPYC 7713 (segundos de audio por segundo de cómputo): PyTorch 3,4x tiempo real, ONNX full precision 3,9x, ONNX int8 4,6x.

Identificación de idioma (probabilidad media de noruego según whisper-large-v3): `ingrid` 1,00, `lars` 1,00; las otras voces entre 0,88 y 1,00.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un modelo de 82M de parámetros, la inferencia cabe holgadamente en cualquier GPU consumer. En fp32 requiere aproximadamente 330 MB de pesos; en int8, unos 115 MB.
- **GPU recomendadas**: cualquier GPU con al menos 1 GB de VRAM es suficiente. Funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer moderna e incluso en GPUs integradas y en el navegador mediante transformers.js con los pesos ONNX int8.
- **Opciones de despliegue**: paquete `kokoro` de Python con PyTorch, ONNX Runtime (full, half, int8), transformers.js para navegador. Requiere `espeak-ng` instalado en el sistema para el módulo G2P.
- **Latencia y throughput**: 3,4x tiempo real en PyTorch, 3,9x en ONNX full precision y 4,6x en ONNX int8 sobre 4 hilos de AMD EPYC 7713. La velocidad depende del procesador y del número de hilos; al compartir arquitectura con Kokoro-82M, iguala su rendimiento en la misma máquina.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER (noruego) | UTMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Canora Norwegian | 82M | no, nb | 5,35-5,68% | 4,12-4,29 | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| Piper `no_NO-talesyntese-medium` | no disponible | no | 8,47% | 3,58 | no disponible en la informacion | Piper |
| Piper `no_NO-nvcc-medium` | no disponible | no | 45,79% | 3,36 | no disponible en la informacion | Piper |
| Kokoro-82M (base) | 82M | múltiples (incluye no disponible para noruego específico) | no disponible | no disponible | Apache 2.0 | Hugging Face |

Canora Norwegian supera a las dos voces Piper noruegas evaluadas tanto en inteligibilidad (WER) como en naturalidad (UTMOS), con la ventaja adicional de mantener el tamaño compacto de Kokoro-82M y ofrecer pesos ONNX listos para desplegar.

## Limitaciones y advertencias

- **Idioma limitado**: el modelo solo sintetiza noruego (`no`, `nb`); no soporta otros idiomas ni cambio de idioma dentro de una misma frase.
- **Dos voces únicas**: solo incluye `ingrid` y `lars`; no permite clonación de voz ni voces adicionales sin un nuevo ajuste fino.
- **Dependencia de espeak-ng**: el módulo G2P incluido requiere `espeak-ng` instalado en el sistema, lo que añade una dependencia externa al despliegue.
- **Riesgo de errores en texto no convencional**: aunque maneja números, fechas y precios, la conversión texto-fonema puede fallar con siglas, nombres propios extranjeros, abreviaturas poco comunes o texto mal formateado.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; al derivar de Kokoro-82M, podría heredar sesgos prosódicos o de estilo del modelo base.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones, pero se recomienda conservar la atribución y revisar las licencias de las dependencias (`kokoro`, `espeak-ng`).
- **Evaluación limitada**: los benchmarks provienen del propio autor sobre 200 frases; no hay evaluación independiente publicada en la información disponible.
- **No apto para otras tareas**: no es un modelo de lenguaje; no genera texto, no razona, no hace tool calling ni procesa imágenes o audio de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/canora-norwegian
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Web de EmpirioLabs: https://empiriolabs.ai
- Todos los modelos de EmpirioLabs: https://huggingface.co/empiriolabsai
- Plataforma de EmpirioLabs: https://platform.empiriolabs.ai
- Discord de EmpirioLabs: https://discord.gg/bM52azW4ZD
- Demo en el navegador (Space): https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech
