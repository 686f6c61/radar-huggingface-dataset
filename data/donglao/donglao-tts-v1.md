# DongLao/DongLao-TTS-v1

## Resumen

DongLao-TTS v1 es un sistema de síntesis de voz (text-to-speech) con clonación de voz zero-shot desarrollado por DongLao. Convierte texto en habla imitando la voz de cualquier persona a partir de una muestra de audio de aproximadamente 5 segundos, sin necesidad de reentrenamiento. Soporta vietnamita, inglés y frases con mezcla de ambos idiomas (code-switching), lo que lo hace relevante para aplicaciones en el mercado vietnamita y entornos bilingües.

El modelo se distribuye en dos variantes: una student, de 28,6 millones de parámetros, orientada a inferencia rápida en CPU, y una teacher, de mayor calidad. Incluye formatos ONNX y GGUF para despliegue sin PyTorch, con tiempos de primera salida inferiores a 50 ms en modo streaming y velocidades de entre 18 y 28 veces el tiempo real en CPU de cuatro hilos. El repositorio ocupa 1,9 GB y la licencia es MIT.

La salida por defecto es de 24 kHz, con la opción de activar DongLao-AudioSR (en CPU) para obtener audio a 48 kHz. El proyecto publica código de entrenamiento, inferencia, API REST e interfaz web en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 28,6M (variante student); no disponible (variante teacher) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX y GGUF (cuantizaciones especificas no disponibles) |
| Idiomas soportados | Vietnamita (vi), ingles (en) y code-switching vi-en |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura concreta del modelo (tipo de red, bloque de atencion o componente de codificacion de voz). Se sabe que el sistema se compone de dos variantes: una student de 28,6 millones de parametros, disenada para inferencia ligera y rapida, y una teacher, orientada a maxima calidad. La clonacion de voz funciona mediante un prompt de voz codificado a partir de una grabacion de 3 a 10 segundos, de la que el modelo utiliza hasta 5 segundos, cortados en el punto de pausa mas cercano para evitar cortes a mitad de palabra.

El entrenamiento utiliza dos conjuntos de datos propios: DongLao/DongLaoAudio-Vi-5000h (5000 horas de audio en vietnamita) y DongLao/DongLaoAudio-Vi-En-2000h (2000 horas en vietnamita e ingles). La model card enlaza varios articulos de referencia (arXiv 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932 y 2506.04152), pero no especifica en la informacion proporcionada que tecnica concreta corresponda a cada uno ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz a partir de texto en vietnamita y en ingles.
- Clonacion de voz zero-shot con una muestra de audio de aproximadamente 5 segundos.
- Soporte de code-switching: frases que mezclan vietnamita e ingles en un mismo enunciado.
- Variante student optimizada para CPU y variante teacher para maxima calidad.
- Streaming con tiempo hasta la primera salida inferior a 50 ms en los formatos ONNX/GGUF.
- Salida de audio a 24 kHz por defecto y 48 kHz mediante el modelo opcional DongLao-AudioSR.
- Control de parametros de sintesis: idioma, velocidad, tono y volumen (en la interfaz web y la API REST).
- 655 voces sinteticas predefinidas incluidas en el paquete, filtrables por idioma, genero y region (bac, trung, nam).
- Ejecucion en GPU o CPU, con o sin PyTorch (formatos ONNX y GGUF).
- Interfaz de linea de comandos, interfaz web y API REST integradas.
- Guardado y recarga de prompts de voz en archivos .npy.

## Casos de uso

