# AmaLS367/Qwen3-TTS-12Hz-1.7B-VoiceDesign-AmaFloat

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign-AmaFloat es una version comprimida sin perdidas del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-VoiceDesign, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado por AmaLS367 en el formato propietario AmaFloat (`.amaf`). El modelo resuelve la generacion de voz a partir de una descripcion textual en lenguaje natural (voice design o "zero-shot voice prompting"): el usuario indica en `--instruct` el tipo de voz deseada y el modelo sintetiza el audio, sin voces predefinidas.

Con 1,7 mil millones de parametros y una tasa de emision de 12 Hz (frames de codigo por segundo de audio), el modelo domina diez idiomas y esta orientado a aplicaciones de TTS multilingue. La relevancia de esta variante concreta reside en el almacenamiento: los pesos BF16 originales ocupan 3,83 GB y no caben en una GPU de 4 GB, mientras que la version AmaFloat ocupa 2,58 GB (67,2 % del original) y permite inferencia en una RTX 3050 Laptop a 1,8x tiempo real. No es una cuantizacion ni un ajuste fino: la descompresion restaura los ficheros originales byte a byte.

El modelo conserva la arquitectura, calidad y licencia Apache-2.0 del original. La única modificacion es el formato de almacenamiento de los pesos, lo que lo hace apto para entornos de VRAM reducida sin renunciar al comportamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-TTS-12Hz-1.7B-VoiceDesign, TTS autoregresivo a 12 Hz) |
| Parametros totales | 1.7B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion sin perdidas AmaFloat (`.amaf`, 67,2 % del peso BF16); pesos subyacentes en BF16 y tokenizador de voz en F32 |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (formato AmaFloat, no compatible con transformers ni qwen-tts sin descomprimir antes) |

Tamanos de fichero: `model` en BF16 pasa de 3,833 GB a 2,577 GB (67,2 %); `speech_tokenizer/model` en F32 pasa de 0,682 GB a 0,516 GB (75,6 %). En total, 4,52 GB a 3,09 GB (68,5 %).

## Arquitectura y entrenamiento

La identificacion `12Hz` del modelo base indica que la salida de audio se representa mediante un codec de tokens discretos a 12 frames por segundo. La arquitectura interna exacta, el numero de tokens de entrenamiento, la composicion del dataset y el proceso de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada. Tampoco consta informacion detallada sobre el tokenizer de voz mas alla de que se almacena en F32 y puede descomprimirse por separado.

La unica innovacion documentada en esta variante es el compresor AmaFloat, implementado en Rust con soporte CUDA (`amafloat-engine`). El README indica que es compresion sin perdidas: `amafloat decompress model.amaf model.safetensors` reproduce el fichero original byte a byte. La model card advierte que la comparacion de audio entre `--hz` y BF16 no se pudo realizar en esta GPU de 4 GB porque BF16 no cabe; para el modelo de 0,6B el autor reporta audio identico entre ambos modos.

## Capacidades

- Sintesis de voz (text-to-speech) en 10 idiomas: chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.
- Diseno de voz por descripcion textual (`--instruct`): tono, genero, velocidad y caracter se controlan con lenguaje natural, sin voces preentrenadas.
- Inferencia en streaming: primera muestra de audio a 414 ms en una RTX 3050 Laptop de 4 GB.
- Despliegue como servidor local compatible con la API de audio de OpenAI (`/v1/audio/speech`), con parametros `input`, `language` e `instructions`.
- Ejecucion offline en GPU consumer: 1.982 MiB de pesos en VRAM en modo `--hz`.
- Capacidades de tool calling, agentes, razonamiento o vision: no disponibles (el modelo es exclusivamente TTS).

## Casos de uso

- Narracion y locucion multilingue: generar locuciones en 10 idiomas a partir de un mismo texto, ajustando el estilo con un prompt de descripcion de voz, adecuado para contenido editorial y audiovisual sin banco de voces.
- Prototipado de asistentes de voz: rellenar respuestas TTS en demos y prototipos con voces definidas por descripcion, sin necesidad de grabar muestras ni entrenar un clonador.
- Accesibilidad: convertir articulos, documentacion o noticias en audio en el propio portatil del usuario (RTX 3050 o superior), con baja latencia de arranque en streaming (414 ms).
- Agentes conversacionales con voz: exponer `amafloat-serve` como endpoint compatible con la API de audio de OpenAI y conectar un LLM que envia el texto al servidor de sintesis.
- Doblaje y localizacion rapida: sintetizar guiones en espanol, frances, aleman, portugues, italiano, japones, coreano o ruso manteniendo el mismo prompt de estilo para coherencia entre idiomas.
- Investigacion en TTS eficiente: utilizar la variante como referencia de compresion sin perdidas frente a BF16 en entornos con menos de 8 GB de VRAM.
- Generacion de audio en procesos por lotes: 1,8x tiempo real permite producir un minuto de voz en unos 33 s en GPU de portatil de 4 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MOS, WER, latencia por idioma) en la informacion disponible. Los unicos datos medidos son de eficiencia en una RTX 3050 Laptop de 4 GB:

