# DongLao/DongLao-TTS-v1-onnx

## Resumen

DongLao-TTS-v1-onnx es la versión exportada a ONNX de DongLao-TTS-v1, un sistema de síntesis de voz (text-to-speech) con clonación de voz zero-shot desarrollado por DongLao. El modelo convierte texto en audio imitando la voz de cualquier persona a partir de una muestra de grabación de unos 5 segundos, sin necesidad de reentrenamiento. Soporta vietnamita, inglés y frases con mezcla de ambos idiomas (code-switching), lo que lo hace especialmente útil para el mercado vietnamita.

La relevancia de esta variante ONNX radica en que elimina la dependencia de PyTorch y permite ejecución en CPU: la versión student tiene 28,6 millones de parámetros y alcanza una velocidad de 15 a 25 veces el tiempo real en 4 hilos de CPU, con un consumo de memoria de aproximadamente 430 MiB en ONNX (87-178 MiB en GGUF). El modelo se distribuye bajo licencia MIT, con un repositorio de 0,5 GB, y ofrece tanto síntesis en streaming como por lotes, además de un catálogo de voces predefinidas sintéticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz; la model card no detalla la arquitectura interna) |
| Parametros totales | 28,6 M (versión student) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la muestra de voz de referencia se limita a 5 segundos) |
| Tipos de cuantizacion | ONNX y GGUF (tamaños concretos de cuantización no disponibles) |
| Idiomas soportados | Vietnamita (vi), inglés (en) y mezcla vi-en |
| Licencia | MIT |
| Formato de pesos | ONNX (variante principal); GGUF disponible según la model card |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, mecanismo de atención o componentes del codificador de voz). Se sabe que existe una variante student de 28,6 millones de parámetros, optimizada para velocidad e inferencia en CPU, y una variante teacher de mayor calidad. El modelo base DongLao-TTS-v1 fue entrenado sobre dos datasets propios: DongLaoAudio-Vi-5000h (5000 horas de audio en vietnamita) y DongLaoAudio-Vi-En-2000h (2000 horas de audio en vietnamita e inglés), lo que suma unas 7000 horas de datos de entrenamiento.

