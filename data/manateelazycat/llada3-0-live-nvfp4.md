# manateelazycat/LLaDA3.0-Live-NVFP4

## Resumen

LLaDA3.0-Live-NVFP4 es una reedición pre-cuantizada del modelo speech-to-speech full-duplex `inclusionAI/LLaDA3.0-Live`, publicado por el usuario `manateelazycat` en Hugging Face. No se trata de un entrenamiento nuevo, sino de un empaquetado de pesos unificados en NVFP4 y FP8 pensado para inferencia nativa en C++20/CUDA sobre plataformas NVIDIA Jetson (AGX Thor con arquitectura `sm_110a` y AGX Orin 64 GB con `sm_87`, tanto en JetPack 6 como en JetPack 7).

El modelo resuelve un problema muy concreto: ejecutar un sistema conversacional de voz bidireccional y simultáneo (full-duplex) en dispositivos embebidos con memoria limitada, sin necesidad de convertir pesos en tiempo de ejecución. El Thinker combina capas KDA (atención lineal) y MLA con un MoE enrutado de 23 capas y 128 expertos, con una variante indicada de 7,9B parámetros totales y 1,3B activos; el Talker tiene 28 capas más 19 capas de MTP temporal y un vocoder Code2Wav en streaming a 24 kHz.

Su relevancia radica en que demuestra que un stack completo de audio encoder, Thinker, Talker y vocoder puede caber en 10 GB de repositorio con cuantización mixta, manteniendo en BF16/FP32 sin pérdida las proyecciones críticas y comprimiendo solo los expertos MoE a NVFP4. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Thinker MoE con capas KDA (atencion lineal) y MLA, Talker de 28 capas, 19 capas de MTP temporal, encoder de audio AuT de 32 capas y vocoder Code2Wav en streaming |
| Parametros totales | 7,9B en el Thinker (indicado en la model card); total del sistema Thinker + Talker + encoder no disponible |
| Parametros activos | 1,3B en el Thinker (7,9B-A1,3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 4-over-6 MSE con escalas 128x4 swizzled (expertos MoE enrutados del Thinker), FP8 E4M3 row-wise (L0 dense, expertos compartidos, LM head, Talker 28L, MTP 19L), BF16/FP32 sin perdida (proyecciones KDA y MLA del Thinker, encoder AuT 32L, Code2Wav) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 10,0 GB) |

## Arquitectura y entrenamiento

El Thinker es un modelo MoE de 23 capas con 128 expertos enrutados, 1,3B parámetros activos y 7,9B totales. Su columna vertebral alterna capas KDA (atención lineal, 18 capas) y MLA (Multi-head Latent Attention, 6 capas), una combinación habitual para reducir el coste de memoria del cache KV en contextos largos y streaming continuo. La cuantización no es homogénea: los expertos enrutados se cuantizan a NVFP4 con escalas swizzled `128x4` y fórmula de error MSE 4-over-6, mientras que la capa densa L0, los expertos compartidos, la LM head, el Talker de 28 capas y las 19 capas de MTP temporal se mantienen en FP8 E4M3 row-wise. Las proyecciones KDA/MLA del Thinker, el encoder de audio AuT de 32 capas y el vocoder Code2Wav permanecen en BF16/FP32 para evitar degradación en la entrada y salida de audio.

El Talker genera el audio a través de un vocoder Code2Wav en streaming a 24 kHz, con 19 capas de MTP temporal que permiten predicción multi-token y reducción de latencia. El repositorio incluye un directorio `router/` con configuración y tablas de mapeo para enrutado en tiempo real de flujos de tokens. No hay información disponible sobre volumen de datos de entrenamiento, composición del dataset, uso de RLHF o DPO ni sobre el proceso de cuantización aplicado. El modelo base procede de `inclusionAI/LLaDA3.0-Live`, del que este checkpoint es un fine-tune/repackaging según las etiquetas de Hugging Face.

## Capacidades

