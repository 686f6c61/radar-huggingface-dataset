# bindx-dev/lfm3-tts-sm8750

## Resumen

`bindx-dev/lfm3-tts-sm8750` no es un modelo de lenguaje completo, sino un componente de inferencia: la conversión a formato ONNX/QAIRT del decodificador de profundidad (depthformer) de la familia LFM3 de Liquid AI, optimizada para el acelerador Hexagon HTP v79 del SoC Qualcomm Snapdragon 8 Elite (SM8750). Lo publica el usuario `bindx-dev` como artefacto derivado de los modelos originales `LiquidAI/LFM3-Audio-2B-GGUF` y `LiquidAI/LFM3-Omni-2B-GGUF`, y su función es ejecutar una única pasada MaskGIT del decodificador de audio en la NPU del dispositivo móvil.

El repositorio contiene únicamente dos ficheros: `tts-sm8750.onnx` (el grafo del depthformer) y `tts-sm8750.bin` (el binario de contexto que el wrapper referencia mediante `ep_cache_context`). No incluye los pesos del backbone de 2B parámetros, ni el codec, ni el proyector multimodal: todo eso permanece en los GGUF y mmproj originales de Liquid AI, que el usuario debe descargar por separado y colocar en la misma carpeta.

Su relevancia es acotada pero específica: demuestra cómo llevar un decodificador de audio de un modelo de 2B parámetros a la NPU Hexagon de un teléfono de gama alta mediante QAIRT, un paso poco documentado en el ecosistema open source. No es un modelo autónomo ni un TTS utilizable por sí solo, y no puede ejecutarse con Piper, Phonon ni otro motor de síntesis de voz genérico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Depthformer MaskGIT (decodificador de profundidad de un modelo LFM3 de 2B), exportado a ONNX + QAIRT para Hexagon HTP v79 |
| Parámetros totales | no disponible (el binario ocupa 218.816.120 bytes; el backbone de 2B reside en los GGUF de Liquid AI) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El componente se distribuye como binario de contexto precompilado; los GGUF asociados usan Q4_K_M (backbone) y F16/Q8_0 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (Apache-2.0 con umbral comercial adicional) |
| Formato de pesos | ONNX (`.onnx`) + binario de contexto QAIRT (`.bin`) |

## Arquitectura y entrenamiento

El artefacto es una conversión, no un entrenamiento. El depthformer original forma parte de la arquitectura LFM3 de Liquid AI, un modelo de audio/omnimodal de 2B parámetros cuyo decodificador de audio emplea un esquema MaskGIT de generación iterativa por pasos de profundidad. BindX ha exportado ese decodificador a ONNX y lo ha compilado con QAIRT para el backend Hexagon HTP v79, de modo que la inferencia se ejecuta en la NPU del Snapdragon 8 Elite en lugar de la CPU o la GPU.

El grafo ONNX representa una sola pasada del depthformer; el codec, el embedding de retroalimentación y el backbone de 2B permanecen fuera de este repositorio y se cargan desde los GGUF y mmproj de Liquid AI. El binario de contexto (`tts-sm8750.bin`, 218.816.120 bytes en disco) se publica con el nombre que el wrapper abre a través de `ep_cache_context`. El autor fija los commits de los modelos originales (`39670cb5` para LFM3-Audio-2B-GGUF y `ecb21b5` para LFM3-Omni-2B-GGUF) y documenta hashes SHA-256 del proyector para garantizar reproducibilidad; advierte de que Liquid recuantizó el decodificador del codec en el commit `3d29af2` y que ese nuevo proyector no ha sido medido en SM8750, por lo que el pin no debe moverse sin una nueva medición. No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF o DPO para este componente.

## Capacidades

- Ejecución del decodificador de profundidad MaskGIT de LFM3 en la NPU Hexagon HTP v79 del Snapdragon 8 Elite.
- Aceleración por hardware de una pasada del depthformer dentro de un pipeline de síntesis de voz más amplio.
- Integración con los GGUF y mmproj de Liquid AI para completar el pipeline de audio (el componente por sí solo no genera voz).
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni comportamiento de agente por sí mismo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No incluye modo thinking, visión ni audio de entrada; es exclusivamente un componente de decodificación de audio.

## Casos de uso