La clonación de voz es zero-shot: el sistema codifica una muestra de referencia de hasta 5 segundos (cortada en el punto de pausa más cercano para evitar cortes a mitad de palabra) y reutiliza esa representación para sintetizar cualquier texto nuevo. El modelo soporta code-switching, es decir, frases que alternan vietnamita e inglés dentro de una misma oración, y genera audio a 24 kHz. La model card cita varios papers de referencia (arXiv 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152), aunque no se especifica en la información disponible qué técnica concreta implementa cada uno.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en vietnamita, inglés o mezcla de ambos.
- Clonación de voz zero-shot: imita la voz de cualquier hablante a partir de una muestra de 3-10 segundos (se usan hasta 5 segundos), sin reentrenamiento.
- Code-switching: lectura natural de frases que combinan vietnamita e inglés en una misma oración.
- Catálogo de voces predefinidas sintéticas (presets) seleccionables por identificador, con variedad de género, edad y timbre.
- Streaming de audio: la model card indica que el primer fragmento de voz se genera en menos de 50 ms en modo streaming.
- Síntesis por lotes (batch).
- Ejecución sin PyTorch mediante ONNX, orientada a CPU; también existe soporte GPU.
- Codificación de voice prompts reutilizables: una muestra se codifica una vez (unos 0,55 segundos) y se guarda en disco para reutilizarla.
- No se mencionan capacidades de visión, audio de entrada distinto de la muestra de referencia, ni tool calling (no aplica a un modelo TTS).

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo puede generar respuestas habladas en vietnamita con una voz corporativa clonada a partir de una muestra de 5 segundos, y su bajo consumo (unos 430 MiB en ONNX) permite desplegarlo en servidores sin GPU para gestionar volumen alto de llamadas.
- Audiolibros y narración de contenidos: con el catálogo de voces predefinidas (voces femeninas de distintas edades y timbres) se pueden narrar textos largos en vietnamita o inglés sin necesidad de grabar a un locutor, usando síntesis por lotes.
- Asistentes de voz embebidos en dispositivos: la variante ONNX/GGUF funciona en CPU con 87-178 MiB de RAM (GGUF), lo que la hace apta para dispositivos con recursos limitados que necesitan TTS local sin GPU.
- Generación de avisos y notificaciones personalizadas: el modelo puede sintetizar mensajes con la voz de un usuario concreto (por ejemplo, recordatorios o alertas) clonando su voz a partir de una grabación breve, con latencia de primer audio inferior a 50 ms en streaming.
- DoBlaje y localización de contenido vi-en: gracias al code-switching, puede leer guiones que mezclan vietnamita e inglés (por ejemplo, tutoriales tecnológicos con términos en inglés) manteniendo una voz consistente.
- Integración en pipelines de aplicaciones web mediante REST API: el repositorio del proyecto incluye API REST y interfaz web, lo que permite conectar el TTS a flujos de generación de contenido o chatbots con salida de voz.
- Accesibilidad: lectura en voz alta de textos para personas con discapacidad visual, con la ventaja de poder elegir entre voces predefinidas o clonar una voz familiar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de rendimiento de inferencia: primer fragmento de audio en menos de 50 ms en streaming, velocidad de 15-25 veces el tiempo real en 4 hilos de CPU, y consumo de memoria de 87-178 MiB (GGUF) o aproximadamente 430 MiB (ONNX).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la variante ONNX orientada a CPU; no se especifica VRAM para la variante GPU.
- GPU recomendadas: no disponibles; el modelo está optimizado para CPU, aunque la model card indica que también puede ejecutarse en GPU.
- Cabe en CPU consumer: sí, es su escenario principal; funciona en CPU con 4 hilos y un consumo de memoria de aproximadamente 430 MiB (ONNX) o 87-178 MiB (GGUF).
- Opciones de despliegue: librería `donglaotts` con extra `[onnx]` (`pip install "donglaotts[onnx]"`), formato GGUF (C++), API REST y interfaz web incluidas en el repositorio del proyecto (https://github.com/DongLaoAI/donglao-tts).
- Latencia y throughput estimados: primer fragmento en menos de 50 ms en streaming; 15-25 veces el tiempo real en 4 hilos de CPU; codificación de un voice prompt en aproximadamente 0,55 segundos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada que permitan contrastar DongLao-TTS-v1-onnx con alternativas de la misma categoría (TTS zero-shot multilingüe). Los datos disponibles solo permiten señalar sus rasgos diferenciales: licencia MIT, soporte específico de vietnamita e inglés con code-switching, y una variante ONNX/GGUF ejecutable en CPU con 28,6 M de parámetros.

## Limitaciones y advertencias

- La calidad de la voz clonada depende de la muestra de referencia: la model card advierte que el ruido, la música de fondo o la reverberación en la grabación se transmiten a la voz generada; se recomienda grabar en habitación silenciosa y cerca del micrófono.
- La muestra de referencia debe contener un solo hablante y durar entre 3 y 10 segundos (se usan como máximo 5); el silencio prolongado al inicio del archivo se elimina.
- Consideraciones éticas y legales: la model card indica explícitamente que solo debe usarse la voz de personas que hayan dado su consentimiento; la clonación de voz sin consentimiento puede tener implicaciones legales.
- Riesgo de uso indebido (suplantación de voz, deepfakes de audio): no se describen mecanismos de marca de agua o detección en la información disponible.
- Cobertura lingüística limitada a vietnamita e inglés; no se menciona soporte para otros idiomas.
- La arquitectura interna no está documentada en la model card, lo que dificulta evaluar su comportamiento fuera de los casos descritos.
- El modelo no es un modelo de lenguaje: no realiza razonamiento, generación de texto ni tool calling; su única función es convertir texto en voz.
- La licencia MIT permite uso comercial, pero las restricciones sobre el uso de voces clonadas dependen de la legislación aplicable y del consentimiento de los hablantes.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1-onnx
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Repositorio del proyecto (código de entrenamiento, inferencia, API REST y web): https://github.com/DongLaoAI/donglao-tts
- Dataset DongLaoAudio-Vi-5000h: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset DongLaoAudio-Vi-En-2000h: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Papers citados en la model card: arXiv 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152
