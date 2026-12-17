# DongLao/DongLao-TTS-v1

## Resumen

DongLao-TTS v1 es un sistema de síntesis de voz (text-to-speech) neuronal con capacidad de clonación de voz zero-shot, desarrollado por DongLao. Convierte texto en audio en vietnamita, inglés y frases mezcladas de ambos idiomas (code-switching), imitando la voz de cualquier persona a partir de una muestra de audio de aproximadamente 5 segundos, sin necesidad de reentrenamiento.

El modelo se distribuye en dos variantes: un student de 28,6 millones de parámetros, pensado para inferencia rápida en CPU (15-25 veces más rápido que tiempo real en 4 hilos, con consumo de 87-178 MiB en GGUF o unos 430 MiB en ONNX), y un teacher de mayor calidad pero más lento. El repositorio ocupa 1,9 GB e incluye pesos en formato safetensors, con soporte para exportación a ONNX y GGUF, streaming y despliegue mediante REST API o interfaz web.

Su relevancia radica en ofrecer clonación de voz zero-shot de calidad utilizable en hardware modesto sin GPU, algo poco habitual en modelos TTS multilingües con code-switching vietnamita-inglés, todo bajo licencia MIT y con código de entrenamiento e inferencia abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS neuronal con codificador de voz y variantes student/teacher) |
| Parámetros totales | 28,6 M (variante student); teacher: no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (TTS); ventana de referencia de voz de hasta 5 segundos |
| Tipos de cuantización | GGUF (87-178 MiB), ONNX (~430 MiB), PyTorch safetensors |
| Idiomas soportados | Vietnamita (vi), inglés (en), y mezcla vi-en |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, GGUF |
| Frecuencia de muestreo de salida | 24 kHz |
| Librería | donglaotts (PyTorch) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, diseño del codificador de voz o del decodificador acústico). Se sabe que emplea un esquema de dos variantes, student y teacher, donde el student de 28,6 M de parámetros está optimizado para velocidad en CPU y el teacher prioriza calidad. El sistema incluye un módulo de codificación de voz (encode_voice) que transforma una muestra de audio de 3-10 segundos en un voice prompt reutilizable, truncado a 5 segundos en el punto de pausa más cercano para evitar cortes a mitad de palabra.

El entrenamiento se realizó sobre dos conjuntos de datos propios: DongLaoAudio-Vi-5000h (5000 horas de vietnamita) y DongLaoAudio-Vi-En-2000h (2000 horas de vietnamita-inglés). No se especifican el número total de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card referencia varios artículos de arXiv (2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152), pero no se indica cuáles corresponden a cada componente arquitectónico.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita, inglés y frases con code-switching vi-en.
- Clonación de voz zero-shot a partir de una muestra de audio de 3-10 segundos (ventana efectiva de 5 segundos).
- Voces predefinidas (presets) sintéticas sin necesidad de grabación: al menos seis voces femeninas identificadas (Như Ái, Lan Anh, Thu Hà, Minh Thư, Bảo Ngọc, Khánh Linh) y una voz masculina (Hoàng Nam).
- Streaming con latencia del primer fragmento inferior a 50 ms en modo streaming.
- Control de parámetros de síntesis: idioma, velocidad, tono y volumen (según la interfaz web/REST).
- Reutilización de voice prompts guardados en disco (.npy) para evitar recodificar la referencia.
- Interfaz de línea de comandos (donglaotts say), REST API y interfaz web.
- No se mencionan capacidades de tool calling, agentes, visión, audio de entrada más allá de la referencia de voz, ni modo de razonamiento.

## Casos de uso

