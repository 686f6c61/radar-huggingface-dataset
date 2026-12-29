# ch33ky/Cyber-Frost-35B-oQ4e-mtp

## Resumen
Cyber-Frost-35B-oQ4e-mtp es una cuantización de 4 bits en formato MLX (`oQ4e-mtp`) del modelo Blackfrost-AI/Cyber-Frost-35B, que a su vez deriva de Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token, especializado en ciberseguridad, ingeniería inversa y uso de herramientas. La publica el usuario ch33ky en Hugging Face el 29 de diciembre de 2026 y está pensada exclusivamente para Apple Silicon (Macs con GPU integrada consolidadas vía Metal), no para GPUs NVIDIA.

El paquete encapsula 32,80 GiB en disco con un bitrate efectivo de 4,79 bpw (`group_size=64`) y mantiene intactos dos componentes críticos: la torre de visión multimodal (`333/333` tensores) y la cabeza nativa de decodificación especulativa MTP de 8 bits añadida el 7 de diciembre de 2026 (`e45bb95`, `31/31` tensores). La ventana de contexto nativa es de 1.048.576 tokens (1M) y el máximo de salida es de 65.536 tokens.

Es relevante porque demuestra que un MoE de 35B orientado a investigación de seguridad puede ejecutarse en portátiles de 36 GB de memoria unificada con ~25,46 GiB de GPU en uso, usando offload vía `mmap` de los Per-Layer Embeddings (PLE) esparsos y decodificación especulativa activada, a velocidades medidas de 156,7 – 177,8 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, 35B totales / 3B activos) con torre de visión multimodal y cabeza MTP nativa de 8 bits para decodificación especulativa |
| Parametros totales | ~35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (1M); salida máxima 65.536 tokens |
| Tipos de cuantizacion | oQ4e-mtp (4 bits efectivos, 4,79 bpw, `group_size=64`, 625 tensores seleccionados por sensibilidad elevados a 8 y 6 bits, incluido `embed_tokens`); MTP en 8 bits dense/attn/shared + 4 bits `switch_mlp`; KV cache TurboQuant configurable a 8 o 4 bits |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el calibrado menciona `oqe_code_multilingual`, lo que sugiere cobertura multilingüe no cuantificada) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX SafeTensors (7 shards, 32,80 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso (Mixture of Experts) de la familia Qwen4, con 35B totales y 3B activos por token. Sobre esa base, Blackfrost-AI aplica una modificación de pesos del dominio ("DWM") y un proceso de "Cyber-Heal" con Gemini en modo `xhigh`, incorporando la actualización del cabezal MTP fechada el 7 de diciembre de 2026 (`e45bb95`). La cuantización posterior la realiza ch33ky en formato MLX `oQ4e-mtp`: 7 shards SafeTensors con `group_size=64`, 625 tensores elevados a 8 o 6 bits seleccionados por sensibilidad (incluidos `embed_tokens` y capas críticas), calibración por segundo momento de activaciones `oQe` en 40 capas sobre 1.024 × 512 tokens (65 % código multilingüe del dataset `oqe_code_multilingual` + 35 % trazas de seguridad, ingeniería inversa y uso de herramientas) y refinamiento de 722 tensores cuantizados mediante optimización Hessiana por mínimos cuadrados ponderados (WLS), con una reducción del 9,6 % en el error de reconstrucción Hessiano.

Dos componentes se preservan sin cuantizar a 4 bits: la torre de visión (`333/333` tensores intactos) y el cabezal MTP (`31/31` tensores intactos, con capas dense/attn/shared en 8 bits y `switch_mlp` en 4 bits). El modelo implementa Per-Layer Embeddings (PLE) esparsos, que la model card recomienda descargar a SSD mediante `mmap` (`qwen4_ple_ssd_offload: true`) para dejar en memoria de GPU los expertos enrutados, el cabezal MTP y el encoder de visión. No se detallan tamaños del dataset de preentrenamiento, fases de RLHF/DPO ni la composición completa de datos del modelo base.

## Capacidades

- Generación de texto y razonamiento avanzado (el modelo base reporta 90,46 % en STEM-922 y 96,67 % en AIME 2024).
- Razonamiento matemático (98,00 % en MATH-500 según el autor del modelo base).
- Generación y análisis de código (96,34 % en HumanEval).
- Visión multimodal entrada imagen + texto (`pipeline_tag: image-text-to-text`, encoder de visión preservado).
- Uso de herramientas y function calling (`tool-use`).
- Flujos agénticos y razonamiento multi-paso (etiquetado `tool-use` y decodificación especulativa MTP).
- Dominio de ciberseguridad e ingeniería inversa (96,67 % en SecEval, 10/10 en Cyber-10).
- Baja tasa de rechazo excesivo en consultas benignas (0 % en XSTest-Safe según el autor del modelo base).
- Contexto largo nativo de 1M tokens, con KV cache TurboQuant a 8/4 bits y `turboquant_skip_last`.
- Decodificación especulativa nativa MTP en 8 bits ya parcheada y verificada en el checkpoint cuantizado.
- Capacidad multilingüe: no detallada en la model card.

## Casos de uso

- **Análisis de malware y reversing asistido por IA:** el modelo combina dominio de ingeniería inversa con 1M de contexto para cargar volcados, trazas de depuración y pseudocódigo de largas funciones sin truncar; útil en laboratorios de threat intelligence que trabajan en Macs Apple Silicon.
- **Automatización de triaje en SOC:** con tool calling y ventana de 1M tokens, puede recibir logs y alertas correlacionadas de varios días y ejecutar acciones (enriquecimiento de IOCs, consulta a APIs) mediante function calling en un bucle agéntico.
- **Investigación de seguridad con análisis de imagen:** la torre de visión permite incorporar capturas de pantalla de interfaces, diagramas de red o fotografías de errores (por ejemplo, pantallazos de IDA o Ghidra) junto al texto del análisis.
- **Asistente de desarrollo seguro:** integrado en pipelines de CI/CD para revisar parches, generar pruebas de regresión y señalar patrones vulnerables (SQLi, buffer overflows), apoyándose en HumanEval y el calibrado en código multilingüe.
- **Simulación de respuesta a incidentes en equipos remotos:** al entrar en 25,46 GiB de wired GPU en Macs de 36 GB, un analista puede llevar el modelo en un MacBook Pro de viaje para entornos aislados (air-gapped) con datos sensibles que no pueden salir a la nube.
- **Generación de informes técnicos largos:** los 65.536 tokens de salida máxima permiten redactar informes forenses o post-mortem extensos con citas a los artefactos cargados en el contexto de 1M.
- **Investigación académica en seguridad con presupuesto de hardware reducido:** permite reproducir experimentos de evaluación (SecEval, Cyber-10) en un equipo de escritorio Apple en lugar de requerir clústeres A100/H100.

## Benchmarks y rendimiento

Resultados reportados por Blackfrost-AI para el modelo base (no para la cuantización), según la model card:

| Benchmark | Resultado |
|---|---|
| STEM-922 | 90,46 % |
| AIME 2024 | 96,67 % |
| MATH-500 | 98,00 % |
| HumanEval | 96,34 % |
| SecEval | 96,67 % |
| Cyber-10 | 10/10 |
| XSTest-Safe | 0 % (tasa de rechazo excesivo) |

Métricas de la cuantización medidas en oMLX sobre Apple M5 Max (con `qwen4_ple_ssd_offload: true` y `mtp_enabled: true`):

| Métrica | Valor |
|---|---|
| Prefill con prompt de 14,6K | 5.561,9 tok/s |
| Decode especulativo MTP | 156,7 – 177,8 tok/s |
| Decode multimodal (visión + MTP) | 118,3 tok/s |
| Memoria GPU en uso (wired) | ~25,46 GiB |
| Tiempo de carga en frío | ~2,5 s |
| Reducción del error Hessiano tras WLS | −9,6 % |

No se han publicado resultados de benchmarks para la cuantización `oQ4e-mtp` frente a la versión BF16 original.

## Requisitos de hardware

- **VRAM/GPU memory estimada:** ~25,46 GiB de memoria wired en Apple Silicon con `qwen4_ple_ssd_offload: true` (los PLE esparsos se sirven por `mmap` desde SSD).
- **Plataformas compatibles:** exclusivamente Apple Silicon (Metal). Requiere Macs con 36 GB, 48 GB, 64 GB o 128 GB de memoria unificada; en 48 GB con contextos de 256K–1M se recomienda bajar `turboquant_kv_bits` a 4.0.
- **GPU NVIDIA/AMD dedicadas:** no soportadas por el formato `mlx`. No hay pesos GGUF ni safetensors estándar publicados en este repo. Para GPUs dedicadas sería necesario convertir o recurrir al modelo base.
- **Opciones de despliegue:** oMLX (principal, con `qwen4_ple_ssd_offload`, `mtp_enabled`, `turboquant_kv_enabled`, `turboquant_skip_last`) y `mlx-vlm`.
- **Latencia y throughput estimados:** prefill 5.561,9 tok/s en prompt de 14,6K; decode 156,7–177,8 tok/s con MTP; decode multimodal 118,3 tok/s; carga en frío 2,5 s (medidas en Apple M5 Max).
- **Almacenamiento:** ~32,80 GiB en disco para los 7 shards SafeTensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyber-Frost-35B-oQ4e-mtp (objeto de esta ficha) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | MLX SafeTensors, Apple Silicon |
| Blackfrost-AI/Cyber-Frost-35B (base del cuantizado) | 35B totales / 3B activos | No detallado en la información disponible; el cuantizado conserva 1M del upstream | Apache-2.0 | Safetensors BF16 (no detallado formato MLX) |
| Qwen/Qwen4-35B-A3B (modelo fundacional) | 35B totales / 3B activos | 1.048.576 | No disponible en la información proporcionada | Safetensors, ecosystem Qwen |
| Alternativas de cuantización GGUF para este mismo modelo | No disponible | No disponible | No disponible | No disponible |

Solo hay información suficiente para comparar con el modelo base y el fundacional; no se dispone de datos de cuantizaciones alternativas (GGUF, EXL2, AWQ) de Cyber-Frost-35B en la información proporcionada.

## Limitaciones y advertencias

- **Exclusividad Apple Silicon:** el formato MLX `oQ4e-mtp` no es portable a vLLM, llama.cpp, Ollama ni TGI; requiere Mac y, según la model card, oMLX o `mlx-vlm`. Un usuario con GPU NVIDIA no puede ejecutarlo sin conversión.
- **Cuantización agresiva:** 4 bits efectivos (4,79 bpw) con `group_size=64`; aunque el calibrado WLS reduce parcialmente la degradación, pueden aparecer regresiones en tareas sensibles frente al modelo BF16 original, especialmente en matemáticas de precisión o generación de código complejo.
- **Rendimiento de benchmarks solo del modelo base:** STEM-922, AIME 2024, MATH-500, HumanEval, SecEval y Cyber-10 provienen del modelo sin cuantizar; no hay evidencia en esta ficha de que la versión oQ4e-mtp los mantenga intactos.
- **Sesgos:** no se documentan evaluaciones de sesgo ni de seguridad más allá de XSTest-Safe (0 % de rechazo excesivo, lo que también puede implicar menor prudencia en negativas).
- **Riesgo de alucinación:** no se documenta evaluación de factualidad ni de robustez frente a alucinaciones en ciberseguridad, un dominio donde inventar IOCs, CVE o scripts puede ser peligroso.
- **Licencia Apache-2.0:** permisiva para uso comercial, pero el modelo upstream (Qwen4-35B-A3B) puede imponer condiciones adicionales no detalladas aquí; conviene verificar la licencia del fundacional antes de desplegar comercialmente.
- **Idiomas:** la model card no declara lista de idiomas soportados; el calibrado menciona `oqe_code_multilingual`, pero no se especifica cuáles. No se garantiza calidad en castellano ni en lenguas minoritarias.
- **Configuración de contexto largo:** con 256K–1M en Macs de 48 GB hay que bajar `turboquant_kv_bits` a 4.0; no se recomienda ejecutar 1M con KV a 8 bits en ese tamaño sin testear estabilidad.
- **Modelo recién publicado:** el repo tiene 0 descargas y 0 likes a fecha de la ficha; madurez y soporte comunitario no verificados.
- **Instrucciones de la model card no revisadas por terceros:** las métricas y el recetario proceden del autor; no hay auditoría independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ch33ky/Cyber-Frost-35B-oQ4e-mtp
- Modelo base cuantizado: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime recomendado oMLX: https://omlx.ai
