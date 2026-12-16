# Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8

## Resumen

Qwen3-ASR-0.6B-zh-TW-mlx-q8 es una version cuantizada a 8 bits en formato MLX del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un ajuste fino de Qwen3-ASR-0.6B orientado a mandarin de Taiwan y a cambio de codigo mandarin-ingles. Lo publica el usuario Maxkuo en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-qwen3-asr, con un tamano de pesos de 0,84 GB.

El modelo resuelve la transcripcion de audio en entornos donde el mandarin de Taiwan y las frases mixtas con ingles son frecuentes (reuniones, clases, dictado). Frente al modelo base en el mismo formato MLX 8-bit, reduce la tasa de error en 2,76 puntos porcentuales de media entre mandarin de Taiwan y code-switching (IC 95 %: 2,15 a 3,45), manteniendo el mismo tamano y la misma velocidad (mediana de 0,211 s por enunciado en un MacBook Air con Apple M5).

La revision del 15 de diciembre de 2026 anade clips sin voz con objetivos vacios para evitar la generacion de frases inventadas ante silencio o ruido, un problema que afectaba a la revision anterior. El modelo se distribuye bajo licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo de reconocimiento automatico del habla basado en Qwen3); detalles internos no disponibles |
| Parametros totales | 0,6 B (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX, group_size=64) |
| Idiomas soportados | zh (mandarin de Taiwan), en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | MLX (8-bit), sin `lm_head` atado; tamano de pesos 0,84 GB |

## Arquitectura y entrenamiento

El modelo es una conversion a 8 bits en MLX del ajuste fino Maxkuo/Qwen3-ASR-0.6B-zh-TW, que a su vez parte de Qwen3-ASR-0.6B. La cuantizacion se realizo con `mlx_qwen3_asr.convert.quantize_model(model, bits=8, group_size=64)` sobre el modelo fuente cargado en float16, guardando los pesos sin el `lm_head` atado. La model card no detalla la arquitectura interna del modelo base (numero de capas, atencion, etc.).

El ajuste fino del modelo fuente se centro en mandarin de Taiwan y en cambio de codigo mandarin-ingles. La revision del 15 de diciembre de 2026 incorpora clips sin voz con objetivos vacios, incluidos 1.107 silencios reales extraidos de los corpus de entrenamiento (aproximadamente la mitad etiquetados como `language Chinese` y la mitad como `language None`), para corregir la tendencia a inventar frases ante silencio o ruido. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en mandarin de Taiwan y en ingles.
- Manejo de cambio de codigo (code-switching) mandarin-ingles dentro de una misma frase.
- Transcripcion de audio de duracion variable (evaluado con enunciados de 3 a 10 s).
- Salida en caracteres chinos; puede producir caracteres simplificados en algunas entradas, por lo que se recomienda convertir con OpenCC (`s2tw`) si se necesita chino tradicional.
- Gestion de silencio y ruido: la revision actual devuelve texto vacio ante clips sin voz (tos detectada como «咳。»).
- No se mencionan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en mandarin de Taiwan: el modelo procesa audio de reunion con frases mixtas en ingles y chino, con una tasa de error de 4,85 % en clases de mandarin y 7,48 % en code-switching segun las pruebas del autor.
- Dictado en Mac: integrado con mlx-qwen3-asr en Apple Silicon, permite dictado local con latencia mediana de 0,211 s por enunciado y 0,84 GB de pesos, adecuado para portatiles con 16 GB de RAM.
- Subtitulado de clases y conferencias: en el conjunto NTUML2021 reduce la tasa de error de 6,45 % a 4,85 % en mandarin y de 13,96 % a 7,48 % en code-switching frente al modelo base MLX 8-bit.
- Transcripcion de audio legislativo o institucional: en el conjunto Legislative Yuan IVOD obtiene 6,66 % de error (sustituciones y eliminaciones), util para archivo y busqueda de sesiones.
- Procesado de audio de campo o telefonia: el modelo maneja ruido de fondo y silencios sin inventar frases, lo que lo hace apto para grabaciones de calidad variable.
- Evaluacion de sistemas ASR en entornos de investigacion: al ser un modelo pequeno y cuantizado, sirve como referencia reproducible en Mac para comparar con vLLM fp8 (diferencias inferiores a 0,4 puntos en todos los conjuntos medidos).

## Benchmarks y rendimiento

Medido en un MacBook Air (Apple M5, 16 GB) con mlx 0.32.4 y mlx-qwen3-asr 0.4.4, `Session(dtype=float16)`, `transcribe(audio, language=None, context="")`. Tasas de error en porcentaje: CER para chino, WER para ingles; sin puntuacion ni mayusculas, simplificado convertido a tradicional.

