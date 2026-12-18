# Maxkuo/Qwen3-ASR-1.7B-zh-TW

## Resumen

Qwen3-ASR-1.7B-zh-TW es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán y en habla con alternancia de códigos mandarín-inglés, desarrollado por Maxkuo como un ajuste fino (fine-tune) del modelo base Qwen/Qwen3-ASR-1.7B. El modelo resuelve el problema de la baja precisión de los sistemas ASR genéricos en variedades del chino distintas del mandarín estándar continental, así como en conversaciones informales donde los hablantes mezclan inglés y mandarín en la misma frase, un fenómeno muy extendido en contextos técnicos y urbanos de Taiwán.

El modelo mantiene exactamente el mismo tamaño, arquitectura y ruta de inferencia que el modelo base, por lo que funciona como reemplazo directo (drop-in replacement) en cualquier entorno donde ya se ejecute Qwen3-ASR-1.7B, incluyendo vLLM y el paquete oficial qwen-asr. Con 1.700 millones de parámetros (según el nombre del modelo y el modelo base), el ajuste se realizó mediante LoRA y se distribuye bajo licencia CC-BY-SA-4.0. Su relevancia actual radica en que ofrece tasas de error significativamente menores que alternativas como Breeze-ASR-25 o TEA-ASR-1.1 en varios conjuntos de evaluación de mandarín taiwanés, además de una mejora notable en la supresión de alucinaciones durante silencios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo base Qwen/Qwen3-ASR-1.7B; ajuste fino con LoRA) |
| Parametros totales | 1.7B (según nombre del modelo y modelo base; alcance del recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (vLLM), 4-bit (W4), 8-bit (MLX), GGUF (1.5 a 4.1 GB) |
| Idiomas soportados | zh (mandarín de Taiwán, chino tradicional), en (inglés) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors, GGUF, MLX, W4 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-ASR-1.7B, un modelo de reconocimiento automático del habla de la familia Qwen3. El ajuste se realizó mediante LoRA (Low-Rank Adaptation) sobre el modelo base, lo que permite conservar la arquitectura original y la ruta de inferencia sin cambios. El modelo resultante mantiene el mismo tamaño (1.7B parámetros) y se puede servir con las mismas herramientas que el modelo base: vLLM (con soporte para Qwen3-ASR), el paquete oficial qwen-asr, mlx-qwen3-asr en Apple Silicon y transcribe.cpp para GGUF.

Los datos de entrenamiento provienen de una combinación de conjuntos de datos, según los metadatos de la model card: Maxkuo/Qwen3-ASR-zh-TW-train (conjunto propio de entrenamiento), JacobLinCool/common_voice_19_0_zh-TW, ky552/ML2021_ASR_ST, CAiRE/ASCEND, JacobLinCool/TaiMECS, urarik/common_voice_16-zh-CN y adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample. Estos conjuntos cubren mandarín de Taiwán, habla con alternancia de códigos, y datos de dominio específico como el corpus ASCEND (conversaciones con mezcla de chino e inglés) y el conjunto de lenguas de Taiwán. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO. Una innovación destacable es la mejora en la supresión de alucinaciones durante silencios: según el autor, en 153 silencios reales el modelo no generó ninguna frase inventada en su servidor (vLLM, fp8), frente a un 30,7% del modelo base en las mismas condiciones y un 17,6% con el paquete oficial qwen-asr (BF16).

## Capacidades

- Reconocimiento automático del habla (speech-to-text) para mandarín de Taiwán y chino tradicional.
- Soporte de alternancia de códigos (code-switching) mandarín-inglés, con evaluación específica en el corpus ASCEND.
- Transcripción de audio en formato WAV y otros formatos soportados por las herramientas de inferencia.
- Integración con vLLM mediante API compatible con OpenAI (endpoint `/v1/audio/transcriptions`).
- Integración con el paquete oficial qwen-asr para transcripción por lotes.
- Capacidad de ejecución en CPU y GPU mediante transcribe.cpp (GGUF) y en Apple Silicon mediante MLX.
- Supresión de alucinaciones en silencios (según el autor, sin frases inventadas en 153 silencios reales en vLLM fp8).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión o audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y actas en mandarín taiwanés: el modelo puede transcribir grabaciones de reuniones con hablantes de Taiwán, incluyendo conversaciones informales con mezcla de inglés, gracias a su entrenamiento en el corpus ASCEND y datos de mandarín taiwanés. Es adecuado porque su tasa de error en NTUML2021 (5,41%) y ASCEND (8,34%) es inferior a la de alternativas como Breeze-ASR-25.
- Subtitulado y transcripción de contenido audiovisual en chino tradicional: para plataformas de vídeo o podcasts dirigidos a audiencia taiwanesa, el modelo genera transcripciones en chino tradicional (con posible conversión desde simplificado mediante OpenCC) y maneja la alternancia de códigos habitual en contenido técnico.
- Atención al cliente por voz en Taiwán: el modelo puede integrarse en sistemas de telefonía o chat de voz para transcribir consultas de clientes en mandarín taiwanés, con la ventaja de que no inventa frases durante silencios, lo que reduce falsos positivos en llamadas con pausas.
- Transcripción de clases y conferencias: el modelo se evaluó en el conjunto NTUML2021 (clases de machine learning de la Universidad Nacional de Taiwán), lo que lo hace adecuado para transcribir material docente con terminología técnica en inglés y mandarín.
- Procesamiento de audio de dominio legislativo o institucional: aunque Breeze-ASR-25 obtiene mejor resultado en el conjunto Legislative Yuan IVOD (5,50% frente a 5,82%), el modelo sigue siendo una opción viable para transcripción de sesiones parlamentarias o actas institucionales en Taiwán, especialmente si se combina con un paso de corrección posterior.
- Despliegue en entornos con recursos limitados: las variantes cuantizadas (W4 de 2,8 GB, MLX q8 de 2,2 GB, GGUF de 1,5 a 4,1 GB) permiten ejecutar el modelo en portátiles Apple Silicon, equipos sin GPU o servidores con VRAM moderada, manteniendo la misma ruta de inferencia que el modelo base.
- Pipeline de transcripción por lotes en servidores: mediante vLLM o qwen-asr, el modelo puede procesar grandes volúmenes de audio en paralelo, siendo un reemplazo directo del modelo base sin cambios en el código de integración.

## Benchmarks y rendimiento

Los resultados declarados por el autor (tasa de error en porcentaje, menor es mejor; CER para chino, WER para inglés) son los siguientes:

| Conjunto de prueba | Este modelo | TEA-ASR-1.1 | Breeze-ASR-25 |
|---|---|---|---|
| Common Voice 19 zh-TW (5.013 enunciados) | 3,17 | 3,62 | 7,09 |
| NTUML2021 (subconjunto, 2.000 enunciados) | 5,41 | 6,42 | 8,66 |
| ASCEND (subconjunto, 439 enunciados) | 8,34 | 9,57 | 17,17 |
| GigaSpeechBench Mandarin (12 dominios) | 3,93 | 4,97 | 10,72 |
| Legislative Yuan IVOD (solo sustituciones y eliminaciones) | 5,82 | 6,69 | 5,50 |

Los resultados de Common Voice 19 zh-TW, NTUML2021 y ASCEND están declarados en el model-index de la model card con el campo `verified: false`. Los datos de GigaSpeechBench Mandarin y Legislative Yuan IVOD aparecen en la tabla comparativa de la model card sin verificación explícita. Todas las evaluaciones se realizaron con el mismo build de vLLM, decodificación greedy y la misma normalización (puntuación y mayúsculas ignoradas, numerales chinos normalizados, simplificado convertido a tradicional). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio principal ocupa 4,7 GB en safetensors (FP16/BF16); la variante W4 ocupa 2,8 GB; la variante MLX q8 ocupa 2,2 GB; las variantes GGUF ocupan entre 1,5 y 4,1 GB según cuantización.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. El modelo se sirve con vLLM (que requiere GPU NVIDIA) y con qwen-asr (compatible con GPU NVIDIA en BF16 o FP8).
- Compatibilidad con GPU de consumo: las variantes cuantizadas (W4, GGUF) y MLX permiten ejecución en equipos con VRAM moderada, aunque no se detallan modelos concretos de GPU de consumo. La variante MLX está pensada para Apple Silicon (8-bit, 2,2 GB).
- Opciones de despliegue: vLLM (con soporte Qwen3-ASR), qwen-asr (paquete oficial), mlx-qwen3-asr (Apple Silicon), transcribe.cpp (GGUF, Windows/Linux/Mac con o sin GPU).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER Common Voice 19 zh-TW | CER NTUML2021 | CER ASCEND | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW (este modelo) | 1.7B | no disponible | 3,17 | 5,41 | 8,34 | CC-BY-SA-4.0 | Hugging Face (Maxkuo) |
| TEA-ASR-1.1 | no disponible | no disponible | 3,62 | 6,42 | 9,57 | no disponible | no disponible en la información |
| Breeze-ASR-25 | no disponible | no disponible | 7,09 | 8,66 | 17,17 | no disponible | no disponible en la información |
| Qwen/Qwen3-ASR-1.7B (base) | 1.7B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

El modelo supera a TEA-ASR-1.1 y Breeze-ASR-25 en Common Voice 19 zh-TW, NTUML2021, ASCEND y GigaSpeechBench Mandarin, pero Breeze-ASR-25 obtiene mejor resultado en Legislative Yuan IVOD (5,50% frente a 5,82%). No se dispone de datos comparativos del modelo base en estos conjuntos en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede generar caracteres simplificados en algunas entradas; el autor recomienda convertir a chino tradicional con OpenCC (`s2tw`) si se necesita chino tradicional.
- La supresión de alucinaciones en silencios se evaluó en 153 silencios reales en vLLM fp8; no se probaron música, televisión ni voces de fondo, por lo que el comportamiento en esos escenarios es desconocido.
- Breeze-ASR-25 obtiene mejor resultado en el conjunto Legislative Yuan IVOD, por lo que el modelo no es la mejor opción para ese dominio específico.
- La licencia CC-BY-SA-4.0 impone obligaciones de atribución y compartir igual (share-alike) para usos derivados, lo que puede ser restrictivo para uso comercial propietario.
- Los resultados de benchmarks declarados en el model-index tienen `verified: false`, por lo que no han sido verificados de forma independiente.
- No se dispone de información sobre sesgos conocidos, longitud de contexto máxima, ni latencia en producción.
- El modelo está especializado en mandarín de Taiwán y alternancia de códigos mandarín-inglés; su rendimiento en otras variedades del chino o en otros idiomas no está documentado.
- El alcance del recuento de parámetros no está verificado; el tamaño de 1.7B se infiere del nombre del modelo y del modelo base, no de una verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Demo en Space: https://huggingface.co/spaces/Maxkuo/taiwan-mandarin-asr-comparison
- Código en GitHub: https://github.com/maxkuo-gc/qwen3-asr-zh-tw
- README en chino tradicional: https://github.com/maxkuo-gc/qwen3-asr-zh-tw/blob/main/README.zh-TW.md
- Variante 0.6B: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Variante 1.7B W4: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4
- Variante 1.7B MLX q8: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Variante 1.7B GGUF: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF
- Variante 0.6B W4: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4
- Variante 0.6B MLX q8: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Variante 0.6B GGUF: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Paquete oficial qwen-asr: https://github.com/QwenLM/Qwen3-ASR
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Discusiones de la comunidad: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW/discussions
