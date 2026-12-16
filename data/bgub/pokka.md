# bgub/pokka

## Resumen

Pokka 1.0 es una familia de modelos de síntesis de voz (text-to-speech) multilingüe desarrollada por bgub, diseñada para funcionar de forma local y en streaming con una latencia muy baja. Cubre 25 idiomas con clonación de voz zero-shot a partir de un clip de 5 segundos y 40 voces de estudio predefinidas, todo empaquetado en un runtime unificado escrito en Rust que soporta Metal, WebGPU, CPU SIMD y WASM en navegador, sin dependencia de PyTorch ni MLX durante la inferencia.

La familia se distribuye en dos niveles Q8: Pokka (421M parámetros, todos los idiomas, 561 MB) y Pokka Mini (91M de backbone / 120M con vocoder, 15 idiomas principales, 225 MB), junto con checkpoints canónicos en PyTorch FP32 y un vocoder independiente Pokka Vocos para latentes de Kyutai Mimi. El modelo resuelve el problema de la síntesis de voz local de calidad con requisitos de hardware muy modestos, lo que lo hace relevante para aplicaciones en dispositivo, accesibilidad y asistentes de voz sin llamadas a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con flow matching y vocoder Vocos sobre latentes Mimi (según tags) |
| Parametros totales | 421M (Pokka); 91M backbone / 120M con vocoder (Pokka Mini) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesamiento por fragmentos a nivel de frase) |
| Tipos de cuantizacion | Q8 (transformer y vocoder), FP32 (flow head y checkpoints canónicos), FP16 (encoder Mimi) |
| Idiomas soportados | 25: en, es, fr, de, it, pt, ru, ar, zh, ja, ko, hi, cs, uk, fa, tr, id, pl, nl, vi, yue, sv, ur, th, bn |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoints PyTorch FP32); bundles Q8 propietarios del runtime Rust |

## Arquitectura y entrenamiento

Pokka combina un transformer de backbone con un cabezal de flow matching y un vocoder Vocos independiente que opera sobre latentes de Kyutai Mimi. El frontend de pronunciación es completamente determinista y sin componentes GPL: incluye normalización de texto (números, monedas, fechas, unidades, abreviaturas), un etiquetador POS en inglés basado en perceptrón promedio (1,29 MB, 98,9% de precisión en 731 heterónimos Misaki, 0,005 ms de overhead en Rust) y reglas fonéticas y de acentuación para los 25 idiomas.

El runtime de inferencia está escrito íntegramente en Rust y comparte los mismos bundles Q8 entre backends (Metal nativo, WebGPU, CPU SIMD y WASM SIMD128). El encoder de voz Mimi se ejecuta en GPU en Apple Silicon (~7,6 ms) y en CPU en el resto de backends. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Síntesis de voz multilingüe en 25 idiomas, con variedades regionales para inglés (en-US, en-GB, en-AU), portugués (pt-BR, pt-PT) y cinco variedades de árabe.
- Clonación de voz zero-shot a partir de un clip de 5 segundos, incluyendo clonación cruzada entre idiomas.
- 40 voces de estudio predefinidas con licencias permisivas (CC0-1.0, CC-BY-4.0, Apache-2.0).
- Streaming de audio PCM de baja latencia (TTFA de 15,1 ms en Pokka Mini sobre Metal).
- Normalización determinista de texto: números, monedas, fechas de calendario, códigos de unidad y abreviaturas.
- Etiquetado POS en inglés para desambiguación de heterónimos.
- Ejecución en navegador mediante WASM SIMD128 (bundle slim de 143 MB).
- No soporta indicaciones escénicas de emoción, canto ni efectos de sonido no verbales.
- No es un modelo de diálogo full-duplex ni speech-to-speech.

## Casos de uso

