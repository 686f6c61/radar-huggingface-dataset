# laion/Humaneness-Voice-1.8-Streaming-FullFT-Experimental

## Resumen

Humaneness Voice 1.8 Streaming Full-FT (Experimental) es un modelo de texto a voz (TTS) de 4.130 millones de parámetros desarrollado por LAION. Se trata de un checkpoint experimental de investigación que adapta la arquitectura Qwen3 + Local Talker de 12 libros de códigos (heredada de Humaneness Voice 1.7 / MOSS-TTS-Local) para realizar streaming simultáneo de entrada de texto y salida de audio dentro de una única caché KV en crecimiento.

El modelo resuelve el problema clásico de los sistemas TTS expresivos, que son offline y deben esperar a que el LLM termine de generar una frase completa antes de sintetizar el primer milisegundo de voz. Aquí se pueden alimentar fragmentos de texto de 1 a 6 palabras y el modelo emite inmediatamente tokens de audio causales a 12,5 Hz (80 ms por trama, 12 libros de códigos) decodificados a 48 kHz, deteniéndose limpiamente al final de cada fragmento sin ver texto futuro.

Es relevante porque demuestra streaming intercalado real con clonación de voz zero-shot, direcciones de actuación en línea y 5 idiomas, con un TTFB en régimen estable de 64 ms en H100 (~102 ms en RTX 3090). No obstante, el propio autor lo marca explícitamente como un research preview no listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 + Local Talker de 12 libros de códigos (MOSS-TTS-Local) |
| Parametros totales | 4.129.990.144 (~4,13B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (BF16, 425 tensores, `model.safetensors` de 8,26 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 de 36 capas combinada con un Local Talker de 12 libros de códigos, más 4 embeddings de tokens de evento de streaming. El tokenizador y decodificador de audio a 48 kHz es `OpenMOSS-Team/MOSS-Audio-Tokenizer-v2`. La innovación principal es el streaming intercalado incremental: texto de entrada y audio de salida comparten una caché KV creciente, de modo que cada fragmento de texto entrante produce tokens de audio causales a 12,5 Hz y el modelo se detiene al final del fragmento.

El entrenamiento consistió en un fine-tuning completo "suave" de 1,0 época sobre 2.000 horas de datos, partiendo del checkpoint DoRA r=128 fusionado en Humaneness Voice Large 1.7 GP-DPO-6k (construido sobre Humaneness Voice Large 1.7). Se usó warmup lineal de 0,10 épocas, LR coseno de 1,5e-5 a 1,5e-6, escala de LR del Talker de 0,5x y FSDP HYBRID_SHARD sobre 32 GPU H100. La pérdida de validación en 7.733 clips disjuntos por hablante bajó de forma monótona de 4,5281 a 4,4081 (paso 1499), y el error absoluto medio de duración sin guiado (CFG=1,0) se redujo 3,5x, de 7,82 s a 2,23 s. El linaje incluye DPO (modelo base GP-DPO-6k), aunque la model card no detalla la composición del dataset ni el proceso de RLHF más allá de esa referencia.

## Capacidades

- Síntesis de voz expresiva con streaming simultáneo de texto de entrada y audio de salida.
- Salida de audio a 48 kHz mediante tokens de audio causales a 12,5 Hz (80 ms por trama, 12 libros de códigos).
- Clonación de voz zero-shot con referencias de 5 a 15 segundos (`VOICE_REF:`).
- Cuatro estilos de prompting intercambiables (`GENERAL:`).
- Direcciones de actuación en línea, por ejemplo `(softly, hesitant)`.
- Expresiones vocales no verbales, como `(soft chuckle)` o `(sharp gasp)`.
- Pausas de silencio explícitas con duración, por ejemplo `[0.40 seconds pause]`.
- Objetivos de duración exacta opcionales, por ejemplo `(2.10 seconds duration)`.
- Classifier-Free Guidance bidireccional en streaming (CFG=2,0).
- Multilingüe en inglés, alemán, francés, español y neerlandés.
- No se documentan capacidades de tool calling, agentes ni visión; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Atención al cliente con voz sintética en tiempo real: el modelo permite alimentar la salida de un LLM por fragmentos y emitir audio con 64 ms de TTFB en H100, lo que hace viable una conversación hablada con latencia percibida baja.
- Lectura de respuestas de asistentes conversacionales: al aceptar texto incremental de 1 a 6 palabras, se integra en pipelines donde el LLM genera en streaming y el usuario empieza a oír la respuesta antes de que el LLM termine.
- Doblaje y locución multilingüe: con soporte para en, de, fr, es y nl y clonación zero-shot de 5 a 15 s, se puede reutilizar una voz de referencia para generar locuciones en varios idiomas.
- Audiolibros y narración expresiva: las direcciones de actuación en línea y las pausas explícitas permiten controlar tono, ritmo y silencios sin editar el audio a posteriori.
- Personajes de videojuegos y experiencias interactivas: las expresiones vocales no verbales y los objetivos de duración exacta facilitan sincronizar diálogos con animaciones o eventos de juego.
- Accesibilidad y lectura de pantalla: la síntesis a 48 kHz con streaming reduce el tiempo hasta la primera palabra en lectores de pantalla que reciben texto de forma incremental.
- Prototipado de agentes de voz: útil en investigación para evaluar arquitecturas de agentes hablados donde el texto y el audio deben fluir de forma intercalada.

## Benchmarks y rendimiento

Las métricas de WER/CER se midieron con Whisper-large-v3-turbo sobre los mismos prompts retenidos, voces de referencia, cortes de fragmento, CFG=2,0 y semilla (20261223), eliminando las direcciones de actuación entre paréntesis antes de puntuar.

| Checkpoint | WER medio micro-fragmentos Parte 1 (10 clips, 5 idiomas) | WER mediano Parte 1 | MAE de duración Parte 1 (`dur=ON`, CFG=2,0) | WER cláusulas expresivas Parte 2 (21 clips, DE y EN) | NLL de validación retenida (7.733 clips) | MAE de duración sin guiado (CFG=1,0, 20 clips, 5 idiomas) |
|---|---|---|---|---|---|---|
| Ground Truth (techo del códec a 48 kHz) | 4,3% | 1,6% | — | — | — | — |
| Pilot antiguo de 100 h (DoRA, 400 pasos) | 25,0% | 26,2% | 9,18 s | — | — | — |
| DoRA r=128 de 2.000 h (época 1, 1.500 pasos) | 15,3% | 9,6% | 1,38 s | 2,9% (mediana 1,9%, 10/21 al 0%) | 4,5398 (4,5281 en paso 2000) | 7,82 s |
| Full-FT suave de 2.000 h (4,13B, 1,0 época) | 17,0% | 14,5% | 2,85 s (1,55 s en suite MN5 de 20 clips) | 2,1% (mediana truncada en la fuente) | 4,4081 | 2,23 s |

El Full-FT mejora la pérdida de validación y el error de duración sin guiado frente al DoRA, pero empeora ligeramente el WER de micro-fragmentos (17,0% frente a 15,3%). La model card está truncada en la columna de la Parte 2, por lo que el dato completo de mediana no está disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan 8,26 GB, por lo que se necesitan aproximadamente 10-12 GB de VRAM en BF16 contando cachés y overhead; no se documentan cuantizaciones alternativas.
- GPU recomendadas: el autor reporta 64 ms de TTFB en régimen estable en H100 y ~102 ms en RTX 3090, lo que indica que el modelo es desplegable en GPU de consumo de gama alta.
- Cabe en GPU de consumo: sí, según el dato de RTX 3090 (24 GB) reportado por el autor; no hay datos publicados para GPUs de 12-16 GB.
- Opciones de despliegue: carga directa con `transformers` (el checkpoint es autocontenido y no requiere fusionar adaptadores); requiere el tokenizador/decodificador `OpenMOSS-Team/MOSS-Audio-Tokenizer-v2`. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFB de 64 ms en H100 y ~102 ms en RTX 3090; no se publica throughput (tokens de audio por segundo ni RTF).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming Full-FT | 4,13B | No disponible | WER 17,0% micro-fragmentos; NLL 4,4081; TTFB 64 ms (H100) | CC BY 4.0 | Hugging Face (LAION) |
| Humaneness Voice 1.8 Streaming DoRA r=128 | No disponible (adaptador sobre 4,13B) | No disponible | WER 15,3% micro-fragmentos; NLL 4,5398; MAE duración 1,38 s | CC BY 4.0 (según modelo base) | Hugging Face (LAION) |
| Humaneness Voice Large 1.7 GP-DPO-6k | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (LAION) |

No se dispone de datos de otros sistemas TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Marcado explícitamente por el autor como research preview experimental y no listo para producción.
- El WER de micro-fragmentos empeora respecto al checkpoint DoRA (17,0% frente a 15,3%), aunque mejora la calibración de duración y la pérdida de validación.
- Riesgo de fuga de etiquetas de actuación habladas: la propia evaluación elimina las direcciones entre paréntesis antes de puntuar para penalizar inserciones accidentales.
- Sesgos conocidos: no se documentan en la model card; al ser un modelo entrenado sobre 2.000 horas de datos de voz, pueden heredarse sesgos de los datos de origen.
- Limitaciones de idioma: solo se declaran en, de, fr, es y nl; no hay datos de rendimiento por idioma individual.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el estado experimental desaconseja su uso en producción sin validación adicional.
- La model card está truncada en la tabla de benchmarks (columna de Parte 2), por lo que faltan métricas completas.
- No se documentan cuantizaciones, longitud de contexto ni soporte de motores de inferencia optimizados, lo que limita el despliegue en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-FullFT-Experimental
- Modelo base (DoRA r=128): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-DoRA-r128-Experimental
- Modelo base (GP-DPO-6k): https://huggingface.co/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k
- Modelo base (Large 1.7): https://huggingface.co/laion/Humaneness-Voice-Large-1.7
- Tokenizador/decodificador de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
- Demo interactiva: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Manual de prompting interactivo 1.7: https://laion-humaneness-voice-large-1-7-prompting-manual.static.hf.space/
