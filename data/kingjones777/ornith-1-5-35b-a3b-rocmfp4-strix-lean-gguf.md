# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF es una cuantización de 4 bits del modelo multimodal ornith-ai/Ornith-1.5-35B-A3B, publicada por el usuario kingjones777 en Hugging Face. Se trata de un modelo de arquitectura MoE (35.505.251.456 parámetros totales, con sufijo A3B que indica unos 3.000 millones de parámetros activos) con capacidad image-text-to-text, es decir, acepta imágenes y texto como entrada. La cuantización emplea el formato propietario ROCmFP4, desarrollado mediante el fork ROCmFPX de llama.cpp, que añade tipos de tensor FP4/FP8 nativos para GPU AMD.

La relevancia de esta ficha radica en que el autor ha empaquetado dos variantes GGUF optimizadas específicamente para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, 128 GB de memoria unificada), con especial atención a la decodificación especulativa mediante MTP (multi-token prediction) y a la protección del output head en Q6_K. Los ficheros ocupan 19,19 GB y 20,74 GB respectivamente, más un mmproj BF16 de 0,9 GB para la parte visual.

El modelo está etiquetado como apache-2.0 y es un derivado cuantizado del modelo base; su utilidad principal es la inferencia local en hardware AMD con ROCm, con velocidad medida de hasta 96,4 tok/s en generación de código y 1773,7 tok/s en procesamiento de prompt en una máquina Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con attention recurrente y head de draft MTP integrada; multimodal image-text-to-text |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B, sin confirmación oficial en la model card) |
| Longitud de contexto | no disponible (la línea de ejemplo de Super ROC usa --context 32768) |
| Tipos de cuantizacion | ROCmFP4 (4,25–4,5 bits/peso), Q5_K, Q6_K, Q8_0, BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ftype 106 Q4_0_ROCMFP4_STRIX_LEAN y LEAN-v1); mmproj BF16 para visión |

## Arquitectura y entrenamiento

La model card no documenta el proceso de entrenamiento del modelo base (datos, número de tokens, composición del dataset, RLHF/DPO), por lo que toda esa información queda como no disponible. La arquitectura descrita por los metadatos de cuantización es un MoE con capas recurrentes (los ficheros mencionan pesos recurrentes, "recurrent layers", y parámetros ssm_alpha y ssm_beta, lo que sugiere componentes de tipo SSM en la arquitectura), routers mantenidos en FP32, expertos compartidos ("shared experts") y un head de draft MTP embebido para decodificación especulativa. El pipeline es image-text-to-text, con un fichero mmproj BF16 separado que aporta la proyección multimodal.

La innovación técnica de esta ficha reside en la cuantización, no en el entrenamiento. El autor usa el fork ROCmFPX de llama.cpp (que añade tipos de tensor FP4/FP8 nativos para AMD) y una receta llamada LEAN con protección qwen35moe-v1: output.weight y token_embd.weight a Q6_K, diez pesos concretos de blk.40 a Q8_0, eh_proj y ssm_alpha/ssm_beta a Q8_0. La variante v1 (2026-10-25) corrige un problema de la primera que impedía que el bloque MTP embebido redactase con Super ROC; con v1, la decodificación especulativa funciona a profundidad 2 y las mediciones reportan 933/1176 tokens draft aceptados, 7/7 llamadas a herramienta correctas en modo required y auto, perplejidad 10,2407 en un corpus de 96 chunks a contexto 512 (1,01727 veces el fichero UD-Q4_K_XL de Unsloth) y KL de 0,08350 con 85,83 % de acuerdo top-1 frente a referencia Q8_0.

## Capacidades

- Generación de texto y conversación multi-turno ("conversational" en los tags).
- Comprensión de imagen y texto (image-text-to-text) gracias al mmproj BF16 suministrado.
- Razonamiento y generación de código: las mediciones del autor incluyen seis prompts de código con 96,4 tok/s de media.
- Llamadas a funciones (tool calling): 7/7 correctas en tool_choice required y 7/7 en auto.
- Decodificación especulativa mediante MTP (head de draft integrado), con aceptación de tokens draft de 933/1176 en las pruebas del autor.
- Modo "think" conmutable (la línea de ejemplo indica --think off, lo que implica que el modelo expone etiquetas think internas).
- Compatible con endpoints ("endpoints_compatible" en los tags).
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en escritorio o estación AMD Strix Halo: el fichero encaja en los 128 GB de memoria unificada de un Ryzen AI Max+ 395 y ofrece 74,6 tok/s de generación y 1773,7 tok/s de prompt processing, suficiente para desarrollo en un solo equipo sin GPU dedicada.
- Generación de código en asistente de IDE: 96,4 tok/s de media en los prompts de código medidos y soporte de tool calling permiten integrarlo en un bucle de sugerencia/aceptación con una latencia interactiva.
- Agentes con llamadas a herramientas: el 7/7 de llamadas correctas en required y auto indica fiabilidad en el formateo de function calling, útil para automatizar consultas a APIs o ejecución de acciones.
- Asistente multimodal de documentación: al aceptar imagen y texto, puede describir capturas, diagramas o páginas escaneadas, aunque el autor no reporta benchmarks de visión.
- Prototipado de investigación sobre decodificación especulativa MTP: la ficha incluye la receta y las cifras de aceptación (933/1176 tokens), útil como referencia para experimentos de draft head.
- Despliegue controlado con servidor local: la línea de Super ROC (superroc serve ... --context 32768 --speculative mtp -d 2) permite levantar un endpoint compatible con API en hardware de consumo alto de gama AMD.

