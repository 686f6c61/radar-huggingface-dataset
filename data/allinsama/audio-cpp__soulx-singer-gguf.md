# Allinsama/audio-cpp__SoulX-Singer-GGUF

## Resumen

SoulX-Singer GGUF es una conversión a GGUF del modelo SoulX-Singer de Soul-AILab, desarrollada por Allinsama para la librería audio.cpp. Se trata de un sistema de síntesis de voz cantada (SVS, singing voice synthesis) y conversión de voz cantada (SVC, singing voice conversion) que produce audio mono a 24 kHz. El modelo base tiene 114.073.663 parámetros y el repositorio ocupa 6,7 GB con pesos en formato GGUF.

El modelo resuelve dos tareas de generación de audio vocal: sintetizar voz cantada a partir de metadatos de fonemas y notas, y convertir la voz de una grabación cantada hacia la identidad de otra voz de referencia. Incorpora además ROSVOT como herramienta separada de preprocesamiento de notas cantadas. Su relevancia actual radica en que ofrece una implementación offline en C++ mediante audio.cpp con backends CUDA, Vulkan y CPU, con cuantización mixta Q8_0 que reduce el uso de VRAM y el tiempo de generación respecto a la inferencia FP16 en Python.

Según los datos de la model card, el modelo soporta mandarín, inglés y cantonés en SVS y SVC. La inferencia es offline, no en streaming en tiempo real. La licencia es Apache 2.0 y los pesos se distribuyen como archivos GGUF separados para las tareas de SVS y SVC, en variantes F16 y Q8_0 mixta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base usa DiT, matrix de atención/denoising, vocoder Vocos y encoder Whisper-base en SVC) |
| Parametros totales | 114.073.663 |
| Parametros activos | no es MoE; no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q8_0 mixta (cuantiza matrices del DiT; Vocos en FP16; normalización, condicionamiento y convoluciones en FP32) |
| Idiomas soportados | mandarín, inglés y cantonés (según la model card); el campo `language` del Hub no está disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo base SoulX-Singer emplea un bloque de denoising con arquitectura DiT como componente principal, un vocoder Vocos para convertir la representación latente en audio, y en la variante SVC incluye un encoder de contenido Whisper-base en FP32 junto a un extractor de tono RMVPE. La cuantización Q8_0 mixta de este repo solo convierte las matrices del DiT, mientras que Vocos permanece en FP16 y las capas de normalización, condicionamiento y convolución se mantienen en FP32 para preservar la calidad. ROSVOT se suministra como paquete GGUF independiente para el preprocesamiento de notas de canto.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La inferencia se realiza con 32 pasos de Euler por defecto y escala de guía 3, con opciones como `num_steps`, `guidance_scale`, `pitch_shift` y `seed`. En SVS el control por defecto es `control=melody`, pudiendo cambiarse a `control=score` para seguir las alturas de las notas. El ajuste automático de tono está desactivado por defecto y se habilita con `auto_pitch_shift=true`.

## Capacidades

- Síntesis de voz cantada (SVS) a 24 kHz mono a partir de metadatos de fonemas y notas en el formato upstream.
- Conversión de voz cantada (SVC) de una grabación vocal aislada hacia la identidad de una voz de referencia a 24 kHz mono.
- Soporte multilingüe en SVS y SVC para mandarín, inglés y cantonés.
- Control por melodía (`control=melody`) o por partitura/pitch (`control=score`), con tamaño de paso de Euler configurable, escala de guía, seed y desplazamiento de tono.
- Ajuste automático de tono opcional (`auto_pitch_shift=true`).
- Preprocesamiento de notas de canto mediante ROSVOT, distribuido en un paquete GGUF separado.
- Inferencia offline en backends CUDA, Vulkan y CPU mediante audio.cpp; no admite streaming en tiempo real.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada más allá de las tareas de SVC y SVS descritas.

## Casos de uso

