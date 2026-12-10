# Aayush9029/cohere-transcribe-2.0-nano-metal-compact

## Resumen

Cohere Transcribe 2.0 Nano Metal Compact es una redistribución cuantizada y empaquetada del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicada por el desarrollador independiente Aayush9029. No se trata de un modelo nuevo ni de un fine-tuning, sino de una conversión del modelo base de Cohere Labs a un formato binario compacto de aproximadamente 210 MB, diseñado específicamente para el motor `CompactEngine` de cohere-metal, que ejecuta inferencia sobre Metal 4 en Apple Silicon.

El objetivo es claro: llevar un modelo ASR multilingüe de 14 idiomas a dispositivos Apple (Macs e iPhones) sin dependencias de Python, sin conversión en tiempo de ejecución y con un consumo de memoria muy reducido (254 MB de VRAM en lugar de 1.042 MB del modelo FP16 estándar). La aplicación Petal para iOS descarga estos ficheros y los mapea en memoria directamente a búferes de GPU mediante `mmap` sobre `MTLBuffer`.

La relevancia radica en la combinación de una pérdida de precisión mínima (WER de 1,84 % frente a 1,82 % en test-clean de LibriSpeech) con una reducción de tamaño de más del 75 %. Es, por tanto, una pieza de infraestructura para despliegue local de transcripción en el ecosistema Apple, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripción de Cohere Labs; el empaquetado usa encoder cuantizado a 3 bits y decoder/embeddings a 4 bits) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder 3 bits (`q3bp_g64`: rotación Walsh-Hadamard + GPTQ en grupos de 64); decoder y token embedding 4 bits (`q4_g32`); capa de salida comparte el embedding |
| Idiomas soportados | 14: en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, ko, vi, más detección automática de idioma |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `weights.compact.bin` (tensores empaquetados, alineados a 16 KiB para `mmap` directo a `MTLBuffer`), acompañado de `compact.json` y `vocab.json` |

## Arquitectura y entrenamiento

El modelo base CohereLabs/cohere-transcribe-2.0-nano es un sistema de reconocimiento automático del habla de Cohere Labs; la información disponible no detalla su arquitectura interna (si es un encoder-decoder transformer clásico, un modelo tipo Whisper o una variante híbrida). El repositorio aquí descrito no entrena ni ajusta el modelo: aplica un proceso de exportación y compresión sobre los pesos originales.

El proceso de compresión, realizado con `tools/export.py` y `tools/build_compact.sh` del repositorio cohere-metal (commit `03ee5b8`), calibra la cuantización sobre 160 clips de LibriSpeech dev-clean. El encoder se cuantiza a 3 bits mediante una rotación Walsh-Hadamard seguida de redondeo GPTQ en grupos de 64; el decoder y los embeddings de tokens a 4 bits en grupos de 32. Un kernel pequeño descomprime cada matriz del encoder en un búfer temporal del tamaño de caché justo antes de su multiplicación de matrices. El vocabulario es de 16.384 tokens y el paquete incluye prompts de decoder para los 14 idiomas en dos modos (`verbatim` y `clean`) y detección automática de idioma. Los SHA-256 de los tres ficheros están publicados en la model card.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Detección automática de idioma, además de selección manual por idioma.
- Dos modos de decodificación: `verbatim` (transcripción literal) y `clean` (transcripción normalizada).
- Ejecución nativa en Apple Silicon (Macs e iPhones) sobre Metal 4, sin Python ni conversión en tiempo de ejecución.
- Mapeo directo de pesos a búferes de GPU mediante `mmap`, con arranque rápido y bajo consumo de memoria.
- No incluye marcas de tiempo por palabra (el motor compacto aún no las soporta).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local en macOS: integrar el paquete en una app de escritorio que transcriba reuniones o notas de voz sin enviar audio a la nube, aprovechando los 254 MB de VRAM y la ausencia de dependencias Python.
- Dictado en iOS: la app Petal descarga estos ficheros y los mapea directamente a la GPU del iPhone, permitiendo dictado multilingüe con detección automática de idioma y sin conexión.
- Subtitulado de contenido audiovisual en 14 idiomas: usar el modo `clean` para generar subtítulos normalizados y el modo `verbatim` cuando se requiera fidelidad literal.
- Atención al cliente por voz en dispositivos Apple: transcripción en el propio dispositivo de llamadas o mensajes de voz, reduciendo latencia y cumplimiento de privacidad al no salir el audio del terminal.
- Investigación en ASR eficiente: servir como referencia reproducible de cuantización extrema (3-4 bits) sobre un modelo ASR, con métricas WER publicadas para comparar técnicas de compresión.
- Prototipado rápido en Mac: validar pipelines de transcripción multilingüe en un portátil Apple Silicon antes de escalar a servidores, gracias al reducido footprint de memoria.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en iPhone, sin coste de infraestructura en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card (LibriSpeech, modo `clean`, según el README de cohere-metal):

