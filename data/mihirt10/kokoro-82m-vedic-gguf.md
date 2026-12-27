# Mihirt10/Kokoro-82M-Vedic-GGUF

## Resumen

Kokoro-82M-Vedic-GGUF es un paquete de pesos GGUF pre-cuantizados para Vedic-Kokoro, una bifurcación del modelo de síntesis de voz hexgrad/Kokoro-82M (82 millones de parámetros, arquitectura no autorregresiva basada en ALBERT PL-BERT, StyleTTS2 e iSTFTNet). Lo publica el usuario Mihirt10 y su propósito es ejecutar TTS de alta fidelidad en C++ puro, sin Python, PyTorch ni espeak-ng, mediante el runtime propio vedic-llama.cpp.

El aporte principal es la compresión del codificador ALBERT con el esquema de cuantización VQ3_H (3,625 bits por peso, subbloques con desplazamiento en base Nikhilam): el archivo principal pesa 39,77 MiB frente a los 58,91 MiB en F32, con una similitud coseno de forma de onda de 0,996406 respecto a FP32, superior a Q8_0 (0,992392). El paquete añade además SSML de Google Cloud, clonación de voz zero-shot, modo full-duplex con LLM y vocoder preservado en F16 (mmproj de 198,80 MiB).

Es relevante porque ata la síntesis de voz a un servidor compatible con la API /v1/realtime y a LLMs GGUF arbitrarios, reduciendo el footprint de ejecución de ~2,5 GB (Python + PyTorch + misaki + espeak-ng) a ~20 MB de C++. No obstante, requiere un runtime no estándar: llama.cpp de serie no puede cargar estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS no autorregresiva: ALBERT PL-BERT (codificador de texto) + StyleTTS2 (predictor de prosodia y manifold de estilo) + iSTFTNet (vocoder) |
| Parametros totales | 5.815.552 según metadatos del Hub; el autor denomina al modelo base Kokoro-82M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de síntesis de voz por cláusula/oración, no de contexto extenso) |
| Tipos de cuantizacion | GGUF con VQ3_H (3,625 bits/peso) y Q4_K en el codificador; F16 en el mmproj; soporte de kv_nq4_h (4,25 bits) en el runtime para caché KV del LLM acoplado |
| Idiomas soportados | en, hi, es, fr, it, pt, ja, zh (8 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Kokoro-82M-Vedic-TTS-Edge.gguf y mmproj-Kokoro-82M-F16.gguf) |

## Arquitectura y entrenamiento

Vedic-Kokoro no entrena un modelo nuevo: reempaqueta los pesos oficiales de hexgrad/Kokoro-82M en dos archivos GGUF. El primero, Kokoro-82M-Vedic-TTS-Edge.gguf (39,77 MiB), contiene el codificador de texto ALBERT PL-BERT con los tensores neuronales comprimidos 7,1x (de 22,18 MiB en FP32 a 3,11 MiB, ~4,49 bits por peso efectivos) mediante VQ3_H y Q4_K, más un léxico de pronunciación offline embebido de 36,66 MiB que elimina la dependencia de espeak-ng. El segundo, mmproj-Kokoro-82M-F16.gguf (198,80 MiB), mantiene en F16 el predictor de prosodia StyleTTS2, el manifold de 54 voces con estilo [510, 256] y el vocoder iSTFTNet para preservar la fase armónica sin artefactos.

La innovación está en el runtime vedic-llama.cpp (C11/C++17) y en la aceleración DSP: recurrencia armónica de adición de ángulos de Baudhayana (reduce de 216.000 a 24.000 llamadas trigonométricas por segundo en SineGen, 9x menos, 80,85 dB de SNR), mariposa de factores primos Good-Thomas 4x5 para STFT/iSTFT de 20 puntos (de 440 a 32 multiplicaciones por trama, 13,75x menos, 130,96 dB de SNR), kernels Snake fusionados y upsampling col2im_1d en GPU con 256 hilos. El vocoder por tramas de 200 ms con solapamiento y guardado (Overlap-Save) y crossfade coseno de 5 ms reduce el tiempo hasta el primer audio a 103,86 ms frente a los 1.376 ms de esperar la oración completa. No se documenta el dataset de entrenamiento original ni si hubo RLHF/DPO: son los del modelo base Kokoro-82M, no detallados en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en 8 idiomas: inglés, hindi, español, francés, italiano, portugués, japonés y chino.
- Control de emociones y estilo mediante SSML de Google Cloud (`<google:style>`) y etiquetas propias como `[excited]`, `[calm]`, `[empathetic]`, `[firm]` o `[whisper]`.
- Efectos de voz emparejados con el hablante: `[breath]`, `[sigh]` y `[chuckle]`.
- Clonación de voz zero-shot mediante `--tts-speaker-file`, dentro de un manifold de 54 voces.
- Modo full-duplex con LLM (`vedic-kokoro-server --vedic-duplex`): interrupción por voz del usuario a 140 ms, ducking suave de -12 dB ante ruidos breves (40 a 120 ms) y rollback exacto por sílaba de la caché KV del LLM.
- Reproducción en streaming con baja latencia (103,86 ms hasta el primer audio).
- Opciones de masterización: 48 kHz Studio Air y -16 LUFS.
- Emisión de microcláusulas mientras un LLM Vedic GGUF (Llama-3.1-8B, Qwen2.5-14B, Qwen2.5-32B) sigue decodificando.
- Integración con la API /v1/realtime compatible con endpoints.
- No es un modelo de texto: la feature-extraction que figura en los tags corresponde al codificador, no a generación de lenguaje.

