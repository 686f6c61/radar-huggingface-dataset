# AmaLS367/Qwen3-TTS-12Hz-1.7B-CustomVoice-AmaFloat

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-AmaFloat es una redistribución del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice del equipo Qwen, publicado por el usuario AmaLS367. No se trata de un finetune ni de una cuantización: los pesos originales en BF16 se han recomprimido sin pérdida mediante el formato propietario AmaFloat (`.amaf`), de modo que al descomprimirlos se recuperan los ficheros originales byte a byte. El resultado reduce el repositorio de 4,52 GB a 3,09 GB (68,5 % del tamaño original).

El modelo subyacente es un sistema text-to-speech de 1,7B parámetros con una tasa de 12 Hz, capaz de sintetizar voz en diez idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) con nueve voces predefinidas (aiden, dylan, eric, ono_anna, ryan, serena, sohee, uncle_fu, vivian) y de seguir instrucciones de estilo (por ejemplo, "muy triste, lento, casi susurrando"). A diferencia de la variante de 0,6B, esta versión sí atiende instrucciones de estilo.

Su relevancia es doble: por un lado, ofrece TTS multilingüe de calidad con control de estilo en un tamaño manejable (2 GB de pesos en VRAM con `--hz`); por otro, sirve como demostración práctica de compresión de pesos sin pérdida aplicada a un modelo real. La contrapartida es que requiere el motor AmaFloat (Rust, solo CUDA) para cargar los ficheros, por lo que no funciona directamente con `transformers` ni con `qwen-tts`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de Qwen3-TTS, tasa 12 Hz; detalles internos no especificados) |
| Parametros totales | 1,7B (según nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no es cuantización: compresión sin pérdida AmaFloat (`.amaf`); pesos originales en BF16 (tokenizador de voz en F32) |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (formato propietario AmaFloat); los originales son safetensors BF16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice (tipo de backbone, capas, mecanismo de atención ni composición del dataset). Se sabe que es un modelo de síntesis de voz con una tasa de 12 Hz, con un componente `speech_tokenizer` separado (originalmente en F32, 0,682 GB) y un modelo principal en BF16 (3,833 GB). El modelo soporta nueve voces fijas y, a diferencia de la variante de 0,6B, acepta instrucciones de estilo en lenguaje natural.

El aporte técnico de esta publicación no está en el entrenamiento, sino en la capa de compresión: AmaFloat recomprime los pesos BF16 a un formato `.amaf` que se descomprime sin pérdida (`amafloat decompress model.amaf model.safetensors`). Según la model card, el audio generado con `--hz` y con BF16 es idéntico byte a byte (comparado en 5 grabaciones). El motor está escrito en Rust y se compila con soporte CUDA (`--features cuda`); la versión 0.3.0 publicada no incluye la funcionalidad de voz, por lo que hay que compilar desde el código fuente.

## Capacidades

- Síntesis de voz (text-to-speech) en diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Nueve voces predefinidas: aiden, dylan, eric, ono_anna, ryan, serena, sohee, uncle_fu y vivian.
- Control de estilo mediante instrucciones en lenguaje natural (por ejemplo, "Very sad, slow, almost whispering." o "Very happy, speaking fast.").
- Generación de audio en streaming, con un tiempo hasta el primer audio de 544 ms con `--hz` (445 ms en BF16) según las mediciones del autor en una Tesla T4.
- Servidor HTTP compatible con la API de speech de OpenAI (`/v1/audio/speech`), con parámetros `input`, `language`, `voice` e `instructions`.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada; el modelo es exclusivamente text-to-speech.

## Casos de uso

- Audiolibros y narración multilingüe: el modelo puede leer texto en cualquiera de los diez idiomas soportados con una de las nueve voces, y las instrucciones de estilo permiten ajustar tono y ritmo (por ejemplo, narración lenta y susurrada para escenas de suspense) sin reentrenar.
- Atención al cliente con voz sintética: el servidor `amafloat-serve` expone una API compatible con OpenAI, de modo que un backend existente puede sustituir el proveedor de TTS por este modelo local manteniendo el mismo contrato de petición.
- Doblaje y localización de contenido: al cubrir diez idiomas con las mismas voces, se puede generar una pista de voz en varios idiomas a partir del mismo guion, usando las instrucciones de estilo para mantener un registro consistente entre idiomas.
- Asistentes de voz en tiempo real: el streaming con 544 ms hasta el primer audio y una velocidad de 1,7× tiempo real en una Tesla T4 permiten integrarlo en pipelines conversacionales donde la latencia inicial importa.
- Generación de voces para prototipado de videojuegos o aplicaciones: las nueve voces y el control de estilo cubren diálogos de personajes sin necesidad de grabar locuciones, y el formato comprimido reduce el espacio en disco del despliegue (3,09 GB frente a 4,52 GB).
- Demostración y evaluación de compresión de pesos sin pérdida: el repositorio sirve como caso real para medir el ahorro de VRAM (1996 MiB frente a 2910 MiB, −31 %) y verificar que la salida de audio es idéntica byte a byte a la del modelo BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, etc.) en la información disponible. El autor sí publica mediciones de rendimiento en una Tesla T4 con una petición a la vez:

