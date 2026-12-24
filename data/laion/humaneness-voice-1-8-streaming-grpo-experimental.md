# laion/Humaneness-Voice-1.8-Streaming-GRPO-Experimental

## Resumen

Humaneness Voice 1.8 Streaming GRPO Experimental es un modelo de texto a voz (TTS) de 4.129.990.144 parámetros desarrollado por LAION, publicado como vista previa de investigación experimental. Se trata de un checkpoint de un modelo base de streaming al que se ha aplicado un entrenamiento con Group Relative Policy Optimization (GRPO, G=8) en línea, con 231 pasos y 59.136 rollouts de streaming completos sobre 5.783 voces en cinco idiomas (inglés, alemán, francés, español y neerlandés). Su objetivo es la síntesis de voz expresiva con entrada de texto y salida de audio intercaladas de forma simultánea (streaming TTS).

El modelo parte de la línea Humaneness Voice de LAION y se construye sobre el tokenizador y decodificador de audio a 48 kHz MOSS-Audio-Tokenizer-v2 de OpenMOSS. La propuesta diferencial es la combinación de GRPO en línea con una recompensa compuesta (85% WER de Whisper y calibración de parada, 8% similitud de hablante con doble codificador y 7% alineación emocional EARS-40), lo que permite afinar la fidelidad del texto en streaming y el parecido de la voz con la referencia. El resultado declarado por el autor es un WER medio del 1,9% en una prueba de estrés de micro-fragmentos en cinco idiomas y un 0,5% en actuación expresiva multioración en alemán e inglés.

Es relevante ahora porque publica pesos BF16 autónomos de 4,13B sin necesidad de fusionar adaptadores, con licencia CC BY 4.0, y porque documenta una curva de aprendizaje de GRPO en línea, además de archivar los 59.136 rollouts para extraer 7.153 pares DPO offline. No obstante, las etiquetas del repositorio lo marcan como experimental y research-preview, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; TTS de streaming con tokenizador y decodificador de audio MOSS-Audio-Tokenizer-v2 (48 kHz); etiqueta de pipeline `moss_tts_local` con código personalizado |
| Parámetros totales | 4.129.990.144 (4,13B) en pesos BF16 |
| Parámetros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repositorio publica pesos BF16; no se enumeran cuantizaciones GGUF/INT4) |
| Idiomas soportados | Inglés (en), alemán (de), francés (fr), español (es) y neerlandés (nl) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors (repo de 8,3 GB), con código personalizado (`custom_code`) y etiqueta `moss_tts_local` |

## Arquitectura y entrenamiento

El modelo es un TTS de streaming que permite entrada de texto y salida de audio intercaladas de forma simultánea, con generación incremental por fragmentos usando caché KV. Emplea el tokenizador y decodificador de audio MOSS-Audio-Tokenizer-v2 de OpenMOSS, que opera a 48 kHz. No se detalla en la información proporcionada la arquitectura interna del backbone (transformer, híbrido u otra), ni el número de tokens de entrenamiento del modelo base.

La línea de entrenamiento documentada es: Humaneness-Voice-Large-1.7-GP-DPO-6k → Humaneness-Voice-1.8-Streaming-DoRA-r128-Experimental → Humaneness-Voice-1.8-Streaming-FullFT-Experimental → Humaneness-Voice-1.8-Streaming-FullFT-5k-Experimental → este checkpoint de Streaming GRPO. La fase GRPO en línea utilizó G=8, 231 pasos, 59.136 rollouts completos sobre 5.783 voces en 5 idiomas, con 32 GPU H100 y 99 minutos de tiempo de pared, sin descartes por NaN, con Dr.GRPO y KL Schulman k3 (KL final 0,0944). La recompensa compuesta fue 85% WER de Whisper y calibración de parada, 8% similitud de hablante con doble codificador y 7% alineación emocional EARS-40. Como subproducto, los 59.136 rollouts se archivarón y minaron en 7.153 pares DPO offline estratificados sobre 3.151 voces y los 5 idiomas (WER del ganador 0,97% frente a 17,11% del perdedor). No se especifica la composición del dataset de preentrenamiento ni si hubo otras fases de RLHF distintas del DPO y el GRPO descritos.