## Casos de uso

- Atención al cliente telefónica automatizada: el servidor full-duplex permite que el agente de voz emita microcláusulas mientras el LLM de fondo decodifica, y que el usuario interrumpa con corte a 140 ms, evitando la sensación de conversación bloqueada.
- Lectura de notificaciones y alertas en tiempo real: con 103,86 ms hasta el primer audio y 9,04x-10,76x de velocidad en tiempo real, es apto para avisos en dispositivos con recursos limitados.
- Accesibilidad y lectores de pantalla offline: al eliminar Python, PyTorch y espeak-ng (~2,5 GB) y quedar en ~20 MB de C++, puede embeberse en sistemas sin intérprete de Python.
- Doblaje y narración multilingüe: los 8 idiomas con léxico de pronunciación embebido y control de emociones vía SSML cubren locuciones con múltiples registros sin servidores externos.
- Asistentes de voz tipo voz-a-voz con LLM local: combinando los pesos GGUF de Kokoro con un LLM Vedic (8B/14B/32B) y la caché KV cuantizada kv_nq4_h, se construye un pipeline completo de ASR-LLM-TTS en un solo runtime.
- Pruebas de voz personalizada en prototipos: la clonación zero-shot con speaker file permite generar demos con voces específicas antes de contratar grabaciones.
- Conducción de agentes en modo manos libres: el ducking a -12 dB ante ruidos breves evita cortes falsos cuando el entorno es ruidoso.

## Benchmarks y rendimiento

Los datos publicados proceden de mediciones del propio autor en un Apple M4 Pro (24 GiB de RAM unificada) con pesos oficiales de Kokoro-82M.

| Metrica | Kokoro original (Python/PyTorch) | llama.cpp estándar (F32/Q8_0) | Vedic-Kokoro (TTS-Edge GGUF) |
|---|---|---|---|
| Huella del entorno de ejecución | ~2.500 MB (Python + PyTorch + misaki + espeak-ng) | ~25 MB C++ (espeak-ng externo fuera de EN) | ~20 MB C++ puro (0 Python, 0 espeak-ng) |
| Tamaño del archivo de backbone | 312 MiB (FP32 + voces .pt) | 58,91 MiB (F32) / 42,83 MiB (Q8_0) + 198,80 MiB mmproj | 39,77 MiB (tts-edge) + 198,80 MiB mmproj |
| Tensores neuronales ALBERT | 22,18 MiB (32,00 bpw) | 22,18 MiB (F32) / 6,10 MiB (Q8_0, 8,81 bpw) | 3,11 MiB (4,49 bpw, 7,1x menor que FP32) |
| Similitud coseno de forma de onda vs FP32 | 1,000000 (referencia) | 0,992392 (Q8_0, deriva de duración de 75 ms) | 0,996406 (supera a Q8_0, coincidencia exacta de 160.200 muestras) |
| Llamadas trigonométricas SineGen/s | 216.000 | 216.000 | 24.000 (9x menos, 80,85 dB SNR) |
| Multiplicaciones STFT/iSTFT 20 puntos/trama | 440 | 440 | 32 (13,75x menos, 130,96 dB SNR) |
| Velocidad de síntesis (30,5 s de audio) | ~5x-8x en caliente (1,5-3,0 s de importación en frío) | 4,61x tiempo real (6,61 s) | 9,04x (la cifra se corta en la información disponible; el rango citado llega a 10,76x) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto porque el modelo es de sínteis de voz. Tampoco se ofrecen métricas objetivas de calidad MOS: la única medida de fidelidad es la similitud coseno frente a FP32.

## Requisitos de hardware

