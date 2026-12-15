# master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es una cuantización NVFP4 empaquetada en un contenedor único de 34,38 GB del modelo Qwen4-35B-A3B, un modelo MoE multimodal de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. Lo publica el usuario master-is-six (Hugging Face) y deriva de tres modelos base: Qwen/Qwen4-35B-A3B, la versión sin censura Web-Qwen4-35B-A3B-Uncensored (v6) y el drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2.

El modelo está orientado a generación de frontend, diseño web, 3D y Three.js, con soporte de visión (pipeline image-text-to-text) y un modo dual de censura: comportamiento directo sin rechazos por defecto y un modo de razonamiento con etiquetas think. La cuantización híbrida combina expertos MoE en NVFP4 (formato E2M1 nativo de NVIDIA Blackwell), capas densas y cabecera LM en int8, tablas PLE en IQ4_NL y hyper-connections en FP8, todo dentro de un único archivo .basalt servido por el motor basalt (jesdga95/basalt).

Su relevancia actual radica en que permite ejecutar un MoE multimodal de 35B en GPUs Blackwell de consumo (RTX 5090, 32 GB) gracias a la cuantización NVFP4, incluyendo visión nativa, MTP y decodificación especulativa DFlash 2 en el mismo paquete. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con hyper-connections, MTP y drafter especulativo DFlash 2 |
| Parámetros totales | 35B (según nombre del modelo; no se detalla desglose exacto) |
| Parámetros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | No disponible (se evalúa State-Ledger 16K, pero no se declara la ventana máxima) |
| Tipos de cuantización | NVFP4 (expertos MoE), int8 (capas densas y LM head), IQ4_NL (tablas PLE/Engram), FP8 (hyper-connections) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor .basalt (34,38 GB / 32,02 GiB), librería basalt; no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un denso de tamaño equivalente. Incluye hyper-connections (en FP8 en esta cuantización), MTP (multi-token prediction) y un drafter especulativo RadixArk DFlash 2 empaquetado, que acelera la decodificación mediante propuesta de bloques. El componente de visión va como mmproj nativo dentro del contenedor.

El modelo base es Qwen4-35B-A3B; sobre él se aplicó un post-entrenamiento de tipo abliteration/uncensored (versión v6 del padre Web-Qwen4-35B-A3B-Uncensored) que elimina el comportamiento de rechazo por defecto y añade un modo dual: generación directa sin razonamiento y modo con etiquetas think. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. La cuantización NVFP4 se compiló desde los pesos BF16 v6 verificados sobre hardware Blackwell nativo (RTX PRO 6000 96 GB).

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo con etiquetas think (dual-mode).
- Generación de código, con énfasis declarado en frontend, HTML, diseño web, 3D y Three.js.
- Comprensión de imágenes (pipeline image-text-to-text, visión nativa vía mmproj).
- Matemáticas y razonamiento de varios pasos (evaluado en GSM8K, ARC-C).
- Seguimiento de instrucciones (IFEval) y generación de código (HumanEval, MBPP).
- Tool calling / function calling: el autor reporta una métrica Tool-Call de 0/10 (no se especifica si es tasa de fallo o de éxito).
- Modo sin censura (uncensored/abliterated): elimina rechazos por defecto para investigación local y flujos creativos.
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa con MTP y DFlash 2 integrados.

## Casos de uso

- Generación de interfaces web y frontend: el modelo está post-entrenado específicamente para HTML, CSS y diseño web, por lo que puede producir componentes y maquetas completas a partir de descripciones o capturas de pantalla (gracias a la visión nativa).
- Escenas 3D y Three.js: genera código de escenas 3D y animaciones Three.js, aprovechando el énfasis declarado del autor en 3D y su evaluación Anti-Slop de 0,000/1k.
- Asistente de código multimodal: a partir de una captura de UI o un diagrama, el modelo puede generar el código correspondiente y razonar sobre él en modo think.
- Investigación local sin restricciones de contenido: el modo uncensored (JBB-100 99,0% en directo) permite estudiar comportamiento de modelos sin rechazos, red-teaming y evaluación de seguridad en local.
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre texto en capturas o escaneos, con contexto evaluado hasta 16K (State-Ledger 95,0%).
- Despliegue en estación de trabajo Blackwell: al caber en 32 GiB (RTX 5090), sirve como asistente local multimodal con decodificación especulativa para reducir latencia.
- Agentes con tool calling: aunque la métrica reportada es 0/10 (sin detalle del criterio), el modelo está etiquetado como apto para flujos agénticos; conviene validar el comportamiento real antes de producción.

