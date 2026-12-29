# Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8

## Resumen
Qwen3-ASR-1.7B-zh-TW-mlx-q8 es la version cuantizada a 8 bits en formato MLX del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW, un ajuste fino de Qwen3-ASR-1.7B orientado a mandarin de Taiwan y a la alternancia de codigos mandarin-ingles. Lo publica el usuario Maxkuo y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-qwen3-asr.

El modelo resuelve la transcripcion de audio en chino tradicional con cambios de idioma frecuentes, un escenario habitual en reuniones, clases y grabaciones taiwanesas. Segun la model card, sobre un MacBook Air con Apple M5 y 16 GB de RAM reduce la tasa de error en 1,94 puntos porcentuales de media frente al modelo base en la misma cuantizacion (intervalo de confianza del 95 % de 1,40 a 2,49), con un tamano de 2,17 GB y una latencia mediana de 0,493 s por enunciado frente a 0,470 s del base.

Es relevante ahora porque ofrece una alternativa local y ligera para ASR en chino tradicional, con una revision del 15 de diciembre de 2026 que elimina las frases inventadas sobre silencio y ruido, y porque incluye un modelo borrador (EchoDraft) para decodificacion especulativa y una version GGUF para transcribe.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Qwen3-ASR; detalles de arquitectura no especificados en la informacion disponible) |
| Parametros totales | 1,7 mil millones (1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); existe version GGUF en otro repositorio |
| Idiomas soportados | zh (mandarin, con enfasis en mandarin de Taiwan y chino tradicional), en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | MLX (8-bit); version GGUF disponible por separado |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen3-ASR-1.7B sobre Maxkuo/Qwen3-ASR-1.7B-zh-TW, convertido posteriormente a MLX de 8 bits. La model card no detalla la arquitectura interna (tipo de transformer, mecanismo de atencion, tarea de entrenamiento), pero indica que el objetivo es el reconocimiento de voz en mandarin de Taiwan y en alternancia mandarin-ingles.

En cuanto al entrenamiento, la revision del 15 de diciembre de 2026 anade clips sin habla con objetivos vacios, incluidos 1.107 silencios reales extraidos de los corpus de entrenamiento, aproximadamente la mitad etiquetados como `language Chinese` y la otra mitad como `language None`. La model card explica que el modelo anterior aprendia que el ruido de sala iba seguido de habla y que no tenia objetivos vacios tras `language Chinese`, lo que provocaba frases inventadas en silencios, ruido o toses. No se indica el numero total de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades
- Reconocimiento automatico del habla en mandarin de Taiwan y en ingles.
- Transcripcion de audio con alternancia de codigos mandarin-ingles.
- Salida en chino tradicional (aunque puede emitir caracteres simplificados en algunas entradas; se recomienda OpenCC `s2tw`).
- Manejo de silencios y ruido sin inventar frases (corregido en la revision del 15 de diciembre de 2026).
- Decodificacion acelerada mediante modelo borrador Qwen3-ASR-1.7B-zh-TW-EchoDraft.
- Ejecucion local en Apple Silicon con MLX.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio u otras: no disponible.

## Casos de uso
- Transcripcion de reuniones en mandarin de Taiwan: el modelo puede procesar grabaciones de reuniones con cambios frecuentes al ingles, un escenario habitual en empresas taiwanesas, con una tasa de error inferior a la del modelo base en el conjunto NTUML2021 (4,60 frente a 6,15 en mandarin; 8,53 frente a 12,27 en alternancia de codigos).
- Subtitulado de clases y conferencias: adecuado para grabaciones de clases universitarias en mandarin, con 209 enunciados de NTUML2021 evaluados y una mejora de 1,55 puntos frente al base.
- Dictado de notas con terminos tecnicos en ingles: en 20 frases de dictado leidas por un mismo hablante, el modelo comete 11 errores frente a 18 del base, por lo que es util para dictado tecnico mixto.
- Transcripcion de audio legislativo o institucional: el conjunto Legislative Yuan IVOD muestra una tasa de sustituciones y borrados de 5,43 frente a 5,66 del base, lo que lo hace viable para archivo y busqueda de sesiones.
- Aplicaciones locales de privacidad en macOS: al ejecutarse con MLX en Apple Silicon, permite transcribir audio sin enviar datos a la nube, con un consumo de 2,17 GB de pesos.
- Procesamiento por lotes de audio en alternancia de codigos: el conjunto ASCEND muestra 8,52 frente a 10,31 del base, por lo que es adecuado para transcribir conversaciones bilingues en entornos de investigacion.
- Integracion en pipelines de transcripcion con decodificacion especulativa: combinado con el modelo borrador EchoDraft, puede acelerar la inferencia en produccion local.

