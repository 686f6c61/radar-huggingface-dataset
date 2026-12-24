# laion/Humaneness-Voice-1.8-Streaming-FullFT-5k-Experimental

## Resumen

Humaneness Voice 1.8 Streaming FullFT 5k Experimental es un modelo de síntesis de voz (text-to-speech) desarrollado por LAION para generación de audio en streaming de forma intercalada con la entrada de texto. Se trata de un full fine-tune de 4.129.990.144 parámetros en BF16 sobre la arquitectura MOSS-TTS, entrenado para producir audio de 48 kHz mediante el tokenizador y decodificador MOSS-Audio-Tokenizer-v2. El modelo cubre cinco idiomas (inglés, alemán, francés, español y neerlandés) y está orientado a TTS expresivo con 40 emociones y capacidad de actuación de voz.

La versión publicada corresponde a la época 2 de un entrenamiento escalonado: parte de los checkpoints DoRA r=128 y full fine-tune de 2.000 horas, y añade 601.167 enunciados nuevos estrictamente disjuntos (3.140 horas adicionales, unas 5.140 horas acumuladas de streaming). El objetivo es reducir el error de reconocimiento en fragmentos cortos (micro-chunks) y eliminar problemas de ritmo, especialmente en neerlandés, donde el WER baja de 37,5% a 4,2% en un conjunto de prueba.

Es relevante ahora porque combina streaming real con caché KV incremental, latencia de primer byte de 65,4 ms en H100 (35,0 ms con CFG=1,0), licencia permisiva CC BY 4.0 y pesos completos autónomos sin necesidad de fusionar adaptadores. El propio autor lo etiqueta como research preview experimental, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS-TTS (text-to-speech en streaming con entrada de texto y salida de audio intercaladas, caché KV incremental) |
| Parametros totales | 4.129.990.144 (4,13B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en), alemán (de), francés (fr), español (es), neerlandés (nl) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 8,3 GB) |

## Arquitectura y entrenamiento

El modelo es un TTS en streaming basado en MOSS-TTS, con un tokenizador y decodificador de audio a 48 kHz (OpenMOSS-Team/MOSS-Audio-Tokenizer-v2). Genera audio de forma incremental, chunk a chunk, manteniendo caché KV, lo que permite emitir audio mientras el texto se va procesando en lugar de esperar a la frase completa. El entrenamiento se organizó en fases: un checkpoint base Large 1.7 GP-DPO 6k, después un ajuste DoRA con rango 128, una primera época de full fine-tune con 2.000 horas y, finalmente, esta época 2 con 3.140 horas adicionales de datos nuevos y disjuntos, hasta unas 5.140 horas acumuladas.

Los datos de entrenamiento cubren 601.167 enunciados nuevos repartidos en 40 emociones por cada uno de los cinco idiomas, con cobertura reforzada de neerlandés. El autor describe el proceso como "gentle full-parameter epoch" (una época suave de ajuste completo de parámetros) y menciona un ajuste previo con DPO en el linaje (checkpoint GP-DPO-6k), aunque no detalla la composición del dataset, el número total de tokens ni la metodología de anotación emocional. Se documentan dos innovaciones técnicas destacables: la capacidad de stream intercalado texto-entrada/audio-salida y una prueba de estrés de micro-chunks en cinco idiomas para medir WER y error de duración.

## Capacidades

- Síntesis de voz en streaming con entrada de texto y salida de audio intercaladas, con caché KV incremental y chunking por secuencia.
- TTS expresivo con 40 emociones y etiquetas de estilo de voz (voice tags) para dirección de actuación.
- Control de duración mediante el interruptor `dur=ON`/`dur=OFF`, con error de duración medido (MAE de 1,63 s en la prueba de micro-chunks).
- Multilingüe: inglés, alemán, francés, español y neerlandés en un mismo modelo.
- Clonación o condicionamiento de voz mediante referencia (`VOICE_REF`) para locutores no vistos en entrenamiento.
- Modos de formato de prompt: "Director Prose", "Compact Voice Tags" y prompts vacíos (sin prefijo `GENERAL:`).
- Salida de audio a 48 kHz mediante MOSS-Audio-Tokenizer-v2.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento; al ser un modelo TTS, esas funciones no aplican.

## Casos de uso

- Atención al cliente con voz sintética en tiempo real: el modo de streaming con TTFB de 65,4 ms en H100 permite empezar a reproducir audio casi inmediatamente, lo que reduce la latencia percibida en telefonía y chat de voz multi-turno en inglés, alemán, francés, español y neerlandés.
- Actuación de voz y audiolibros expresivos: las 40 emociones y las etiquetas de dirección permiten generar locuciones con matices dramáticos, y el control `dur=ON` ayuda a ajustar la duración al guion.
- Doblaje y localización multilingüe: un único checkpoint cubre cinco idiomas y puede condicionarse con una voz de referencia, lo que simplifica la generación de pistas dobladas con coherencia de timbre.
- Agentes de voz interactivos: la generación intercalada de audio mientras llega el texto encaja en pipelines de agentes conversacionales que necesitan respuestas habladas de baja latencia.
- Prototipado de videojuegos y NPC: la etiqueta "voice-acting" y el soporte de emociones permiten generar diálogos de personajes variados sin un estudio de grabación, usando voces de referencia distintas por personaje.
- Investigación en TTS en streaming: la disponibilidad de pesos completos en safetensors, licencia CC BY 4.0 y una demo comparativa de checkpoints facilita reproducir las métricas de WER y duración y servir como baseline para nuevos fine-tunes.
- Generación de avisos y notificaciones habladas: el control de duración y el soporte multilingüe permiten producir mensajes cortos con longitud acotada en aplicaciones de accesibilidad o teleasistencia.

