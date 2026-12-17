# DongLao/DongLao-TTS-v1-f16-gguf

## Resumen

DongLao-TTS-v1-f16-gguf es un modelo de síntesis de voz (text-to-speech) en formato GGUF con cuantización f16, publicado por el autor DongLao. Se trata de la conversión a GGUF del modelo base DongLao-TTS-v1, orientada a ejecución en CPU mediante un runtime en C++ sin dependencias de Python ni PyTorch en tiempo de inferencia. El modelo realiza clonación de voz zero-shot a partir de una muestra de audio de hasta 5 segundos, sin necesidad de reentrenamiento.

El modelo soporta vietnamita, inglés y code-switching entre ambos idiomas (frases mixtas), y está pensado para despliegues ligeros: la variante student tiene 28,6 millones de parámetros y el archivo GGUF f16 ocupa aproximadamente 77 MiB. Según la model card, alcanza una latencia inferior a 50 ms hasta el primer audio en modo streaming y una velocidad entre 15 y 25 veces el tiempo real sobre 4 hilos de CPU, con un consumo de RAM de entre 87 y 178 MiB.

La relevancia actual del modelo radica en su enfoque de despliegue en el borde (edge): permite TTS de calidad con clonación de voz en hardware sin GPU, con licencia MIT y código fuente completo disponible en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS con variantes student y teacher; la model card no detalla la arquitectura interna) |
| Parametros totales | 39.750.594 (metadatos del Hub); la variante student declara 28,6M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el prompt de voz se limita a 5 segundos de audio) |
| Tipos de cuantizacion | f16 (este repositorio); el modelo base dispone de otras variantes (ONNX, PyTorch) |
| Idiomas soportados | Vietnamita (vi), ingles (en) y code-switching vi-en |
| Licencia | MIT |
| Formato de pesos | GGUF (student-f16.gguf); encoder de voz en ONNX (repositorio separado) |
| Frecuencia de muestreo de salida | 24 kHz |
| Tamano del repositorio | 0,1 GB (aproximadamente 77 MiB el archivo GGUF f16) |
| Libreria | donglaotts |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo (tipo de transformer, mecanismo de atención o diseño del decoder acústico). Lo que sí se indica es que el sistema se compone de dos variantes: un modelo student ligero (28,6M de parámetros, usado por defecto) y un modelo teacher de mayor calidad. El pipeline incluye un encoder de voz independiente (VoiceEncoder) que convierte una muestra de audio de referencia en un prompt de voz codificado como matriz numpy de dimensiones [número de frames, 64].

El entrenamiento se realizó sobre dos datasets propios: DongLaoAudio-Vi-5000h (5.000 horas de vietnamita) y DongLaoAudio-Vi-En-2000h (2.000 horas de vietnamita-inglés). No se especifican en la información disponible el número total de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card referencia varios papers de arXiv (2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152), pero no se detalla qué innovación técnica concreta aporta cada uno. La innovación principal destacada es el runtime C++ para CPU con soporte de streaming y la conversión a GGUF/ONNX sin dependencia de PyTorch.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita, inglés y frases mixtas vi-en (code-switching).
- Clonación de voz zero-shot a partir de una muestra de audio de 3 a 10 segundos (se usa un máximo de 5 segundos, cortada en el punto de pausa más cercano).
- Voces predefinidas (presets) sintéticas, seleccionables por identificador (por ejemplo, `hoang-nam`), sin necesidad de grabación.
- Streaming de audio con latencia inferior a 50 ms hasta el primer audio.
- Ejecución en CPU mediante runtime C++ (biblioteca `libdtts_c.so`) sin Python ni PyTorch en inferencia.
- Soporte de múltiples formatos de entrada para la muestra de voz: wav, flac, ogg y mp3.
- Generación determinista mediante semilla (`seed`).
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada más allá del prompt de voz.

## Casos de uso

