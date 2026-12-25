# Edge0/Audio8-TTS-Realistic-0.6b

## Resumen

Audio8-TTS-Realistic-0.6b (también referido en la model card como Audio8-TTS-Realistic-Air) es un modelo de síntesis de voz (text-to-speech) de 601 millones de parámetros desarrollado por Edge0. Se presenta como una evolución de Audio8-TTS-Preview-0.6b, con mejoras sustanciales en el realismo de la locución (prosodia y expresividad) y una ampliación de la cobertura multilingüe de 11 a 23 idiomas, manteniendo la misma arquitectura compacta de 0,6B.

El modelo emplea una arquitectura DualAR (dos transformers autorregresivos: uno lento que predice un token semántico por fotograma de audio y otro rápido que predice los codebooks del codec acústico), inspirada en Fish Audio S2 Pro. Incluye un codec de audio neuronal a 44,1 kHz empaquetado en el repositorio, junto con tokenizador, procesador y código personalizado de Transformers. Su principal valor diferencial es ofrecer clonación de voz zero-shot y generación de habla en 23 idiomas con un modelo lo bastante pequeño para ejecutarse en GPU de consumo y con soporte nativo en llama.cpp/GGUF, además de un adaptador de servicio de alto rendimiento para SGLang Omni.

La relevancia actual del modelo radica en combinar un tamaño reducido (0,6B) con cobertura multilingüe amplia, clonación de voz zero-shot y múltiples vías de despliegue (Transformers, llama.cpp/GGUF y SGLang Omni), bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (transformer autorregresivo lento + transformer autorregresivo rápido sobre codec acústico neuronal) |
| Parametros totales | 601.159.424 (modelo principal, excluyendo el codec) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto y audio |
| Tipos de cuantizacion | GGUF (bundle F32 compartido en llama.cpp); BF16 en Transformers; FP32 en CPU |
| Idiomas soportados | 23: zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

Detalles arquitectónicos adicionales:

| Componente | Configuracion |
|---|---|
| Slow AR | 24 capas, ancho 896, 14 cabezas de atención, 2 cabezas KV |
| Fast AR | 4 capas, ancho 896, 14 cabezas de atención, 2 cabezas KV |
| Tokens acústicos | 10 codebooks, 4.096 entradas por codebook |
| Codec | 44,1 kHz, 2.048 muestras por fotograma (~21,5 fotogramas/s) |

## Arquitectura y entrenamiento

Audio8-TTS-Realistic-0.6b se basa en una arquitectura DualAR inspirada en Fish Audio S2 Pro. El transformer autorregresivo lento (24 capas, ancho 896, 14 cabezas de atención y 2 cabezas KV) predice un token semántico por cada fotograma de audio. El transformer autorregresivo rápido (4 capas, ancho 896, 14 cabezas de atención y 2 cabezas KV) predice los codebooks del codec correspondientes a ese fotograma, condicionado por el estado oculto del modelo lento y por los codebooks anteriores. El codec acústico neuronal opera a 44,1 kHz con 2.048 muestras por fotograma del modelo (aproximadamente 21,5 fotogramas por segundo) y 10 codebooks de 4.096 entradas cada uno; el codec se incluye en el repositorio y se encarga tanto de codificar audio de referencia como de decodificar la forma de onda, por lo que no requiere un checkpoint adicional.

El modelo se presenta como una versión refinada del modelo base Audio8-TTS-Preview-0.6b, con mejoras en naturalidad de prosodia y expresividad, y con 12 idiomas añadidos respecto a los 11 del Preview. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que la calidad varía por idioma y remite a una evaluación por idioma, pero no se han proporcionado los datos concretos de esa evaluación en la información disponible. La versión se ha probado en ejecución con PyTorch 2.8.0 y Transformers 4.57.3 en una NVIDIA H20 en BF16, cubriendo carga del modelo, generación en inglés y chino con y sin audio de referencia, y generación en árabe, cantonés, portugués y ruso.

## Capacidades

- Generación de voz (text-to-speech) en 23 idiomas, incluyendo chino, inglés, japonés, coreano, alemán, francés, español, italiano, ruso, árabe, finés, hindi, indonesio, malayo, neerlandés, noruego, polaco, portugués, sueco, tailandés, turco, vietnamita y cantonés.
- Clonación de voz zero-shot a partir de una grabación de referencia limpia y su transcripción exacta.
- Generación de voz sin referencia (síntesis directa a partir de texto).
- Soporte de streaming en la integración con llama.cpp/GGUF.
- Servicio de alto rendimiento mediante adaptador SGLang Omni con paged attention, batching dinámico y API de voz compatible con OpenAI.
- Inferencia local nativa con llama.cpp y GGUF (bundle F32 compartido, CLI, clonación de voz y streaming).
- Interfaz de inferencia estándar de Transformers (con `trust_remote_code=True`).
- No se documentan capacidades de razonamiento, generación de código, matemáticas, visión ni tool calling, al tratarse de un modelo especializado en texto a voz.

## Casos de uso