- Creación de demos musicales: el modelo puede sintetizar líneas vocales a partir de metadatos de fonemas y notas, lo que permite generar maquetas cantadas sin grabación real.
- Conversión de voz para coros o usos creativos: SVC traslada la identidad de una voz de referencia sobre una interpretación vocal aislada, útil para unificar varias pistas vocales en una misma identidad.
- Localización de canciones: al soportar mandarín, inglés y cantonés, permite adaptar una interpretación existente a otro de los idiomas soportados mediante SVS o SVC con los metadatos correspondientes.
- Investigación en procesamiento de voz: el paquete GGUF y la inferencia en C++ con audio.cpp facilitan experimentos comparativos con Python FP16 con paridad de backend y control de VRAM.
- Validación de pipelines de audio en producción: la disponibilidad de backends CPU, Vulkan y CUDA permite desplegar inferencia en entornos sin GPU dedicada o en equipos con RTX 5090, manteniendo la calidad de salida verificada con ASR.
- Integración con flujos de separación de acompañamiento y mezcla: la model card indica que la separación y la mezcla son pasos separados, por lo que el modelo encaja como eslabón de un pipeline de producción de audio vocal.
- Evaluación asistida por ASR: la propia model card valida las salidas con comprobaciones de reconocimiento automático de letras, un uso práctico para validar calidad antes de publicar.

## Benchmarks y rendimiento

La model card no incluye benchmarks académicos (MMLU, HumanEval, GSM8K u otros). Incluye, en cambio, mediciones de RTF y VRAM pico en una RTX 5090 con 8 hilos, build Debug, peticiones calentadas, 32 pasos y guía 3, con ajuste automático de tono activado y SVS con control por score. El RTF más bajo es mejor; un RTF de 0,1 implica un segundo de cómputo por diez segundos de audio.

| Carga de trabajo | Implementación | RTF | VRAM pico |
|---|---|---|---|
| SVC, 51,48 s | Python FP16 | 0,08508 | 4.416 MiB |
| SVC, 51,48 s | audio.cpp F16 | 0,07415 | 4.532 MiB |
| SVC, 51,48 s | audio.cpp Q8_0 mixta | 0,06649 | 4.150 MiB |
| SVS score, ~8 s | Python FP16 | 0,10070 | 3.492 MiB |
| SVS score, ~8 s | audio.cpp F16 | 0,06909 | 2.342 MiB |
| SVS score, ~8 s | audio.cpp Q8_0 mixta | 0,06656 | 1.982 MiB |

La cuantización mixta Q8_0 reduce el tiempo de generación aproximadamente un 22 % en SVC y un 34 % en SVS frente a las ejecuciones de Python FP16, y en SVS reduce la VRAM pico aproximadamente un 43 %.

También se publican resultados de validación con backends CPU y Vulkan (peticiones de 8 segundos, primera ejecución con configuración de grafo, sin ajuste automático de tono):

| Backend | Tarea | Duración de salida | Tiempo de petición | RTF | Verificación |
|---|---|---|---|---|---|
| Vulkan, RTX 5090 | SVC | 8,00 s | 1,05 s | 0,13131 | Letras esperadas reconocidas |
| Vulkan, RTX 5090 | SVS melody | 8,00 s | 0,59 s | 0,07422 | Letras esperadas reconocidas |
| CPU, Ryzen 9 7900X | SVC | 8,00 s | 71,43 s | 8,92874 | Letras esperadas reconocidas |
| CPU, Ryzen 9 7900X | SVS melody | 8,00 s | 55,55 s | 6,94399 | Letras esperadas reconocidas |

## Requisitos de hardware

- VRAM medida con Q8_0 mixta en la validación oficial: aproximadamente 4.150 MiB en SVC y 1.982 MiB en SVS sobre RTX 5090. Con F16: aproximadamente 4.532 MiB en SVC y 2.342 MiB en SVS.
- GPU recomendadas: RTX 5090 como referencia con rendimiento publicado; en principio cualquier GPU compatible con CUDA o Vulkan con al menos los MiB anteriores de VRAM. No se publican mediciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, según las mediciones, en una RTX 5090; no hay datos para GPU de gama inferior.
- Backends de despliegue: audio.cpp con `--backend cuda`, `--backend vulkan` o `--backend cpu`. Para SVC se requiere una build con SOXR para el preprocesamiento de tono.
- Latencia y rendimiento: RTF 0,06649 en SVC y 0,06656 en SVS con Q8_0 y CUDA en RTX 5090; RTF 0,13131 y 0,07422 en Vulkan; RTF 8,92874 y 6,94399 en CPU (Ryzen 9 7900X) para clips de 8 segundos.
- No se distribuyen opciones vLLM, llama.cpp, Ollama ni TGI: el modelo está pensado para audio.cpp.

