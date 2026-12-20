# medalion-tech/pl-med-asr-postprocessor

## Resumen

pl-med-asr-postprocessor es un modelo de lenguaje de 752 millones de parámetros desarrollado por medalion-tech, especializado en el postprocesado de transcripciones de dictado médico en polaco generadas por cualquier motor ASR (Whisper, VoxMedic, wav2vec2/CTC). Está construido sobre Qwen/Qwen3.5-0.8B (Apache-2.0) y se distribuye en formatos safetensors y GGUF.

El modelo corrige terminología clínica distorsionada fonéticamente y nombres de fármacos, normaliza cifras y unidades con ITN (por ejemplo, "pięćdziesiąt mikrogramów" → `50 µg`), restaura puntuación y mayúsculas en salidas CTC crudas, resuelve autocorrecciones dictadas por el médico ("pięćdziesiąt, przepraszam, sto miligramów" → `100 mg`) y elimina bucles de repetición de Whisper.

Su rasgo diferencial es la combinación del modelo neuronal con dos capas deterministas de seguridad (`ClinicalDiffGuard` y gating por confianza a nivel de token) que bloquean sustituciones de fármacos LASA, cambios de polaridad de negaciones, alteraciones de símbolos `<`/`>`/`≤`/`≥`/`%` y alucinaciones numéricas. En el conjunto de prueba `final2281`, reduce el content WER de whisper-large-v3-turbo de 12,33% a 9,79% y obtiene 124/130 (95,38%) en su paquete de seguridad clínica, frente a 105/130 (80,77%) de Qwen3.5-9B en zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only text-only (base: Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (812 MB), GGUF Q4_K_M (535 MB), PyTorch BF16 |
| Idiomas soportados | pl (polaco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 752 millones de parámetros con arquitectura text-only. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal no reside en la arquitectura sino en el sistema de inferencia que lo rodea, descrito en `postprocessor.py` y `guard.py`. El pipeline consta de tres fases: preprocesado con eliminación de bucles de repetición de Whisper (`trim_whisper_loops`) y troceado determinista de textos largos; corrección neuronal selectiva con decodificación greedy (`temperature=0`) y gating por margen de logit (`top1 − top2`) recogido mediante `n_probs=2` tanto en PyTorch como en `llama-server`/`llama-cpp-python`, con umbrales de 4,0 para sustituciones de palabras polacas existentes y 1,0 para correcciones de diacríticos; y una capa final determinista, `ClinicalDiffGuard`, que verifica cada diff a nivel de palabra antes de devolver el texto. El determinismo se validó comparando `batch=1` frente a `batch=16` con resultado 64/64.

## Capacidades

- Corrección de terminología médica y nombres de fármacos con errores fonéticos, compuestos partidos y diacríticos polacos ausentes, con lista opcional de términos de sugerencia (`terms`).
- Normalización de escritura clínica (ITN) de números, dosis y unidades (`mg`, `µg`, `ml`, `mmHg`, `%`), incluidos formatos pegados como `50mcg` o `150mg`.
- Reconstrucción de puntuación y mayúsculas en transcripciones CTC crudas (wav2vec2).
- Resolución de autocorrecciones dictadas ("przepraszam", "poprawka", "to znaczy") preservando negaciones clínicas ("stosuje Metformax, nie Glucophage").
- Eliminación de bucles de repetición típicos de Whisper.
- Protección determinista frente a sustituciones de fármacos LASA (Imuran ↔ Imigran, Clonazepam ↔ Clobazam), cambios de polaridad de negación, alteración de símbolos `<`/`>`/`≤`/`≥`/`%`, códigos TNM (`T3N2`) y dimensiones (`10x8x35`).
- Verificación de palabras nuevas frente a un diccionario de formas polacas verificadas (`pl_verified_words.txt.gz`).
- Soporte de `endpoints_compatible` en el Hub.
- No dispone de visión, audio ni tool calling; es un modelo text-only de postprocesado.

## Casos de uso

- AI Scribe para consultas médicas: el modelo actúa como capa de postprocesado tras Whisper o VoxMedic, corrigiendo terminología clínica y fármacos en tiempo real con latencia mediana de 480-687 ms en CPU, adecuada para dictado en consulta.
- Dictado de informes radiológicos y cardiológicos: la normalización ITN de unidades (`mmHg`, `%`, `mg`) y la protección de símbolos `<`/`>`/`≤`/`≥` y dimensiones (`10x8x35`) evitan errores críticos en mediciones y hallazgos.
- Integración en sistemas EDM/HIS de consulta: el modelo puede recibir la lista de fármacos del paciente mediante `terms` para desambiguar nombres y bloquear distractores LASA antes de volcar el texto al historial.
- Transcripción de notas con correcciones orales: resuelve autocorrecciones del tipo "pięćdziesiąt, przepraszam, sto miligramów" → `100 mg`, un patrón frecuente en dictado clínico que los ASR suelen transcribir literalmente.
- Postprocesado de salidas CTC de wav2vec2: reduce el content WER de 40,62% a 33,23% (−7,39 pp) y añade puntuación y mayúsculas ausentes en el motor CTC.
- Despliegue local en equipos de consulta sin GPU: la versión GGUF Q4_K_M (535 MB) funciona en CPU con 8 hilos a 480 ms de mediana y 98,75% de conformidad con BF16, viable en portátiles de gabinete.
- Limpieza de transcripciones largas con bucles de Whisper: `trim_whisper_loops` y el troceado determinista permiten procesar dictados extensos sin truncar el presupuesto de tokens.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba no visto `final2281` (1.681 grabaciones médicas + 600 generales del corpus polaco de voz), medidos como content WER:

| Motor ASR | WER original | WER tras postprocesado | Delta |
|---|---|---|---|
| whisper-large-v3-turbo | 12,33% | 9,79% | −2,54 pp |
| whisper-large-v3-turbo (human+anoni) | 14,96% | 12,33% | −2,63 pp |
| whisper-medium | 14,27% | 11,93% | −2,34 pp |
| whisper-medium (human+anoni) | 21,00% | 16,62% | −4,38 pp |
| VoxMedic (no visto en entrenamiento) | 7,36% | 6,32% | −1,04 pp |
| wav2vec2 (sin puntuación) | 40,62% | 33,23% | −7,39 pp |

Paquete determinista de seguridad clínica (130 elementos):

| Modelo | Aciertos | Tasa |
|---|---|---|
| pl-med-asr-postprocessor | 124/130 | 95,38% |
| Qwen3.5-9B zero-shot (>10× mayor) | 105/130 | 80,77% |

Con 0 errores de negación, 0 sustituciones de fármacos LASA y 0 alucinaciones de números o unidades.

Conformidad de cuantizaciones frente a PyTorch BF16:

| Formato | Tamaño | Conformidad | Latencia mediana (CPU, 8 hilos) |
|---|---|---|---|
| GGUF Q8_0 | 812 MB | 100,0% (80/80) | 687 ms |
| GGUF Q4_K_M | 535 MB | 98,75% | 480 ms |

Determinismo batch=1 vs batch=16: 64/64.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,5 GB de pesos más overhead de activaciones y KV cache; no se publica cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) con holgura amplia dado el tamaño de 752 M de parámetros.
- Despliegue en CPU: validado con GGUF Q8_0 y Q4_K_M mediante llama.cpp con 8 hilos (687 ms y 480 ms de mediana respectivamente).
- Opciones de despliegue: PyTorch (BF16), llama.cpp, `llama-server`, `llama-cpp-python` (con `n_probs=2` para el gating de confianza), GGUF en general; soporte `endpoints_compatible` en el Hub.
- Throughput: no disponible más allá de las latencias medianas en CPU indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-med-asr-postprocessor | 752 M | no disponible | Postprocesado ASR médico polaco con capas deterministas | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.5-9B (zero-shot) | ~9 B | no disponible | LLM generalista; 105/130 (80,77%) en el paquete de seguridad clínica | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | LLM generalista text-only, sin ajuste clínico | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros modelos específicos de postprocesado ASR médico en polaco.

## Limitaciones y advertencias

- El modelo es una herramienta de apoyo a la transcripción, no un producto sanitario; cada descripción clínica, diagnóstico, dosis y resultado requiere verificación médica antes de su validación en documentación clínica.
- Solo soporta polaco (`pl`); no se ha validado en otros idiomas.
- Depende de las capas deterministas `ClinicalDiffGuard` y del gating por confianza; su comportamiento fuera del pipeline descrito (por ejemplo, sin `n_probs=2` en llama.cpp) puede degradar la protección.
- Riesgo de alucinación mitigado por el diccionario de palabras verificadas y la verificación de números y unidades, pero no eliminado en su totalidad; la documentación reporta 0 alucinaciones en el paquete de seguridad de 130 elementos, no en producción general.
- La cuantización Q4_K_M reduce la conformidad al 98,75% frente a BF16, lo que implica pequeñas divergencias en el 1,25% restante.
- No se dispone de información sobre sesgos, longitud de contexto máxima ni composición del dataset de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el aviso de no ser producto sanitario debe respetarse en despliegues clínicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-med-asr-postprocessor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Script de guarda determinista: https://huggingface.co/medalion-tech/pl-med-asr-postprocessor/blob/main/guard.py
- Pipeline de postprocesado: https://huggingface.co/medalion-tech/pl-med-asr-postprocessor/blob/main/postprocessor.py
- Diccionario de formas polacas verificadas: https://huggingface.co/medalion-tech/pl-med-asr-postprocessor/blob/main/pl_verified_words.txt.gz
- Ejemplo visual (tema claro): https://huggingface.co/medalion-tech/pl-med-asr-postprocessor/resolve/main/assets/example_light.png
- Ejemplo visual (tema oscuro): https://huggingface.co/medalion-tech/pl-med-asr-postprocessor/resolve/main/assets/example_dark.png
