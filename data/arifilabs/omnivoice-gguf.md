# ArifiLabs/OmniVoice-GGUF

## Resumen

OmniVoice-GGUF es la cuantización en formato GGUF del modelo de síntesis de voz k2-fsa/OmniVoice, publicada por ArifiLabs para su uso con el runtime nativo llama-voice.cpp. Se trata de un modelo TTS (text-to-speech) no autorregresivo basado en difusión enmascarada (masked diffusion), con 613 millones de parámetros, orientado a clonación de voz y diseño de voz sin referencia, que cubre más de 600 idiomas según la model card del autor.

La relevancia de esta versión radica en que permite ejecutar síntesis de voz multilingüe de forma local en C++20 con backend ggml-vulkan, sin dependencias de Python, alcanzando según el autor 4,52 veces tiempo real (4,52x RT) con un TTFA de 436 ms y unos 308 MiB de VRAM activa en la cuantización Q5_0. El modelo original está bajo licencia Apache-2.0, lo que facilita su uso comercial, si bien requiere un vocoder complementario (HiggsDAC) con una licencia distinta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS no autorregresivo basado en difusión enmascarada (masked diffusion), según model card |
| Parámetros totales | 612.577.280 (≈613M) según metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q5_0 (413,5 MiB) y Q8_0 (626,6 MiB) |
| Idiomas soportados | 600+ idiomas según model card; el Hub declara en, ar, ro, bs, hr, sr, fr, de, es, it, pl, pt, zh, ja, ko |
| Licencia | Apache-2.0 (pesos); runtime y conversores bajo MITNC-1.0; vocoder HiggsDAC bajo Boson Higgs Audio 2 Community License |
| Formato de pesos | GGUF (nativo para llama-voice.cpp / ggml-vulkan) |

## Arquitectura y entrenamiento

El modelo subyacente, k2-fsa/OmniVoice, es un sistema TTS no autorregresivo de difusión enmascarada con 613 millones de parámetros. A diferencia de los modelos TTS autorregresivos basados en decodificación secuencial de tokens de audio, la difusión enmascarada permite generar la salida de forma paralela por cláusulas, lo que explica los tiempos de respuesta bajos reportados por el autor (436 ms de TTFA para la primera cláusula). El modelo se distribuye en dos cuantizaciones GGUF (Q5_0 y Q8_0) generadas con el conversor de llama-voice.cpp.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card destaca dos capacidades nativas del modelo original: Voice Design sin audio de referencia (diseño de voz mediante descripción textual) y soporte de marcadores inline como `[sigh]`. La conversión a GGUF está diseñada para ejecutarse sobre ggml-vulkan en C++20, y requiere como componente complementario el vocoder HiggsDAC (higgs-dac-decoder-f16.gguf, 42,7 MiB) del repositorio ArifiLabs/Higgs-Audio-V2-Codec-GGUF.

## Capacidades

- Síntesis de voz multilingüe con cobertura declarada de más de 600 idiomas, con ejemplos verificados en la model card para francés, bosnio, serbio (cirílico), árabe y rumano.
- Clonación de voz mediante archivos `.voice` de referencia.
- Voice Design sin referencia: generación de voces descritas por atributos textuales (género, edad, tono, acento, estilo, p. ej. susurro).
- Marcadores inline de expresividad, como `[sigh]` (suspiro).
- Modo Auto-Voice para síntesis nativa por idioma sin referencia.
- Ejecución local sin Python mediante llama-voice-cli con backend Vulkan.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Audiolibros y narración multilingüe: el modelo puede generar narración en decenas de idiomas con voces diseñadas por descripción textual, sin necesidad de grabar locuciones de referencia, lo que reduce el coste de producción de contenido en varios idiomas.
- Atención al cliente con voz sintética: la clonación de voz y el diseño sin referencia permiten crear voces de marca consistentes para IVR y asistentes telefónicos, ejecutándose en local con unos 308 MiB de VRAM activa en Q5_0.
- Doblaje y localización de vídeo: con cobertura de 600+ idiomas y la capacidad de clonar una voz de referencia, se puede doblar contenido manteniendo el timbre del hablante original en idiomas como francés, árabe o serbio.
- Accesibilidad y lectores de pantalla: la síntesis local en C++ sin dependencias de Python facilita integrar TTS en aplicaciones de escritorio y dispositivos con recursos limitados, con latencia de primera cláusula de 436 ms según el autor.
- Generación de voz para videojuegos y prototipado: el Voice Design permite crear voces de personajes (anciano, susurro, acento británico) mediante prompts descriptivos, acelerando el prototipado sin contratar actores de voz.
- Automatización de contenido formativo: generación de locuciones para cursos y tutoriales en múltiples idiomas con una única infraestructura, aprovechando la licencia Apache-2.0 para uso comercial.
- Investigación en TTS: al ser una cuantización GGUF de un modelo de difusión enmascarada, sirve como base reproducible para experimentos de eficiencia y calidad en entornos sin GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo TTS. La model card sí reporta métricas específicas de síntesis de voz y rendimiento de inferencia:

