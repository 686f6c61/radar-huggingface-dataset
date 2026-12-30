# mesmertech/mesm-neutts-micro

## Resumen

Mesm-NeuTTS-Micro (denominado también NeuTTS-Micro v2 Turbo) es un modelo de síntesis de voz (text-to-speech) en inglés, desarrollado por mesmertech mediante destilación de neuphonic/neutts-mini-1. Resuelve la síntesis de voz de alta calidad y el clonado de voz y lo hace íntegramente en CPU local, incluso en el navegador mediante WebAssembly: el modelo es CPU-only, no depende de GPU y la síntesis se ejecuta en el cliente. Su relevancia reciente reside en que condensa un TTS de 78,54 MB en un cuerpo de pesos de 14,59 MB (backbone) más un decoder de streaming de 6,35 MB, un total de 20,95 MB (20,14 MB con compresión Brotli-11), y añade opcionalmente un codificador de voz de 5,48 MB para clonado, incrementando el total.

El modelo base declara 29.965.519 parámetros y se distribuye en formato GGUF cuantizado con licencia propia neutts-open-license-1.1. Atiende solo inglés (frente a los nueve idiomas del modelo original) y genera audio mono a 24 kHz mediante streaming, con una latencia de tiempo hasta el primer audio (TTFA) de 20,7 ms a un hilo y 8,0 ms a cuatro hilos en un Intel Core i7-14700K. Es una opción orientada a despliegue en cliente ligero, dispositivos con CPU y aplicaciones web, no a maximizar la similitud de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS backbone + decoder en streaming (arquitectura detallada no disponible) |
| Parametros totales | 29.965.519 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (nivel de cuantizacion de los pesos no disponible); pesos comprimidos con Brotli-11 |
| Idiomas soportados | Inglés (en) |
| Licencia | neutts-open-license-1.1 (etiqueta `license: other`) |
| Formato de pesos | GGUF, con binarios WASM y cargador para navegador |

## Arquitectura y entrenamiento

El modelo es un destilado de neuphonic/neutts-mini-1 sobre datos en inglés. Se compone de tres ficheros: un backbone de 14.592.512 bytes (13.864.482 con Brotli-11), un decoder en streaming de 6.354.528 bytes (6.276.548 comprimidos) y un codificador de voz opcional de 5.480.640 bytes (5.384.787 comprimidos). Los pesos de habla suman 20.947.040 bytes (20.141.030 comprimidos) y el conjunto con clonado alcanza 26.427.680 bytes (25.525.817 comprimidos). Se acompaña de un runtime escrito en C++ nativo y de dos builds WASM (cuatro hilos, 5.226.077 bytes / 1.292.114 comprimidos; un hilo, 5.172.194 bytes / 1.278.839 comprimidos) que producen muestras idénticas al runtime nativo con la misma semilla.

La destilación reduce el tamaño de los pesos originales Q8_0 de Mini 1 en un factor de 3,75× para habla (78,54 MB originales frente a 20,95 MB) y de 4,83× con el codificador (127,74 MB frente a 26,43 MB). No se indica el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El proceso de selección de checkpoint declarado emplea un conjunto de desarrollo inglés de 80 prompts (DEV-80) con umbrales explícitos por métrica. No se documentan innovaciones como decodificación especulativa o atención lineal. La optimización principal documentada es la ingeniería del runtime: en comparación con el baseline (decoder FP32 y empaquetado desactivado), Turbo es 2,38× más rápido a un hilo y 2,51× a cuatro; el ahorro de carga en frío es de un quinto del tiempo (34 ms frente a 169 ms).

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con salida de audio mono a 24 kHz en streaming.
- Clonado de voz a partir de una grabación y su transcripción, mediante el codificador de voz opcional.
- Ejecución local en CPU, tanto en procesos nativos en C++ como en navegador sobre WebAssembly (builds de uno y cuatro hilos).
- Voces integradas: el sitio añade 53–85 kB comprimidos por voz; solo una grabación nueva requiere el codificador.
- Control determinista mediante semilla (se documenta el uso de semilla 42 en las demos espectrales).
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal, visión ni audio de entrada más allá de la referencia para clonado.
- Multilingüe: no, limitado a inglés (el modelo base soporta nueve idiomas).

## Casos de uso

