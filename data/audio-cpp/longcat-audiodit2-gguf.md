# audio-cpp/LongCat-AudioDiT2-GGUF

## Resumen

LongCat-AudioDiT2 NAR 3.5B DMDR es un modelo de síntesis de voz (text-to-speech) desarrollado por Meituan LongCat, distribuido en formato GGUF por el proyecto audio-cpp para su uso con la librería audio.cpp. El modelo sintetiza habla en inglés y chino y permite clonación de voz zero-shot a partir de una muestra de referencia. Esta ficha cubre el checkpoint NAR (non-autoregressive) de 3.5B parámetros en su variante DMDR, que es el único incluido en estos paquetes; los checkpoints AR y NFT son modelos separados y no forman parte de esta distribución.

La relevancia de esta publicación es doble. Por un lado, expone un modelo TTS de Meituan con licencia MIT, lo que facilita su uso comercial. Por otro, lo empaqueta en GGUF autocontenido para audio.cpp, eliminando la dependencia de un runtime Python u ONNX en inferencia. Cada paquete incluye el checkpoint fusionado, el codificador de texto UMT5, el tokenizador y el VAE de forma de onda, de modo que la generación se ejecuta íntegramente en C++.

El modelo produce audio mono a 24 kHz mediante un esquema de dos pasadas entrenado y está pensado para despliegues offline (no streaming). Su implementación en audio.cpp reside en una rama de desarrollo no fusionada en main, y el autor advierte que se añadió principalmente por su arquitectura y bloques reutilizables, sin compromiso de soportar otras variantes ni de optimizar más el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) no autorregresiva con VAE de forma de onda y codificador de texto UMT5 |
| Parametros totales | 3.5B (checkpoint NAR DMDR) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (proyecciones F16, VAE y acondicionamiento numérico F32) y Q8_0 (proyecciones Q8_0, VAE y acondicionamiento F32) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | MIT (checkpoint de Meituan); codificador UMT5 y tokenizador bajo Apache-2.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS no autorregresivo basado en un diffusion transformer (DiT) de 3.5B parámetros en su variante DMDR. La generación combina tres componentes: un codificador de texto UMT5 (Google, Apache-2.0) que procesa el texto de entrada, el transformer de difusión que produce la representación latente y un VAE de forma de onda que decodifica a audio mono a 24 kHz. La síntesis emplea el esquema de dos pasadas con el que fue entrenado el modelo.

Los paquetes GGUF fusionan el checkpoint NAR 3.5B DMDR junto con el codificador de texto, el tokenizador y el VAE, de modo que no se requiere descargar componentes por separado ni disponer de Python u ONNX en tiempo de inferencia. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. Los checkpoints AR (autorregresivo) y NFT son modelos independientes y no están incluidos.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés y chino con salida mono a 24 kHz.
- Clonación de voz zero-shot a partir de un audio de referencia y su transcripción.
- Procesamiento de texto largo mediante troceado automático (por defecto 200 puntos de código Unicode por fragmento).
- Codificación de la referencia una sola vez por petición en tareas de clonación.
- Inferencia autocontenida en C++ sin runtime Python ni ONNX.
- Ejecución en backends CUDA, CPU y Vulkan (verificados en la validación del autor).
- Generación offline, no en streaming.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Síntesis de locuciones para audiolibros y contenido largo: el troceado automático en fragmentos de 200 puntos de código permite procesar textos extensos; una prueba de siete fragmentos generó 74,07 segundos de audio.
- Clonación de voz para doblaje o personalización: con una muestra de referencia y su transcripción se obtiene una voz sintética consistente, útil para prototipos de asistentes con voz de marca.
- Integración en aplicaciones C++ nativas: al ser GGUF autocontenido y no requerir Python, encaja en software de escritorio o embebido que ya use audio.cpp.
- Generación de avisos y mensajes hablados en inglés o chino: el modelo sintetiza frases cortas con una sola llamada, adecuado para sistemas de anuncios o interfaces de voz.
- Evaluación e investigación de arquitecturas TTS: el autor lo publica por sus bloques reutilizables, lo que sirve para estudiar DiT no autorregresivos con VAE en un pipeline reproducible.
- Pruebas de accesibilidad: conversión de texto a voz para lectores de pantalla en entornos con recursos limitados, usando la variante Q8_0 que reduce el uso de VRAM.

## Benchmarks y rendimiento

Datos de validación publicados por el autor (10 de diciembre de 2026, RTX 5090, Linux, ocho hilos de CPU, build CUDA Debug, semilla 1024). Inglés: 10,581 s de audio; clonación en chino: 11,520 s.