| Métrica | Valor | Contexto |
|---|---|---|
| Velocidad de generación | 4,52x tiempo real (RT) | Q5_0, backend ggml-vulkan, SER7 Vulkan0 |
| TTFA (time to first audio) | 436 ms | Cláusula 1, Q5_0 |
| VRAM activa | ~308 MiB | Q5_0 |
| DNSMOS OVRL | 3,46 (francés), 3,40 (bosnio), 3,15 (serbio cirílico), 3,41 (árabe), 3,45 (rumano) | Auto-Voice nativo |
| DNSMOS | 3,39 (voz femenina EE. UU.), 3,52 (varón anciano con suspiro) | Voice Design |

## Requisitos de hardware

- VRAM estimada para inferencia: ~308 MiB activos en Q5_0 según el autor; el archivo Q5_0 ocupa 413,5 MiB y el Q8_0 626,6 MiB en disco, más 42,7 MiB del vocoder HiggsDAC.
- GPU recomendadas: el autor reporta ejecución en un SER7 (mini-PC con GPU integrada AMD) mediante Vulkan, lo que indica que no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, con margen amplio; cualquier GPU con soporte Vulkan y unos pocos cientos de MiB de VRAM libre es suficiente.
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20 con ggml-vulkan) mediante llama-voice-cli; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 436 ms de TTFA y 4,52x tiempo real en Q5_0 sobre SER7 Vulkan0, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| OmniVoice-GGUF (este) | 613M | 600+ (declarados) | Apache-2.0 (pesos) | GGUF / llama-voice.cpp | Clonación y Voice Design, 4,52x RT |
| Breeze-TTS-2-GGUF | No disponible | No disponible | Personal / investigación (según model card) | GGUF | Enfoque en actuación de voz teatral en inglés con cues inline `(laugh)` / `(sigh)` |
| k2-fsa/OmniVoice (original) | 613M | 600+ | Apache-2.0 | Pesos originales (no GGUF) | Modelo base sin cuantizar del que deriva esta versión |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Requiere un vocoder complementario obligatorio (higgs-dac-decoder-f16.gguf, 42,7 MiB) cuya licencia es la Boson Higgs Audio 2 Community License, distinta de la Apache-2.0 de los pesos; conviene revisar sus términos antes de uso comercial.
- El runtime, los conversores y la documentación de ArifiLabs están bajo MITNC-1.0, una licencia MIT con una exclusión específica para Anthropic/Claude; los equipos con escáneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben solicitar confirmación por escrito al autor.
- La cobertura de 600+ idiomas es una afirmación de la model card; el Hub solo declara 15 idiomas y los ejemplos de audio verificados se limitan a unos pocos (francés, bosnio, serbio, árabe, rumano, inglés).
- Los valores DNSMOS reportados (3,15 a 3,52) son moderados y varían por idioma; el serbio en cirílico obtiene la puntuación más baja (3,15).
- No hay información sobre sesgos, riesgo de alucinación en texto o comportamiento en textos largos; al ser un modelo TTS, el riesgo principal es la calidad de la prosodia y la fidelidad de la clonación.
- La clonación de voz plantea riesgos de uso indebido (suplantación, deepfakes); aunque la licencia Apache-2.0 no lo restringe, es responsabilidad del despliegue aplicar controles.
- No se documentan límites de longitud de contexto ni de texto de entrada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/OmniVoice-GGUF
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Vocoder requerido: https://huggingface.co/ArifiLabs/Higgs-Audio-V2-Codec-GGUF
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Colección Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