- No se especifican requisitos mínimos de VRAM. Por tamaño, el archivo principal (39,77 MiB) y el mmproj (198,80 MiB) suman unos 240 MiB en disco y caben en cualquier GPU de consumo, incluidos iGPU y sistemas embebidos de gama baja.
- El autor valida sobre Apple M4 Pro (24 GiB de RAM unificada) y documenta kernels para CPU, Apple Metal, NVIDIA CUDA, AMD ROCm y Vulkan.
- GPU recomendadas: no disponibles; el cuello de botella no es la memoria, sino tener un backend soportado por vedic-llama.cpp.
- En consumer GPU cabe en cualquier tarjeta con soporte CUDA, ROCm o Vulkan, incluyendo GTX 1650 o RTX 4060; no se requiere A100 ni H100.
- Opciones de despliegue: exclusivamente vedic-llama.cpp (rama `vedic/main`, referencia `vedic/kokoro-duplex`). El servidor se lanza con `vedic-kokoro-server` y, para full-duplex, con `--vedic-duplex`. Stock llama.cpp, vLLM, Ollama y TGI no pueden cargar VQ3_H.
- Latencia: 103,86 ms de time-to-first-audio en streaming (frente a 1.376 ms del Kokoro original); interrupción full-duplex a 140 ms; latencia total de voz-duplex documentada en 145,38 ms.
- Throughput: 9,04x a 10,76x tiempo real para 30,5 s de audio en el entorno de medida; 4,61x en llama.cpp estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Runtime | Licencia | Fidelidad/velocidad | Disponibilidad |
|---|---|---|---|---|---|---|
| Kokoro-82M-Vedic-GGUF | 5.815.552 según Hub (base "82M") | 8 (en, hi, es, fr, it, pt, ja, zh) | vedic-llama.cpp (C++ ~20 MB) | Apache 2.0 | 0,996406 coseno vs FP32; 103,86 ms hasta primer audio; 9,04x-10,76x tiempo real | GGUF en Hub, con 0 descargas |
| hexgrad/Kokoro-82M (original) | 82M | mismo conjunto | Python + PyTorch + misaki + espeak-ng (~2.500 MB) | Apache 2.0 | Referencia FP32; espera a la oración completa (1.376 ms) | Popular y ampliamente desplegado |
| llama.cpp Kokoro (F32/Q8_0) | 82M | inglés sin espeak-ng; resto requiere espeak-ng | llama.cpp estándar (~25 MB) | Apache 2.0 | 0,992392 coseno (Q8_0), deriva de 75 ms; 4,61x tiempo real | Disponible en el ecosistema llama.cpp |
| Estilos SSML + clonación | Requiere wrappers externos en los anteriores | Igual | Python adicional | — | No comparable | Solo en Vedic-Kokoro |

En rendimiento puro (similitud, latencia de streaming, full-duplex), Vedic-Kokoro supera al Kokoro original y a llama.cpp estándar; su desventaja es la dependencia de un runtime propio mantenido por un único proyecto y un número de descargas y likes de 0 y 1 respectivamente en el momento del registro.

## Limitaciones y advertencias

- Dependencia crítica de runtime: los pesos usan VQ3_H y no cargan en llama.cpp estándar ni en vLLM, Ollama o TGI; el proyecto debe mantenerse y compilarse desde la rama `vedic/main`.
- Madurez bajo: el repositorio tiene 0 descargas y 1 like; creado y actualizado el 2026-12-27, lo que sugiere una publicación reciente sin validación comunitaria.
- Discrepancia en el recuento de parámetros: el Hub reporta 5.815.552 parámetros mientras que el modelo base se rotula Kokoro-82M; conviene verificar el origen exacto de los tensores antes de producción.
- La cifra de velocidad de síntesis aparece truncada en la documentación ("9.04x incl. col…"), por lo que el techo de 10,76x no está confirmado para el archivo TTS-Edge concreto.
- No se documenta la composición del dataset de entrenamiento, sesgos lingüísticos por idioma, ni evaluaciones subjetivas de calidad (MOS), ni tasa de alucinación prosódica.
- El modo full-duplex exige además un LLM Vedic GGUF (Llama-3.1-8B, Qwen2.5-14B o Qwen2.5-32B) del mismo autor, de modo que el sistema completo queda ligado a ese ecosistema.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la atribución a hexgrad deben conservarse.
- Soporte de idiomas fuera del inglés depende del léxico embebido; no se detalla la cobertura para variantes regionales del español (por ejemplo, castellano frente a otras normas) ni de otras lenguas.
- No hay resultados de benchmarks independientes; todos los datos son mediciones del propio autor en un único equipo (Apple M4 Pro).

## Enlaces

- Hugging Face: https://huggingface.co/Mihirt10/Kokoro-82M-Vedic-GGUF
- Repositorio Vedic-Kokoro: https://github.com/mihirtailoraipm-ux/vedic-kokoro
- Runtime Vedic-llama.cpp: https://github.com/mihirtailoraipm-ux/vedic-llama.cpp
- Rama de referencia Kokoro-Duplex: https://github.com/mihirtailoraipm-ux/vedic-llama.cpp/tree/vedic/kokoro-duplex
- Perfil del autor (pesos LLM Vedic 8B/14B/32B): https://huggingface.co/Mihirt10
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