## Benchmarks y rendimiento

El autor no publica los benchmarks convencionales (MMLU, HumanEval, GSM8K). Los únicos datos son los relativos a la cuantización y a la inferencia local:

| Metrica | Resultado | Contexto |
|---|---|---|
| Prompt processing (1566 tokens) | 1773,7 tok/s | Strix Halo, ROCm 7.13, temperatura 0 |
| Generación (hasta 256 tokens) | 74,6 tok/s | Tras el prompt anterior |
| Generación de código (media de 6 prompts) | 96,4 tok/s (rango 92,6–101,3) | Hasta 256 tokens por prompt |
| Tokens draft aceptados | 933/1176 | MTP profundidad 2 |
| Tool calls correctas | 7/7 required, 7/7 auto | Muestreo del autor |
| Perplejidad | 10,2407 | Corpus de 96 chunks, contexto 512 |
| KL divergencia vs Q8_0 | 0,08350 | Acuerdo top-1: 85,83 % |
| Decode solo, LEAN vs FAST | 62,83 t/s (63,8 en hasta cuatro GPU) | Fichero de 17,88 GiB, 4,32 BPW |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero STRIX_LEAN ocupa 17,88 GiB (19,19 GB), el LEAN-v1 unos 20,74 GB y el mmproj BF16 0,9 GB; a contexto 32768 se requiere memoria adicional para la caché KV.
- GPU objetivo del autor: AMD Radeon 8060S (gfx1151) con 128 GB de memoria unificada; los chips más pequeños pueden mantener capas en memoria del sistema a menor velocidad.
- RDNA 3/3.5/4 (gfx1100, 1101, 1102, 1103, 1150, 1152, 1200, 1201): soporte en preview, sin velocidades publicadas.
- No cabe en GPU de consumo con menos de ~20 GB de VRAM salvo manteniendo capas en RAM; no es compatible con CUDA ni con Ollama/LM Studio estándar.
- Despliegue: Super ROC (superroc serve) con soporte MTP, o compilación de llama.cpp con tipos ROCmFP4 (fork ROCmFPX). vLLM, TGI y llama.cpp mainline no soportan los tipos de tensor ROCmFP4.
- Latencia y throughput: generación 54,95–96,4 tok/s según configuración; prompt processing 1773,7 tok/s; la profundidad de draft 2 reduce el decode sin MTP de 62,83 a 54,95 tok/s (0,87x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B ROCmFP4 STRIX LEAN (esta ficha) | 35,5B totales (~3B activos, no confirmado) | no disponible | 1773,7 tok/s prompt, 74,6 tok/s gen, 96,4 tok/s código | apache-2.0 | GGUF para ROCmFPX |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35,5B | no disponible | no disponible en la información proporcionada | apache-2.0 | HF (BF16/GGUF) |
| ornith-ai/Ornith-1.5-35B-A3B-GGUF (GGUF oficial) | 35,5B | no disponible | no disponible | apache-2.0 | GGUF compatible con llama.cpp |
| Unsloth UD-Q4_K_XL del mismo modelo | 35,5B | no disponible | Referencia de perplejidad: 10,2407/1,01727 = ~10,07 (este fichero es 1,7 % peor) | apache-2.0 | GGUF estándar |

## Limitaciones y advertencias

- **Compatibilidad rígida con el runtime**: los ficheros Q4_0_ROCMFP4_* y Q*_0_ROCMFPX* no cargan en llama.cpp estándar, Ollama ni LM Studio; requieren Super ROC o el fork ROCmFPX.
- **Solo AMD**: los tipos de tensor ROCmFP4 son nativos de AMD; no hay soporte documentado para NVIDIA.
- **Calidad degradada frente al Q8_0**: KL de 0,08350 y 85,83 % de acuerdo top-1 frente a Q8_0, y perplejidad 1,7 % superior al UD-Q4_K_XL de referencia.
- **MTP defectuoso en la variante original**: el fichero STRIX_LEAN inicial no redacta con Super ROC; solo v1 lo hace a profundidad 2 (y a costa de bajar de 62,83 a 54,95 tok/s).
- **Contexto no confirmado**: la línea de ejemplo usa 32768 tokens pero la model card del modelo base no fija el máximo.
- **Visión sin evaluación**: no hay datos de качество en tareas de imagen; el mmproj BF16 consume ~0,9 GB adicionales.
- **Idiomas desconocidos**: la tarjeta no lista idiomas, por lo que no se garantiza rendimiento en castellano ni en otros idiomas no ingleses.
- **Riesgo de alucinación**: sin benchmarks estándar ni eval de seguridad, el comportamiento en producción con recuperación abierta no está acotado.
- **Sesgos**: no documentados; el modelo base no incluye análisis de sesgo en la información disponible.
- **Licencia**: apache-2.0 permite uso comercial, pero el modelo base debe cumplir su propia licencia al redistribuir derivados.
- **Reproducibilidad**: el comando exacto de cuantización de v1 no se registró; solo se indica la receta LEAN y el fichero de protección qwen35moe-v1.txt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF
- Modelo base BF16: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Super ROC (runtime): https://github.com/kingjones30/superroc
- Preview AMD (RDNA 3/3.5/4): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de hardware: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (fork de llama.cpp con FP4/FP8): https://github.com/charlie12345/ROCmFPX