- Síntesis de voz en dispositivo móvil: el componente permite ejecutar la etapa de decodificación de audio de LFM3 en la NPU de un Snapdragon 8 Elite, reduciendo el consumo energético y la latencia frente a la ejecución en CPU, siempre que se acompañe de los GGUF y mmproj de Liquid AI.
- Investigación en aceleración NPU: sirve como referencia para estudiar cómo se exporta y compila un depthformer MaskGIT a QAIRT/Hexagon, un flujo escasamente documentado en el ecosistema open source.
- Prototipado de asistentes de voz offline: combinado con el backbone de 2B y el codec, permite construir un pipeline TTS que no requiere conexión a la nube en dispositivos con SM8750.
- Evaluación de reproducibilidad de conversiones: los hashes SHA-256 y los commits fijados permiten verificar que una conversión propia coincide byte a byte con la publicada, útil en auditorías de cadena de suministro de modelos.
- Benchmarking de latencia en NPU: permite medir el rendimiento real de una pasada del decodificador en HTP v79 y compararlo con ejecuciones en CPU o GPU del mismo grafo.
- Integración en aplicaciones Android de accesibilidad: un pipeline TTS local y acelerado por NPU puede alimentar lectores de pantalla o interfaces de voz sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon 8 Elite (SM8750) con Hexagon HTP v79; el binario de contexto está compilado específicamente para esa NPU.
- VRAM/RAM: no disponible; el binario de contexto ocupa 218.816.120 bytes y debe convivir en memoria con el backbone de 2B (GGUF Q4_K_M) y el mmproj (F16 o Q8_0).
- GPU recomendadas: no aplica; el componente está pensado para la NPU Hexagon, no para GPU de escritorio.
- ¿Cabe en GPU de consumo? El componente en sí es pequeño, pero el pipeline completo requiere el backbone de 2B y el codec, por lo que el conjunto no está diseñado para GPUs de consumo convencionales.
- Opciones de despliegue: QAIRT/ONNX Runtime con el execution provider de Hexagon; no es compatible con vLLM, llama.cpp, Ollama, TGI, Piper ni Phonon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bindx-dev/lfm3-tts-sm8750 | no disponible (componente de un 2B) | no disponible | ONNX + QAIRT | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-Audio-2B-GGUF | 2B | no disponible | GGUF | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-Omni-2B-GGUF | 2B | no disponible | GGUF | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: no genera voz por sí solo y no puede ejecutarse con Piper, Phonon ni otro motor TTS genérico.
- Depende de los GGUF y mmproj de Liquid AI, que no se incluyen en este repositorio y deben descargarse por separado desde los enlaces fijados.
- El binario de contexto está compilado exclusivamente para Hexagon HTP v79 en SM8750; no funcionará en otras NPU ni en otros SoC.
- La licencia LFM Open License v1.0 es Apache-2.0 con un umbral comercial adicional; debe leerse antes de cualquier uso comercial.
- La redistribución de derivados exige conservar licencia, copyright, atribución y cualquier NOTICE upstream, e indicar qué ficheros se modificaron; los repositorios GGUF de Liquid no incluyen fichero NOTICE.
- El pin a `ecb21b5` está condicionado por el proyector medido; moverlo a `3d29af2` introduce un proyector recuantizado no validado en SM8750.
- Riesgo de alucinación y sesgos: no evaluables en la información disponible, al tratarse de un componente de decodificación y no de un modelo generativo de texto.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide planificar su uso en producción sin una validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bindx-dev/lfm3-tts-sm8750
- Modelo original de audio: https://huggingface.co/LiquidAI/LFM3-Audio-2B-GGUF
- Modelo original omni: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Pesos LFM3-Audio-2B Q4_K_M: https://huggingface.co/LiquidAI/LFM3-Audio-2B-GGUF/resolve/39670cb5c42e9c4bfe046519ba7ffbe47f9552ad/LFM3-Audio-2B-Q4_K_M.gguf
- mmproj LFM3-Audio-2B F16: https://huggingface.co/LiquidAI/LFM3-Audio-2B-GGUF/resolve/39670cb5c42e9c4bfe046519ba7ffbe47f9552ad/mmproj-LFM3-Audio-2B-F16.gguf
- Pesos LFM3-Omni-2B Q4_K_M: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF/resolve/ecb21b5210b7487d8d7e07d454f7a538864e3fcc/LFM3-Omni-2B-Q4_K_M.gguf
- mmproj LFM3-Omni-2B Q8_0: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF/resolve/ecb21b5210b7487d8d7e07d454f7a538864e3fcc/mmproj-LFM3-Omni-2B-Q8_0.gguf
- Licencia LFM Open License v1.0: https://www.liquid.ai/lfm-license