## Capacidades

- Síntesis de voz (texto a audio) en streaming incremental, con entrada de texto y salida de audio intercaladas simultáneamente.
- Síntesis expresiva y actuación de voz (voice acting): el autor reporta resultados específicos en cláusulas multioración expresivas en alemán e inglés.
- Multilingüe en cinco idiomas: inglés, alemán, francés, español y neerlandés.
- Clonación o condicionamiento por voz de referencia (`VOICE_REF`): se proporcionan archivos de referencia de voz en los ejemplos.
- Control de duración opcional mediante el interruptor `dur=ON`/`dur=OFF` (se reporta MAE de duración).
- Control mediante etiquetas de voz y "voice tags" compactas; se menciona una guía de prompting (`PROMPTING_GUIDE.md`).
- Parada controlada mediante la etiqueta `<|audio_end|>` (tasa de parada limpia del 96,4% tras GRPO).
- Generación con CFG (se reporta CFG=2.0), temperatura y top_p configurables.
- No se declara soporte de tool calling, function calling, agentes, visión, audio de entrada ni razonamiento de múltiples pasos.

## Casos de uso

- Atención al cliente con voz sintética en tiempo real: el modelo genera audio por fragmentos con baja latencia declarada (TTFB de ~65 ms en H100 y ~101 ms en RTX 3090), lo que permite respuestas habladas que empiezan a reproducirse antes de completar la frase.
- Audiolibros y narración multilingüe: con actuación expresiva multioración y control de duración, es adecuado para narraciones con marcas de voz y guiones en inglés, alemán, francés, español y neerlandés.
- Doblaje y localización de contenido: al soportar cinco idiomas y clonación por voz de referencia, permite generar versiones localizadas manteniendo la identidad de la voz mediante la recompensa de similitud de hablante.
- Asistentes de voz embebidos con streaming: la generación incremental por caché KV encaja en pipelines donde el texto llega de forma progresiva desde un LLM y el audio debe empezar a sonar sin esperar la frase completa.
- Videojuegos y personajes interactivos: el control de emociones (EARS-40) y las etiquetas de voz permiten voces de personajes con matices emocionales en diálogos dinámicos.
- Investigación en RL para TTS: el repositorio documenta la curva de aprendizaje de GRPO y los pares DPO extraídos, lo que lo hace útil como referencia reproducible para estudiar optimización por recompensa en síntesis de voz.
- Evaluación comparativa de checkpoints: el espacio de demostración interactivo permite comparar las cinco etapas de la línea de forma lado a lado, útil para validar degradaciones o mejoras entre fases.

## Benchmarks y rendimiento

Datos reportados por el autor con Whisper-large-v3-turbo, prompts idénticos, semilla 20261223 y CFG=2.0:

| Checkpoint | WER medio micro-fragmentos (10 clips, 5 idiomas) | WER mediano | MAE de duración (`dur=ON`) | WER en 21 cláusulas expresivas (DE y EN) |
|---|---:|---:|---:|---|
| Ground Truth (techo del códec a 48 kHz) | 4,3% | 1,6% | — | — |
| Piloto antiguo de 100 h (DoRA, 400 pasos) | 25,0% | 26,2% | 9,18 s | — |
| 2.000 h DoRA r=128 (época 1, 1.500 pasos) | 15,3% | 9,6% | 1,38 s | 2,9% (med 1,9%, 10/21 a 0%) |
| 2.000 h Full-FT suave (época 1, 1.499 pasos) | 17,0% | 14,5% | 2,85 s | 2,1% (med 0,0%, 12/21 a 0%) |
| Tier-S +3,14k Full-FT suave (época 2, 5,14k acumulados) | 11,2% | 4,3% | 1,63 s | 2,5% (med 0,0%, 12/21 a 0%) |
| Streaming GRPO (G=8, 231 pasos, 59.136 rollouts) | 1,9% | 2,0% | 1,89 s | 0,5% (med 0,0%, CER 0,2%, 18/21 a 0,0%) |

Curva de aprendizaje de GRPO en línea (231 pasos, 32 H100):