## Benchmarks y rendimiento

Resultados medidos en un MacBook Air (Apple M5, 16 GB) con mlx 0.32.4 y mlx-qwen3-asr 0.4.4, `Session(dtype=float16)`, `transcribe(audio, language=None, context="")`. Tasa de error en porcentaje: CER para chino y WER para ingles; se ignoran puntuacion y mayusculas, y el simplificado se convierte a tradicional.

| Conjunto de prueba | Enunciados | Qwen3-ASR-1.7B (MLX 8-bit) | Este modelo | Diferencia |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 400 | 5,14 | 3,58 | −1,56 |
| Legislative Yuan IVOD (sustituciones + borrados) | 288 | 5,66 | 5,43 | −0,23 |
| NTUML2021 lectures, mandarin | 209 | 6,15 | 4,60 | −1,55 |
| NTUML2021 lectures, alternancia de codigos | 188 | 12,27 | 8,53 | −3,74 |
| ASCEND test (alternancia de codigos) | 439 | 10,31 | 8,52 | −1,79 |
| GigaSpeechBench mandarin | 400 | 3,94 | 4,00 | +0,06 |
| Frases en ingles, media de 3 conjuntos | 600 | 14,42 | 13,52 | −0,90 |

Media sobre mandarin de Taiwan y alternancia de codigos: 1,94 puntos porcentuales menos que el base (IC 95 %: 1,40 a 2,49). En ingles, 0,90 puntos menos que el base (IC 95 %: −2,00 a +0,02).

Silencios y ruido (revision del 15 de diciembre de 2026):

| Prueba (sin habla) | Revision anterior | Esta revision |
|---|---|---|
| 153 silencios reales de Common Voice | 91 frases inventadas (59,5 %) | 0 (152 vacios, 1 sonido corto) |
| 5 grabaciones de dictado sin habla | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware
- VRAM estimada: 2,17 GB de pesos en 8 bits MLX; requiere memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (MacBook Air M5, 16 GB en las mediciones); no se especifican requisitos para GPU NVIDIA u otras.
- Caben en GPU de consumo: si, en Apple Silicon con al menos 16 GB de memoria unificada; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: mlx-qwen3-asr sobre MLX; version GGUF para transcribe.cpp; los resultados con vLLM fp8 se mencionan solo como referencia comparativa.
- Latencia y throughput: mediana de 0,493 s por enunciado frente a 0,470 s del base (1,05 veces) en 100 enunciados de ASCEND de 3 a 10 s, en un MacBook Air M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en zh-TW / code-switching | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8 (este) | 1,7B | no disponible | 3,58 CER CV19 zh-TW; 8,52 CER ASCEND | CC BY-SA 4.0 | MLX 8-bit |
| Maxkuo/Qwen3-ASR-1.7B-mlx-q8 | 1,7B | no disponible | 5,14 CER CV19 zh-TW; 10,31 CER ASCEND | no disponible | MLX 8-bit |
| Qwen3-ASR-1.7B | 1,7B | no disponible | referencia base del ajuste fino | no disponible | no disponible |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF | 1,7B | no disponible | mismos pesos en GGUF | no disponible | GGUF |

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan en la informacion disponible.
- Riesgo de alucinacion: las revisiones anteriores inventaban frases en silencios y ruido; la revision del 15 de diciembre de 2026 corrige el problema, pero conviene validar en audio propio.
- Limitaciones de idioma y contexto: el ajuste se centra en mandarin de Taiwan y alternancia mandarin-ingles; en GigaSpeechBench mandarin el rendimiento empeora ligeramente (4,00 frente a 3,94).
- Puede emitir caracteres simplificados en algunas entradas; es necesario aplicar OpenCC `s2tw` para chino tradicional.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y compartir bajo la misma licencia; conviene revisar las obligaciones de la licencia antes de produccion.
- Las mediciones de velocidad corresponden a la revision anterior; la model card advierte de que el tamano y la arquitectura son identicos, pero no hay medicion de velocidad de la revision actual.
- No se dispone de datos sobre arquitectura interna ni sobre el proceso de entrenamiento (tokens, dataset, RLHF).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Modelo base con precision completa: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Modelo base en MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-mlx-q8
- Modelo borrador: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft
- Version GGUF: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF
- Todas las versiones: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW#which-version-to-use--選哪個版本
- Libreria mlx-qwen3-asr: https://github.com/moona3k/mlx-qwen3-asr
- Discusiones del modelo: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8/discussions