- Clonado de voz en el navegador: la aplicación descarga los pesos (25,5 MB comprimidos con codificador) y ejecuta la clonación y la síntesis en el cliente sin servidor; adecuado para herramientas web gratuitas de generación de voz con privacidad por diseño, ya que la grabación no sale del dispositivo.
- Lectura de texto en aplicaciones offline: el backbone y el decoder de 20,9 MB caben en repositorios pequeños y permiten narrar contenidos en dispositivos con CPU, sin GPU, con TTFA de 8–21 ms.
- Accesibilidad web: integración como lector de pantalla o lector de artículos en una página mediante el build WASM de un hilo (5,17 MB), generando audio en streaming a 24 kHz.
- Sistemas embebidos y IoT con voz: el pico de memoria nativa a cuatro hilos es de +95 MB tras la carga con voz en caché (+112 MB clonando y hablando), frente a +221/+256 MB de Mini 1, lo que permite desplegar en dispositivos con RAM limitada.
- Evaluación y prototipado rápido de modelos TTS: gracias a su tamaño reducido y a la semejanza espectral con Mini 1 (misma referencia y transcripción, semilla 42), sirve como banco de pruebas para experimentos de destilación y runtime sin consumir VRAM.
- Generación de audio para pruebas de regresión en CI: el runtime nativo con pesos de 21 MB se puede incluir en un pipeline de integración continua para verificar que los cambios en el código no alteran las muestras generadas con semilla fija.
- Locución de contenido en inglés en herramientas de terceros: dado que el idioma es solo inglés, encaja en generación de avisos, anuncios y narraciones en ese idioma, no en mercados multilingües.

## Benchmarks y rendimiento

Resultados declarados sobre DEV-80 en inglés (conjunto de desarrollo; las métricas son estimaciones automáticas; el subconjunto limpio tiene 24 ejemplos de LibriTTS):

| Medida | Mini 1 | Micro v2 Turbo | Umbral seleccion |
|---|---:|---:|---:|
| Audiobox PQ limpieza (↑) | 7,74 | 7,721 | ≥ 7,45 |
| UTMOSv2 limpieza (↑) | 3,38 | 3,331 | ≥ 3,20 |
| NISQA MOS limpieza (↑) | 4,85 | 4,989 | ≥ 4,40 |
| WavLM-L similitud limpieza (↑) | 0,564 | 0,536 | ≥ 0,50 |
| WER estándar Whisper (↓) | 1,19 % | 1,12 % | ≤ 2,0 % |
| Zumbido 80 Hz limpieza (↓) | 0,97 dB | 0,607 dB | ≤ 1,5 dB |

En los ocho prompts "hard entity", el WER de Turbo fue del 26,56 %, lo que eleva el WER global de los 80 ítems al 3,22 %. Sobre los 80 ítems completos, Turbo obtuvo 6,993 en Audiobox PQ, 3,141 en UTMOSv2 y 4,351 en NISQA.

Comparativa declarada de otros modelos sobre DEV-80 inglés:

| Modelo | Tamano del fichero | WavLM-L (↑) | PQ (↑) | WER estándar (↓) |
|---|---:|---:|---:|---:|
| ZipVoice-Distill | 185 MB (INT8) | 0,633 | 7,59 | 3,94 % |
| Kyutai Pocket-TTS | 235,7 MB | 0,509 | 7,68 | 1,26 % |
| F5-TTS v1 | 1,35 GB | 0,619 | 7,63 | 4,43 % |
| Qwen3-TTS-1.7B | 4,54 GB | 0,683 | 7,80 | 2,32 % |

Velocidad en CPU (Intel Core i7-14700K, C++ nativo, núcleos de rendimiento anclados, mediana de tres rondas intercaladas):

| Pesos / runtime | 1 hilo | TTFA 1 hilo | 4 hilos | TTFA 4 hilos | Carga, 4 hilos |
|---|---:|---:|---:|---:|---:|
| Mini 1 Q8_0 / baseline | 12,92× | 34,5 ms | 29,03× | 13,6 ms | 169 ms |
| Mini 1 Q8_0 / Turbo | 14,60× | 32,7 ms | 30,39× | 13,2 ms | 79 ms |
| Micro v2 / Turbo | 30,72× | 20,7 ms | 72,78× | 8,0 ms | 34 ms |

En una prueba separada de diez segundos, con la librería original: Mini 1 Q8_0 rinde 12,7× / 33,7 ms (1 hilo) y 27,8× / 13,6 ms (4 hilos); con la librería Turbo, Mini 1 Q8_0 rinde 14,2× / 32,6 ms y 34,2× / 12,3 ms; Micro v2 con librería Turbo rinde 33,5× / 19,5 ms y 79,1× / 7,5 ms. A librería fija, el cambio de pesos aporta 2,36× a un hilo y 2,31× a cuatro.

