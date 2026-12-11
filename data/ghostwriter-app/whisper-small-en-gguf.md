# ghostwriter-app/whisper-small.en-gguf

## Resumen

whisper-small.en-gguf es una conversión al formato GGUF del modelo openai/whisper-small.en, publicada por el usuario ghostwriter-app para su uso con transcribe.cpp, un motor de inferencia de reconocimiento automático del habla escrito en C++. El modelo base es Whisper small.en, un transformer encoder-decoder de OpenAI entrenado exclusivamente con datos en inglés para transcripción de audio, con 241,75 millones de parámetros y ventanas de audio de 30 segundos con decodificación por trozos para audio de formato largo.

El interés de esta ficha reside en la cuantización: el repositorio ofrece seis variantes GGUF (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van desde 969 MB hasta 172 MB, con una degradación de WER prácticamente nula en las variantes cuantizadas según los datos del autor (3,11% en F32 frente a 2,97% en F16 y Q6_K, 3,09% en Q8_0 y Q4_K_M). Esto lo convierte en una opción atractiva para transcripción local en hardware modesto, incluidas CPU y GPUs de consumo.

La relevancia actual es la de un modelo ASR ligero, determinista y de licencia permisiva (Apache-2.0), pensado para integrarse en aplicaciones de escritorio o pipelines donde no se quiere depender de servicios en la nube. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el autor no es el equipo original de OpenAI sino un tercero que redistribuye la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, sequence-to-sequence) |
| Parametros totales | 241.750.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s con decodificacion por trozos para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles unicamente (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo base es Whisper small.en, un transformer encoder-decoder presentado en el articulo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., OpenAI, 2022). El encoder procesa espectrogramas mel de audio y el decoder genera tokens de texto de forma autorregresiva. La variante small.en se entrenó exclusivamente con datos en inglés y solo para la tarea de reconocimiento del habla (no traducción), a diferencia de las variantes multilingües.

Según la model card original, Whisper se entrenó con 680.000 horas de audio etiquetado mediante supervisión débil a gran escala, lo que le permite generalizar a dominios y datasets sin fine-tuning. La model card no detalla la composición exacta del dataset ni si hubo fases de RLHF o DPO; tampoco se indica el número de tokens de texto utilizados. La conversión a GGUF se realizó a partir del commit e872752 del modelo upstream (fijado el 2026-04-25) y se validó numéricamente contra la referencia de transformers en el commit 0a26478 de transcribe.cpp (2026-09-13).

## Capacidades

- Transcripción de voz a texto en inglés, con salida de texto plano.
- Manejo de audio de formato largo mediante decodificación por trozos sobre ventanas de 30 segundos.
- Marcas de tiempo a nivel de segmento (el campo `timestamps: segment` de la model card indica timestamps por segmento, no a nivel de palabra).
- Modelo solo de reconocimiento: no soporta traducción (`translate: false`).
- No soporta detección automática de idioma (`lang_detect: false`), coherente con su naturaleza monolingüe.
- No soporta streaming (`streaming: false`); requiere audio completo o troceado externo.
- No dispone de tool calling, function calling ni capacidades de agente: es un modelo ASR puro, no un LLM generativo de propósito general.
- No tiene visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo puede procesar grabaciones en inglés en un portátil sin conexión, usando la variante Q4_K_M (172 MB) o Q5_K_M (194 MB) con transcribe.cpp y un WAV de 16 kHz mono. Es adecuado por su tamaño reducido y su WER cercano al 3% en LibriSpeech.
- Subtitulado de vídeos en inglés: la salida con timestamps por segmento permite generar ficheros de subtítulos alineados por bloques, útiles para plataformas de vídeo o archivos personales.
- Integración en aplicaciones de escritorio: al compilarse con CMake y ejecutarse como binario CLI, el modelo se puede empaquetar dentro de una app nativa (macOS, Linux, Windows) sin dependencias de Python ni de servicios externos.
- Preprocesado de datasets de audio: para investigadores que necesitan transcribir corpus en inglés a gran escala, las variantes F16 o Q8_0 ofrecen un equilibrio entre fidelidad (WER 2,97-3,09%) y velocidad en CPU o GPU.
- Transcripción en dispositivos con GPU integrada: los datos de rendimiento del autor muestran un RTF de 92,12 con Metal en un M4 Max y de 12,47 con Vulkan en un Ryzen 4750U, lo que permite transcripción más rápida que tiempo real en hardware de consumo.
- Prototipado de pipelines ASR: para equipos que evalúan motores de transcripción, la disponibilidad de seis cuantizaciones con WER medido permite comparar coste, latencia y precisión antes de comprometerse con una configuración de producción.
- Automatización de accesibilidad: generación de transcripciones para contenido educativo o institucional en inglés, con la ventaja de la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (WER sobre LibriSpeech test-clean completo, 2.620 enunciados, batch size 1, sin timestamps):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 969 MB | 3,11% |
| F16 | 493 MB | 2,97% |
| Q8_0 | 270 MB | 3,09% |
| Q6_K | 212 MB | 2,97% |
| Q5_K_M | 194 MB | 3,11% |
| Q4_K_M | 172 MB | 3,09% |

