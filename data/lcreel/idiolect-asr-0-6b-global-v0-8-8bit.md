# lCREEl/idiolect-asr-0.6b-global-v0.8-8bit

## Resumen

Idiolect-ASR 0.6B Global v0.8 (MLX 8-bit) es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario lCREEl en Hugging Face. Se trata de un ajuste fino (SFT con warm-start de precisión) del modelo mlx-community/Qwen3-ASR-0.6B-bf16, orientado a su uso dentro del proyecto Idiolect, un harness de corrección y refinamiento de transcripciones para Apple Silicon. El modelo se distribuye cuantizado a 8 bits en formato MLX, con un tamaño de repositorio de aproximadamente 1,0 GB y un peso descrito por el autor de unos 960 MB.

El modelo está pensado para transcripción multilingüe con especial énfasis en coreano, inglés, japonés y chino, según las etiquetas de la model card. Su propuesta diferencial no es solo la transcripción base, sino la incorporación de un vocabulario personalizado (parámetro `vocab=`) y modos de post-procesado como `mode=clean` para refinar disfluencias y un sistema de rescate de términos (post-rescue) que intenta recuperar términos técnicos que el decodificador podría haber perdido.

La relevancia de esta versión radica en las mejoras declaradas frente a su predecesora v0.6-8bit en métricas de recuperación de términos y tasa de error de coincidencia (MER), así como en la eliminación de bucles de repetición en el decodificador. No obstante, se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con información técnica muy limitada más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3-ASR; el autor no detalla la arquitectura interna) |
| Parametros totales | no disponible (el nombre indica 0.6B, pero el recuento no está verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (`group_size=64`); el modelo base está en bf16 |
| Idiomas soportados | coreano, inglés, japonés y chino (según etiquetas de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que deriva de mlx-community/Qwen3-ASR-0.6B-bf16, un modelo de reconocimiento del habla de la familia Qwen3 en formato MLX, y que esta versión se ha obtenido mediante un ajuste fino supervisado (SFT) con warm-start de precisión, es decir, partiendo de los pesos del modelo base y aplicando un entrenamiento adicional orientado a las tareas del harness Idiolect. El resultado se distribuye cuantizado a 8 bits con `group_size=64`, lo que reduce el peso a unos 960 MB.

El entrenamiento parece centrado en tres frentes: la incorporación de vocabulario personalizado para mejorar la recuperación de términos (TermRecall), el refinamiento de disfluencias en modo `clean` y el rechazo de términos distractores inyectados artificialmente. La model card reporta mejoras medibles en estas áreas, pero no especifica el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias más allá del uso del harness de post-procesado Two-Tower v0.3 y del mecanismo de rescate de términos.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano, inglés, japonés y chino.
- Transcripción con vocabulario personalizado mediante el parámetro `vocab=`, orientado a recuperar términos técnicos o de dominio específico.
- Modo `clean` para el refinamiento de disfluencias en la transcripción.
- Rechazo de distractores: capacidad declarada de no inyectar términos técnicos aleatorios en habla no técnica (0/12 falsas inyecciones en la prueba reportada).
- Estabilidad del decodificador: eliminación de bucles de repetición en la prueba `pron_k0` (de 3 a 0).
- Integración con el harness Two-Tower v0.3 y el mecanismo post-rescue para la recuperación de términos.
- Ejecución en Apple Silicon mediante MLX y la librería mlx-audio.
- Soporte de tool calling, agentes, visión o audio más allá del ASR: no disponible.

## Casos de uso

- Transcripción de reuniones técnicas multilingües: el modelo puede transcribir audio en coreano, inglés, japonés o chino y, gracias al parámetro `vocab=`, mantener la grafía correcta de nombres de productos, APIs y términos de dominio que un ASR genérico deformaría.
- Subtitulado de contenido audiovisual: el modo `clean` permite generar subtítulos con disfluencias reducidas (MER de 27,20 % frente a 30,91 % en la versión anterior), lo que mejora la legibilidad sin necesidad de un post-procesado externo pesado.
- Dictado técnico en entornos de desarrollo: la capacidad de rechazo de distractores evita que el modelo inserte términos técnicos que no se han pronunciado, un problema habitual cuando se transcribe habla coloquial con un vocabulario cargado de jerga.
- Investigación en ASR personalizado: el harness Idiolect y el mecanismo post-rescue permiten experimentar con recuperación de términos y evaluar el impacto de distintas estrategias de rescate sobre la tasa de error.
- Prototipado en Apple Silicon: al estar cuantizado a 8 bits MLX con un peso de unos 960 MB, es adecuado para pruebas locales en portátiles Mac sin GPU dedicada, integrándose vía mlx-audio.
- Evaluación comparativa de harnesses de corrección: los benchmarks internos del autor (TermRecall, CopyRate, MER) sirven como referencia para comparar estrategias de post-procesado en pipelines de ASR.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor en la model card, comparando esta versión v0.8 con la v0.6-8bit sobre el benchmark Korean Voice + Harness (`real_self_v1`). No se aportan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

| Prueba | v0.6-8bit | v0.8-8bit | Variación |
|---|---|---|---|
| `vocab=` Oracle+2dist TermRecall | 71,0 % | 77,4 % | +6,4 pp |
| `vocab=` Oracle+2dist MER | 18,52 % | 16,98 % | -1,54 pp |
| Two-Tower v0.3 Zero-Shot CopyRate (Model-Only) | 77,8 % | 83,3 % | +5,5 pp |
| Two-Tower v0.3 Zero-Shot MER (Model-Only) | 30,43 % | 28,60 % | -1,83 pp |
| Two-Tower v0.3 + Post-Rescue Full Stack | 17/31 (54,8 %) | 18/31 (58,1 %, 100 % hint recovery) | +3,3 pp |
| Two-Tower v0.3 + Post-Rescue MER | 25,10 % | 23,27 % | -1,83 pp |
| `mode=clean` Disfluency MER | 30,91 % | 27,20 % | -3,71 pp |
| Distractor Rejection MER | 43,13 % | 37,57 % | -5,56 pp |
| Distractor Rejection False Injection | no disponible | 0/12 | no disponible |
| Decoder Stability `pron_k0` Repetition loops | 3 | 0 | -3 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El autor indica un peso de aproximadamente 960 MB para la versión MLX 8-bit, lo que sugiere un consumo de memoria en el entorno de 1 GB para los pesos, sin contar overhead de runtime.
- GPU recomendadas: el modelo está diseñado para Apple Silicon (MLX), por lo que el hardware objetivo son los chips Apple M1/M2/M3/M4. No se documenta soporte para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: sí, en el ecosistema Apple Silicon; no se indica compatibilidad con RTX 4090 u otras GPU de consumo x86.
- Opciones de despliegue: mlx-audio (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Idiolect-ASR 0.6B Global v0.8 8-bit | no disponible (nombre sugiere 0.6B) | no disponible | coreano, inglés, japonés, chino | no disponible | safetensors (MLX 8-bit) |
| mlx-community/Qwen3-ASR-0.6B-bf16 (base) | no disponible | no disponible | no disponible | no disponible | safetensors (bf16) |
| Whisper large-v3 | no disponible en la información proporcionada | no disponible | multilingüe | no disponible en la información proporcionada | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoría. La comparación más directa es con su modelo base Qwen3-ASR-0.6B-bf16, del que se diferencia por el ajuste fino, la cuantización a 8 bits y las mejoras reportadas en el harness Idiolect.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican los términos de uso comercial, por lo que su adopción en producción requiere contactar con el autor o asumir el riesgo legal.
- Modelo de nicho con cero descargas y cero likes: no hay evidencia de uso en producción ni validación independiente de los resultados reportados.
- Los benchmarks son internos del autor y se basan en un conjunto propio (`real_self_v1`, Korean Voice + Harness), no en benchmarks estándar de ASR como LibriSpeech o Common Voice, lo que limita la comparabilidad.
- Idiomas limitados a coreano, inglés, japonés y chino; no se documenta soporte para español ni otras lenguas.
- Dependencia del ecosistema MLX y Apple Silicon: no es desplegable en infraestructura x86 con GPU NVIDIA sin conversión adicional, que no está documentada.
- Riesgo de alucinación y de inyección de términos: aunque el autor reporta 0/12 falsas inyecciones en su prueba, se trata de una muestra muy pequeña y no garantiza comportamiento robusto en dominios no evaluados.
- Sin información sobre sesgos, datos de entrenamiento ni composición del dataset, lo que impide evaluar riesgos de sesgo lingüístico o cultural.
- El recuento de parámetros no está verificado y el tamaño real del modelo no debe inferirse del nombre ni del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lCREEl/idiolect-asr-0.6b-global-v0.8-8bit
- Modelo base: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-bf16
- Repositorio del proyecto Idiolect: https://github.com/CREE1116/idiolect