## Comparativa con modelos similares

No se ha publicado información comparativa con otros modelos en la información disponible. Los únicos puntos de comparación internos son las tres implementaciones del mismo modelo (Python FP16 oficial, audio.cpp F16 y audio.cpp Q8_0 mixta) con los datos de RTF y VRAM recogidos en la sección anterior. Tampoco se dispone de datos de modelos de igual tamaño o de la misma categoría (SVS/SVC) para comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- La inferencia es offline y no admite streaming en tiempo real; el pico de rendimiento en GPU de consumo depende del hardware y del backend.
- El rendimiento en CPU es muy bajo: RTF entre 6,94 y 8,93 en Ryzen 9 7900X para clips de 8 segundos, lo que limita su uso interactivo en ese backend.
- SVS requiere metadatos de fonemas y notas tanto de referencia como de destino en el formato upstream; no acepta letras planas ni MIDI por sí solos. La preparación de metadatos es un paso separado.
- SVC exige voces fuente aisladas y audio de referencia de la voz destino; la separación de acompañamiento y la mezcla no están incluidas en el modelo.
- La variante SVC necesita una build de audio.cpp con SOXR para el preprocesamiento de tono.
- Los resultados de CPU y Vulkan se obtuvieron con peticiones de 8 segundos y primera ejecución, sin ajuste automático de tono, por lo que no son comparables directamente con las mediciones calentadas de CUDA.
- No se informa de sesgos, tasas de alucinación ni comportamiento fuera de los idiomas mandarín, inglés y cantonés; no hay datos para otros idiomas.
- La licencia Apache 2.0 permite uso comercial según sus términos, pero se recomienda comprobar las condiciones del modelo base Soul-AILab/SoulX-Singer y de las herramientas incluidas (Whisper-base, RMVPE, Vocos, ROSVOT) antes de producción.
- El modelo tiene 114.073.663 parámetros y el repositorio ocupa 6,7 GB; el tamaño de descarga y almacenamiento debe considerarse en despliegues embebidos.
- No se han publicado benchmarks académicos ni comparativas con modelos alternativos, lo que dificulta una evaluación objetiva frente a otros sistemas de SVS y SVC.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Allinsama/audio-cpp__SoulX-Singer-GGUF
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-Singer (revisión `40493ad90286056c7a9095035164434a79daa8c9`)
- Implementación de referencia: https://github.com/Soul-AILab/SoulX-Singer (commit `81aeb3ae772c70093c3de74dc23c92d983801ae4`)
- Librería audio.cpp: https://github.com/0xShug0/audio.cpp
- Paquetes y ejemplos de audio citados en la model card: `SoulX-Singer-GGUF/soulx-singer-f16.gguf`, `SoulX-Singer-GGUF/soulx-singer-q8_0.gguf`, `SoulX-Singer-SVC-GGUF/soulx-singer-svc-f16.gguf`, `SoulX-Singer-SVC-GGUF/soulx-singer-svc-q8_0.gguf` y `ROSVOT-GGUF` (rutas relativas al repositorio)
- Demo de voz de referencia: https://huggingface.co/audio-cpp/SoulX-Singer-GGUF/resolve/main/demo/reference-voice.wav
- Demo de canto fuente para SVC: https://huggingface.co/audio-cpp/SoulX-Singer-GGUF/resolve/main/demo/source-singing.wav
- Demo de salida SVC Q8_0: https://huggingface.co/audio-cpp/SoulX-Singer-GGUF/resolve/main/demo/svc-q8.wav
