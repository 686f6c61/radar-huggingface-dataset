# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit es un checkpoint derivado por fusión (merge) de modelos, publicado por el usuario CreeJee, orientado a Apple Silicon mediante la librería MLX. Combina una arquitectura MoE Qwen4 de 35B de parámetros totales y 3B activos (según el identificador del modelo) con capas recurrentes Gated DeltaNet congeladas, un tronco de razonamiento conciso ("Swift"), reducción de rechazos ("Heretic"), especialización dual en ciberseguridad ofensiva y defensiva, y correcciones multilingües (especialmente coreano). Se distribuye cuantizado en 4 bits para expertos en formato `oQ4e-mtp` y con soporte de visión (`image-text-to-text`).

El modelo integra siete modelos base mediante proyecciones ortogonales en FP64, manteniendo congeladas las capas recurrentes Gated DeltaNet para preservar la recurrencia de contexto largo sin bucles, y protegiendo las direcciones de "abliteration" y las proyecciones multilingües con residuales de proyección del orden de 1.6e-16. La relevancia actual radica en que ofrece una alternativa local, ejecutable en hardware Apple, para tareas de seguridad (red-team, blue-team, AppSec, reglas YARA), con contexto declarado de 1M tokens y trazas de razonamiento más cortas.

El repositorio ocupa 60,7 GB con 7 shards safetensors, y el autor reporta un tamaño residente aproximado de 20,9 GiB con descarga de PLE a SSD. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Qwen4 (`qwen4_moe`) con capas recurrentes Gated DeltaNet (GDN) y módulos QSA y shared_expert; pipeline `image-text-to-text` (visión) |
| Parametros totales | 35B (según identificador del modelo; recuento de parámetros sin verificar) |
| Parametros activos | 3B (según identificador del modelo) |
| Longitud de contexto | 1M tokens (mencionado en la model card como recurrencia de contexto largo) |
| Tipos de cuantizacion | 4 bits para expertos (`oQ4e-mtp`); `lm_head` en 8 bits; parcheo en MLX de 8 bits sobre 176 módulos |
| Idiomas soportados | Multilingüe con corrección específica para coreano/CJK; lista de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, 7 shards, 3.260 claves, 35.342.160.506 bytes de payload) |

## Arquitectura y entrenamiento

El modelo es un merge de siete checkpoints: `ukisai/Swift-Qwen4-35B-A3B` (tronco de razonamiento conciso), `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (eliminación de rechazos mediante 44 "writers" 2D en BF16, capas L18 a L39), `Blackfrost-AI/Cyber-Frost-35B` (red-team, reversing, bug-hunting), `rezraf/Qwen4-35B-A3B-Cyber` v3 (blue-team, AppSec, YARA, GRPO anti-bucle), `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` (esqueleto cuantizado MLX), `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (corrección de fugas de contenido han/CJK).

La fusión emplea proyección ortogonal de subespacio en FP64 (`max_orth_res = 1.53e-16`), con escalas de mezcla diferenciadas: QSA 0,35, `shared_expert` 0,25, `linear_attn` 0,0 (congelado). Las 150 capas recurrentes `linear_attn` permanecen 100 % congeladas frente a las ediciones de ciberseguridad, con 16 `linear_attn.out_proj` protegidos byte a byte. El autor reporta una ortogonalidad media entre `Cyber-Frost` y `rezraf v3` de 0,007137 en coseno delta (más del 99,2 % de subespacios ortogonales) y un sobre de norma anti-bucle con `rel_L2` entre 0,091 % y 0,721 % en los 160 módulos duales de ciberseguridad. La fidelidad del parcheo MLX de 8 bits sobre 176 módulos tiene coseno de pesos mínimo 0,999885 y medio 0,999944.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, más allá de la mención a GRPO anti-bucle en el modelo base `rezraf`.

## Capacidades