| Metrica | BF16 | `--hz` | Diferencia |
|---|---:|---:|---:|
| Pesos en VRAM (MiB) | 2910 | 1996 | −31 % |
| Velocidad (× tiempo real) | 1,87 | 1,7 | no indicada |
| Primer audio en streaming (ms) | 445 | 544 | no indicada |

| Fichero | Original (GB) | `.amaf` (GB) | Ratio |
|---|---:|---:|---:|
| `model` (BF16) | 3,833 | 2,577 | 67,2 % |
| `speech_tokenizer/model` (F32) | 0,682 | 0,516 | 75,6 % |
| Conjunto | 4,52 | 3,09 | 68,5 % |

## Requisitos de hardware

- GPU NVIDIA con CUDA obligatoria: el motor AmaFloat solo compila y ejecuta con `--features cuda`; no hay soporte de CPU ni de otras aceleradoras según la model card.
- VRAM estimada en inferencia: 1996 MiB con `--hz` y 2910 MiB en BF16 (medido en Tesla T4). A esto hay que sumar el overhead del runtime y del tokenizador de voz, no cuantificado en la información disponible.
- GPU recomendadas: el autor valida en Tesla T4 (16 GB). Por consumo de VRAM (≈2 GB), el modelo cabe en cualquier GPU consumer con al menos 4 GB libres (por ejemplo, RTX 3050, RTX 4060, RTX 4090), aunque no se han publicado mediciones en esas tarjetas.
- Despliegue: motor propio `amafloat-tts` (CLI) y `amafloat-serve` (servidor con API compatible con OpenAI). No es compatible con vLLM, llama.cpp, Ollama ni TGI, y los ficheros `.amaf` no cargan en `transformers` ni en `qwen-tts` sin descomprimir antes.
- Latencia y throughput: 544 ms hasta el primer audio en streaming con `--hz` y 1,7× tiempo real en Tesla T4, una petición a la vez. No hay datos de concurrencia ni de throughput con múltiples peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces / estilo | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-AmaFloat (este) | 1,7B | 10 | 9 voces + instrucciones de estilo | Apache-2.0 | `.amaf`, requiere motor AmaFloat (CUDA) |
| Qwen3-TTS-12Hz-1.7B-CustomVoice (original) | 1,7B | 10 | 9 voces + instrucciones de estilo | Apache-2.0 | safetensors BF16, ecosistema Qwen TTS |
| Qwen3-TTS-12Hz-0.6B | 0,6B | no disponible | sin instrucciones de estilo (según la model card) | no disponible | safetensors |

La diferencia clave frente al original es únicamente el formato de almacenamiento: mismo modelo, misma licencia y misma salida de audio, con un 31 % menos de VRAM y un 31,5 % menos de tamaño en disco, a cambio de depender de un motor propio y de compilar desde fuente. Frente a la variante de 0,6B, esta versión añade el seguimiento de instrucciones de estilo.

## Limitaciones y advertencias

- Solo CUDA: no hay soporte de CPU, macOS ni ROCm documentado.
- Los ficheros `.amaf` no se cargan en `transformers` ni en `qwen-tts`; es obligatorio descomprimirlos con `amafloat decompress` para usar el modelo con el ecosistema estándar.
- La release 0.3.0 de AmaFloat no incluye la funcionalidad de voz; hay que compilar desde el código fuente con `cargo build --release ... --features cuda`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el equipo Qwen: es una redistribución de terceros, por lo que la reproducibilidad y el mantenimiento del motor no están garantizados por el desarrollador original.
- No se han publicado evaluaciones de calidad de voz (MOS, inteligibilidad, WER) ni comparativas con otros sistemas TTS; las únicas métricas son de velocidad y tamaño.
- No hay información sobre sesgos, comportamiento en voces no nativas, ni sobre el dataset de entrenamiento del modelo base.
- La licencia Apache-2.0 se hereda del modelo original; el formato y el motor AmaFloat son un proyecto independiente y su licencia no se detalla en la información disponible.
- El rendimiento medido (1,7× tiempo real, 544 ms de primer audio) corresponde a una Tesla T4 con una sola petición; no hay datos de concurrencia ni de latencia bajo carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-1.7B-CustomVoice-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Proyecto AmaFloat (GitHub): https://github.com/AmaLS367/AmaFloat
- Documentación de voz de AmaFloat: https://github.com/AmaLS367/AmaFloat/blob/master/docs/speech.md