- Atencion al cliente automatizada en vietnamita: el modelo sintetiza respuestas con una voz de marca consistente a partir de una unica grabacion de referencia, y soporta frases mixtas vi-en tipicas de soporte tecnico con terminos en ingles.
- Audiolibros y lectura de contenidos: el modelo student permite generar horas de audio en CPU a 18-28 veces el tiempo real, lo que reduce el coste de procesar libros completos sin depender de GPU.
- Sistemas de megafonia y avisos institucionales: las 655 voces predefinidas filtrables por region (bac, trung, nam) permiten elegir un acento adecuado para mensajes publicos en distintas zonas de Vietnam.
- Asistentes de voz para aplicaciones moviles o embebidas: los formatos GGUF (87-178 MiB de RAM) y ONNX (aproximadamente 430 MiB) permiten desplegar la sintesis en dispositivos sin GPU.
- Doblaje y localizacion de contenido bilingue: el soporte de code-switching permite locutar guiones que alternan vietnamita e ingles, como tutoriales de producto o material formativo.
- Accesibilidad y lectura de pantalla: la latencia inferior a 50 ms hasta la primera salida en streaming hace viable la lectura en tiempo real de notificaciones y mensajes para usuarios con discapacidad visual.
- Automatizacion de llamadas y notificaciones: mediante la API REST (`POST /api/voices` para registrar voces) se pueden generar mensajes de voz personalizados en pipelines de backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas de rendimiento publicadas son de inferencia y no comparativas: tiempo hasta la primera salida inferior a 50 ms en streaming (ONNX/GGUF), velocidad de 18-28 veces el tiempo real en 4 hilos de CPU y consumo de memoria de 87-178 MiB (GGUF) o aproximadamente 430 MiB (ONNX).

## Requisitos de hardware

- VRAM: no disponible. El modelo esta disenado para funcionar sin GPU; no se publican cifras de VRAM para la variante GPU.
- RAM en CPU: 87-178 MiB con GGUF y aproximadamente 430 MiB con ONNX.
- Rendimiento en CPU: 18-28 veces el tiempo real sobre 4 hilos, con TTFA inferior a 50 ms en streaming.
- GPU recomendadas: no disponibles. La model card indica que se usa GPU si esta disponible, pero no especifica modelos concretos.
- Cabe en cualquier equipo con CPU moderno: los requisitos de memoria de 87-178 MiB lo situan muy por debajo de los limites de cualquier portatil o placa embebida.
- Opciones de despliegue: paquete Python `donglaotts` (con extras `[torch]` y `[serve]`), ONNX Runtime, C++/GGUF, CLI `donglaotts say`, interfaz web y API REST con `donglaotts serve`. No se menciona soporte de vLLM, TGI, llama.cpp ni Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion zero-shot | Licencia | Despliegue sin GPU |
|---|---|---|---|---|---|
| DongLao-TTS v1 | 28,6M (student) | vi, en | Si (5 s de audio) | MIT | Si (ONNX, GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Es un sistema de texto a voz, no un modelo de lenguaje: no genera texto, razonamiento, codigo ni vision.
- La cobertura linguistica se limita a vietnamita e ingles; no se documenta soporte de otros idiomas.
- La calidad de la voz clonada hereda las condiciones de la muestra: la model card advierte que la muestra debe grabarse con microfono cercano, en sala silenciosa, sin musica de fondo ni reverberacion, con una sola persona hablando, porque el ruido de la muestra se transfiere a la voz generada.
- La muestra se recorta a 5 segundos, por lo que no se aprovecha audio de referencia mas largo.
- El modelo solo debe usarse con voces de personas que hayan dado su consentimiento; el uso indebido para suplantacion de identidad es un riesgo directo de la clonacion zero-shot.
- La calidad de la variante student es inferior a la teacher; la teacher es mas lenta.
- No se publican resultados de benchmarks objetivos, por lo que no hay evidencia comparativa de naturalidad o inteligibilidad.
- No se documentan sesgos concretos del modelo ni el proceso de filtrado de los datasets de 7000 horas totales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 17 de diciembre de 2026, por lo que es un lanzamiento muy reciente y poco contrastado en produccion.
- La licencia MIT permite uso comercial, pero no exime de las obligaciones legales sobre el consentimiento de las voces clonadas.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1
- Repositorio de codigo: https://github.com/DongLaoAI/donglao-tts
- Lista de voces: https://github.com/DongLaoAI/donglao-tts/blob/main/src/donglaotts/voices/voices.json
- Dataset vietnamita: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset vi-en: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Articulos referenciados por el autor: arXiv 2509.06926, arXiv 2306.06546, arXiv 2505.18825, arXiv 2406.11838, arXiv 2104.09864, arXiv 2505.16932, arXiv 2506.04152 (no se indica en la informacion proporcionada a que componente corresponde cada uno)
- Muestras de audio: https://huggingface.co/DongLao/DongLao-TTS-v1/resolve/main/samples/
