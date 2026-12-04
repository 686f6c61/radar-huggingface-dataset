# cpral/MikolAI-143M-v0.3-Polish-PL-TTS

## Resumen

MikołAI 143M v0.3 es un modelo de síntesis de voz (text-to-speech) en polaco desarrollado por el usuario cpral, entrenado desde cero para producir un único timbre masculino sintético. Con aproximadamente 143 millones de parámetros y salida de audio a 48 kHz, el modelo lee texto polaco en bruto y genera voz mediante un esquema de flow matching, siguiendo la arquitectura que el autor denomina BlueTTS / Supertonic.

El modelo resuelve el problema de disponer de un TTS ligero, monolingüe y de código abierto para polaco, con un tamaño de repo de apenas 0,6 GB y un único archivo de pesos de 572,4 MB, lo que lo hace desplegable en entornos modestos. Es relevante por su enfoque de entrenamiento: los datos de voz empleados fueron generados previamente por el modelo VoxCPM2, es decir, se trata de una destilación sintética de un TTS mayor a uno mucho más pequeño.

La versión v0.3 incorpora un enkoder de texto basado en ConvNeXt y atención, un campo vectorial de 64M parámetros con condicionamiento temporal y de estilo, un predictor de longitud y un decodificador de códec neuronal. El modelo está pensado para lectura de textos largos mediante troceado automático de la librería de inferencia, ya que las pesos solo generan clips de unos 25 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlueTTS / Supertonic (flow matching con ConvNeXt + attention) |
| Parametros totales | 143.078.869 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los pesos generan clips de ~25 s; el troceado lo gestiona la libreria) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el repo) |
| Formato de pesos | safetensors (model.safetensors, 572,4 MB) |

## Arquitectura y entrenamiento

El modelo se compone de cuatro bloques principales. El enkoder de texto (7,2M parámetros) procesa las letras en bruto mediante 6 bloques ConvNeXt y 4 capas de atención. El campo vectorial (64,0M parámetros) consta de 4 bloques ConvNeXt con dilataciones 1/4/16/48, condicionamiento por tiempo de flujo y por estilo, y cross-attention hacia el texto con RoPE; opera sobre latentes de 144 dimensiones a 15,6 fotogramas por segundo. Un predictor de longitud (0,35M) estima la duración total del enunciado a partir del texto y el estilo de voz. Finalmente, el decodificador de códec (71,5M) convierte latentes de 24 dimensiones a 93,75 fotogramas por segundo en audio mediante 8 capas de atención.

El entrenamiento se realizó desde cero sobre voz generada por el modelo VoxCPM2, empleando tres conjuntos de datos publicados por RockTheBoat (dos particiones de una única voz y un conjunto específico para la lectura de números en palabras). No se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el uso de flow matching con condicionamiento de estilo y la compactación de un TTS mayor en 143M parámetros.

## Capacidades

- Síntesis de voz en polaco a partir de texto en bruto, con salida a 48 kHz.
- Voz única masculina sintética, con condicionamiento de estilo y control de CFG y número de pasos de muestreo.
- Lectura de textos largos mediante troceado automático y uso del fragmento anterior como contexto.
- Conversión de números a palabras (el dataset incluye un conjunto específico de números leídos en palabras).
- Exportación de audio en formatos Opus (64 kbit/s), WAV y FLAC.
- Control de calidad/velocidad mediante parámetros `cfg` y `kroki` (pasos) en la API de inferencia.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de audiolibros y relatos: el modelo puede narrar textos largos de decenas de miles de caracteres gracias al troceado automático de la librería `mikolai`, como demuestran las pruebas con textos de 21.000 a 55.000 caracteres. Es adecuado por su voz consistente y su bajo coste computacional.
- Accesibilidad para personas con discapacidad visual: convertir artículos, documentos o páginas web en polaco a voz sintetizada en local, sin depender de servicios en la nube, gracias a los 572 MB de pesos.
- Sistemas de megafonía y avisos automatizados: generar locuciones pregrabadas para estaciones, comercios o transporte con el CLI `mikolai`, que produce directamente archivos Opus listos para reproducir.
- Asistentes de voz y contestadores telefónicos: integrar la síntesis en pipelines de IVR para leer confirmaciones de citas o mensajes de bienvenida, como el ejemplo de la model card sobre una cita de peluquería.
- Prototipado de aplicaciones de voz en investigación: servir como base ligera y entrenable para estudios de TTS en polaco, con código de entrenamiento y experimentos publicado por el autor.
- Generación de contenido para podcast o vídeo: producir narraciones de guiones en polaco con control de velocidad mediante el parámetro `kroki` (por ejemplo, 8 pasos para mayor rapidez).
- Pruebas de calidad de síntesis y evaluación de flow matching: usar el modelo como referencia compacta para comparar arquitecturas TTS con decodificador de códec neuronal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 143M parámetros y pesos de 572,4 MB en safetensors, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente. No se documenta soporte en A100/H100, aunque por tamaño no debería haber problema.
- Cabe en GPU consumer: sí, con amplio margen; también es viable en CPU para clips cortos, aunque no se documenta latencia.
- Opciones de despliegue: librería oficial `mikolai` (paquete Python y CLI), instalable vía pip desde el wheel del repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles. El parámetro `kroki` (8 pasos) permite reducir el coste de muestreo a cambio de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MikołAI 143M v0.3 | 143M | clips ~25 s, troceado externo | pl | openmdw-1.1 | Hugging Face (repo cpral) |
| VoxCPM2 | no disponible | no disponible | no disponible | no disponible | usado como generador de datos, no como comparativa directa |
| Alternativas TTS polacas open source | no disponible | no disponible | pl | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta polaco; el texto en otros idiomas no está contemplado.
- Voz única: no permite clonación de voz ni selección entre múltiples timbres; el estilo es fijo (masculino sintético).
- Entrenado sobre voz generada por VoxCPM2: puede heredar artefactos, sesgos acústicos o limitaciones del modelo generador, y no se ha validado con voz humana real.
- Generación limitada a clips de ~25 segundos por pasada; la calidad en textos largos depende del troceado y del contexto previo que gestiona la librería, lo que puede producir inconsistencias en la prosodia entre fragmentos.
- Riesgo de errores de pronunciación en palabras poco frecuentes, siglas, extranjerismos o números complejos, pese al conjunto específico de números.
- No se documentan sesgos demográficos ni de otro tipo; al ser una voz sintética única, la diversidad de habla es nula.
- Licencia openmdw-1.1: conviene revisar el archivo LICENSE del repo antes de uso comercial, ya que la etiqueta del repo indica "other" y no se detallan restricciones adicionales.
- No se documentan requisitos de atribución ni limitaciones de despliegue en producción; el autor califica el repo de código de entrenamiento como "desordenado".
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MOS, WER) frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/MikolAI-143M-v0.3-Polish-PL-TTS
- Librería de inferencia: https://github.com/adamo1139/mikolai
- Repo de entrenamiento y experimentos: https://github.com/adamo1139/syntezujemy_polska_mowe
- Dataset parte 1: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-partia1-czyste
- Dataset parte 2: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-partia2-czyste
- Dataset de números: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-liczby-slownie-czyste2
- Texto de prueba "Moje sny": https://www.wattpad.com/story/184317072
- Texto de prueba "Moja Wspaniała Przygoda Pokemon": https://www.wattpad.com/story/146673104
- Texto de prueba "The Ghost": https://www.wattpad.com/story/90155243
