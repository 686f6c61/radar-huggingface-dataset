# Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8

## Resumen

Qwen3-ASR-0.6B-zh-TW-mlx-q8 es una version cuantizada a 8 bits en formato MLX del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un ajuste fino de Qwen3-ASR-0.6B orientado a mandarin de Taiwan y a habla con alternancia de codigos mandarin-ingles. Lo publica el usuario Maxkuo y esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-qwen3-asr`. El modelo resuelve la transcripcion de audio en contextos donde el mandarin estandar de Qwen3-ASR rinde peor, como reuniones legislativas, clases universitarias o dictado tecnico con terminos en ingles.

La relevancia actual del artefacto es practica: con 0.84 GB de pesos en 8 bits, ofrece una tasa de error 2,76 puntos porcentuales inferior a la del modelo base en formato MLX 8-bit (promedio de mandarin de Taiwan y code-switching, IC 95 % de 2,15 a 3,45) con la misma velocidad (mediana de 0,211 s por enunciado en un MacBook Air con Apple M5 y 16 GB). Ademas, la revision del 15 de diciembre de 2026 corrige un fallo grave de la revision anterior: la generacion de frases inventadas ante silencio o ruido.

El modelo es un ASR de 0,6 mil millones de parametros, con vocabulario y datos en chino tradicional y capacidad de alternancia de codigos con ingles, distribuido bajo licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo de reconocimiento automatico del habla Qwen3-ASR, exportado a MLX) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX q8); existe tambien version GGUF para transcribe.cpp |
| Idiomas soportados | Zh (mandarin de Taiwan, chino tradicional) y en (ingles); alternancia de codigos mandarin-ingles |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | MLX (8-bit); tamano del repo 1,7 GB, pesos de 0,84 GB |

## Arquitectura y entrenamiento

El modelo es una conversion a 8 bits en formato MLX del ajuste fino Maxkuo/Qwen3-ASR-0.6B-zh-TW, que a su vez parte de Qwen3-ASR-0.6B. La model card no detalla la arquitectura interna (tipo de encoder, decoder, atencion o longitud de contexto), por lo que esos datos figuran como no disponibles. La conversion mantiene el mismo tamano (0,84 GB) y la misma velocidad que la version MLX 8-bit del modelo base, lo que la hace un reemplazo directo (drop-in) de Maxkuo/Qwen3-ASR-0.6B-mlx-q8.

El entrenamiento del ajuste fino se centro en mandarin de Taiwan y en habla con code-switching, con datos de evaluacion que incluyen Common Voice 19 zh-TW, grabaciones del Yuan Legislativo (IVOD), clases de NTUML2021, ASCEND y GigaSpeechBench. La revision del 15 de diciembre de 2026 anadio clips sin habla con objetivos vacios, incluidos 1.107 silencios reales extraidos de los corpus de entrenamiento, aproximadamente la mitad etiquetados como `language Chinese` y la mitad como `language None`, para evitar la generacion de frases inventadas ante silencio o ruido. No se indica si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Transcripcion de voz a texto en mandarin de Taiwan (chino tradicional) e ingles.
- Manejo de alternancia de codigos mandarin-ingles, con mejora especialmente marcada en ese escenario (reduccion de 6,48 puntos en NTUML2021 code-switching).
- Deteccion implicita de silencio y ruido: la revision actual devuelve transcripcion vacia en 152 de 153 silencios reales evaluados.
- Uso con la libreria `mlx-qwen3-asr` mediante `Session` y `transcribe(audio, language=None, context="")`.
- Compatibilidad con modelo borrador Qwen3-ASR-0.6B-zh-TW-EchoDraft para decodificacion especulativa y aceleracion.
- No se documentan capacidades de vision, audio bidireccional, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones legislativas o administrativas en Taiwan: el modelo reduce la tasa de error en el conjunto IVOD del Yuan Legislativo (6,66 % frente a 6,80 % del base) y procesa audio de voz con terminologia formal en chino tradicional.
- Apuntes y transcripcion de clases universitarias: en NTUML2021, el error baja de 6,45 % a 4,85 % en mandarin y de 13,96 % a 7,48 % en code-switching, lo que lo hace adecuado para grabaciones docentes con terminos tecnicos en ingles.
- Dictado tecnico en Mac: con 0,211 s de mediana por enunciado y 26 errores frente a 31 del base en 20 frases de dictado con terminos en ingles, sirve para aplicaciones de dictado locales en Apple Silicon.
- Atencion al cliente en mandarin de Taiwan con inserciones en ingles: el soporte de code-switching permite transcribir conversaciones reales donde el cliente mezcla ambos idiomas.
- Subtitulado y archivado de contenido audiovisual: el formato MLX 8-bit de 0,84 GB permite procesar lotes en equipos Apple sin GPU dedicada.
- Evaluacion de calidad de audio o deteccion de segmentos sin habla: la revision actual evita frases inventadas ante silencio o ruido, lo que facilita el filtrado de grabaciones.
- Integracion en pipelines de investigacion sobre ASR en chino tradicional: licencia CC-BY-SA-4.0 y disponibilidad de versiones GGUF y MLX permiten comparar formatos y motores.

## Benchmarks y rendimiento

Resultados medidos en un MacBook Air (Apple M5, 16 GB) con mlx 0.32.4 y mlx-qwen3-asr 0.4.4, `Session(dtype=float16)`. Tasas de error en porcentaje (CER para chino, WER para ingles), sin puntuacion ni mayusculas y con simplificado convertido a tradicional. Son subconjuntos muestreados, no directamente comparables con la model card de precision completa.

| Conjunto de prueba | Enunciados | Qwen3-ASR-0.6B (MLX 8-bit) | Este modelo | Diferencia |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 400 | 6,96 | 4,98 | −1,98 |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 288 | 6,80 | 6,66 | −0,14 |
| NTUML2021 lectures, mandarin | 209 | 6,45 | 4,85 | −1,60 |
| NTUML2021 lectures, code-switching | 188 | 13,96 | 7,48 | −6,48 |
| ASCEND test (code-switching) | 439 | 11,51 | 9,41 | −2,10 |
| GigaSpeechBench Mandarin | 400 | 5,06 | 4,81 | −0,25 |
| Frases en ingles, media de 3 conjuntos | 600 | 18,08 | 16,20 | −1,88 |

Promedio sobre mandarin de Taiwan y code-switching: 2,76 puntos menos que el modelo base (IC 95 % 2,15 a 3,45). En ingles, 1,88 puntos menos. Frente a la revision anterior de este modelo, +0,04 (IC 95 % −0,21 a +0,28). El formato MLX 8-bit queda a menos de 0,4 puntos del mismo modelo servido con vLLM fp8 en todos los conjuntos.

Pruebas de silencio y ruido (revision del 15 de diciembre de 2026):

| Prueba sin habla | Revision anterior | Revision actual |
|---|---|---|
| 153 silencios reales extraidos de Common Voice | 103 frases inventadas (67 %) | 0 (152 vacios, 1 sonido corto) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pesos de 0,84 GB en 8 bits; el repo ocupa 1,7 GB. En Apple Silicon se ejecuta en memoria unificada, medido en un MacBook Air con M5 y 16 GB.
- GPU recomendadas: Apple Silicon (M5 medido; el formato MLX esta pensado para chips Apple). No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; no se dispone de datos para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx-qwen3-asr` con MLX; version GGUF para transcribe.cpp; el modelo base de precision completa se ha servido con vLLM fp8 para comparacion.
- Latencia y throughput: mediana de 0,211 s por enunciado (100 enunciados ASCEND de 3 a 10 s, dos rondas intercaladas con el modelo base, ambos con la misma mediana). Aceleracion opcional con el modelo borrador Qwen3-ASR-0.6B-zh-TW-EchoDraft.
- Nota sobre tarjetas graficas y VRAM: los datos de trafico y utilidad no sustituyen un perfilado en produccion; no se aportan cifras de consumo energetico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-ASR-0.6B-zh-TW-mlx-q8) | 0,6B | No disponible | 4,98 % CER en Common Voice 19 zh-TW; 7,48 % en NTUML code-switching | CC-BY-SA-4.0 | MLX 8-bit y GGUF |
| Maxkuo/Qwen3-ASR-0.6B-mlx-q8 (base en MLX 8-bit) | 0,6B | No disponible | 6,96 % en Common Voice 19 zh-TW; 13,96 % en NTUML code-switching | No disponible en la informacion | MLX 8-bit |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW (precision completa) | 0,6B | No disponible | Referencia de la model card completa | No disponible en la informacion | Precision completa y derivados |
| Qwen3-ASR-0.6B servido con vLLM fp8 (mismo modelo) | 0,6B | No disponible | A menos de 0,4 puntos del formato MLX en todos los conjuntos | No disponible en la informacion | vLLM fp8 |

