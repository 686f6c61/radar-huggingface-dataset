# mlx-community/whisper-base-ar-quran-mlx

## Resumen

`mlx-community/whisper-base-ar-quran-mlx` es la conversión al formato MLX de `tarteel-ai/whisper-base-ar-quran`, un modelo Whisper Base (74 millones de parámetros) especializado en reconocimiento automático del habla (ASR) para recitación del Corán en árabe. Lo publica la comunidad `mlx-community`, que adapta modelos populares para su ejecución nativa en Apple Silicon mediante el framework MLX, y el modelo base original procede de Tarteel AI. La conversión la realizó Ridlo Abelian (Amal Produktif / Yayasan Amal Produktif Indonesia) y está verificada sobre Metal en Apple M4.

El modelo resuelve un problema concreto: transcribir audio de recitación coránica en árabe de forma offline en equipos Mac con chip de la serie M (M1, M2, M3, M4), sin depender de servicios en la nube. Al tratarse de un Whisper Base ajustado específicamente al dominio coránico, ofrece una precisión superior a la de un Whisper Base genérico en este tipo de audio, con un coste computacional muy bajo (137 MB en safetensors fp16).

Es relevante ahora porque permite desplegar ASR especializado en árabe coránico en el borde (edge AI) sobre hardware de consumo Apple, con latencia baja y sin conexión, lo que encaja en aplicaciones educativas, religiosas y de accesibilidad. La ficha se publica con licencia Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 74 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Base usa ventanas de audio de 30 s; no se especifica en la información proporcionada) |
| Tipos de cuantizacion | fp16 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, fp16, 137,0 MB) |

## Arquitectura y entrenamiento

El modelo es un Whisper Base de 74 millones de parámetros en arquitectura encoder-decoder transformer, adaptado por Tarteel AI al dominio de la recitación coránica en árabe. La conversión a MLX mantiene la paridad de parámetros (244/244) y se ha verificado con una pasada completa de encoder y decoder sobre Metal en Apple M4, con `embed_audio` de forma `(1, 1500, 512)` y `logits` de forma `(1, 4, 51865)` en `float16`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia conversión a MLX para aceleración en Apple Silicon.

## Capacidades

- Reconocimiento automático del habla (ASR) en árabe, especializado en recitación del Corán.
- Transcripción offline en Apple Silicon mediante `mlx-whisper`, sin necesidad de conexión a internet.
- Ejecución nativa con Metal en chips M1, M2, M3 y M4.
- Soporte de audio de entrada en ventanas estándar de Whisper (hasta 30 segundos por segmento, según la arquitectura Whisper Base).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de recitación coránica en aplicaciones móviles o de escritorio: el modelo convierte audio de recitación en texto árabe de forma offline en un Mac, lo que resulta adecuado para apps educativas que no pueden depender de la nube.
- Herramientas de estudio y memorización del Corán: permite generar transcripciones alineadas con la recitación para que el usuario compare su lectura con el texto de referencia.
- Procesamiento por lotes de archivos de audio coránico en pipelines locales: al ser un modelo de 137 MB, se puede ejecutar en lotes sobre colecciones de grabaciones sin coste de inferencia en la nube.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de recitaciones en eventos o clases presenciales grabadas en un Mac.
- Investigación en ASR de árabe dialectal y coránico: sirve como punto de partida o referencia para experimentos de ajuste fino y evaluación en dominio religioso.
- Integración en sistemas de búsqueda de versículos: la transcripción permite indexar y buscar pasajes coránicos a partir de audio.
- Prototipado rápido en edge AI: al ejecutarse en Apple Silicon con MLX, es útil para validar ideas de producto antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 137,0 MB en fp16 (safetensors), más el overhead del runtime de MLX; cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon.
- GPU recomendadas: Apple M1, M2, M3 y M4 (verificado en M4 Metal). No está pensado para GPUs NVIDIA ni AMD, ya que usa el framework MLX.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip de la serie M; no se documenta soporte para otros aceleradores.
- Opciones de despliegue: `mlx-whisper` (librería oficial para inferencia MLX de Whisper); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/whisper-base-ar-quran-mlx | 74 M | Whisper Base (ventanas de 30 s) | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| tarteel-ai/whisper-base-ar-quran | 74 M | Whisper Base | no disponible | Apache 2.0 | Hugging Face, formato original |
| Whisper Base genérico (openai/whisper-base) | 74 M | Whisper Base | no disponible en esta ficha | MIT (según el original) | Hugging Face, múltiples formatos |

La comparativa detallada con métricas de rendimiento no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el formato MLX, optimizado para Apple Silicon, mientras que el modelo de Tarteel AI está ajustado al dominio coránico y el Whisper Base genérico no lo está.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al estar especializado en recitación coránica, su rendimiento en árabe conversacional general puede ser inferior al de un Whisper Base genérico.
- Riesgo de alucinación: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio con ruido, solapamiento de voces o acentos no vistos en entrenamiento.
- Limitaciones de contexto o idioma: soporta únicamente árabe; no se documenta multilingüismo. La ventana de audio está limitada por la arquitectura Whisper Base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; debe conservarse la atribución al modelo original de Tarteel AI.
- Caveats para producción: solo funciona en Apple Silicon con MLX; no hay soporte documentado para GPUs NVIDIA ni para despliegues en servidor tradicional. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/whisper-base-ar-quran-mlx
- Modelo base original: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Perfil del autor de la conversión: https://huggingface.co/ridloabelian