## Benchmarks y rendimiento

Evaluación con Whisper-large-v3-turbo, prompts idénticos, semilla `20261223` y `CFG=2.0`.

| Checkpoint | Part 1 micro-chunks WER medio (10 clips, 5 idiomas) | Part 1 WER mediano | Part 1 MAE de duración (`dur=ON`) | Part 2 cláusulas expresivas 21 clips WER (DE y EN) |
|---|---|---|---|---|
| Ground Truth (techo del códec a 48 kHz) | 4,3% | 1,6% | — | — |
| Pilot 100 h (DoRA, 400 st) | 25,0% | 26,2% | 9,18 s | — |
| 2.000 h DoRA r=128 (época 1, 1.500 st) | 15,3% | 9,6% | 1,38 s | 2,9% (mediana 1,9%, 10/21 a 0%) |
| 2.000 h Gentle Full-FT (época 1, 1.499 st) | 17,0% | 14,5% | 2,85 s | 2,1% (mediana 0,0%, 12/21 a 0%) |
| Tier-S +3,14k Gentle Full-FT (época 2, 5,14k acum.) | 11,2% | 4,3% | 1,63 s | 2,5% (mediana 0,0%, CER 1,7%, 12/21 a 0%) |

Mejoras específicas reportadas en la época 2: en neerlandés, `nl_orig` pasa de 37,5% (DoRA) a 18,8% (2k FT) y a 4,2% (Tier-S); `nl_vtw` pasa de 42,1% a 33,3% y a 3,5%. También se reportan clips de micro-chunk con WER de 0,0% en `fr_orig` (duración exacta 15,3 s == 15,3 s) y `es_empty`. TTFB en régimen estable: 65,4 ms en H100 con CFG=2,0, 35,0 ms con CFG=1,0 y aproximadamente 102 ms en RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,13B parámetros en BF16 (unos 8,3 GB de pesos), se requiere al menos esa cantidad más las cachés de streaming y del decodificador; no se publica la cifra exacta.
- GPU recomendadas: H100 (65,4 ms de TTFB con CFG=2,0, 35,0 ms con CFG=1,0) y RTX 3090 (aproximadamente 102 ms de TTFB). No se especifican A100 ni otras tarjetas.
- Cabe en GPU de consumo: no confirmado de forma explícita, aunque la RTX 3090 se usa en las mediciones de TTFB. No se indica si cabe en GPUs con menos memoria.
- Opciones de despliegue: no disponible. El repo usa la librería `moss_tts_local` con código personalizado (`custom_code`) y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFB de 65,4 ms en H100 (CFG=2,0), 35,0 ms con CFG=1,0 y aproximadamente 102 ms en RTX 3090. El throughput (tokens de audio por segundo o factor en tiempo real) no está disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas frente a otros modelos TTS de la misma categoría; todas las cifras de la tabla de benchmarks son internas de la propia familia Humaneness Voice. No se dispone de datos de alternativas comparables para esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming FullFT 5k Experimental | 4,13B | no disponible | WER micro-chunks 11,2% (mediana 4,3%), TTFB 65,4 ms en H100 | CC BY 4.0 | Hugging Face (research preview) |
| Alternativas TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo etiquetado por el autor como experimental y research preview: no está validado para producción y sus métricas provienen de conjuntos internos de micro-chunks y cláusulas expresivas.
- Riesgo de alucinación y de desviación de contenido en TTS: el WER de 11,2% en micro-chunks implica errores de pronunciación o contenido no despreciables; en alemán y neerlandés las cifras individuales son peores que la mediana global.
- La duración no siempre se respeta: con `dur=OFF` hay casos como el alemán DE 1, donde la predicción (29,7 s) supera notablemente el objetivo (20,7 s).
- Limitaciones de idioma: solo cubre inglés, alemán, francés, español y neerlandés; no hay soporte documentado de otros idiomas.
- Sesgos conocidos: no se reportan sesgos de género, edad o acento, pero el modelo está entrenado con datos de locutores anotados emocionalmente y puede heredar los sesgos del corpus, que no se detalla.
- Restricciones de licencia: CC BY 4.0 permite uso comercial y modificaciones con atribución obligatoria; es necesario citar a LAION y respetar los términos de la licencia.
- Caveats de producción: requiere código personalizado (`custom_code`) y el tokenizador MOSS-Audio-Tokenizer-v2, no se documentan opciones de cuantización ni despliegue optimizado, y el rendimiento en GPU de consumo solo está medido en RTX 3090.
- Los enlaces a muestras y guía de prompting se referían a archivos del repo (`samples/`, `PROMPTING_GUIDE.md`); su disponibilidad está sujeta al estado del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-FullFT-5k-Experimental
- Modelo base (Full-FT época 1): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-FullFT-Experimental
- Modelo base (DoRA r=128): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-DoRA-r128-Experimental
- Modelo base (Large 1.7 GP-DPO 6k): https://huggingface.co/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k
- Tokenizador/decodificador de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
- Demo comparativa de checkpoints: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Guía de prompting: PROMPTING_GUIDE.md (en el repositorio del modelo)
- Licencia: LICENSE (CC BY 4.0, en el repositorio del modelo)
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
