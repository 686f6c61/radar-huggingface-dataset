# ArifiLabs/Kokoro-82M-GGUF

## Resumen

Kokoro-82M-GGUF es la version cuantizada en formato GGUF del modelo de sintesis de voz hexgrad/Kokoro-82M, publicada por ArifiLabs. Se trata de un modelo de text-to-speech de 97,3 millones de parametros en arquitectura StyleTTS2 con decodificador ISTFTNet, entrenado para generar audio a 24 kHz en multiples idiomas. ArifiLabs empaqueta en un solo fichero los pesos, las 54 voces predefinidas y el front-end fonetico (CMUdict para ingles US/GB y un conversor grafo-fonema neuronal), de modo que no requiere Python ni espeak-ng en tiempo de ejecucion.

La relevancia del modelo reside en su coste: con 162 MiB en cuantizacion Q8_0 y una velocidad declarada de hasta 22,8 veces tiempo real en GPU, puede ejecutarse en un portatil, en una iGPU o en un hub de domotica. El modelo base es Apache-2.0 y soporta ingles, espanol, frances, hindi, italiano, japones, portugues y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con decodificador ISTFTNet (sintesis neuronal de audio) |
| Parametros totales | 97.325.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (216 MiB) y Q8_0 (162 MiB) |
| Idiomas soportados | en, es, fr, hi, it, ja, pt, zh |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF (auto-contenido: pesos, 54 voces y front-end KG2P) |

## Arquitectura y entrenamiento

El modelo subyacente, Kokoro-82M de hexgrad, emplea una arquitectura StyleTTS2 con decodificador ISTFTNet, orientada a la sintesis directa de forma de onda a 24 kHz. Esta version GGUF no reentrena el modelo: es una conversion cuantizada del base model original, que integra en el propio fichero el diccionario CMUdict (ingles estadounidense y britanico) y un conversor grafo-fonema neuronal (KG2P), eliminando la dependencia de espeak-ng y de paquetes de voces `.pt` externos. Los detalles de composicion del dataset y del proceso de entrenamiento (numero de tokens de audio o uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

Como innovacion de la conversion destaca el empaquetado de las 54 voces junto a los pesos en un unico GGUF y el soporte de la libreria llama-voice.cpp, con la que se reporta un rendimiento de 22,8 veces tiempo real en GPU (159,9 ms para generar 3,65 s de audio) y 13,5 veces tiempo real en referencia.

## Capacidades

- Sintesis de voz multilingue a 24 kHz en 8 idiomas (en, es, fr, hi, it, ja, pt, zh) con acentos US/GB para ingles.
- 54 voces predefinidas embebidas en el fichero, sin descarga adicional.
- Front-end fonetico integrado (CMUdict y KG2P) que evita la dependencia de espeak-ng.
- Lectura de texto tecnico: la model card menciona soporte de codigo hablado, matematicas, anos y acronimos (por ejemplo `prefill`, `API`, `72°`).
- Ejecucion sin Python mediante el runtime C++20 llama-voice.cpp.
- No soporta zero-shot voice cloning; el autor recomienda OmniVoice-GGUF o Breeze-TTS-2-GGUF para ese caso.

## Casos de uso

- Asistentes de voz en un hub de domotica o Raspberry Pi: el fichero Q8_0 de 162 MiB cabe en memoria de un dispositivo embebido y permite respuestas habladas en castellano con la voz `ef_dora` sin dependencias externas.
- Lectura de documentos tecnicos y articulos en aplicaciones de accesibilidad: el front-end integrado pronuncia correctamente codigo, acronimos y cifras sin postprocesado manual.
- Audiolibros y narracion automatizada: con las 54 voces y varios idiomas se puede asignar voces distintas por personaje o por seccion manteniendo un solo fichero de modelo.
- Generacion de voz en aplicaciones de escritorio en C++ sin Python: llama-voice.cpp ofrece una CLI y un runtime nativo que se integra en binarios sin anadir un entorno de Python ni PyTorch.
- Prototipado rapido de interfaces conversacionales: 13,5 veces tiempo real en CPU/ige y 22,8 veces en GPU permiten ciclos de iteracion de audio casi instantaneos en un portatil.
- Demos y plug-ins de navegador o escritorio: el tamano compacto (162 MiB en Q8_0) facilita distribuir el modelo junto a la aplicacion sin descarga de pesos adicionales ni de voces.
- Localizacion de contenido multimodular: traduccion asistida y doblaje ligero en los 8 idiomas soportados, con voces dedicadas por locale (por ejemplo `bm_george` para ingles britanico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de velocidad: 22,8 veces tiempo real en GPU (159,9 ms para 3,65 s de audio) y 13,5 veces tiempo real en referencia, con los ficheros de 162 MiB (Q8_0) y 216 MiB (F16).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 162 MiB en Q8_0 y 216 MiB en F16 para el modelo y el front-end; el pico de trabajo dependerá del runtime.
- GPU recomendadas: el autor reporta pruebas en una iGPU AMD Radeon 780M; cualquier GPU moderna con soporte de llama-voice.cpp es suficiente.
- Cabe en GPU de consumo: si, con amplia holgura; tambien en CPU y en dispositivos embebidos.
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20, version v0.7.3 verificada), con CLI `llama-voice-cli` y opcion de descarga integrada; no se documentan otros runtimes en la informacion disponible.
- Latencia y throughput: hasta 22,8 veces tiempo real en GPU y 13,5 veces tiempo real en referencia; 159,9 ms para 3,65 s de audio en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-GGUF | 97,3 M | no disponible | 22,8x RT en GPU, 13,5x RT en referencia | Apache-2.0 | GGUF, llama-voice.cpp |
| OmniVoice-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF; orientado a voice cloning |
| Breeze-TTS-2-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF; orientado a voice cloning |

Los dos modelos hermanos mencionados por el autor se diferencian por ofrecer clonacion de voz zero-shot, capacidad que Kokoro-82M-GGUF no cubre. No se dispone de datos de contexto ni de rendimiento de esos dos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No incluye clonacion de voz zero-shot; para ese caso de uso el autor apunta a otros modelos del mismo ecosistema.
- La licencia Apache-2.0 cubre los pesos; el runtime y los scripts de conversion de ArifiLabs usan MITNC-1.0, que conviene revisar antes de uso comercial.
- El proceso de cuantizacion Q8_0 puede introducir diferencias menores de calidad frente a la referencia F16; el autor recomienda F16 como referencia completa.
- No se documentan datos de sesgo, evaluacion de calidad perceptual (MOS) ni analisis de alucinacion en la informacion disponible.
- El soporte depende en la practica de llama-voice.cpp v0.7.3; el rendimiento puede variar en otras versiones del runtime.
- La model card no detalla el contexto de entrada textual ni la longitud maxima del texto sintetizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Runtime llama-voice.cpp (v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de voces GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