| Métrica | Inicio | Final |
|---|---:|---:|
| WER en streaming en línea | 14,6% | 5,2% |
| CER en streaming en línea | 11,7% | 3,6% |
| Similitud de hablante con doble codificador | 0,489 | 0,572 |
| Alineación emocional EARS-40 | 0,669 | 0,679 |
| Tasa de parada limpia `<|audio_end|>` | 93,2% | 96,4% |
| KL final (Schulman k3) | — | 0,0944 |

Se reporta además un WER máximo de 3,9% entre los 10 clips de la prueba de estrés y WER de 0,97% (ganador) frente a 17,11% (perdedor) en los pares DPO extraídos. No hay en la información proporcionada benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS.

## Requisitos de hardware

- Pesos publicados en BF16 de 4,13B parámetros; el repositorio ocupa 8,3 GB, por lo que la inferencia en BF16 requiere del orden de 8-10 GB de VRAM solo para pesos, más el decodificador de audio MOSS-Audio-Tokenizer-v2 y las cachés KV.
- El autor reporta TTFB de ~65 ms en H100 y ~101 ms en RTX 3090, lo que indica que el modelo cabe y funciona en GPU de consumo de gama alta como la RTX 3090; no se detalla el uso de memoria exacto en esos entornos.
- GPU recomendadas para entrenamiento o evaluación a escala: H100 (la fase GRPO se ejecutó en 32× H100); para inferencia, cualquier GPU con al menos ~10-12 GB de VRAM es un punto de partida razonable según el tamaño de pesos, aunque no está confirmado en la información.
- No se enumeran opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; la etiqueta `moss_tts_local` y `custom_code` sugieren ejecución mediante código personalizado del repositorio.
- Latencia declarada: ~65 ms (H100) y ~101 ms (RTX 3090) de tiempo hasta el primer byte; no se reporta throughput agregado.
- No se publican requisitos para cuantizaciones GGUF o INT4/INT8.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de terceros para contrastar.

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Humaneness Voice 1.8 Streaming GRPO Experimental | 4,13B | No disponible | WER medio 1,9% (micro-fragmentos, 5 idiomas) | CC BY 4.0 | Hugging Face (LAION) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo marcado como experimental y research-preview: no debe asumirse estabilidad de API, de pesos ni de comportamiento entre versiones.
- Riesgo de alucinación y errores de pronunciación: aunque el WER reportado es bajo en las pruebas del autor (1,9% medio, máximo 3,9%), se midió con Whisper-large-v3-turbo y prompts concretos; en dominios, acentos o vocabulario fuera de distribución el error puede aumentar.
- Sesgos: no se documentan análisis de sesgo por idioma, género o acento; las voces de referencia y los datos de entrenamiento pueden introducir sesgos no caracterizados.
- Cobertura lingüística limitada a cinco idiomas (en, de, fr, es, nl); no se declara soporte para otros idiomas ni para code-switching.
- El modelo se condiciona a una voz de referencia (`VOICE_REF`); su uso para clonar voces de terceros puede tener implicaciones legales y éticas al margen de la licencia.
- Licencia CC BY 4.0: permite uso comercial y modificación con atribución; no obstante, al ser una vista previa de investigación conviene validar el comportamiento en producción antes de desplegarlo.
- Dependencia de código personalizado (`custom_code`, `moss_tts_local`) y del decodificador MOSS-Audio-Tokenizer-v2: la reproducibilidad depende de mantener versiones compatibles de ambas piezas.
- No se publican detalles sobre el dataset de entrenamiento, por lo que no se puede auditar su procedencia ni los permisos de las voces empleadas.
- No se dispone de información sobre cuantización, contexto máximo soportado ni requisitos de memoria detallados, lo que dificulta estimar costes de despliegue a priori.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-Experimental
- Modelo base inmediato: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-FullFT-5k-Experimental
- Modelo base Full-FT: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-FullFT-Experimental
- Modelo base DoRA r128: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-DoRA-r128-Experimental
- Modelo base GP-DPO 6k: https://huggingface.co/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k
- Tokenizador y decodificador de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
- Espacio de demostración interactivo: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Guía de prompting: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-Experimental/blob/main/PROMPTING_GUIDE.md
- Licencia: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-Experimental/blob/main/LICENSE