## Limitaciones y advertencias

- Puede emitir caracteres simplificados en algunas entradas; si se necesita chino tradicional, hay que convertir con OpenCC (`s2tw`).
- Sesgos y cobertura: los datos de evaluacion son subconjuntos muestreados; los resultados no son directamente comparables con los de la model card de precision completa.
- Riesgo de alucinacion: la revision anterior inventaba frases completas ante silencio o ruido (67 % de los silencios). Aunque la revision actual lo corrige en las pruebas disponibles, conviene validar en produccion con audio de dominio propio.
- La licencia CC-BY-SA-4.0 obliga a atribuir y a compartir derivados bajo la misma licencia; revisar implicaciones para uso comercial.
- Idiomas limitados a chino (mandarin de Taiwan) e ingles; no se documenta soporte para otros idiomas ni para mandarin continental mas alla de lo indicado en la model card completa.
- No se documentan capacidades de puntuacion, diarizacion, marcas de tiempo ni traduccion.
- No se dispone de informacion sobre seguridad, filtros de contenido ni comportamiento con audio de baja calidad fuera de los conjuntos evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Modelo base (precision completa): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Version base en MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-mlx-q8
- Modelo borrador para decodificacion especulativa: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft
- Version GGUF: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Todas las versiones: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW#which-version-to-use--選哪個版本
- Libreria de inferencia: https://github.com/moona3k/mlx-qwen3-asr
- Discusiones y reporte de errores: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8/discussions
