# drmhse/nano-edge-tts-standalone

## Resumen

nano-edge-tts-standalone es un modelo de síntesis de voz (text-to-speech) para inglés desarrollado por el usuario drmhse, destilado por destilación de conocimiento a partir de Kokoro-82M. Reduce los 82 millones de parámetros del modelo original a 3,26 millones (aproximadamente 1/25) y produce audio a 24 kHz manteniendo las 28 voces americanas y británicas de Kokoro. El modelo completo, con las 28 voces incluidas, ocupa 3,6 MB.

Su relevancia radica en la eficiencia: el autor reporta 217× tiempo real en un único núcleo de Apple M4, 42× tiempo real en una pestaña de navegador mediante WebAssembly, y 6 ms hasta el primer audio en una RTX A4000. Se distribuye con motores independientes para línea de comandos, navegador, Node, Python (solo NumPy), C/C++/Rust/Go/Swift/Zig y CUDA, lo que permite inferencia totalmente offline en CPU, ARM64, navegador y GPU sin servidor.

El repositorio tiene 1.977 descargas y 11 likes, con licencia Apache 2.0 y actualización el 29 de diciembre de 2026. Está pensado para despliegue en el borde (edge) y aplicaciones donde el tamaño y la latencia importan más que la fidelidad absoluta de la voz.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (destilada de Kokoro-82M; detalles internos no disponibles) |
| Parametros totales | 3,26 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; procesa texto de longitud variable, sin ventana declarada) |
| Tipos de cuantizacion | No disponible (pesos en ONNX; no se listan variantes de cuantización) |
| Idiomas soportados | Inglés (variedades americana y británica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (el repositorio incluye también binarios ejecutables y librerías; tamaño total del repo 1,0 GB) |

## Arquitectura y entrenamiento

El modelo es el resultado de una destilación de conocimiento de Kokoro-82M a una red de 3,26 millones de parámetros. La model card no detalla la topología interna (capas, dimensiones, mecanismo de atención o componente vocoder), pero sí indica que conserva las 28 voces de Kokoro y su calidad medida mediante puntuación automática de naturalidad. El audio de salida es a 24 kHz.

No se especifican en la información disponible el número de tokens o horas de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor enfatiza que el paquete incluye diccionarios de pronunciación (la mayor parte del tamaño descargado: 9 MB en versión compacta o 19 MB en versión completa en navegador; 31-36 MB en binarios de escritorio), y que el motor de inferencia ocupa menos de 1 MB (4 MB en CUDA).

## Capacidades

- Síntesis de voz en inglés a 24 kHz con 28 voces americanas y británicas (por ejemplo af_heart, am_michael, bf_emma, am_fenrir, bm_george, af_bella).
- Normalización de texto con números, importes, horas, direcciones de correo y unidades (se muestran ejemplos con teléfonos, horas, temperaturas y tiempos de receta).
- Inferencia en tiempo real y streaming (42× tiempo real en navegador; 217× en un núcleo M4).
- Ejecución offline sin servidor en múltiples plataformas: macOS Apple silicon, Linux x86-64, Linux ARM64, Windows e Intel Mac.
- Despliegue en WebAssembly para navegador (paquete npm de 9 MB, cacheado tras la primera carga).
- Uso desde línea de comandos (`nano6`), Python (solo NumPy), Node, C/C++/Rust/Go/Swift/Zig y librería CUDA para GPU Nvidia.
- Procesamiento de textos largos aprovechando todos los núcleos de CPU (un M4 de diez núcleos genera una hora de audio en 6 segundos).
- No se documentan capacidades de clonación de voz, control de emoción, multilingüismo ni tool calling.

## Casos de uso

- Lectura de documentos y libros en local: el binario `nano6` acepta un fichero de texto (`-f chapter.txt`) y genera un WAV completo; útil para convertir capítulos o informes en audio sin conexión y sin coste de API.
- Accesibilidad web: el paquete WebAssembly de 9 MB permite leer en voz alta contenido de una página en el propio navegador del usuario, sin enviar texto a ningún servidor, lo que reduce riesgos de privacidad.
- Asistencia por voz en aplicaciones de escritorio: integración mediante la librería C desde aplicaciones nativas en C, C++, Rust, Go, Swift o Zig para generar avisos o respuestas habladas con latencia de milisegundos.
- Automatización de tareas con scripts y cron: uso desde línea de comandos o pipes (`echo ... | ./nano6 -o - | ffplay`) para anuncios de estado, alertas de monitorización o resúmenes periódicos en servidores Linux ARM64 (Raspberry Pi 5, AWS Graviton2).
- Sistemas embebidos y dispositivos de borde: con 3,6 MB de modelo y motor inferior a 1 MB, cabe en dispositivos con recursos muy limitados donde no es viable un TTS en la nube ni un modelo de 82 M.
- Servicios de backend en Python: `nano6.py` solo requiere NumPy, por lo que puede incrustarse en un backend sin dependencias pesadas para generar locuciones bajo demanda con la librería CUDA si hay GPU Nvidia.
- Prototipado y pruebas de UX: el playground web del autor permite probar voces y entradas (teléfonos, horas, recetas) antes de integrar el modelo en producción.

## Benchmarks y rendimiento

La model card no incluye tablas numéricas de benchmarks estándar (tipo MMLU o similares, que no aplican a un modelo TTS). Sí aporta métricas de rendimiento declaradas por el autor:

| Metrica | Valor |
|---|---|
| Tamano del modelo con 28 voces | 3,6 MB |
| Velocidad en un nucleo Apple M4 | 217× tiempo real |
| Velocidad en pestana de navegador | 42× tiempo real |
| Latencia hasta el primer audio (RTX A4000) | 6 ms |
| Una hora de audio en M4 de 10 nucleos | 6 s |
| Una hora de audio en un nucleo de portatil | 17 s |
| Comparacion con Kokoro-82M | Igual puntuacion automatica de naturalidad (sin valor numerico publicado) |
| Diccionarios compactos vs completos | 264 de 25.600 palabras mal reconocidas frente a 259 |

No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 3,6 MB (pesos ONNX) y el motor CUDA 4 MB; el consumo de VRAM no se detalla, pero es despreciable frente a cualquier GPU moderna (el resto del espacio lo ocupan los diccionarios de pronunciación, 9-19 MB).
- GPU recomendadas: RTX A4000 (6 ms hasta el primer audio según el autor); no se listan otras GPU, aunque la librería CUDA es genérica para Nvidia.
- CPU: funciona en CPU sin GPU. En Apple M4 alcanza 217× tiempo real por núcleo; en navegador 42×; en Raspberry Pi 5 y AWS Graviton2 está soportado el binario ARM64.
- Cabe en cualquier GPU de consumo (incluso en CPU y en navegador), dado el tamaño de 3,6 MB.
- Opciones de despliegue: binario `nano6` (macOS Apple silicon, Linux x86-64, Linux ARM64, Windows), paquete npm con WebAssembly, `nano6.py` con NumPy, librería C, librería CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS de este tipo).
- Latencia y throughput: 6 ms hasta el primer audio en RTX A4000; 217× tiempo real en un núcleo M4; 42× en navegador; una hora de audio en 6 segundos con diez núcleos M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nano-edge-tts-standalone | 3,26 M | 24 kHz, inglés (28 voces) | Apache 2.0 | Hugging Face, npm, binarios | Destilado de Kokoro-82M; 3,6 MB |
| Kokoro-82M | 82 M | 24 kHz, inglés (28 voces) | Apache 2.0 | Hugging Face | Modelo base; 25× más grande; misma naturalidad reportada |
| Otros TTS locales (Piper, Coqui, etc.) | No disponible | No disponible | No disponible | No disponible | No se incluyen datos en la información proporcionada |

