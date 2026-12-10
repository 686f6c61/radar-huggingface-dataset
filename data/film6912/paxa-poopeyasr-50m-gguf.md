# FILM6912/paxa-poopeyasr-50m-GGUF

## Resumen

Paxa PoopeyASR-50M GGUF es la conversión no oficial al formato GGUF del reconocedor de voz Paxa PoopeyASR-50M, un modelo de reconocimiento automático del habla (ASR) de 50,5 millones de parámetros desarrollado por Paxa Labs para tailandés e inglés. La conversión la firma FILM6912 y mantiene la licencia CC BY-SA 4.0 del modelo original. Se trata de una arquitectura CTC orientada a streaming, diseñada para ejecutarse en CPU con requisitos de memoria muy reducidos.

El interés de esta ficha reside en que empaqueta un modelo ASR bilingüe (th/en) en variantes cuantizadas de entre 35 y 202 MB, con un runner nativo en C++/GGML que permite inferencia offline y en streaming sin dependencias de Python, PyTorch ni los safetensors originales. El modelo procesa audio en ventanas de 640 ms y produce transcripciones con marcas temporales por sílaba.

Es relevante para quienes necesitan ASR ligero en entornos con recursos limitados (CPU, dispositivos embebidos, pipelines de bajo coste), aunque con la advertencia de que los GGUF no cargan en audio.cpp, llama.cpp, whisper.cpp ni Ollama sin modificar: requieren el ejecutable `poopeyasr` incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR con clasificador de segmentación y cabecera CTC (detalles internos no disponibles) |
| Parametros totales | 50.531.787 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de procesamiento de 640 ms; contexto total no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q4_0, mixed conservative, mixed quality (experimental) |
| Idiomas soportados | th (tailandes), en (ingles) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (incluye runner C++/GGML nativo; pesos originales en safetensors) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de indicar que es un reconocedor CTC con un clasificador de segmentación, convoluciones, parámetros de normalización, embeddings de duración y repetición, y una cabecera final de caracteres. El modelo procesa audio en chunks de 640 ms y emite transcripciones con marcas temporales por sílaba. El tamaño de 50,5 M de parámetros y las ventanas de 640 ms sugieren un diseño orientado a baja latencia y streaming.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en ASR). La conversión a GGUF se realizó directamente desde `model.safetensors` en FP32 (revisión `da328c7a9ef7177a15e8e3e7fedcd6a56fc5629d`), sin reentrenamiento. En las variantes cuantizadas, el clasificador de segmentación, las convoluciones, los parámetros de normalización, los embeddings de duración/repetición, la cabecera de caracteres y todos los sesgos permanecen en F32; las recetas mixtas protegen además determinadas matrices lineales. Los tensores F32 se verificaron bit a bit contra el original durante la conversión.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en tailandés e inglés.
- Inferencia offline sobre ficheros WAV y modo streaming con chunks de llamada de 100 ms por defecto (configurable con `--chunk-samples`), manteniendo chunks de procesamiento de 640 ms.
- Salida en JSON con el texto transcrito y marcas temporales por sílaba (`start`, `end`, `text`).
- Ejecución en CPU con backend GGML, sin necesidad de Python, PyTorch ni safetensors en tiempo de inferencia.
- Soporte de cuantización mixta con matrices lineales en F16/Q8_0/Q4_0 y tensores protegidos en F32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en tailandés e inglés: el modelo procesa WAV de 16 kHz mono y devuelve texto con marcas temporales por sílaba, útil para generar subtítulos o actas con referencias temporales.
- Subtitulado automático de vídeo: las marcas de inicio y fin por sílaba permiten alinear subtítulos con precisión sin necesidad de un forzado de alineamiento adicional.
- ASR en streaming de baja latencia: el modo `--stream` con chunks de 100 ms y ventanas de 640 ms encaja en aplicaciones de transcripción en vivo sobre CPU, como paneles de accesibilidad o monitorización de llamadas.
- Despliegue en dispositivos con recursos limitados: las variantes Q8_0 (59,68 MB) y Q4_0 (35,43 MB) permiten ejecutar ASR en CPU sin GPU, adecuado para edge computing o entornos sin acelerador.
- Pipelines de transcripción por lotes: el ejecutable nativo acepta ficheros WAV y escribe el resultado en JSON, lo que facilita su integración en scripts de procesamiento masivo de audio.
- Prototipado e investigación en ASR tailandés: al ser un modelo pequeño y con licencia CC BY-SA 4.0, sirve como base para experimentos de cuantización y evaluación de CER en entornos académicos.
- Transcripción bilingüe en atención al cliente: para organizaciones que atienden en tailandés e inglés, el modelo cubre ambos idiomas con un único artefacto de bajo coste.

## Benchmarks y rendimiento