- Audiolibros y narración automatizada: el modelo puede sintetizar texto largo en cualquiera de los 23 idiomas soportados con prosodia natural y expresividad mejorada, adecuado para producción de contenido narrado sin locutor humano.
- Clonación de voz para doblaje y localización: a partir de una grabación de referencia limpia y su transcripción, el modelo reproduce la voz del hablante en otro idioma, lo que permite localizar contenido audiovisual manteniendo la identidad vocal.
- Asistentes de voz en tiempo real: su tamaño de 0,6B y el soporte de streaming en llama.cpp/GGUF permiten desplegar síntesis de voz en dispositivos locales o en GPU de consumo, con latencia reducida.
- Atención al cliente automatizada: la API compatible con OpenAI de SGLang Omni permite integrar el modelo en pipelines de IVR o agentes conversacionales con batching dinámico y paged attention para atender múltiples sesiones concurrentes.
- Generación de voz para aplicaciones de accesibilidad: el modelo puede convertir texto en voz en 23 idiomas para lectores de pantalla, sistemas de navegación o interfaces de accesibilidad, ejecutándose localmente sin depender de servicios en la nube.
- Contenido educativo y e-learning: síntesis de lecciones y materiales formativos en múltiples idiomas, con la opción de clonar la voz del instructor para mantener coherencia entre módulos.
- Prototipado de videojuegos y medios interactivos: generación de voces de personajes no jugables (NPC) mediante clonación zero-shot de referencias breves, con despliegue local en llama.cpp para evitar costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación por idioma y una tabla de evaluación, pero los valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El modelo principal tiene 601 millones de parámetros y el repositorio ocupa 6,3 GB (incluye codec, tokenizador y pesos en varios formatos); en BF16 los pesos del modelo principal rondarían los 1,2 GB, a lo que hay que sumar el codec y el estado de inferencia.
- GPU recomendadas: la model card indica que se recomienda una GPU con CUDA; las pruebas de ejecución se realizaron en una NVIDIA H20 en BF16. No se especifican otras GPU recomendadas.
- GPU de consumo: no se confirma explícitamente qué GPU de consumo son suficientes; el tamaño reducido del modelo principal y la disponibilidad de GGUF para llama.cpp sugieren viabilidad en GPU de consumo, pero no hay datos concretos en la información disponible.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), llama.cpp/GGUF (bundle F32 compartido, CLI, clonación de voz y streaming), SGLang Omni (paged attention, batching dinámico y API compatible con OpenAI) y el Playground en Hugging Face Spaces sobre ZeroGPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audio8-TTS-Realistic-0.6b | 601M (sin codec) | 2.048 posiciones | 23 | Apache 2.0 | Hugging Face, llama.cpp/GGUF, SGLang Omni |
| Audio8-TTS-Preview-0.6b | 601M (modelo base) | no disponible | 11 | no disponible en la informacion | Hugging Face |
| Fish Audio S2 Pro | no disponible | no disponible | no disponible | no disponible | Referencia arquitectonica citada en la model card |

La información proporcionada solo permite comparar con el modelo base (Audio8-TTS-Preview-0.6b), que comparte tamaño de 0,6B pero cubre 11 idiomas frente a los 23 de esta versión y presenta menor realismo según la model card. Fish Audio S2 Pro se cita únicamente como inspiración arquitectónica, sin datos comparativos de parámetros, contexto o licencia. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- La calidad de la síntesis varía según el idioma; la model card advierte explícitamente de esta variación y remite a una evaluación por idioma cuyos datos no están disponibles.
- La clonación de voz zero-shot requiere una grabación de referencia limpia y una transcripción que coincida exactamente con el contenido hablado; discrepancias en la transcripción pueden degradar el resultado.
- El modelo usa código personalizado de Transformers y requiere `trust_remote_code=True`; es recomendable revisar los archivos del repositorio antes de cargarlo.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto más allá de las 2.048 posiciones empaquetadas de texto y audio.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre el uso de voces clonadas; el uso de clonación de voz con grabaciones de terceros puede tener implicaciones legales y éticas que la model card no aborda.
- El Playground en Hugging Face Spaces está alojado en ZeroGPU y su disponibilidad depende de la cola y de la cuota diaria de GPU del usuario.
- El recuento de parámetros no está verificado por la plataforma y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El modelo está especializado en texto a voz; no ofrece capacidades de razonamiento, código, matemáticas ni visión.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b
- Web de Edge0: https://edge0.ai/
- Repositorio GitHub: https://github.com/Edge0-AI/Audio8_TTS
- Demo: https://edge0-ai.github.io/Audio8_TTS/realistic-0.6b/
- Paper (arXiv): https://arxiv.org/abs/2610.14776
- Playground (Hugging Face Spaces): https://huggingface.co/spaces/Edge0/Audio8-TTS-Realistic-Air
- Guía de llama.cpp: https://github.com/Edge0-AI/Audio8_TTS/blob/0f8c4fade0cb14e38fbf737d0488553f16a0d658/guides/llama-cpp.md
- Guía de llama.cpp en chino: https://github.com/Edge0-AI/Audio8_TTS/blob/0f8c4fade0cb14e38fbf737d0488553f16a0d658/guides/llama-cpp_zh.md
- Bundle GGUF: https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b/tree/main/llama-cpp