- Generación de texto y razonamiento conciso con trazas de etiquetas think más cortas ("Swift").
- Especialización dual en ciberseguridad: red-team (reversing, bug-hunting, CTF) y blue-team (AppSec, detección, reglas YARA).
- Comportamiento "uncensored"/"abliterated" mediante reducción direccional de rechazos.
- Capacidad de visión: pipeline `image-text-to-text`.
- Soporte multilingüe con corrección anti-fuga para coreano y contenido han/CJK.
- Recurrencia de contexto largo (declarado hasta 1M tokens) con capas Gated DeltaNet congeladas y comportamiento anti-bucle.
- Soporte de tool calling y uso en agentes: mencionado en la model card como "Fable-5 Coding/Tool-Use" en el modelo base `rezraf`.
- Capacidades de codificación y matemáticas: no detalladas explícitamente en la información disponible.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede analizar código y binarios para identificar debilidades explotables, aprovechando su especialización red-team y su contexto de hasta 1M tokens para revisar repositorios completos.
- Generación de reglas YARA y detección defensiva: la componente blue-team/AppSec permite redactar firmas y reglas de detección a partir de muestras o descripciones de amenazas.
- Investigación de seguridad ofensiva en CTF y red-team: el comportamiento "uncensored" y la especialización en reversing facilitan la resolución de retos y la generación de exploits en entornos controlados.
- Análisis de logs y operaciones de seguridad (SecOps): el modelo base reporta resultados en SecLog-Bench y Rook-SecOps, útil para triaje de alertas y correlación de eventos.
- Asistencia de codificación con tool calling: puede integrarse en flujos de desarrollo para generación y revisión de código con llamadas a herramientas, aprovechando el entrenamiento en tool-use del modelo base.
- Procesamiento multimodal local en Apple Silicon: al soportar `image-text-to-text` y ejecutarse en MLX, permite tareas de análisis de imágenes y texto en equipos Mac sin depender de la nube.
- Investigación multilingüe con foco en coreano: la corrección anti-fuga CJK lo hace adecuado para aplicaciones que manejan contenido en coreano sin fugas de tokens han.

## Benchmarks y rendimiento

Los únicos datos de benchmarks disponibles provienen del modelo base `rezraf/Qwen4-35B-A3B-Cyber` v3 citado en la model card, no del checkpoint final:

| Benchmark | Resultado | Modelo de referencia |
|---|---|---|
| SecBench EN | 83,0 % (Q4) / 78,0 % (BF16) | rezraf/Qwen4-35B-A3B-Cyber v3 |
| Rook-SecOps | 96,1 % | rezraf/Qwen4-35B-A3B-Cyber v3 |
| SecLog-Bench | 36,1 % | rezraf/Qwen4-35B-A3B-Cyber v3 |
| Bucles (loops) | 0 | rezraf/Qwen4-35B-A3B-Cyber v3 |

No se han publicado resultados de benchmarks del checkpoint fusionado final en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor reporta aproximadamente 20,9 GiB residentes con descarga de PLE a SSD y unos 33,0 GiB en disco para los 7 shards; el repositorio completo ocupa 60,7 GB.
- Hardware objetivo: Apple Silicon (librería MLX); no se especifican GPU NVIDIA recomendadas.
- Cabe en equipos Apple con memoria unificada suficiente (del orden de 24-32 GB o más, según el uso de offload a SSD); no hay datos para GPU consumer NVIDIA.
- Opciones de despliegue: MLX (librería nativa del checkpoint, `oMLX v0.8.6rc2`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit | 35B totales / 3B activos | 1M tokens (declarado) | Ciberseguridad dual + uncensored + multilingüe, MLX 4-bit | Apache 2.0 | Hugging Face (676 descargas) |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | no disponible | Blue-team, AppSec, YARA, GRPO anti-bucle | no disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | no disponible | Red-team, reversing, bug-hunting | no disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | Razonamiento conciso + uncensored | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está deliberadamente "uncensored"/"abliterated": puede generar contenido ofensivo o peligroso y no debe exponerse sin filtros a usuarios finales no confiables.
- Uso restringido por el autor a investigación de seguridad autorizada, análisis de vulnerabilidades, CTF y laboratorios; el uso indebido queda bajo responsabilidad del usuario pese a la licencia Apache 2.0.
- Riesgo de alucinación inherente a modelos de lenguaje, no cuantificado en la información disponible.
- Los benchmarks reportados corresponden a modelos base, no al checkpoint fusionado; el rendimiento real del merge no está verificado.
- El recuento de parámetros (35B/3B) es no verificado según la propia plataforma.
- Limitaciones de idioma: la lista de idiomas soportados no está disponible; la corrección se centra en coreano/CJK.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin censura y la especialización ofensiva pueden incumplir políticas de proveedores o normativas según el contexto.
- Dependencia de MLX limita el despliegue fuera de hardware Apple; no hay soporte documentado para otros runtimes.
- La cuantización 4-bit de expertos puede degradar la precisión frente a BF16, aunque el autor reporta fidelidad de coseno de pesos superior a 0,9998.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit
- Base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Base: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Derivado relacionado: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