La model card reporta CER (character error rate, menor es mejor) sobre 64 grabaciones del conjunto de test FLEURS (32 en tailandés, 32 en inglés), evaluadas en offline y streaming (128 casos por modelo). La normalización aplicada es NFC, minúsculas, eliminación de espacios y puntuación Unicode.

| Modelo | Thai offline | Thai streaming | English offline | English streaming |
|---|---:|---:|---:|---:|
| Original FP32 | 12,350 % | 13,015 % | 9,821 % | 10,328 % |
| GGUF F32 | 12,350 % | 13,015 % | 9,821 % | 10,328 % |
| GGUF F16 | 12,350 % | 13,015 % | 9,851 % | 10,358 % |
| GGUF Q8_0 | 12,350 % | 13,015 % | 9,791 % | 10,299 % |
| GGUF Q4_0 | 12,478 % | 13,066 % | 9,940 % | 10,657 % |
| Mixed conservative (84,87 MB) | 12,350 % | 12,963 % | 9,851 % | 10,388 % |
| Mixed quality (64,29 MB, experimental) | 12,375 % | 12,989 % | 9,791 % | 10,239 % |

El autor advierte que se trata de una evaluación limitada, no del benchmark completo del modelo original, y que las pequeñas mejoras de CER en variantes cuantizadas no demuestran superioridad general. La variante mixed conservative se seleccionó por fidelidad al output original (16 ediciones de caracteres frente a FP32 en el holdout, frente a 20 de otras variantes).

## Requisitos de hardware

- VRAM estimada: no aplica; el backend probado es CPU exclusivamente. El tamaño en disco de los pesos va de 35,43 MB (Q4_0) a 202,14 MB (F32).
- GPU recomendadas: no se documenta soporte de GPU; CPU es el único backend probado.
- Cabe en cualquier CPU moderna con compilador C++17, CMake y OpenMP; no requiere GPU de consumo.
- Opciones de despliegue: runner nativo `poopeyasr` incluido en el repositorio (compilado con CMake); cargador de referencia en Python opcional que descuantiza a FP32. No es compatible con vLLM, llama.cpp, whisper.cpp, audio.cpp sin modificar ni Ollama.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que el tiempo de inferencia se escribe en stderr. El modo streaming usa chunks de llamada de 100 ms y chunks de procesamiento de 640 ms.
- Compilación: `GGML_NATIVE=ON` genera binarios para la CPU de compilación; es necesario recompilar en otra CPU. No se incluyen binarios específicos de plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / ventana | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Paxa PoopeyASR-50M GGUF | 50,5 M | th, en | chunks de 640 ms | CC BY-SA 4.0 | GGUF | Runner C++ propio, CPU |
| Whisper tiny | ~39 M | multilingue | 30 s | MIT | safetensors, GGUF (whisper.cpp) | Ecosistema amplio, no streaming nativo por chunks de 640 ms |
| Whisper base | ~74 M | multilingue | 30 s | MIT | safetensors, GGUF | Mayor tamaño, mayor cobertura de idiomas |
| Wav2Vec2 / MMS pequeños | variable | variable | variable | variable | safetensors | Depende del checkpoint concreto |

No se dispone de comparaciones de CER entre estos modelos dentro de la información proporcionada; los datos de la tabla de benchmarks solo permiten comparar variantes del propio Paxa PoopeyASR-50M.

## Limitaciones y advertencias

- Solo se han documentado evaluaciones en tailandés e inglés; no hay evidencia de rendimiento en otros idiomas.
- La evaluación es limitada: 64 grabaciones FLEURS (128 casos por modelo), insuficiente para extrapolar a dominios ruidosos, acentos o audio telefónico.
- Los GGUF no cargan en audio.cpp, llama.cpp, whisper.cpp ni Ollama sin modificar; requieren el ejecutable `poopeyasr` del repositorio.
- Solo se ha probado el backend CPU; no hay soporte documentado de GPU.
- El modelo es una conversión no oficial y no está afiliado ni respaldado por Paxa Labs.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; hay que revisar implicaciones para uso comercial.
- Riesgo de alucinación y errores de transcripción inherente a ASR; el CER medido ronda el 10-13 % en el conjunto de evaluación, con mayor error en streaming y en tailandés.
- La variante mixed quality está marcada como experimental y no recomendada por el propio autor.
- No se documentan sesgos específicos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FILM6912/paxa-poopeyasr-50m-GGUF
- Modelo original: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Repositorio audio.cpp (dependencia GGML/FFT): https://github.com/0xShug0/audio.cpp
- Revisión del modelo base: `da328c7a9ef7177a15e8e3e7fedcd6a56fc5629d`
- Ficheros de procedencia y hashes: `models/*.json`, `models/SHA256SUMS`, `provenance.json` dentro del repositorio