| Implementación | RTF / RTFx inglés | RTF / RTFx clonación | VRAM pico | VRAM retenida |
|---|---|---|---|---|
| Python oficial | 0,01026 / 97,47× | 0,01309 / 76,39× | 16.140 MiB | 16.140 MiB |
| audio.cpp F16 | 0,00722 / 138,50× | 0,00999 / 100,10× | 9.966 MiB | 9.966 MiB |
| audio.cpp Q8_0 | 0,00828 / 120,77× | 0,01040 / 96,15× | 6.774 MiB | 6.774 MiB |

Las salidas en inglés y chino transcriben el texto de entrada completo con Qwen3-ASR 1.7B Q8_0 (la puntuación china difiere). Peticiones repetidas tras cambiar la forma del texto o del contexto producen WAV idénticos. No se han publicado resultados de benchmarks estándar (tipo MMLU o HumanEval, no aplicables a TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9.966 MiB en pico con F16 y 6.774 MiB con Q8_0 (medido en RTX 5090 con audio.cpp).
- GPU recomendadas: RTX 5090 (medida por el autor); por consumo de VRAM, una GPU con 10-12 GB o más cubre F16, y con 8 GB o más cubre Q8_0.
- Cabe en GPU de consumo: sí, Q8_0 en tarjetas de 8 GB y F16 en tarjetas de 10-12 GB, según las cifras de VRAM pico.
- Opciones de despliegue: audio.cpp mediante `audiocpp_cli` con backend CUDA, CPU o Vulkan; la implementación está en la rama feature/longcat-audiodit2, no fusionada en main.
- Tamaños de paquete: F16 7,55 GiB y Q8_0 4,43 GiB (repo de 12,9 GB en total).
- Latencia y throughput: RTF de 0,00722 (F16) y 0,00828 (Q8_0) en inglés, es decir, entre 120× y 138× más rápido que tiempo real en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LongCat-AudioDiT2 NAR 3.5B DMDR (esta ficha) | 3,5B | en, zh | MIT | GGUF (audio.cpp) | TTS no autorregresivo con clonación zero-shot; RTFx 120-138× en RTX 5090 |
| LongCat-AudioDiT2 AR | no disponible | en, zh | MIT (upstream) | checkpoint original | Checkpoint autorregresivo separado, no incluido en estos paquetes |
| LongCat-AudioDiT2 NFT | no disponible | en, zh | MIT (upstream) | checkpoint original | Checkpoint NFT separado, no incluido en estos paquetes |
| Otros modelos TTS de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Implementación en rama de desarrollo (feature/longcat-audiodit2) no fusionada en main de audio.cpp; puede cambiar sin aviso.
- El autor advierte que no planea soportar otras variantes ni seguir optimizando el rendimiento; solo se incluye el checkpoint NAR DMDR.
- Generación offline, no en streaming, lo que limita su uso en对话 interactivo en tiempo real.
- Solo inglés y chino; no se documentan otros idiomas.
- Solo dos cuantizaciones disponibles (F16 y Q8_0); no hay versiones de menor precisión para hardware muy limitado.
- Riesgo de alucinación o artefactos en la voz clonada y posible sensibilidad a la calidad de la muestra de referencia; conviene validar con ASR como hizo el autor.
- Uso responsable de la clonación de voz: riesgo de suplantación; la licencia MIT no exime de obligaciones legales sobre consentimiento y derechos de imagen.
- Obligación de conservar LICENSE, LICENSE-APACHE-2.0 y THIRD_PARTY_NOTICES.txt por los componentes UMT5 (Apache-2.0).
- No se dispone de información sobre sesgos del dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/audio-cpp/LongCat-AudioDiT2-GGUF
- Pesos F16: https://huggingface.co/audio-cpp/LongCat-AudioDiT2-GGUF/resolve/main/longcat-audiodit2-nar-3.5b-dmdr-f16.gguf
- Pesos Q8_0: https://huggingface.co/audio-cpp/LongCat-AudioDiT2-GGUF/resolve/main/longcat-audiodit2-nar-3.5b-dmdr-q8_0.gguf
- Checkpoint original (DMDR): https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B/tree/main/dmdr
- Código upstream: https://github.com/meituan-longcat/LongCat-AudioDiT2
- audio.cpp: https://github.com/0xShug0/audio.cpp
- Rama de implementación: https://github.com/0xShug0/audio.cpp/tree/feature/longcat-audiodit2