| Metrica | BF16 | `--hz` |
|---|---:|---:|
| Cabe en 4 GB | no (out of memory) | si |
| Pesos en VRAM, MiB | — | 1.982 |
| Velocidad, x tiempo real | — | 1,8 |
| Primer audio en streaming, ms | — | 414 |

El pico de VRAM reportado para 31 s de habla fue de 3,6 GB, dejando poco margen para otros programas.

## Requisitos de hardware

- VRAM estimada: 1.982 MiB solo de pesos en modo `--hz`; pico de 3,6 GB durante 31 s de sintesis.
- GPU: requisito de NVIDIA con CUDA (el build se compila con `--features cuda`). Solo se ha medido en RTX 3050 Laptop de 4 GB.
- Version BF16: 3,833 GB solo para `model`, mas 0,682 GB del tokenizador de voz; 4,52 GB en total, no cabe en GPUs de 4 GB.
- Consumer GPU: si, en tarjetas de 4 GB o mas con el formato AmaFloat; con BF16 se requiere una GPU de mayor capacidad.
- Despliegue: CLI `amafloat-tts` y servidor `amafloat-serve` (API de audio de OpenAI). Requiere compilar desde el codigo fuente de AmaFloat: la release 0.3.0 no incluye todavia la funcionalidad de voz.
- No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ni carga directa en `transformers` o `qwen-tts` sin descomprimir antes el `.amaf`.
- Latencia: 414 ms hasta el primer audio en streaming; throughput de 1,8x tiempo real en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tasa | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (original) | 1.7B | 12 Hz, no disponible | 10 | Apache-2.0 | Hugging Face, carga en transformers |
| Qwen3-TTS-12Hz-0.6B (mencionado en el README) | 0.6B | 12 Hz | no disponible | Apache-2.0 (según modelo base) | no disponible en la informacion |
| Variante AmaFloat | 1.7B | 12 Hz, no disponible | 10 | Apache-2.0 | Hugging Face, requiere AmaFloat |

El modelo base y la variante comparten parametros y licencia; la diferencia esta en el formato: el original se carga con `transformers` o `qwen-tts`, mientras que el `.amaf` requiere el motor AmaFloat y usa un 67,2 % del espacio de disco y VRAM del BF16. No hay datos de benchmarks para comparar calidad con modelos TTS de otros fabricantes.

## Limitaciones y advertencias

- Solo CUDA; no hay version CPU documentada.
- Los ficheros no se cargan en `transformers` ni en `qwen-tts` sin descomprimir previamente.
- El build actual del motor (release 0.3.0) no incluye la sintesis de voz: hay que compilar desde fuente con `--features cuda`.
- La verificacion de equivalencia de audio frente a BF16 no se realizo para este modelo de 1,7B por falta de VRAM; el autor solo certifica la identidad byte a byte de los ficheros descomprimidos.
- Pico de 3,6 GB en una GPU de 4 GB: margen muy justo para coexistir con otras cargas graficas.
- Riesgo de artefactos, alucinaciones de voz y errores de pronunciacion: no disponible, no hay evaluacion publicada en la informacion proporcionada.
- Sesgos y calidad por idioma: no disponible; el README solo incluye muestras en ingles y ruso.
- Licencia Apache-2.0 del modelo base: uso comercial permitido con las obligaciones habituales de atribucion y aviso de cambios en el formato.
- Repositorio recien creado (2026-12-31) con 0 descargas y 0 likes: sin validacion de la comunidad.
- El README incluye imagenes y enlaces de audio que dependen de rutas relativas del repo; no son especificaciones de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-1.7B-VoiceDesign-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Documentacion de voz: https://github.com/AmaLS367/AmaFloat/blob/master/docs/speech.md
- Muestra de audio en ingles: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-1.7B-VoiceDesign-AmaFloat/resolve/main/assets/design-en.wav
- Muestra de audio en ruso: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-1.7B-VoiceDesign-AmaFloat/resolve/main/assets/design-ru.wav
