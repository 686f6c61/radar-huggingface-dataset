# KRAFTON/Raon-1-mini-mlx

## Resumen

Raon-1 mini es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado desde cero por KRAFTON AI, el brazo de inteligencia artificial de la editora surcoreana de videojuegos KRAFTON. Con 28.800 millones de parámetros totales y solo 4.300 millones activos por token, está diseñado para destacar en conversación multi-turno en coreano y en tareas agénticas, manteniendo un coste de inferencia propio de un modelo mucho más pequeño.

La variante aquí descrita, `KRAFTON/Raon-1-mini-mlx`, es la conversión de los pesos originales al formato MLX para Apple Silicon, cuantizada a NVFP4. El modelo base emplea una arquitectura híbrida de 25 capas que combina 18 capas de Raon Delta Attention (atención lineal con estado de tamaño fijo) y 7 capas de Gated MLA con caché KV, lo que permite soportar de forma nativa hasta 262.144 tokens de contexto con un consumo de memoria muy reducido.

Su relevancia actual radica en tres factores: una licencia Apache 2.0 plenamente permisiva para uso comercial, un modo de razonamiento con seis niveles de esfuerzo configurables por petición, y la posibilidad de ejecutar la ventana completa de 256K tokens en tan solo 20 GiB de VRAM gracias a la cuantización NVFP4. Todo ello lo posiciona como una alternativa eficiente a modelos MoE de tamaño similar en despliegues con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (18 capas Raon Delta Attention + 7 capas Gated MLA), 25 capas |
| Parametros totales | 28,8 B (28.783.240.418 según safetensors) |
| Parametros activos | 4,3 B (6 de 128 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | NVFP4 (esta variante MLX); el modelo base ofrece MXFP8 y NVFP4 |
| Idiomas soportados | Coreano, inglés, japonés, chino, español, francés y tailandés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización NVFP4 |

Otros parámetros técnicos del modelo base: tamaño oculto de 2.560, 40 cabezas de atención (dimensión 128 en RDA; 192 QK / 128 V en Gated MLA), rango LoRA de query/KV de 576/512 en Gated MLA, tamaño intermedio de experto de 1.088, FFN densa de 12.032 en la primera capa, función de activación SiTU-GLU, conexiones residuales Raon-mHC con 4 flujos, vocabulario de 259.840 tokens, LM head no atada y codificación posicional NoPE (sin codificación posicional explícita).

## Arquitectura y entrenamiento

Raon-1 mini es un transformer MoE disperso entrenado desde cero por KRAFTON AI. La innovación principal reside en la capa Raon Delta Attention (RDA), que desacopla las compuertas de borrado y escritura de Kimi Delta Attention (KDA) para mejorar el rendimiento en contextos largos. Además, incorpora Raon-mHC, una versión optimizada de las manifold-constrained hyper-connections de DeepSeek que reduce el coste computacional y acelera el entrenamiento. El layout híbrido reserva solo 7 de las 25 capas a atención completa con caché KV (unos 8 KiB por token en BF16), mientras que las 18 restantes mantienen un estado de tamaño fijo, lo que explica la eficiencia de memoria en contextos de 256K.

El enrutamiento MoE activa 6 de 128 expertos más uno compartido por token, con un tamaño intermedio de experto de 1.088. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está disponible en los materiales consultados. Sí se documenta el soporte de decodificación especulativa mediante un modelo borrador DFlash2, que acelera la generación. El modelo se distribuye con acceso bajo solicitud (gated) en Hugging Face, aunque la licencia declarada es Apache 2.0.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento integrado y seis niveles de esfuerzo configurables por petición: `none`, `low`, `medium`, `high`, `xhigh` y `max`.
- Razonamiento matemático y científico de alto nivel, con resultados destacados en AIME 2026, HMMT Feb 2026 y GPQA Diamond.
- Conversación multi-turno: lidera la comparativa mostrada frente a modelos MoE similares en MultiChallenge (64,9).
- Búsqueda y recuperación agéntica: 55,9 en BrowseComp Plus según la model card.
- Tool calling / function calling para flujos agénticos, con soporte declarado para Hermes Agent, Pi y OpenCode.
- Ejecución de tareas de ingeniería de software (SWE-Verified) y tareas económicas/profesionales (GDPVal).
- Capacidades multilingües entrenadas en siete idiomas, con especial énfasis en coreano e inglés.
- Contexto largo nativo de 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificación especulativa mediante modelo borrador DFlash2.
- Inferencia eficiente en memoria: NVFP4 permite contexto completo de 256K en 20 GiB de VRAM.

## Casos de uso

- Atención al cliente en coreano: el modelo fue entrenado específicamente para conversación multi-turno en coreano y obtiene 64,9 en MultiChallenge, por lo que puede gestionar diálogos prolongados con historial extenso sin perder el hilo gracias a su ventana de 256K tokens.
- Asistentes agénticos con herramientas: al soportar tool calling y estar validado con Hermes Agent, Pi y OpenCode, puede integrarse en pipelines que requieran llamadas a APIs, consultas a bases de datos o ejecución de comandos en varios pasos.
- Análisis de documentos largos: con 262.144 tokens de contexto nativo y solo 8 KiB por token de caché KV en BF16, es viable procesar contratos, informes o bases de código completas en una sola pasada.
- Razonamiento matemático y científico asistido: los seis niveles de esfuerzo permiten ajustar el coste computacional según la dificultad; para problemas de competición se seleccionaría `max`, y para consultas rutinarias `none` o `low`.
- Investigación web automatizada: su rendimiento en BrowseComp Plus (55,9) lo hace adecuado para agentes que navegan, extraen y sintetizan información de múltiples fuentes.
- Desarrollo de software asistido: con resultados en SWE-Verified y soporte de tool calling, puede integrarse en entornos de CI/CD para revisión de código, generación de parches o resolución de issues.
- Despliegue local en Apple Silicon: la variante MLX con NVFP4 está pensada para ejecutarse en equipos Mac con memoria unificada, permitiendo prototipado y demos sin infraestructura GPU dedicada.
- Evaluación de modelos multilingües: al cubrir siete idiomas, sirve como base para experimentos de transferencia entre lenguas, especialmente coreano-inglés.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (no específicos de la variante MLX):

| Benchmark | Raon-1 mini |
|---|---|
| AIME 2026 | 96,7 |
| HMMT Feb 2026 | 87,1 |
| GPQA Diamond | 86,0 |
| MultiChallenge | 64,9 |
| BrowseComp Plus | 55,9 |

La model card menciona comparaciones frente a Qwen3.6 35B-A3B, Gemma 4 26B-A4B, Flint (40B-A2.5B) e Inkling 2 Mini en los gráficos de highlights (AA-Omniscience, GPQA Diamond, IFBench, MultiChallenge, BrowseComp Plus, SWE-Verified, GDPVal y un benchmark interno de chat en coreano), pero los valores numéricos de esos competidores no están disponibles en el texto consultado. No se han publicado en la información disponible resultados desglosados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: la cuantización NVFP4 permite inferencia con contexto completo de 256K en 20 GiB de VRAM según la model card; el repo MLX ocupa 18,7 GB en disco.
- GPU recomendadas: no se especifican modelos concretos en la documentación; por el perfil de memoria, encajan GPUs con 24 GiB o más (RTX 4090, L40S, A100 40GB) y, en el ecosistema Apple, equipos con memoria unificada de 24 GB o superior.
- Cabe en GPU de consumo: sí, en GPUs con al menos 24 GiB para NVFP4 con contexto largo; con contextos reducidos el margen aumenta.
- Opciones de despliegue: esta variante usa MLX (Apple Silicon). Para el modelo base, la model card no detalla backends concretos más allá del soporte de decodificación especulativa con DFlash2; vLLM, llama.cpp o TGI no se mencionan explícitamente.
- Latencia y throughput: no disponibles. La decodificación especulativa con DFlash2 está orientada a reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Raon-1 mini | 28,8 B | 4,3 B | 262.144 | Apache 2.0 | MoE híbrida con RDA; acceso bajo solicitud |
| Qwen3.6 35B-A3B | 35 B | 3 B | no disponible | no disponible | Citado como referencia en la model card |
| Gemma 4 26B-A4B | 26 B | 4 B | no disponible | no disponible | Citado como referencia en la model card |
| Flint | 40 B | 2,5 B | no disponible | no disponible | Citado como referencia en la model card |
| Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible | Citado como referencia en la model card |

Los datos de los competidores provienen únicamente de los gráficos de highlights de la model card; sus especificaciones completas y resultados numéricos no están disponibles en la información consultada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está sujeto a un formulario de solicitud (gated) con datos personales y de uso previsto, lo que añade fricción frente a modelos de descarga libre.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o alineación en la información disponible; al estar entrenado con especial énfasis en coreano, el comportamiento en otros idiomas puede ser menos robusto.
- Alucinación: no se publican tasas de alucinación ni resultados en benchmarks de veracidad más allá de AA-Omniscience (sin valores numéricos en el texto); en tareas agénticas conviene validar las salidas.
- Cobertura de idiomas: aunque se entrenó en siete idiomas, la model card solo destaca rendimiento fuerte en coreano y "sólido" en inglés; el español no tiene evaluación publicada.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso gated y los términos del formulario deben revisarse antes de un despliegue en producción.
- Formato: esta variante está atada a MLX y NVFP4; para GPUs NVIDIA u otros backends habría que usar el modelo base en MXFP8 o NVFP4.
- Contexto largo: aunque soporta 256K tokens, no se publican resultados específicos de recuperación en contextos extremos más allá de las métricas citadas.
- Datos de entrenamiento: no se detalla el volumen de tokens, la composición del corpus ni las fases de alineación, lo que dificulta evaluar riesgos de contaminación o sesgo.

## Enlaces

- Modelo en Hugging Face (variante MLX): https://huggingface.co/KRAFTON/Raon-1-mini-mlx
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Organización KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- Página corporativa de KRAFTON AI: https://krafton.ai/en/
- Playground de Raon-1 mini: https://raon-console.krafton.ai/playground/guest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Cuenta de X de KRAFTON AI: https://x.com/Krafton_AI
- Comunidad en Discord: https://discord.gg/sDG7mmZPnc
- Web de KRAFTON: https://www.krafton.com/en/
- Wikipedia (Krafton): https://en.wikipedia.org/wiki/Krafton