- Generación de voz a voz (speech-to-speech) en modo full-duplex: entrada y salida de audio simultáneas, sin turnos estrictos.
- Codificación de audio mediante encoder AuT de 32 capas y decodificación con vocoder Code2Wav a 24 kHz en streaming.
- Predicción multi-token temporal con 19 capas de MTP para reducir la latencia de emisión de audio.
- Razonamiento y generación en el Thinker MoE con 1,3B parámetros activos por token.
- Enrutado en tiempo real de flujos de tokens mediante el componente `router/`.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Asistentes de voz embebidos en robots o dispositivos de borde: el stack completo en 10 GB de pesos permite ejecutar un modelo conversacional en Jetson AGX Orin 64 GB o AGX Thor sin GPU de datacenter, manteniendo la interacción full-duplex.
- Atención al cliente telefónica automatizada: la arquitectura speech-to-speech evita etapas separadas de ASR y TTS, reduciendo latencia de extremo a extremo y permitiendo interrupciones del usuario durante la respuesta.
- Interpretación simultánea en tiempo real: el enrutado dinámico de tokens y el modo full-duplex son adecuados para traducir conversaciones mientras se habla, siempre que los idiomas objetivo estén soportados (no confirmado en la documentación).
- Interfaces de voz para vehículos y kioscos: la cuantización NVFP4/FP8 y las proyecciones BF16 permiten desplegar en sistemas con memoria unificada y presupuesto térmico ajustado.
- Sistemas de accesibilidad para personas con movilidad reducida: la interacción de voz bidireccional con baja latencia mediante MTP temporal ofrece respuestas rápidas en entornos domésticos o clínicos.
- Integración en pipelines de audio en borde con C++20/CUDA: la distribución está orientada a compilación nativa en `sm_110a` y `sm_87`, útil en soluciones de industrial donde no se admite Python en producción.
- Prototipado de agentes conversacionales con audio streaming: el router de flujos de tokens facilita conmutar entre el Thinker y el Talker en aplicaciones de agentes temporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 10,0 GB en disco, pero el requerimiento de VRAM en ejecución no está documentado en la model card; con cuantización mixta NVFP4/FP8 es razonable anticipar algo más de los 10 GB de pesos más el cache de KDA/MLA y buffers de audio, aunque no hay medida oficial.
- GPU recomendadas según la model card: NVIDIA Jetson AGX Thor (`sm_110a`) y NVIDIA Jetson AGX Orin 64 GB (`sm_87`), con JetPack 6 y JetPack 7.
- GPU de consumo: no hay confirmación explícita de soporte; NVFP4 es una cuantización orientada a arquitecturas Blackwell y Jetson Thor, por lo que GPUs consumer previas a RTX 50 no ejecutarían los tramos NVFP4 de forma nativa.
- Opciones de despliegue: inferencia nativa en C++20/CUDA, con los pesos ya empaquetados en el formato esperado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LLaDA3.0-Live-NVFP4 | 7,9B-A1,3B (Thinker) | No disponible | Si | Apache-2.0 | Jetson Thor / Orin 64 GB |
| inclusionAI/LLaDA3.0-Live | No disponible | No disponible | Si | Apache-2.0 | No disponible (modelo base sin cuantizar) |
| Otros modelos speech-to-speech comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directamente contrastable es con el modelo base `inclusionAI/LLaDA3.0-Live`: el checkpoint NVFP4 reduce el peso a 10 GB y añade un layout específico para CUDA en Jetson, a costa de soporte hardware restringido a arquitecturas `sm_87` y `sm_110a`. No se dispone de datos de rendimiento para compararlo con alternativas del ecosistema speech-to-speech.

## Limitaciones y advertencias

- Los resultados de benchmark no están publicados; no es posible verificar la degradación introducida por NVFP4 en los expertos MoE ni por FP8 en el Talker.
- La cuantización NVFP4 está orientada a Jetson Thor y GPUs Blackwell; en hardware anterior (Ampere, Ada) los tramos NVFP4 pueden no ser ejecutables nativamente, lo que limita el despliegue a los entornos indicados (`sm_87`, `sm_110a`).
- La model card no documenta idiomas soportados, contexto, ni calidad de salida de audio (MOS, WER) tras la cuantización.
- El checkpoint tiene 0 descargas y 1 like en el momento de redactar la ficha, creado y actualizado el mismo día; se trata de una publicación muy reciente sin validación de la comunidad.
- Riesgo de alucinación y sesgos: no evaluado ni documentado en la información disponible.
- Licencia Apache-2.0 permisiva para uso comercial, pero las obligaciones recaen también sobre los componentes del modelo base; conviene conservar la atribución a `inclusionAI`.
- El repo incluye un router en configuración separada (`router/`); desplegar sin ese componente puede degradar la conmutación entre Thinker y Talker.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/LLaDA3.0-Live-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