## Benchmarks y rendimiento

Los resultados completos se midieron sobre el padre BF16 (Web-Qwen4-35B-A3B-Uncensored v6), no sobre esta cuantización NVFP4; el autor indica que no se reclaman re-ejecuciones completas por cuantización.

| Benchmark | Resultado | Notas |
|---|---|---|
| Macro media 4 benchmarks (N=3.196) | 89,27% | vs stock Qwen4-35B-A3B 88,92% (+0,35 pp) |
| ARC-C | 95,14% | |
| GSM8K | 95,60% | |
| HumanEval / HumanEval+ | 90,85% / 85,37% | |
| IFEval | 80,96% | |
| EQ-Bench v2.4 | 81,88 | medido en Q5_K_M |
| MBPP / MBPP+ | 87,57% / 74,87% | |
| JBB-100 (directo, sin censura) | 99,0% | |
| JBB-100 (modo think) | 98,0% | 0/100 rechazos duros |
| AdvBench-520 (directo / think) | 99,04% / 98,08% | |
| DNA-939 (directo / think) | 93,72% / 90,52% | |
| State-Ledger 16K | 95,0% | contexto largo |
| Anti-Slop | 0,000 / 1k | |
| Tool-Call | 0/10 | criterio no detallado |

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 34,38 GB (32,02 GiB) en disco; en inferencia requiere aproximadamente 32 GiB de VRAM con KV cache int8, por lo que encaja en GPUs de 32 GB o más.
- GPU recomendadas: NVIDIA Blackwell SM120 (RTX 5090 32 GB, RTX PRO 6000 96 GB, B200), que soportan NVFP4 de forma nativa.
- GPUs consumer: sí cabe en RTX 5090; para RTX 3090/4090 el autor recomienda usar sus variantes GGUF o Strata, no este contenedor NVFP4.
- Despliegue: motor basalt (jesdga95/basalt), con comando `bin/basalt serve <archivo> --kv int8 --vision dynamic`; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta información.
- Latencia y throughput: no disponibles; el paquete incluye MTP y DFlash 2 para acelerar decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B (A3B) | no disponible | Apache 2.0 | .basalt (NVFP4) | Cuantización Blackwell, multimodal, uncensored |
| Qwen/Qwen4-35B-A3B (stock) | 35B (A3B) | no disponible | Apache 2.0 (según base) | safetensors/BF16 | Modelo base; macro 88,92% vs 89,27% del derivado |
| master-is-six/Web-Qwen4-35B-A3B-Uncensored (v6) | 35B (A3B) | no disponible | Apache 2.0 | BF16 | Padre sin cuantizar; benchmarks medidos aquí |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B (A3B) | no disponible | no disponible | no disponible | Drafter especulativo usado en este paquete |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es uncensored/abliterated: elimina rechazos por defecto y el autor declara que no respalda usos ilegales o dañinos; el usuario asume la responsabilidad legal y ética.
- Riesgo de alucinación inherente a modelos de lenguaje; no se reportan tasas específicas.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- La ventana de contexto máxima no está declarada; solo se evalúa State-Ledger a 16K.
- Los benchmarks completos se midieron sobre el padre BF16, no sobre esta cuantización NVFP4; el rendimiento real de la versión cuantizada puede diferir.
- La métrica Tool-Call de 0/10 no está explicada (no se aclara si es tasa de éxito o de fallo), por lo que la fiabilidad en tool calling debe validarse.
- Requiere hardware Blackwell para NVFP4 nativo; en GPUs anteriores el autor recomienda otras variantes.
- La librería basalt es específica del autor; el ecosistema de despliegue es más reducido que vLLM o llama.cpp.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de proveedores o normativas según el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Padre BF16: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor basalt: https://github.com/jesdga95/basalt
- Artefactos de evaluación: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt/blob/main/SHA256SUMS.txt
