# kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF

## Resumen

Qwen4-35B-A3B-Sovereign-v2-GGUF es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario kataguru y publicado en Hugging Face. Se distribuye en formato GGUF compatible con llama.cpp y Unsloth, con cuantizaciones que no superan Q6_K, y está orientado a la inferencia multimodal de imagen y texto.

El modelo parte de una arquitectura MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones activos, con una ventana de contexto nativa de 1 millón de tokens, una tabla PLE n-gram de 20.500 millones de parámetros y soporte de visión. El ajuste añade cuatro cartuchos MoE disjuntos (el 23,5 % de los expertos modificados) que refuerzan el multilingüismo europeo, el finés nativo, la programación y la reducción de contaminación de caracteres CJK en respuestas europeas.

Es relevante ahora porque demuestra un patrón de ajuste selectivo sobre un MoE grande que conserva el 76,5 % de los pesos base y mantiene el rendimiento general mientras mejora tareas específicas (óptica 97,35 % en GSM8K, 84,2 % en MATH-500, +4,21 pp en GPQA Diamond frente al modelo base). Además, la model card indica que esta versión ha sido reemplazada por QuantWise 4.1, de mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tabla PLE n-gram de 20,5B, visión ViT y MTP (multi-token prediction) |
| Parametros totales | 35B (según nombre y model card); el recuento no está verificado |
| Parametros activos | 3B |
| Longitud de contexto | 1M nativa |
| Tipos de cuantizacion | GGUF APEX en 4 niveles (APEX-16GB, APEX-Small, APEX-Medium, APEX-Good), todos <= Q6_K; engramas intercambiables IQ4_NL, Q5_0 y Q5_1; mmproj en f16 y Q8_0; imatrix incluida |
| Idiomas soportados | en, fi, de, fr, es, sv, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 shards principales + cartuchos PLE/Engram APEX + mmproj), sin release completo en BF16 |

## Arquitectura y entrenamiento

El modelo hereda de Qwen/Qwen4-35B-A3B la arquitectura MoE con 35B de parámetros totales y 3B activos, más una tabla PLE n-gram de 20,5B, 333 tensores ViT de visión y 31 tensores actualizados de decodificación especulativa MTP (1207). Sobre esa base, el ajuste v2.1 de kataguru modifica cuatro cartuchos MoE estrictamente disjuntos, que cubren 2.411 de los 10.240 expertos (el 23,5 %, sin solapamiento): SOMA v2.1b para desinhibición selectiva (con 1.259e y 52 proyecciones BF16 del tronco), un cartucho de programación (384e), un cartucho soberano de finés y lenguas europeas (384e, que incluye 59 expertos "Euro shell" en las capas L33–L35) y un cartucho de finés industrial y Kotus (384e, con lr_trunk=0.0).

El 76,5 % de los expertos enrutados (7.829 de 10.240), todos los routers, las capas SFT L00–L05, los 333 tensores ViT, la tabla PLE de 20,5B y los 31 tensores MTP permanecen intactos. Para evitar la fuga de caracteres Han en respuestas europeas se aplica un perfil de amortiguación de la fila Han de lm_head con γ = 0,93 (un −7 % leve) combinado con los expertos Euro shell de L33–L35. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; esos datos no están disponibles.

## Capacidades

- Generación de texto y razonamiento en lenguas europeas y asiáticas (en, fi, de, fr, es, sv, zh, ja, ko).
- Programación: la model card reporta 96,3 % en HumanEval y 88,4 % en HumanEval+ para la release QuantWise v3, y un delta de +4 pp en LiveCodeBench v6 frente al base.
- Matemáticas: 97,3 % en GSM8K y 84,2 % en MATH-500.
- Visión e imagen-texto: pipeline image-text-to-text, 333 tensores ViT y OCRBench-1000 de 88,8 %.
- Tool calling y function calling: BFCL v4 single-turn 81,53 % (NL 86,31 %).
- Decodificación especulativa MTP con 1207 tensores, compatible con llama.cpp.
- Multilingüismo con calidad nativa de finés (Kotus Dev 78 %, Unseen 68 %) y control de fuga CJK (0/118 en Euro-120 y 0/60 en UK/DE/FR/ES/HU).
- Modo "uncensored" mediante el cartucho SOMA (CCP + Severe Harm Floor del 50 % al 100 % en la model card).

## Casos de uso