Memoria nativa a cuatro hilos:

| | Tras carga | Pico con voz en caché | Pico clonando y hablando |
|---|---:|---:|---:|
| Mini 1 | +168 MB | +221 MB | +256 MB |
| Micro v2 Turbo | +50 MB | +95 MB | +112 MB |

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para CPU, sin requisitos de GPU.
- VRAM estimada: no aplica (0 GB); el despliegue es CPU-only.
- Memoria nativa: +50 MB tras la carga, +95 MB de pico con voz en caché y +112 MB clonando, a cuatro hilos (incrementos sobre el proceso host de Python); el navegador añade el heap WASM, los bytes descargados y los búferes de audio.
- Hardware de referencia: Intel Core i7-14700K con núcleos de rendimiento anclados; no se han publicado medidas para otras CPU.
- Descarga: 20,14 MB comprimidos sin clonado y 25,53 MB con clonado; el engine WASM con cargador ocupa 1,29 MB comprimidos (cuatro hilos) o 1,28 MB (un hilo); cada voz integrada añade 53–85 kB comprimidos.
- Rendimiento: 30,72× tiempo real a un hilo y 72,78× a cuatro hilos (frase de aproximadamente siete segundos); TTFA de 20,7 ms (1 hilo) y 8,0 ms (4 hilos); carga de 34 ms a cuatro hilos.
- Opciones de despliegue: librería nativa en C++ y build WebAssembly en navegador. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Clonado de voz | WavLM-L (DEV-80) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mesm-NeuTTS-Micro | 20,95 MB (habla); 26,43 MB con encoder | Solo inglés | Sí (encoder opcional, 5,48 MB) | 0,536 | neutts-open-license-1.1 | Hugging Face y web mesmer.tools |
| neuphonic/neutts-mini-1 (Q8_0) | 78,54 MB habla; 127,74 MB con encoder | Nueve idiomas | Sí | 0,564 | no disponible | Hugging Face |
| ZipVoice-Distill | 185 MB (INT8) | no disponible | no disponible | 0,633 | no disponible | no disponible |
| Kyutai Pocket-TTS | 235,7 MB | no disponible | no disponible | 0,509 | no disponible | no disponible |
| Qwen3-TTS-1.7B | 4,54 GB | no disponible | no disponible | 0,683 | no disponible | no disponible |

El modelo sacrifica idiomas (de nueve a uno) y similitud de hablante (de 0,564 a 0,536) a cambio de una reducción de peso de 3,75×–4,83× y una velocidad de 30,72×/72,78× en CPU. Qwen3-TTS-1.7B obtiene la mejor similitud del grupo (0,683) con un peso 217× mayor en bruto.

## Limitaciones y advertencias

- Solo inglés: la destilación elimina los otros ocho idiomas del modelo base; no sirve para contenido multilingüe.
- Similitud de hablante degradada: WavLM-L baja de 0,564 a 0,536 frente a Mini 1; en entidades difíciles el WER de Turbo es del 26,56 %, quizás de mal pronóstico de nombres propios o términos raros.
- Métricas de evaluación: las puntuaciones de DEV-80 son estimaciones automáticas sobre un conjunto de desarrollo de solo 80 prompts; el 24 de ejemplo limpios proceden de LibriTTS y no representan grabaciones telefónicas ruidosas.
- La evaluación nativa reutilizó codificaciones de referencia en caché y no aísla el efecto de sustituir el codificador de voz.
- Uso comercial: la licencia neutts-open-license-1.1 es "other"; su texto debe revisarse antes de producción, condiciones concretas no disponibles.
- Escalado a GPU: no documentado; el diseño es CPU-only y los benchmarks no cubren entornos acelerados.
- Calidad insuficiente en referencias ruidosas: "una buena puntuación limpia dice poco sobre una grabación telefónica con ruido", según la propia model card.
- Número de parámetros: los 29.965.519 de los metadatos del Hub no se desglosan entre pesos de habla y encoder.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; modelo recién publicado.

## Enlaces

- Hugging Face: https://huggingface.co/mesmertech/mesm-neutts-micro
- Ficheros del repositorio: https://huggingface.co/mesmertech/mesm-neutts-micro/tree/main
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Demo de clonado de voz en el navegador: https://mesmer.tools/free-tools/voice-cloning
- Licencia (referenciada en la model card): LICENSE
