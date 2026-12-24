# ArifiLabs/OmniVoice-GGUF

## Resumen

OmniVoice-GGUF es la version cuantizada en formato GGUF del modelo de sintesis de voz k2-fsa/OmniVoice, desarrollado por ArifiLabs para su ejecucion nativa en C++20 mediante el runtime llama-voice.cpp sobre el backend ggml-vulkan. Se trata de un modelo de text-to-speech no autorregresivo basado en difusion enmascarada (masked-diffusion) con 612.577.280 parametros, que cubre mas de 600 idiomas, soporta clonacion de voz y diseno de voz sin audio de referencia (Voice Design) e incluye marcas inline como `[sigh]`.

El modelo resuelve la sintesis de voz multilingue de alta calidad en hardware modesto: con la cuantizacion Q5_0 (413,5 MiB) alcanza 4,52x tiempo real en Vulkan con 436 ms de tiempo hasta el primer audio y unos 308 MiB de VRAM activa. Es relevante porque permite ejecutar TTS con clonacion de voz en local, sin Python y en GPU de consumo, compitiendo con alternativas en la nube de mayor coste.

Esta ficha se centra en la version GGUF publicada por ArifiLabs; el modelo original es k2-fsa/OmniVoice y el vocoder necesario (HiggsDAC) es un proyecto hermano del mismo autor, lo que conviene tener en cuenta para el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text-to-speech no autorregresivo basado en masked-diffusion (TTS) |
| Parametros totales | 612.577.280 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_0 y Q8_0 (formato GGUF) |
| Idiomas soportados | 15 idiomas en los metadatos del Hub: en, ar, ro, bs, hr, sr, fr, de, es, it, pl, pt, zh, ja, ko (el modelo original cubre mas de 600 idiomas) |
| Licencia | Apache-2.0 (pesos); el vocoder HiggsDAC usa Boson Higgs Audio 2 Community License; runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF (nativo para ggml-vulkan / llama-voice.cpp) |

## Arquitectura y entrenamiento

OmniVoice es un modelo de text-to-speech no autorregresivo basado en difusion enmascarada (masked-diffusion), una alternativa a los modelos autoregresivos de sintesis de voz que genera audio de forma paralela y no secuencial. El modelo tiene 612.577.280 parametros y ha sido cuantizado a Q5_0 y Q8_0 por ArifiLabs para su ejecucion en el runtime C++20 llama-voice.cpp con backend ggml-vulkan. La cuantizacion Q5_0 ocupa 413,5 MiB y la Q8_0 626,6 MiB; en Q5_0 las cabezas de audio quedan bloqueadas en Q8_0 para preservar calidad.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo incorpora capacidades destacadas como Voice Design (diseno de voz sin audio de referencia), marcas inline como `[sigh]` y cobertura de mas de 600 idiomas segun el autor original. El vocoder HiggsDAC (42,7 MiB en F16) es un componente obligatorio y se distribuye como proyecto hermano fungible.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue con cobertura de mas de 600 idiomas en el modelo original (15 declarados en los metadatos del Hub).
- Clonacion de voz (voice cloning) a partir de referencias o mediante auto-voz nativa.
- Diseno de voz sin referencia (zero-ref Voice Design): permite describir caracteristicas como genero, edad, tono y acento (por ejemplo "male, low pitch, british accent, whisper").
- Soporte de marcas inline de estilo, como `[sigh]` nativo y efectos vocales en el texto.
- Ejecucion nativa en C++20 sin Python mediante llama-voice.cpp.
- Generacion en tiempo real: 4,52x tiempo real en Vulkan con 436 ms de time-to-first-audio.
- Audio nativo con el vocoder HiggsDAC F16 (42,7 MiB).
- Multiplataforma a traves de Vulkan (probado en SER7 Vulkan0).
- Razonamiento, codigo o vision: no aplica (es un modelo TTS, no un LLM).

## Casos de uso

- Narracion multilingue de contenidos: generar audiolibros o podcasts en frances, arabe, bosnio, rumano, etc., con voces consistentes descritas mediante Voice Design y sin necesidad de grabar locuciones.
- Clonacion de voz para accesibilidad: crear voces personalizadas para usuarios con discapacidad del habla a partir de muestras cortas, ejecutandose en local para proteger datos biometricos.
- Atencion al cliente por voz: sintetizar respuestas en 15 idiomas con baja latencia (436 ms de TTFA) para sistemas IVR o agentes conversacionales desplegados en servidores modestos.
- Dooblaje y localizacion de video: generar pistas de audio en varios idiomas manteniendo el timbre de la voz original mediante clonacion, con sincronizacion en tiempo real (4,52x RT).
- Sistemas embebidos y de borde: 308 MiB de VRAM activa en Q5_0 permiten ejecutar el TTS en mini-PCs o GPUs de consumo sin depender de la nube.
- Generacion de audio para videojuegos: crear barks y dialogos de personajes con voces disenadas por descripcion ("elderly male", "warm female") y efectos vocales inline.
- Prototipado de investigacion en TTS: servir de referencia ligera para comparar calidad (DNSMOS medidos entre 3,15 y 3,52 en los ejemplos publicados) en entornos sin Python.
- Accesibilidad y lectura de pantalla: convertir texto en voz natural para aplicaciones de lectura en movil o escritorio con consumo minimo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, WER, MOS) en la informacion disponible. Los unicos datos cuantitativos publicados en la model card son metricas de ejecucion y calidad de audio percibida:

| Metrica | Valor |
|---|---|
| Factor tiempo real (Q5_0, Vulkan) | 4,52x RT |
| Time-to-first-audio (TTFA) | 436 ms |
| VRAM activa (Q5_0) | ~308 MiB |
| TTFA en reposo (v0.7.3) | 723 ms (3,6x RT) |
| Bloqueo bajo carga (v0.7.3) | 0,0 ms (3,5x RT) bajo un LLM de 6K |
| Peso Q5_0 | 413,5 MiB |
| Peso Q8_0 | 626,6 MiB |
| Vocoder HiggsDAC F16 | 42,7 MiB |
| DNSMOS OVRL (ejemplos) | 3,15 (serbio) a 3,52 (masculino mayor con `[sigh]`) |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 308 MiB activos con cuantizacion Q5_0, mas 42,7 MiB del vocoder HiggsDAC F16.
- GPU recomendadas: cualquier GPU compatible con Vulkan; la model card indica pruebas en un SER7 Vulkan0 (iGPU de APU AMD). No se han publicado pruebas en A100, H100, RTX 4090 u otras GPU de gama alta; no disponible.
- Cabe en GPUs de consumo y en iGPU con soporte Vulkan gracias a su huella de ~350 MiB.
- Opciones de despliegue: llama-voice.cpp v0.7.3 (CLI llama-voice-cli y runtime C++20); no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 436 ms de TTFA y 4,52x tiempo real en Vulkan; 723 ms en reposo y 0,0 ms de bloqueo bajo carga con un LLM de 6K en pruebas verificadas.
- Requisitos de sistema: sin dependencias de Python para la ejecucion; compilacion en C++20 con backend ggml-vulkan.

## Comparativa con modelos similares

| Aspecto | OmniVoice-GGUF (Q5_0) | k2-fsa/OmniVoice (original) | Breeze-TTS-2-GGUF | Higgs-Audio-V2-Codec-GGUF |
|---|---|---|---|---|
| Tipo | TTS cuantizado GGUF | TTS original | TTS cuantizado GGUF | Vocoder |
| Parametros | 612.577.280 | 612M (según model card) | No disponible | 42,7 MiB F16 |
| Idiomas | 15 en metadatos / 600+ cubiertos | 600+ | Ingles destacado | No aplica |
| Contexto | No disponible | No disponible | No disponible | No aplica |
| Licencia | Apache-2.0 (pesos) | Apache-2.0 | No disponible | Boson Higgs Audio 2 Community License |
| Uso recomendado | Clonacion multilingue y Voice Design | Referencia de investigacion | Actuacion teatral en ingles | Vocoder obligatorio |

La model card recomienda OmniVoice-GGUF para clonacion multilingue, Voice Design regional y generacion rapida (4,52x RT), y Breeze-TTS-2-GGUF para actuacion teatral en ingles con marcas inline `(laugh)` / `(sigh)`. No se han proporcionado datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Requiere un vocoder externo obligatorio (`higgs-dac-decoder-f16.gguf`, 42,7 MiB) con su propia licencia (Boson Higgs Audio 2 Community License), distinta de la Apache-2.0 de los pesos.
- La licencia del runtime y los scripts de conversion es MITNC-1.0, que puede imponer restricciones adicionales al uso comercial.
- El modelo original cubre mas de 600 idiomas, pero en los metadatos del Hub solo figuran 15; conviene verificar la cobertura real para idiomas fuera de esa lista.
- Riesgo de alucinacion en TTS: el modelo puede generar prosodia o pronunciacion incorrecta en idiomas o textos poco representados.
- Los datos de calidad publicados (DNSMOS entre 3,15 y 3,52) corresponden a ejemplos seleccionados por el autor; no hay evaluaciones independientes ni MOS humano.
- No se han publicado resultados de benchmarks estandarizados ni de WER/MOS; la comparativa con alternativas es limitada.
- La longitud de contexto no esta especificada, lo que dificulta dimensionar entradas de texto largas.
- Las pruebas de rendimiento se limitaron a un equipo concreto (SER7 Vulkan0); no hay datos en GPU discretas.
- Algunas voces de ejemplo corresponden a Voice Design generado, pero la clonacion de voces reales requiere consentimiento y puede conllevar implicaciones legales segun la jurisdiccion.

## Enlaces

- [ArifiLabs/OmniVoice-GGUF en Hugging Face](https://huggingface.co/ArifiLabs/OmniVoice-GGUF)
- [Modelo original k2-fsa/OmniVoice](https://huggingface.co/k2-fsa/OmniVoice)
- [ArifiLabs/Higgs-Audio-V2-Codec-GGUF (vocoder)](https://huggingface.co/ArifiLabs/Higgs-Audio-V2-Codec-GGUF)
- [Repositorio llama-voice.cpp (v0.7.3)](https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3)
- [Comparador de audio en vivo](https://arifilabs.com/llama-voice-cpp/benchmarks.html)
- [Space interactivo de showcase](https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase)
- [Coleccion de modelos de voz GGUF de ArifiLabs](https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723)
- [Producto llama-voice.cpp](https://arifilabs.com/llama-voice-cpp/)