- Atención al cliente automatizada en vietnamita e inglés: el modelo puede generar respuestas habladas con una voz concreta (clonada o preset) en entornos sin GPU, con latencia inferior a 50 ms en streaming, adecuado para IVR y chatbots de voz.
- Lectura de notificaciones y avisos en aplicaciones móviles o dispositivos embebidos: el archivo GGUF de 77 MiB y el consumo de 87-178 MiB de RAM permiten integrarlo en dispositivos con recursos limitados.
- Audiolibros y contenido educativo en vietnamita: la clonación zero-shot permite mantener una voz consistente a lo largo de horas de texto con una única muestra de 5 segundos.
- Doblaje y localización de contenido vi-en: el soporte de code-switching permite leer frases que mezclan vietnamita e inglés de forma natural, útil en tutoriales y material técnico bilingüe.
- Sistemas de accesibilidad (lectura de pantalla): la ejecución en CPU sin GPU facilita el despliegue en equipos de escritorio y portátiles modestos.
- Generación de voces sintéticas para prototipado: los presets incluidos permiten generar audio sin grabar muestras, útil en pruebas y demos.
- Integración en pipelines de CI/CD o servidores REST: el proyecto incluye API REST y interfaz web en el repositorio de GitHub, lo que facilita su exposición como servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye mediciones de rendimiento (no benchmarks de calidad): latencia inferior a 50 ms hasta el primer audio en streaming, velocidad de 15 a 25 veces el tiempo real sobre 4 hilos de CPU, y consumo de RAM de 87-178 MiB en GGUF (aproximadamente 430 MiB en ONNX). La model card afirma que la calidad del formato f16 es equivalente a f32 según sus propias mediciones, pero no se proporcionan métricas objetivas (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU consume 87-178 MiB de RAM (GGUF) o aproximadamente 430 MiB (ONNX).
- GPU recomendadas: no disponibles; el modelo está optimizado para CPU. Puede ejecutarse en GPU según la model card, pero no se especifican modelos concretos.
- Cabe en cualquier GPU consumer y en CPU de gama baja; el runtime C++ requiere cmake y un compilador C++17 para compilarse una sola vez.
- Opciones de despliegue: runtime C++ propio (`libdtts_c.so`), librería Python `donglaotts` (con extra `[onnx]`), CLI `dtts_cli`, API REST y interfaz web incluidas en el repositorio de GitHub. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: menos de 50 ms hasta el primer audio en streaming; 15-25 veces el tiempo real en 4 hilos de CPU.
- El encoder de voz (VoiceEncoder) se descarga aparte: 3 archivos ONNX de aproximadamente 312 MiB en total, sin necesidad de PyTorch.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, se puede comparar con otros sistemas TTS de código abierto, pero sin datos objetivos de rendimiento:

| Modelo | Parametros | Idiomas | Licencia | Ejecucion en CPU |
|---|---|---|---|---|
| DongLao-TTS-v1-f16-gguf | 39,75M (student 28,6M) | vi, en | MIT | Si (runtime C++ GGUF) |
| Alternativas TTS open source | No disponible en la informacion | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con datasets propios de vietnamita e inglés, la cobertura de acentos y variedades dialectales puede ser limitada.
- Riesgo de alucinación: en TTS, el riesgo se manifiesta como pronunciación incorrecta o artefactos en textos fuera de dominio; la model card advierte que el ruido en la muestra de voz de referencia se propaga a la voz generada.
- Limitaciones de contexto o idioma: solo vietnamita e inglés (incluido code-switching); no se soportan otros idiomas. El prompt de voz se limita a 5 segundos.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; la model card exige usar únicamente voces de personas que hayan dado su consentimiento.
- Caveats para producción: el runtime C++ debe compilarse (cmake y C++17); el encoder de voz se descarga por separado (aproximadamente 312 MiB); la calidad del formato f16 se declara equivalente a f32 solo según mediciones propias del autor, sin benchmarks públicos; el número de descargas (68) y likes (0) indica un modelo reciente y poco validado por la comunidad.
- La model card está redactada principalmente en vietnamita, con una versión en inglés enlazada (README.en.md).

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1-f16-gguf
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Repositorio de código (entrenamiento, inferencia, REST API, interfaz web): https://github.com/DongLaoAI/donglao-tts
- Repositorio ONNX (encoder de voz): https://huggingface.co/DongLao/DongLao-TTS-v1-onnx
- Dataset vietnamita: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset vietnamita-inglés: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Papers referenciados en la model card (arXiv): 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152