| Modelo | Tamano fichero | Memoria GPU | WER test-clean | WER test-other |
|---|---:|---:|---:|---:|
| Nano estándar (encoder FP16) | 913 MB | 1.042 MB | 1,82 % | 3,45 % |
| Este modelo compacto | 210 MB | 254 MB | 1,84 % | 3,56 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: 254 MB en modo compacto (frente a 1.042 MB del modelo FP16 estándar).
- Hardware: exclusivamente Apple Silicon (Macs e iPhones) con Metal 4.
- Sistema operativo: iOS 26+ y macOS 26+ (operaciones tensoriales de Metal 4).
- No es compatible con GPUs NVIDIA, AMD ni con CPU genérica a través de este paquete.
- Despliegue: motor `CompactEngine` del repositorio cohere-metal; la app Petal para iOS consume directamente los ficheros. No se contemplan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Nano compacto Metal) | no disponible | no disponible | 14 | Apache 2.0 | Hugging Face, formato propietario compacto |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | 14 | Apache 2.0 | Hugging Face, pesos estándar |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio por ventana | ~99 | MIT | Hugging Face, múltiples formatos (incl. GGUF, MLX) |
| Whisper small (OpenAI) | 244 M | 30 s de audio por ventana | ~99 | MIT | Hugging Face, múltiples formatos |

La comparación con Whisper es orientativa por categoría (ASR multilingüe); no se dispone de WER comparables entre ambos en la información proporcionada. La ventaja diferencial de este paquete es su tamaño (210 MB) y su integración nativa con Metal, mientras que Whisper ofrece mayor cobertura de idiomas y ecosistema de despliegue más amplio.

## Limitaciones y advertencias

- No es una versión oficial de Cohere: es una redistribución de terceros; la model card lo indica explícitamente.
- Formato propietario: solo funciona con el motor `CompactEngine` de cohere-metal; no es cargable por frameworks estándar (transformers, vLLM, llama.cpp).
- Sin marcas de tiempo por palabra: el motor compacto no las soporta todavía, lo que limita su uso en subtitulado sincronizado fino.
- Cuantización agresiva (3 bits en encoder): aunque el WER apenas se degrada en LibriSpeech, el comportamiento en audio ruidoso, acentos no vistos o dominios especializados (médico, legal, técnico) no está documentado.
- Dependencia de hardware y SO muy concretos: requiere Apple Silicon con Metal 4 e iOS 26+/macOS 26+; no hay soporte para otras plataformas.
- Riesgo de alucinación y errores en nombres propios, cifras y términos poco frecuentes, inherente a los sistemas ASR; no se han publicado evaluaciones de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del motor cohere-metal (MIT) por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aayush9029/cohere-transcribe-2.0-nano-metal-compact
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor de inferencia cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
- Exportación compacta: https://github.com/brunobar79/cohere-transcribe-2-nano-compact
