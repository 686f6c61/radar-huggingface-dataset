# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic + Dual-Cyber Multilingual-Fix (MLX Splash, oQ3e-mtp) es un derivado de Qwen4-35B-A3B publicado por el usuario CreeJee. Se construye mediante un merge ortogonal en precision FP64 que combina el tronco Swift de UkisAI, la eliminacion de rechazos Heretic de OS-Software, dos ajustes finos de ciberseguridad (Cyber-Frost-35B y rezraf/Qwen4-35B-A3B-Cyber v3) y correcciones multilingues de Baguvics y LPFchan, sobre una cuantizacion oQ3e-mtp de 3 bits para Apple Silicon.

El modelo es un MoE con atencion hibrida: 150 modulos recurrentes `linear_attn` de tipo Gated DeltaNet congelados durante las ediciones de ciberseguridad, mas 40 modulos QSA. La model card indica contexto de hasta 1M tokens y trazas de razonamiento concisas mediante etiquetas think, con soporte vision (pipeline `image-text-to-text`).

Su relevancia practica es doble: por un lado, ofrece una variante "uncensored/abliterated" con capacidades de red-team, blue-team y AppSec (reglas YARA, analisis de vulnerabilidades) para investigacion autorizada; por otro, es un ejemplo de tecnica de merge: proyeccion ortogonal en subespacios FP64, congelacion selectiva de modulos recurrentes y verificacion byte a byte de los 16 `linear_attn.out_proj` frente a cambios de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet (`linear_attn`) + QSA, con expertos compartidos |
| Parametros totales | ~35B segun el nombre del modelo (no disponible el desglose exacto) |
| Parametros activos | ~3B segun el nombre del modelo (no disponible el desglose exacto) |
| Longitud de contexto | Hasta 1M tokens (recurrencia GDN; no disponible la ventana efectiva verificada) |
| Tipos de cuantizacion | 3 bits en expertos (`oQ3e-mtp`), `lm_head` en 8-bit/S8_K, pesos no expertos en BF16 |
| Idiomas soportados | No disponibles de forma explicita; incluye correcciones anti-leak para CJK y coreano |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~29.1 GiB en disco) |

## Arquitectura y entrenamiento

La arquitectura base es Qwen4 MoE con mezcla de modulos recurrentes Gated DeltaNet (`150` instancias de `linear_attn`) y `40` bloques QSA, mas expertos compartidos (`shared_expert`). El derivado aplica un merge en tres capas: eliminacion de rechazos Heretic (44 writers 2D en BF16, `L18..39`), ajustes de ciberseguridad sobre 160 matrices no recurrentes (`QSA` y `shared_expert`) extraidos por SVD de rango 32 de Cyber-Frost-35B y rezraf v3, y correcciones de fuga de idioma (`u_lang` proyectado sobre 50 writers no recurrentes). Los 150 modulos `linear_attn` se mantienen congelados frente a las ediciones de ciberseguridad; 16 de sus `out_proj` son byte-identicos al upstream Heretic+Baguvics.

La proteccion de subespacios usa proyeccion ortogonal en FP64 con residuo maximo `1.63e-16`. La model card reporta una ortogonalidad media entre Cyber-Frost y rezraf v3 de `0.007137` en coseno delta y una envolvente de norma rel_L2 mediana de `0.303%` en los 160 modulos de ciberseguridad combinados. No se detalla el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO); si se menciona Dr. GRPO y datos de coding/tool-use en el ajuste rezraf v3, y un ajuste GRPO anti-bucle (zero-loop) como ancla principal.

## Capacidades

- Generacion de texto conversacional y razonamiento con trazas breves (etiquetas think).
- Soporte de vision y entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Ciberseguridad ofensiva y defensiva: red-team, blue-team, purple-team, AppSec y generacion de reglas YARA.
- Razonamiento de codigo y uso de herramientas (tool-use) segun el ajuste rezraf v3 (Fable-5 Coding/Tool-Use).
- Capacidad de agente multi-paso y razonamiento iterativo, con mitigacion de bucles via GRPO.
- Multilingue con correcciones explicitas anti-leak para CJK y coreano.
- Respuestas sin negativa (abliterated/uncensored) orientadas a investigacion autorizada.

## Casos de uso