El WER de referencia de OpenAI sobre la misma partición es 3,05%, aunque OpenAI no publica su configuración exacta de evaluación. El autor advierte que las cifras son de una sola ejecución y que las reducciones en GPU pueden desplazar el WER del corpus en torno a 0,1 puntos porcentuales entre ejecuciones, principalmente por alucinaciones en clips cortos.

Métricas adicionales de la model card:

| Metrica | Valor |
|---|---|
| WER FLEURS en (Q8_0) | 6,14% |
| RTF en M4 Max (CPU) | 21,91 |
| RTF en M4 Max (Metal) | 92,12 |
| RTF en Ryzen 4750U (CPU) | 6,26 |
| RTF en Ryzen 4750U (Vulkan) | 12,47 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de LLM en la información disponible, ya que no son aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los ficheros, la variante Q4_K_M (172 MB) y Q5_K_M (194 MB) caben holgadamente en cualquier GPU de consumo, mientras que F32 (969 MB) requiere alrededor de 1 GB de memoria.
- GPU recomendadas: no hay una lista oficial; los datos del autor cubren Metal en Apple M4 Max y Vulkan en AMD Ryzen 4750U (GPU integrada). Cualquier GPU con soporte Metal o Vulkan debería funcionar con transcribe.cpp.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs de consumo e incluso en iGPU y CPU.
- Opciones de despliegue: transcribe.cpp (compilación con CMake, binario `transcribe-cli`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible; el formato GGUF es propio de transcribe.cpp en este caso.
- Latencia y throughput: los RTF publicados (92,12 con Metal en M4 Max, 12,47 con Vulkan en Ryzen 4750U, 21,91 y 6,26 en CPU respectivamente) indican que el modelo transcribe entre 6 y 92 veces más rápido que tiempo real según el hardware. No se especifica la cuantización usada para estas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| whisper-small.en-gguf (esta ficha) | 241,75 M | Ventanas de 30 s | 3,11% (F32) | Apache-2.0 | Hugging Face (transcribe.cpp) |
| openai/whisper-small.en (base) | 241,75 M | Ventanas de 30 s | 3,05% (reportado por OpenAI) | Apache-2.0 | Hugging Face (transformers) |
| openai/whisper-base.en | 74 M | Ventanas de 30 s | No disponible en esta informacion | Apache-2.0 | Hugging Face |
| openai/whisper-medium.en | 769 M | Ventanas de 30 s | No disponible en esta informacion | Apache-2.0 | Hugging Face |

La comparación con whisper-base.en y whisper-medium.en se incluye por categoría (ASR en inglés de OpenAI), pero no se dispone de sus cifras de WER ni de sus especificaciones completas en la información proporcionada. No se han identificado alternativas de otros fabricantes en la documentación consultada.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe inglés; no soporta otros idiomas ni traducción.
- No soporta streaming ni detección de idioma, lo que limita su uso en aplicaciones de tiempo real o audio multilingüe.
- Riesgo de alucinación en clips cortos o con ruido: el propio autor señala que las diferencias de WER entre ejecuciones se deben principalmente a alucinaciones en el límite de ruido.
- El WER de 3,05% reportado por OpenAI no es directamente comparable con el 3,11% del autor, ya que OpenAI no publica su configuración exacta de evaluación.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en producción ni de mantenimiento continuado por parte del autor de la conversión.
- La conversión está vinculada a un commit concreto de transcribe.cpp (0a26478) y del modelo upstream (e872752); cambios futuros en cualquiera de los dos podrían invalidar la validación numérica.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial, pero el repositorio incluye un fichero NOTICE que documenta la derivación y debe conservarse.
- No es un LLM: no genera texto libre, no razona, no ejecuta código ni soporta tool calling; cualquier expectativa en ese sentido es un error de categoría.
- El formato GGUF de este repositorio está pensado para transcribe.cpp, no necesariamente para llama.cpp u otros motores GGUF, lo que puede limitar la portabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/whisper-small.en-gguf
- Modelo base: https://huggingface.co/openai/whisper-small.en
- Commit del modelo base: https://huggingface.co/openai/whisper-small.en/commit/e872752
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Página de modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/whisper-small.en.md
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio original de OpenAI Whisper: https://github.com/openai/whisper
- Licencia en el repositorio: https://huggingface.co/handy-computer/whisper-small.en-gguf/blob/main/LICENSE
- NOTICE del repositorio: https://huggingface.co/handy-computer/whisper-small.en-gguf/blob/main/NOTICE
