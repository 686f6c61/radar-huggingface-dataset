# cstr/qwen3-asr-0.6b-GGUF

## Resumen

Qwen3-ASR 0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Alibaba, construido como un speech-LLM: un codificador de audio de estilo Whisper que alimenta directamente un LLM Qwen3 de 0.6B que genera la transcripción de forma autorregresiva. Esta ficha cubre la conversión a GGUF publicada por cstr para su uso con el runtime CrispASR, que permite ejecutar el modelo en CPU y en hardware de consumo sin necesidad de GPU dedicada.

El modelo cubre 30 idiomas y 22 dialectos del chino con detección automática de idioma, y reporta un WER medio del 6.42 % en el Open ASR Leaderboard de Hugging Face. Su licencia Apache-2.0 lo hace apto para uso comercial sin restricciones significativas. El repo GGUF ofrece seis variantes de cuantización desde F16 (1.88 GB) hasta Q3_K con importance matrix (531 MB), con la Q4_K como opción recomendada por el autor.

La relevancia de esta conversión radica en que traslada un modelo ASR multilingüe de calidad competitiva a un formato ejecutable en CPU de cuatro núcleos a velocidad superior al tiempo real, lo que abre su uso en entornos sin GPU, despliegues en el borde y aplicaciones de transcripción de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-LLM: codificador de audio (subsampler 2D-conv + 18 capas Transformer + proyector 896→1024) + LLM Qwen3 0.6B (28 capas, GQA 16/8, head_dim 128, Q-norm/K-norm, SwiGLU, RoPE θ=1e6) |
| Parametros totales | 938.034.704 (pesos safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K, Q4_K con importance matrix, Q3_K con importance matrix |
| Idiomas soportados | 30 idiomas (ar, cs, da, de, el, en, es, fa, fi, fil, fr, hi, hu, id, it, ja, ko, mk, ms, nl, pl, pt, ro, ru, sv, th, tr, vi, yue, zh) y 22 dialectos del chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ggml); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un speech-LLM en el que el audio se procesa mediante un codificador de estilo Whisper: un subsampler convolucional 2D seguido de 18 capas Transformer y una cabeza proyectora que transforma las representaciones de 896 a 1024 dimensiones. Los frames resultantes se insertan en las posiciones del marcador de audio dentro de un prompt ChatML y se alimentan al LLM Qwen3 0.6B, que genera la transcripción token a token de forma autorregresiva. El LLM emplea 28 capas con GQA de 16 cabezas de consulta y 8 de clave/valor, head_dim de 128, normalización Q/K, activación SwiGLU y RoPE con θ=1e6.

El runtime CrispASR incorpora una caché KV persistente, de modo que la decodificación por token es O(1) respecto al tamaño de la caché en lugar de requerir un reenvío completo del contexto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La conversión GGUF incluye una receta de cuantización específica para este modelo: en Q4_K, las matrices `attn_v` y `ffn_down` del LLM se mantienen en Q6_K y las proyecciones de entrada y salida del codificador de audio (`audio.conv_out`, `proj1`, `proj2`) en F16, mientras que en las variantes sub-Q8 el codificador de audio completo se mantiene en Q8_0 para evitar bucles de repetición en audio largo.

## Capacidades

- Transcripción de voz a texto multilingüe en 30 idiomas y 22 dialectos del chino.
- Detección automática del idioma de entrada sin necesidad de especificarlo.
- Generación autorregresiva de la transcripción condicionada por el audio, con soporte de audio de larga duración en una sola pasada (verificado con un clip de 145 segundos).
- Manejo de audio en formato WAV para las pruebas del autor (`samples/jfk.wav`).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta un modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en CPU: la variante Q4_K transcribe más rápido que el tiempo real en una CPU de cuatro núcleos, lo que permite procesar grabaciones en servidores sin GPU o en portátiles convencionales.
- Subtitulado automático de vídeo multilingüe: la detección automática de idioma y la cobertura de 30 idiomas permiten generar subtítulos en un pipeline único sin seleccionar el idioma de origen manualmente.
- Atención al cliente con voz: integrado en un sistema telefónico, transcribe las llamadas para su análisis posterior o para alimentar un motor de intenciones, con la ventaja de ejecutarse en infraestructura de bajo coste.
- Archivado y búsqueda de contenido audiovisual: la transcripción de grandes volúmenes de audio permite indexar y buscar por texto en bibliotecas de podcasts, grabaciones o archivos históricos.
- Aplicaciones en el borde o dispositivos embebidos: la variante Q3_K con importance matrix ocupa 531 MB, lo que la hace viable en dispositivos con memoria limitada y sin acelerador dedicado.
- Investigación en ASR y evaluación de cuantizaciones: las variantes con importance matrix y el harness de comparación A/B del autor permiten estudiar el impacto de la cuantización en modelos speech-LLM con datos reproducibles.
- Transcripción de contenido en dialectos del chino: la cobertura de 22 dialectos es útil para aplicaciones dirigidas a mercados chinos donde los modelos ASR convencionales rinden peor.