La única comparativa con datos explícitos en la model card es frente a Kokoro-82M: nano-edge-tts conserva las 28 voces y, según el autor, iguala la puntuación automática de naturalidad con 1/25 de los parámetros.

## Limitaciones y advertencias

- Solo inglés (americano y británico); no se declara soporte para otros idiomas, lo que impide usarlo directamente en castellano.
- La calidad se evalúa mediante puntuación automática de naturalidad: no se aportan métricas perceptuales (MOS) humanas ni comparaciones con sistemas de mayor tamaño.
- Los diccionarios compactos (9 MB) producen más errores en palabras poco comunes que los completos (19 MB): 264 frente a 259 palabras mal reconocidas de 25.600 en la prueba del autor, con diferencias en nombres raros.
- El repositorio es de un autor individual (drmhse) con 11 likes y 1.977 descargas; conviene validar estabilidad y mantenimiento antes de usarlo en producción.
- No se documentan sesgos de voz, control de emoción, clonación de voz ni gestión de textos fuera de dominio; la pronunciación de nombres propios y extranjerismos puede fallar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Kokoro-82M debe verificarse igualmente (también Apache 2.0 según la información disponible).
- El código de los motores se distribuye como binarios y paquetes (npm, librería C, CUDA); revisar compatibilidad de versiones (macOS 12+, AVX2, glibc 2.17+ en Linux).
- El modelo está etiquetado con `custom_code`, por lo que puede requerir código personalizado al cargarse en algunos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drmhse/nano-edge-tts-standalone
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Playground web: https://www.drmhse.com/projects/nano-edge-tts/
- Binario macOS Apple silicon: https://huggingface.co/drmhse/nano-edge-tts-standalone/resolve/main/bin/darwin-aarch64/nano6
- Muestras de audio: https://huggingface.co/drmhse/nano-edge-tts-standalone/resolve/main/samples/