- Atención al cliente automatizada en vietnamita e inglés: el modelo puede generar respuestas habladas con una voz de marca consistente clonada a partir de una grabación de 5 segundos, manteniendo el mismo timbre en conversaciones multi-turno mediante voice prompts guardados.
- Audiolibros y narración de contenido: síntesis de texto largo en vietnamita o inglés con voces predefinidas o clonadas, controlando velocidad y tono desde la REST API para adaptarse a distintos géneros.
- Sistemas de megafonía y avisos en comercios o transporte: el bajo consumo en CPU (87-178 MiB en GGUF) permite ejecutar el modelo en dispositivos embebidos sin GPU para anuncios en tiempo real con code-switching vi-en.
- Accesibilidad y lectura de pantalla: integración en aplicaciones de lectura que convierten texto en audio con la voz preferida del usuario, clonada a partir de una muestra grabada una sola vez.
- Doblaje y localización de contenido: generación de pistas de voz en vietnamita o inglés para vídeos y materiales formativos, con voces sintéticas predefinidas que evitan problemas de derechos de imagen.
- Asistentes de voz para aplicaciones móviles o IVR: despliegue mediante ONNX (~430 MiB) o GGUF para respuestas habladas de baja latencia (primer fragmento en menos de 50 ms en streaming) en entornos sin GPU.
- Prototipado de productos de voz: la REST API y la interfaz web permiten probar voces, ajustar parámetros y exportar audio sin escribir código, útil para validar experiencias de usuario antes de integrar el modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de eficiencia: 28,6 M de parámetros en el student, primer fragmento en menos de 50 ms en streaming, 15-25 veces más rápido que tiempo real en 4 hilos de CPU, y consumos de memoria de 87-178 MiB (GGUF) y aproximadamente 430 MiB (ONNX).

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; en CPU el consumo es de 87-178 MiB (GGUF) o unos 430 MiB (ONNX). El consumo en GPU no está especificado.
- GPU recomendadas: no se indican modelos concretos; la model card menciona que usa GPU si está disponible, pero está optimizado para CPU.
- Compatibilidad con GPU de consumo: no disponible como dato explícito; al ser un modelo de 28,6 M de parámetros en su variante student, es previsible que quepa en cualquier GPU de consumo, aunque no se confirma.
- Opciones de despliegue: PyTorch (librería donglaotts), ONNX, GGUF (C++), REST API (donglaotts serve), interfaz web, línea de comandos.
- Latencia y throughput: primer fragmento en menos de 50 ms en streaming; 15-25 veces tiempo real en 4 hilos de CPU. No se especifican cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con otros modelos TTS. Como referencia cualitativa de la categoría, los sistemas TTS zero-shot multilingües habituales (por ejemplo, modelos basados en clonación de voz con referencias de pocos segundos) suelen manejar ventanas de referencia de 3-10 segundos y frecuencias de 16-24 kHz; DongLao-TTS v1 se sitúa en 24 kHz con soporte específico de code-switching vietnamita-inglés y licencia MIT, pero no hay cifras comparativas verificables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; la calidad de la voz clonada depende de la muestra de referencia y puede heredar ruido, acento o características del audio original.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la síntesis puede producir pronunciaciones incorrectas en palabras poco frecuentes o en code-switching complejo; no se reportan tasas de error.
- Limitaciones de idioma: solo vietnamita e inglés; no hay soporte declarado para otros idiomas, incluido el español.
- Limitaciones de contexto de voz: la referencia se limita a 5 segundos efectivos; muestras más largas se truncan en la pausa más cercana.
- Restricciones de licencia: MIT permite uso comercial, pero la model card advierte de usar únicamente voces de personas que hayan dado su consentimiento; la clonación de voz sin consentimiento puede tener implicaciones legales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación comunitaria; no se publican benchmarks de calidad (MOS, WER) ni pruebas de robustez; la variante teacher no tiene tamaño ni requisitos documentados.
- La documentación está principalmente en vietnamita, con un README en inglés; no hay versión en español.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1
- Repositorio GitHub: https://github.com/DongLaoAI/donglao-tts
- Dataset vietnamita: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset vietnamita-inglés: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Artículos referenciados en la model card (arXiv): 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152
- Muestras de audio: https://huggingface.co/DongLao/DongLao-TTS-v1/resolve/main/samples/ (subcarpetas vi, en, mix)