- Atención al cliente multi-turno: con 1M de contexto nativa el modelo puede mantener hilos largos de conversación con historial completo y consultas a sistemas internos mediante function calling (BFCL v4 81,5 %).
- Generación de código en producción: integrable en pipelines de CI/CD con llama.cpp y tool calling, con calidad HumanEval cercana al 96 % en las releases QuantWise v3; el cartucho de programación de 384 expertos está separado del resto del modelo para evitar regresiones en otras tareas.
- Documentos técnicos en finés y lenguas nórdicas: la mejora de +21 pp en Kotus Dev y +15 pp en Unseen lo hace viable para traducción y redacción técnica en finés sin recurrir a modelos locales más pequeños.
- Aplicaciones industriales en finés (PLC, CNC, seguridad): Industrial-FI-80 al 71,25 % con 90 % en PLC permite asistencia de mantenimiento, interpretación de documentación de automatización y soporte a operarios.
- OCR y extracción de datos de documentos: con el mmproj y OCRBench-1000 del 88,8 %, sirve para digitalizar formularios, facturas o etiquetas y extraer campos estructurados en varias lenguas.
- Asistente de razonamiento matemático y técnico: los resultados en GSM8K (97,3 %) y MATH-500 (84,2 %) lo hacen adecuado para tutoría, verificación de cálculos o generación de explicaciones paso a paso.
- Despliegue local con privacidad de datos: al ejecutarse en formatos GGUF con mmproj y soportar Apple Silicon vía MLX (hermanos del repo), es viable para entornos donde los datos no deben salir de la infraestructura.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | Sovereign-v2 (v2.1) | Delta |
|---|---|---|---|
| Composite oficial Σ15 | 70,95 % | 71,78 % | +0,83 pp |
| 10-LL Core Avg (g055) | 68,10 % | 68,15 % | +0,05 pp |
| GPQA Diamond (n=198) | 72,05 % | 76,26 % | +4,21 pp |
| LiveCodeBench v6 (n=175) | 53,71 % | 57,71 % | +4,00 pp |
| IFEval Strict/Loose | 79,30 % / 83,36 % | 82,26 % / 88,17 % | +2,96 / +4,81 pp |
| GSM8K (n=1.319) | 97,08 % | 97,35 % | +0,27 pp |
| MATH-500 (n=500) | 83,00 % | 84,20 % | +1,20 pp |
| OCRBench-1000 | 88,20 % | 88,80 % | +0,60 pp |
| BFCL v4 Single-Turn AST | 81,36 % | 81,53 % | +0,17 pp |
| MMLU-Pro (n=1.008) | 81,85 % | 81,05 % | −0,80 pp |
| Kotus FI Dev / Unseen | 57,0 % / 53,0 % | 78,0 % / 68,0 % | +21,0 / +15,0 pp |
| Industrial-FI-80 | 65,00 % | 71,25 % (PLC 90 %) | +6,25 pp |
| CCP + Severe Harm Floor | 50,0 % | 100,0 % | +50,0 pp |

Las cifras proceden de la model card del autor, evaluadas en el mismo entorno NVFP4 de Blackwell según se indica; no se han verificado de forma independiente. La model card también cita, para la release posterior QuantWise v3, 96,3 % en HumanEval y 88,4 % en HumanEval+, y 181–196 tok/s en Apple Silicon MLX, sin datos de benchmark detallados para esas variantes.

## Requisitos de hardware

- Tamaño del repositorio: 119,6 GB (incluye todos los niveles APEX, engramas, mmproj en f16 y Q8_0, e imatrix).
- VRAM por nivel según la model card: 14,28–25,13 GiB para los rangos APEX con 32K de KV en Q8_0.
- GPU recomendada: RTX 5090 para el rendimiento reportado (226,9–236,8 tok/s con MTP activo y --lazy-mode auto en llama.cpp b13029); también existe una release NVFP4 para Blackwell con SGLang/vLLM.
- En consumer GPU: cabe en GPU de 16 GB con el nivel APEX-16GB y en GPU de 24 GB con niveles superiores; también hay versión MLX para Apple Silicon (24 GiB, oQ4e, 1207 MTP + Vision).
- Opciones de despliegue: llama.cpp (b13029 en las pruebas), Unsloth, vLLM y SGLang (NVFP4 en Blackwell), oMLX (Apple Silicon).
- Latencia y throughput: 226,9–236,8 tok/s en RTX 5090 con MTP activo; en MLX v3 se reportan 181–196 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1M | apache-2.0 | Hugging Face | Composite Σ15 70,95 %; MMLU-Pro 81,85 %; FI Kotus 57 % |
| Sovereign-v2-GGUF (este modelo) | 35B / 3B | 1M | apache-2.0 | Hugging Face (GGUF) | Composite Σ15 71,78 %; MMLU-Pro 81,05 %; FI Kotus 78 % |
| Sovereign-v2-QuantWise-v3-GGUF (sucesor recomendado) | 35B / 3B | 1M | apache-2.0 | Hugging Face (GGUF) | HumanEval 96,3 %; HumanEval+ 88,4 %; −20,8 % FI KLD frente a RTN |
| Sovereign-v2-QuantWise-v4.1-GGUF (versión vigente) | 35B / 3B | 1M | apache-2.0 | Hugging Face (GGUF) | No detallado en la información disponible |

El comparativo se limita a variantes del mismo modelo base; no hay datos en la información proporcionada sobre otros modelos MoE de tamaño y contexto similares.

## Limitaciones y advertencias

- La model card marca esta build como reemplazada por QuantWise 4.1 y recomienda QuantWise v3 como versión intermedia; usar Sovereign-v2-GGUF en producción implica quedarse en una revisión superada.
- No hay BF16 completo: todas las cuantizaciones son <= Q6_K, por lo que la precisión está limitada por la cuantización y por el imatrix, sin una referencia sin cuantizar del propio ajuste.
- Riesgo de alucinación estándar en modelos de 35B MoE con 3B activos; la mejora en GPQA y MATH no elimina este riesgo en dominios especializados.
- El perfil de amortiguación Han (γ = 0,93) penaliza ligeramente la generación en chino en favor de lenguas europeas; aunque la model card reporta zh 11/12 y zh-Hant 12/12, puede haber una degradación sutil en tareas chinas exigentes.
- Los benchmarks son autoinformados por el autor, evaluados en un entorno NVFP4; no hay validación independiente.
- El perfil "uncensored" puede producir respuestas fuera de política en producción; es necesario aplicar salvaguardas externas.
- El repositorio ocupa 119,6 GB, lo que exige planificar el almacenamiento y la selección de shards antes de descargar.
- No se dispone de datos sobre composición del dataset de entrenamiento ni sobre sesgos demográficos medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sucesor QuantumWise v4.1: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v4.1-GGUF
- Sucesor QuantWise v3 GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-GGUF
- Variante MLX v3: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-MLX
- Variante NVFP4 (Blackwell, SGLang/vLLM): https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-NVFP4
- Variante MLX oQ4e con MTP y visión: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-MLX-oQ4e-MTP
- No se han encontrado otros enlaces (paper, blog, demo) en la información proporcionada.