- Investigacion de vulnerabilidades autorizada: analisis de codigo y generacion de PoC en entornos controlados, aprovechando el ajuste de red-team y el comportamiento sin rechazos.
- Ingenieria de deteccion (blue-team): redaccion y depuracion de reglas YARA y firmas de deteccion; la rama rezraf reporta `83.0%` en SecBench EN (Q4) y `96.1%` en Rook-SecOps.
- Analisis de logs de seguridad: el ajuste SecLog-Bench (`36.1%`, `0` bucles) busca reducir bucles en tareas de parsing y clasificacion de registros.
- Automatizacion agentica de SecOps: pipelines con tool calling y contexto largo (hasta 1M tokens) para correlacionar alertas y trazas de multiples fuentes.
- Despliegue local en Mac de 16-24 GB: ejecucion en Apple Silicon con `qwen4_ple_ssd_offload` y ~17.1 GiB residentes para laboratorios de CTF o pruebas de seguridad locales.
- Evaluacion comparativa de merges: como referencia tecnica de proyeccion ortogonal y congelacion selectiva de `linear_attn` para experimentos de edicion de modelos.
- Asistencia multimodal de bajo coste en entornos investigadores: capturas de pantalla, diagramas o documentos tecnicos como entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo final en la informacion disponible. La model card cita metricas del ajuste rezraf v3 (no del merge completo):

| Benchmark | rezraf/Qwen4-35B-A3B-Cyber v3 | Notas |
|---|---|---|
| SecBench EN | 83.0% (Q4) / 78.0% (BF16) | Heredado del ajuste upstream |
| Rook-SecOps | 96.1% | Heredado del upstream |
| SecLog-Bench | 36.1% | Con `0` bucles reportados |
| MMLU / HumanEval / GSM8K | No disponible | No se reportan en la informacion |

## Requisitos de hardware

- VRAM/RAM: ~17.1 GiB residentes con `qwen4_ple_ssd_offload: true`; ~29.1 GiB en disco (7 shards).
- Destino declarado por el autor: Macs con 16-24 GB de memoria unificada (Apple Silicon).
- Backend: MLX (biblioteca `mlx`), variante `oMLX`/`Splash`.
- No apto para GPU NVIDIA via vLLM, TGI o llama.cpp sin conversion previa: el repositorio solo distribuye pesos MLX en 3 bits, y no se reporta soporte de esos backends.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Opciones alternativas del mismo autor en otros formatos: hubs GGUF (`Multilingual-Fix-GSQ-RCO-GGUF`, `Heretic-Cyber-GGUF`, entre otros), Strata y Basalt.

## Comparativa con modelos similares

| Modelo | Parametros (nombre) | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-oQ3e-mtp (este) | 35B-A3B | Hasta 1M (GDN) | Cyber + Heretic + multilingue | apache-2.0 | MLX safetensors, 3-bit |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B-A3B | No disponible | Eliminacion de rechazos | No disponible | No disponible en la informacion |
| rezraf/Qwen4-35B-A3B-Cyber | 35B-A3B | No disponible | Cyberseguridad + GRPO | No disponible | No disponible en la informacion |
| Blackfrost-AI/Cyber-Frost-35B | 35B-A3B | No disponible | Red-team / reversing | No disponible | No disponible en la informacion |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre 35B-A3B | No disponible | Correccion de fuga CJK | No disponible | No disponible en la informacion |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion; solo se dispone de metricas parciales del ajuste rezraf v3.

## Limitaciones y advertencias

- Contenido abliterated/uncensored: el modelo reduce rechazos explicitamente; puede producir contenido ofensivo, insecure o incorrecto. La model card restringe su uso a investigacion de seguridad autorizada y asume responsabilidad por parte del usuario.
- Riesgo de alucinacion: amplificado por la eliminacion de negativas y por la ausencia de benchmarks verificados del merge completo.
- Sesgos y fuga de idioma: aunque el merge incluye correcciones anti-leak CJK/coreano, no se aportan evaluaciones cuantitativas de idioma que validen el resultado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo agrega datos de ajuste cuya legalidad y terminos de los datos upstream no se detallan.
- Sin soporte GPU NVIDIA documentado: la distribucion es exclusivamente MLX y 3 bits en expertos, con posible perdida de calidad frente a BF16 (no cuantificada para el merge).
- El contexto de 1M tokens se cita de forma nominal; no hay medicion publicada de la degradacion a contexto extremo.
- No apto para usos activos ofensivos no autorizados; el aviso de la model card es explicito al respecto.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Hub unificado oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- GGUF Multilingual-Fix GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Multilingual-Fix Unsloth-UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF Heretic Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF Heretic-Cyber Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base Cyber rezraf: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base MLX oQ3e: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
