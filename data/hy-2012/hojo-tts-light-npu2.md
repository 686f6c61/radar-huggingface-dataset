# HY-2012/Hojo-TTS-Light-NPU2

## Resumen

Hojo-TTS-Light-NPU2 es un paquete de despliegue precompilado del modelo de síntesis de voz Hojo-TTS-Light-40M, adaptado por el usuario HY-2012 para ejecutarse íntegramente sobre la NPU del chip AX650N de Axera. El modelo original, de 40 millones de parámetros, es un sistema de text-to-speech bilingüe (chino e inglés) que genera audio a 24 kHz con 15 voces predefinidas. Lo relevante de esta publicación no es el modelo en sí, sino el trabajo de conversión y cuantización que permite ejecutarlo en hardware de borde con aceleración NPU dedicada.

La ficha se centra en el paquete tal y como está publicado: pesos en formato propietario `.axmodel` para NPU2, binarios C++ para aarch64 y scripts auxiliares para preparar los embeddings de entrada en el host. La arquitectura interna del modelo original no se detalla en la model card; se sabe que consta de un módulo LM de 10 capas decode-only, un módulo `fine_local` y un decoder, todos ellos cuantizados de forma independiente.

El interés práctico reside en el rendimiento medido: un RTF de 0,49–0,60 en el AX650N, con fidelidad numérica muy alta frente a la referencia en fp32 (coseno de 0,99965 en `fine_local` y 0,99999 en magnitud logarítmica del decoder). Es, por tanto, una opción para integrar TTS en dispositivos empotrados sin GPU, aunque con limitaciones claras de vocabulario de voces y de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS con módulo LM decode-only de 10 capas + módulo fine_local + decoder de audio |
| Parametros totales | 40M (según nombre del modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LM en s8 con hidden bf16; fine_local en INT8; decoder en SmoothQuant + U16 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.axmodel` (formato propietario de Axera), más ficheros binarios auxiliares (`id2code.bin`, `speaker_vecs.bin`, `speaker_embeds.bin`, `.npz`) |
| Muestreo de audio | 24 kHz |
| Voces disponibles | 15 (índices 0–14; 0–12 inglés, 13–14 chino) |
| Plataforma objetivo | AX650N (Ax_Version V3.10.2), npu_mode NPU2 |
| Herramienta de conversión | Pulsar2 7.0-patch1 (imagen `pulsar2:7.0-patch1`) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo original más allá de nombrar sus tres componentes: un LM de 10 capas en modo decode-only que opera sobre embeddings de prompt en bf16 y produce tokens de código de voz; un módulo `fine_local` que refina la representación intermedia; y un decoder que reconstruye la forma de onda a 24 kHz. El paquete NPU2 incluye cada componente como un `.axmodel` independiente, lo que permite cargarlos y encadenarlos desde el binario C++ `hojo_tts_cpp`.

No se proporcionan datos sobre el entrenamiento del modelo original: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Tampoco se detalla el mecanismo de atención ni si emplea técnicas como decodificación especulativa. Lo que sí está documentado es el proceso de conversión: los pesos se llevaron de ONNX a safetensors de Hugging Face y de ahí a `llm_build2`, con cuantización diferenciada por módulo. La innovación técnica destacable es precisamente esa cuantización mixta: s8 para el LM, INT8 para `fine_local` y SmoothQuant con U16 para el decoder, que consigue una fidelidad numérica superior a la de la variante NPU3 de referencia en el decoder (coseno de 0,99999 frente a 0,99563 en magnitud logarítmica).

## Capacidades

- Síntesis de voz a partir de texto en chino e inglés, con salida de audio a 24 kHz.
- Selección de voz entre 15 timbres predefinidos (13 en inglés, 2 en chino).
- Generación de locuciones cortas y largas: los ejemplos publicados cubren desde 3,3 s hasta 13,4 s de audio.
- Ejecución completa en NPU del AX650N, sin intervención de CPU para los cálculos del modelo (el host solo prepara los embeddings de entrada).
- Integración mediante binario C++ (`hojo_tts_cpp`, `tts_driver`) para aarch64, con código fuente y scripts de compilación cruzada incluidos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en dispositivos empotrados: el paquete se ejecuta íntegramente en la NPU del AX650N con un RTF de 0,49–0,60, lo que permite generar locuciones más rápido que en tiempo real en hardware sin GPU, adecuado para altavoces inteligentes o terminales de kiosco.
- Señalización y anuncios en transporte público o edificios: las 15 voces fijas y el soporte bilingüe permiten generar avisos pregrabados o dinámicos en chino e inglés desde un equipo de bajo consumo.
- Lectura de contenido en aplicaciones de accesibilidad: el modelo convierte texto en voz a 24 kHz, con ejemplos de frases largas de hasta 13,4 s, útil para lectores de pantalla en dispositivos con NPU.
- Integración en pipelines de C++ sobre Linux aarch64: el repositorio incluye el binario `hojo_tts_cpp` y su código fuente, de modo que un equipo puede invocarlo desde un servicio local pasando un fichero de embeddings generado por `tools/prepare_prompt_embeds.py`.
- Prototipado de interfaces de voz sin GPU: al no requerir CUDA, el paquete sirve para validar flujos de TTS en placas AX650N antes de invertir en infraestructura con aceleradores convencionales.
- Generación de audiolibros o contenido narrado en entornos de borde: la licencia Apache 2.0 permite usar el paquete en productos comerciales, siempre que se respeten las condiciones de la licencia del modelo original.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad y velocidad del proceso de conversión a NPU2, comparadas con la variante NPU3 de referencia:

| Métrica | NPU2 (este paquete) | Referencia NPU3 |
|---|---|---|
| LM greedy, coincidencia token a token | 60/60 | no disponible |
| fine_local vs ONNX fp32 (coseno) | 0,99965 | 0,99967 |
| decoder vs ONNX fp32, magnitud logarítmica (coseno) | 0,99999 | 0,99563 |
| decoder vs ONNX fp32, fase (coseno) | 0,99995 | 0,96756 |
| RTF | 0,49–0,60 | 0,44–0,53 |

No se han publicado resultados de benchmarks estándar de TTS (MOS, WER, MCD) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Axera AX650N con NPU2, firmware `Ax_Version V3.10.2`.
- VRAM: no aplica; el modelo se ejecuta sobre la NPU del SoC, no sobre memoria de GPU. El repositorio completo ocupa 0,2 GB.
- GPU recomendadas: ninguna; el paquete está compilado exclusivamente para NPU2 de AX650 y aarch64.
- ¿Cabe en GPU de consumo? No es el caso de uso: los pesos en `.axmodel` no son compatibles con CUDA ni con llama.cpp, Ollama, vLLM o TGI.
- Opciones de despliegue: binario `hojo_tts_cpp` sobre Linux aarch64 en la placa AX650N, con `tools/prepare_prompt_embeds.py` ejecutándose en el host para generar los embeddings de entrada.
- Latencia y throughput: RTF medido de 0,49–0,60 en AX650N, es decir, entre 0,49 y 0,60 segundos de cómputo por segundo de audio generado.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Hojo-TTS-Light-NPU2 (este paquete) | 40M | zh, en | no disponible | Apache 2.0 | NPU2 AX650N |
| Hojo-TTS-Light (AXERA-TECH) | 40M | zh, en | no disponible | no disponible en la información | NPU3 |
| Hojo-TTS-Light-40M (HojoAI) | 40M | zh, en | no disponible | no disponible en la información | genérica (ONNX/safetensors) |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en hardware AX650N con NPU2; no es portable a GPU, CPU genérica ni a otras NPU sin reconvertir los pesos.
- El conjunto de voces está cerrado a 15 timbres y no se documenta clonación de voz ni voces personalizadas.
- Solo cubre chino e inglés; no hay soporte de castellano ni de otros idiomas.
- No se detallan sesgos del modelo original ni tasas de alucinación o errores de pronunciación; la model card no incluye evaluaciones de calidad perceptual (MOS).
- El flujo de uso exige generar previamente los embeddings de prompt en el host con `prepare_prompt_embeds.py`, lo que añade un paso fuera del dispositivo.
- La licencia Apache 2.0 del paquete no exime de verificar las condiciones del modelo original `HojoAI/Hojo-TTS-Light-40M` antes de un uso comercial.
- El número de descargas (16) y de likes (0) indica una adopción muy baja; no hay evidencia de uso en producción.
- No se publican garantías de estabilidad del binario C++ ni de compatibilidad con versiones de firmware distintas de `Ax_Version V3.10.2`.

## Enlaces

- [Hugging Face: HY-2012/Hojo-TTS-Light-NPU2](https://huggingface.co/HY-2012/Hojo-TTS-Light-NPU2)
- [Modelo original en Hugging Face: HojoAI/Hojo-TTS-Light-40M](https://huggingface.co/HojoAI/Hojo-TTS-Light-40M)
- [Proyecto de cuantización NPU3: AXERA-TECH/Hojo-TTS-Light](https://huggingface.co/AXERA-TECH/Hojo-TTS-Light)
- [Repositorio GitHub con conversión y SDK C++: ml-inory/hojo-tts-light.axera](https://github.com/ml-inory/hojo-tts-light.axera)
- [Audio de ejemplo en chino](https://huggingface.co/HY-2012/Hojo-TTS-Light-NPU2/resolve/main/audio/demo_zh.wav)
- [Audio de ejemplo en inglés](https://huggingface.co/HY-2012/Hojo-TTS-Light-NPU2/resolve/main/audio/demo_en.wav)