| Conjunto de prueba | Enunciados | Qwen3-ASR-0.6B (MLX 8-bit) | Este modelo | Diferencia |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 400 | 6,96 | 4,98 | −1,98 |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 288 | 6,80 | 6,66 | −0,14 |
| NTUML2021 lectures, mandarin | 209 | 6,45 | 4,85 | −1,60 |
| NTUML2021 lectures, code-switching | 188 | 13,96 | 7,48 | −6,48 |
| ASCEND test (code-switching) | 439 | 11,51 | 9,41 | −2,10 |
| GigaSpeechBench mandarin | 400 | 5,06 | 4,81 | −0,25 |
| Frases en ingles, media de 3 conjuntos | 600 | 18,08 | 16,20 | −1,88 |

Media entre mandarin de Taiwan y code-switching: 2,76 puntos menor que el modelo base (IC 95 %: 2,15 a 3,45; mandarin de Taiwan −1,24, code-switching −4,29); +0,04 frente a la revision anterior (IC 95 %: −0,21 a +0,28). Ingles: 1,88 menor que el modelo base. Sin bucles de repeticion.

Pruebas de silencio y ruido (revision del 15 de diciembre de 2026):

| Prueba (sin voz) | Revision anterior | Revision actual |
|---|---|---|
| 153 silencios reales de Common Voice | 103 frases inventadas (67 %) | 0 (152 vacios, 1 sonido corto) |
| 5 grabaciones de dictado sin voz + 14 copias escaladas a −58…−37 dBFS | frases | 0 (tos como «咳。」) |
| 20 grabaciones domesticas de 5 s (sala silenciosa, teclado, movimiento, respiracion) | 3 «《大话西游》。」 | 0 |

Velocidad: mediana de 0,211 s por enunciado (100 enunciados ASCEND de 3–10 s, dos rondas intercaladas con el modelo base, misma maquina) para ambos modelos. En 20 frases de dictado (387 tokens), el modelo base cometio 31 errores y este 26.

## Requisitos de hardware

- VRAM/RAM estimada: 0,84 GB de pesos en MLX 8-bit; el tamano del repo es 1,7 GB.
- GPU recomendadas: Apple Silicon (medido en Apple M5 con 16 GB); no se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon; no hay datos para GPU NVIDIA.
- Opciones de despliegue: mlx-qwen3-asr (libreria MLX) en Apple Silicon; el modelo fuente puede servirse con vLLM fp8 (diferencias inferiores a 0,4 puntos en todos los conjuntos).
- Latencia y throughput: mediana de 0,211 s por enunciado de 3–10 s en Apple M5, un enunciado a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media Taiwan Mandarin + code-switching) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-ASR-0.6B-zh-TW-mlx-q8) | 0,6 B | no disponible | 2,76 puntos mejor que el base MLX 8-bit | CC BY-SA 4.0 | Hugging Face, formato MLX |
| Maxkuo/Qwen3-ASR-0.6B-mlx-q8 (base, MLX 8-bit) | 0,6 B | no disponible | referencia (0) | no disponible | Hugging Face, formato MLX |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW (precision completa) | 0,6 B | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Qwen3-ASR-0.6B servido con vLLM fp8 | 0,6 B | no disponible | dentro de 0,4 puntos respecto a este formato | no disponible | vLLM |

## Limitaciones y advertencias

- Puede producir caracteres simplificados en algunas entradas; convertir con OpenCC (`s2tw`) si se necesita chino tradicional.
- Solo se ha medido en un modelo de Mac (Apple M5, 16 GB); no hay datos de rendimiento en otras maquinas.
- Las reuniones no se evaluaron en Mac; los datos de reuniones proceden de la model card del modelo de precision completa.
- Los subconjuntos de prueba son muestras, por lo que los numeros no son directamente comparables con los de la model card de precision completa.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y compartir igual, pero impone obligaciones de licencia derivada.
- Riesgo de alucinacion reducido pero no eliminado: la revision actual corrige la invencion de frases ante silencio y ruido, pero no hay datos sobre otros dominios.
- No hay informacion sobre sesgos, contexto maximo ni rendimiento fuera de mandarin de Taiwan e ingles.
- El autor pide no publicar grabaciones de terceros sin consentimiento al reportar errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Modelo fuente (precision completa): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Modelo base en MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-mlx-q8
- Libreria mlx-qwen3-asr: https://github.com/moona3k/mlx-qwen3-asr
- Discusiones / reporte de errores: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8/discussions