## Benchmarks y rendimiento

El autor reporta el WER medio del modelo base en el Open ASR Leaderboard de Hugging Face: 6.42 %. Además, publica mediciones propias de error sobre 42 clips (primeros 4 archivos de FLEURS en 10 idiomas, `jfk.wav` y una grabación de 3 minutos en inglés), con CER para zh/yue/ja y WER para el resto, con idioma detectado automáticamente:

| Variante | Error medio, 41 clips cortos | Grabación de 3 minutos | Transcripciones vacías |
|---|---|---|---|
| F16 | 0.112 | 0.071 | 0 |
| Q4_K anterior | 0.137 | 0.071 | 0 |
| Q4_K actual | 0.121 | 0.076 | 0 |

Para la variante con importance matrix, el autor reporta:

| Archivo | Error medio | Clip largo |
|---|---|---|
| F16 | 0.111 | 0.071 |
| `q4_k.gguf` (actual) | 0.129 | 0.084 |
| `q4_k-imatrix.gguf` anterior | 0.123 | 0.089 |
| `q4_k-imatrix.gguf` (actual) | 0.116 | 0.084 |

La comparación de coseno de logits del primer token frente al F16 en clips retenidos muestra 0.890 para Q4_K sin importance matrix y 0.941 para Q4_K con importance matrix (medición con la receta anterior). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en F16 ocupa 1.88 GB; Q8_0 961 MB; Q4_K 669 MB; Q3_K con importance matrix 531 MB. Al ejecutarse en CPU mediante ggml, no requiere VRAM dedicada.
- GPU recomendadas: no se especifican en la información disponible; el runtime documentado es CrispASR con soporte de CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 2 GB de memoria libre puede alojar la variante F16; las variantes cuantizadas caben en menos de 1 GB.
- Opciones de despliegue: CLI `qwen3-asr-main` del proyecto CrispStrobe/CrispASR, basado en ggml. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor indica que la variante Q4_K es más rápida que el tiempo real en una CPU de cuatro núcleos. No se proporcionan cifras concretas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR 0.6B (esta ficha, GGUF) | 938 M | no disponible | 30 + 22 dialectos | Apache-2.0 | GGUF |
| Whisper large-v3 | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Otros modelos de la familia CrispASR (CTC/transducer) | no disponible | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada. El autor señala que este es el primer speech-LLM de la familia CrispASR, mientras que el resto de modelos del conjunto usan arquitecturas CTC, transducer o encoder-decoder dedicadas.

## Limitaciones y advertencias

- Riesgo de alucinación y bucles de repetición: el autor documenta que las cuantizaciones sub-Q8 con el codificador de audio en baja precisión producían bucles de repetición ("hey, hey, hey, …") o transcripciones vacías en audio largo; las versiones rebakeadas con el codificador en Q8_0 corrigen este problema, pero las variantes antiguas siguen disponibles y pueden presentarlo.
- Las cuantizaciones de 4 bits pierden precisión frente al F16: el error medio sube de 0.112 a 0.121 en la Q4_K actual, y en otros modelos Qwen3-ASR las matrices del LLM en 4 bits llegaron a devolver transcripciones vacías con detección automática de idioma.
- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado por Alibaba, es previsible un sesgo hacia el chino y sus dialectos, aunque no se cuantifica.
- Limitaciones de contexto e idioma: no se especifica la longitud máxima de audio soportada ni la ventana de contexto; la cobertura declarada es de 30 idiomas, sin datos sobre el rendimiento en cada uno.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Para producción: el runtime es una CLI específica del proyecto CrispASR, no un servidor de inferencia estándar; la integración requiere adaptar el pipeline al binario `qwen3-asr-main` o portar el formato GGUF a otro runtime compatible con ggml.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/qwen3-asr-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Issue sobre bucles de repetición en audio largo: https://github.com/CrispStrobe/CrispASR/issues/218
- Ejecución de la puerta de recuantización: https://github.com/CrispStrobe/CrispASR/actions/runs/48053563450
- Dataset de calibración de importance matrix: https://huggingface.co/datasets/cstr/crispasr-imatrix-calib
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Mozilla Common Voice: https://commonvoice.mozilla.org