- Lectura de artículos y libros en dispositivo: el modelo procesa párrafos largos mediante fragmentación automática por frases en `tts.generate(...)` / `tts.stream(...)`, con voces naturales en inglés y principales idiomas europeos, adecuado para aplicaciones de lectura por voz sin conexión.
- Asistentes de voz locales: con TTFA de 15,1 ms en Pokka Mini sobre Metal y 35,5 ms en Pokka, cumple los requisitos de latencia de asistentes conversacionales en tiempo real sin depender de servicios en la nube.
- Accesibilidad y lectores de pantalla: el runtime WASM SIMD128 (143 MB) permite integrar síntesis de voz en aplicaciones web para usuarios con discapacidad visual, con 25 idiomas y normalización de fechas, números y unidades.
- Clonación de voz para contenido personalizado: a partir de un clip de 5 segundos se puede generar audio con la voz del usuario en cualquiera de los 25 idiomas, útil para doblaje personal, audiolibros o avatares.
- Aplicaciones móviles y de escritorio en Apple Silicon: el backend Metal nativo ejecuta Pokka Mini a 75,4× tiempo real (78,5× en párrafos), lo que permite generar audio más rápido que en tiempo real en un portátil M4 Pro.
- Integración en pipelines de CI/CD para generación de avisos o locuciones: la ausencia de dependencia de PyTorch y la distribución en bundles Q8 autocontenidos simplifican el despliegue en contenedores y entornos reproducibles.
- Atención al cliente automatizada con voces de estudio: las 40 voces predefinidas con licencias permisivas permiten desplegar locuciones comerciales sin preocupaciones de licencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| UTMOS22 EN Studio | 4,325 |
| Praat HNR | 11,85 dB |
| Curvatura de pitch | 12,25 ¢ |
| Error macro MiniMax 21 idiomas | 4,19% |
| Error Shared-14 (Pokka Mini) | 2,67% (0 cap-hits) |
| WER Seed-TTS-Eval EN (200 hablantes no vistos) | 1,40% |
| WER Seed-TTS-Eval EN (Kokoro-82M, referencia) | 1,91% |
| Velocidad Pokka Mini (Metal, M4 Pro) | 75,4× tiempo real (15,1 ms TTFA) |
| Velocidad Pokka Mini (CPU Rust) | 39,7× tiempo real |
| Velocidad Pokka (Metal, M4 Pro) | 24,6× tiempo real (35,5 ms TTFA) |
| Velocidad Pokka (CPU Rust) | 9,7× tiempo real |
| Velocidad WebGPU | 17,6× tiempo real |
| Codificación de voz Mimi (Metal) | ~7,6 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los bundles Q8 ocupan 561 MB (Pokka) y 225 MB (Pokka Mini), más el encoder Mimi FP16.
- GPU recomendadas: Apple Silicon con Metal (M4 Pro medido), GPU con soporte WebGPU, CPU con SIMD.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los bundles Q8; no se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: runtime Rust propio (Metal, WebGPU, CPU SIMD, WASM SIMD128), Python vía `pokka._native`, bundle web slim de 143 MB. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA de 15,1 ms (Pokka Mini Metal), 35,5 ms (Pokka Metal); 75,4× RT (Mini Metal), 39,7× RT (Mini CPU), 24,6× RT (Pokka Metal), 9,7× RT (Pokka CPU), 17,6× RT (WebGPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pokka 1.0 | 421M | no disponible | 1,40% WER Seed-TTS-Eval EN; 4,325 UTMOS22 | Apache-2.0 | Hugging Face (bgub/pokka) |
| Pokka Mini | 91M / 120M con vocoder | no disponible | 2,67% error Shared-14 | Apache-2.0 | Hugging Face (bgub/pokka) |
| Kokoro-82M | 82M | no disponible | 1,91% WER Seed-TTS-Eval EN | no disponible | no disponible |

## Limitaciones y advertencias

- No soporta control teatral de emociones ni indicaciones escénicas (`[whispering]`, `[crying]`, `[shouting]`), canto ni efectos de sonido no verbales.
- No es un modelo de diálogo full-duplex ni speech-to-speech.
- Los prompts largos en inglés deben fragmentarse por frases mediante `tts.generate(...)` / `tts.stream(...)` porque usa tokens fonéticos (~5,5 tokens por palabra).
- La calidad no es uniforme entre los 25 idiomas: inglés y los principales idiomas europeos y CJK tienen mayor naturalidad que los idiomas de recursos bajos.
- Riesgo de alucinación en la pronunciación de texto no normalizado o fuera de las reglas deterministas del frontend.
- La licencia Apache-2.0 permite uso comercial, pero las voces de estudio tienen licencias específicas (CC0-1.0, CC-BY-4.0, Apache-2.0) que deben respetarse individualmente.
- El bundle web slim omite el encoder Mimi y solo acepta voces predefinidas o latentes guardados.
- Instalar desde GitHub requiere Python 3.12+, Rust y Cargo; para japonés se necesita el paquete opcional `pyopenjtalk-plus`.
- No se han publicado datos sobre sesgos demográficos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/bgub/pokka
- Demo y comparativas: https://pokka.bgub.dev
- Repositorio GitHub: https://github.com/bgub/pokka
