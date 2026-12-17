# Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark

## Resumen
DeepSeek-V4.1-Flash-1214-One-DGX-Spark es una cuantizacion adaptativa EXL3 (formato exl3/exllamav3) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por Mia-AiLab. Empaqueta el backbone de texto en ~1,55 bits por peso (bpw) enrutado, tres capas de decodificacion especulativa DSpark a 1,50 bpw y el codificador de vision nativo en BF16, sumando 108,475 GiB repartidos en 88 shards de safetensors. Su proposito es ejecutar el modelo completo con contexto de 1M tokens y KV compartido de 1M en 5 bits en una unica NVIDIA DGX Spark (GB10, 128 GB) mediante la receta TensorFold.

El modelo base es un transformer MoE multimodal (texto e imagen) de DeepSeek, con capacidad de tool calling y razonamiento, distribuido bajo licencia MIT. La cuantizacion busca reducir el coste de hardware sin perder apenas calidad: segun la model card, retiene el 98,8 % del promedio macro de cuatro suites frente a una configuracion de doble DGX Spark a 2,9 bpw. Es relevante ahora porque demuestra que modelos MoE de gran tamano pueden servir en un unico nodo de consumo profesional con contexto de un millon de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con capas MTP/DSpark para decodificacion especulativa |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (contexto completo validado); KV compartido de 1M en 5 bits con 4 slots concurrentes |
| Tipos de cuantizacion | EXL3 adaptativo mixto (mul1): backbone de texto ~1,55 bpw enrutado, DSpark 1,50 bpw, vision en BF16 nativo, proyecciones densas/shared/indexer/head en alta precision; modo de ejecucion INT8 (por defecto) o FP16 |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (88 shards, 192.495 tensores, 116.474.022.072 bytes); libreria exllamav3 |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de 40 capas enrutadas en el backbone de texto, segun se detalla en la composicion del paquete. La cuantizacion EXL3 emplea un esquema adaptativo de anchura mixta (mul1) que asigna ~1,549913 bpw a las proyecciones enrutadas y mantiene en alta precision las proyecciones densas, compartidas, de indexado y de cabeza. Se anaden tres capas MTP (multi-token prediction) DSpark, reajustadas a 1,50 bpw, que actuan como drafter para decodificacion especulativa. El codificador de vision es nativo en BF16 con 32 bloques, aligner, delimitadores de imagen y sesgos de enrutado de imagen en FP32 (40 de texto + 3 MTP).

Un elemento distintivo son las tablas Engram: embeddings FP8 sin cuantizar (~188,83 GiB) que se mantienen externos en los shards 47 y 48 del modelo base para no duplicarlos; la receta de servicio los empaqueta automaticamente para streaming NVMe con O_DIRECT. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico y resolucion de problemas (evaluado con GSM8K y suites de AIME/Olimpiada).
- Generacion y edicion de codigo (evaluado con HumanEval, MBPP y LeetCode-Hard).
- Vision: entrada image-text-to-text con codificador de imagen BF16 y enrutado de imagen.
- Tool calling y function calling, incluido uso de herramientas en paralelo (evaluado con BFCL v4).
- Razonamiento agente multi-paso y encadenamiento de herramientas (multi-step tools, agentic coding).
- Contexto largo real de hasta 1M tokens, con pruebas de multi-needle a 45K/90K y razonamiento de 5 saltos a 96K.
- Decodificacion especulativa integrada (DSpark) para acelerar la generacion.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite mantener historiales extensos y documentacion de producto sin truncar; su soporte de tool calling facilita consultar sistemas internos.
- Generacion de codigo en produccion: con HumanEval pass@1 del 66,46 % y soporte de edicion de codigo, puede integrarse en pipelines de CI/CD para sugerencias, revisiones y parches, llamando a herramientas de build o test.
- Agentes de automatizacion de tareas: el rendimiento en BFCL v4 (66,67 %) y en multi-step tools lo hace apto para orquestar llamadas encadenadas a APIs y flujos con varios pasos.
- Analisis de documentos e imagenes: al ser multimodal image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados junto a texto largo.
- Asistencia matematica y tecnica: con GSM8K al 94 % y la suite dura de matematicas al 100 %, es util en tutoria o resolucion de problemas de ingenieria con justificacion paso a paso.
- Procesamiento de repositorios y bases de codigo extensas: el contexto de 1M tokens permite analizar codebases completas o registros largos en una sola pasada, con prefill de 1.178–1.657 tok/s en 256K–853K.
- Despliegue en entornos con recursos limitados: al caber en una unica DGX Spark de 128 GB, es adecuado para prototipado y servicio on-premise sin cluster multi-GPU.

## Benchmarks y rendimiento

Evaluacion del paquete frente a la configuracion de doble DGX Spark a 2,9 bpw (619 problemas estandarizados y suite dura de 53 tareas):

| Benchmark / Metrica | 1x DGX Spark (1,55 bpw, TP=1) | 2x DGX Spark (2,9 bpw, TP=2) | Delta |
|---|---:|---:|---:|
| Promedio macro de 4 suites (619) | 76,28 % | 77,20 % | -0,92 pts (98,8 % retenido) |
| BFCL v4 Tool Use (255, 17 categorias) | 66,67 % | 66,28 % | +0,39 pts |
| GSM8K Math (100, flex) | 94,00 % | 96,00 % | -2,00 pts |
| HumanEval Code (164, pass@1) | 66,46 % | 69,51 % | -3,05 pts |
| MBPP Code (100, pass@1) | 78,00 % | 77,00 % | +1,00 pt |
| Suite dura de matematicas, codigo y 96K (53) | 53/53 (100 %) | 53/53 (100 %) | empate |
| Decode C=1 / C=2 / C=4 (DSpark activo) | 37,0 / 58,5 / 80,8–86,7 tok/s | 55,9 / — / 119,3 tok/s | -50 % hardware |
| Prefill en contexto largo (256K–853K) | 1.178–1.657 tok/s | 2.376–2.713 tok/s | contexto completo 1M |

Calidad frente a los pesos fuente (panel de 123 conversaciones retenidas de 4K, 268.575 tokens, 128.774 tokens de asistente evaluados):

| Build | Payload | Modo | KL (nats) | Top-1 Agreement | PPL cuantizada (fuente 2,3318) | Deriva PPL |
|---|---:|---|---:|---:|---:|---:|
| 1,55 bpw (esta release) | 108,5 GiB | INT8 (por defecto) | 0,05035 | 93,43 % | 2,3486 | +0,72 % |
| 1,55 bpw (esta release) | 108,5 GiB | FP16 | 0,04994 | 93,45 % | 2,3493 | +0,75 % |
| 2,5 bpw | 172 GiB | INT8 | 0,01529 | 96,40 % | 2,3237 | -0,35 % |
| 2,9 bpw | 199 GiB | INT8 | 0,01014 | 97,13 % | 2,3252 | -0,28 % |

Desglose por dominio del panel de 123 filas (modo INT8): generacion de codigo KL 0,01685 y top-1 95,24 %; single tool calls KL 0,02069 y top-1 97,72 %; parallel tool calls KL 0,02152 y top-1 98,04 %; matematicas KL 0,02297 y top-1 95,93 %; agentic coding KL 0,02590 y top-1 97,50 %; edicion de codigo KL 0,03178 y top-1 97,56 %; multi-step tools KL 0,07088 y top-1 89,84 %; chat general KL 0,07231 y top-1 91,20 %.

## Requisitos de hardware
- VRAM estimada: 108,475 GiB de pesos empaquetados, validado en una unica NVIDIA DGX Spark (GB10) de 128 GB; requiere espacio adicional para el KV compartido de 1M en 5 bits (4 slots concurrentes).
- GPU recomendadas: una unica NVIDIA DGX Spark (GB10, 128 GB) es el objetivo de diseno. En la model card se comparan configuraciones de doble DGX Spark (2,9 bpw) y builds de 2,5 bpw para 2x RTX PRO 6000.
- Almacenamiento externo obligatorio: los shards 47 y 48 del modelo base (tablas Engram FP8, ~188,83 GiB) deben estar disponibles en NVMe para streaming O_DIRECT; se verifican con external_engram.sha256.
- Cabe en GPU de consumo: no disponible (no se menciona soporte para GPUs consumer como RTX 4090 en la informacion proporcionada).
- Opciones de despliegue: libreria exllamav3 (EXL3) con la receta TensorFold del repositorio MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 37,0 tok/s (C=1), 58,5 tok/s (C=2) y 80,8–86,7 tok/s (C=4) con DSpark activo en 1x Spark; prefill de 1.178–1.657 tok/s en contextos de 256K–853K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-One-DGX-Spark (1,55 bpw) | no disponible (MoE, 40 capas enrutadas) | 1M | Macro 76,28 %; BFCL v4 66,67 %; GSM8K 94 %; HumanEval 66,46 % | MIT | Hugging Face (Mia-AiLab) |
| DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000 (2,5 bpw) | no disponible | 1M | KL 0,01529; top-1 96,40 %; PPL 2,3237 | MIT | Hugging Face (Mia-AiLab) |
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | no disponible | 1M | KL 0,01014; top-1 97,13 %; PPL 2,3252 | MIT | Hugging Face (Mia-AiLab) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (fuente) | no disponible | 1M | PPL fuente 2,3318 | MIT | Hugging Face |

Los tres builds comparados son cuantizaciones del mismo modelo base con distintos niveles de bits por peso (1,55, 2,5 y 2,9 bpw). La version de 1,55 bpw sacrifica ~0,92 puntos de promedio macro frente a 2,9 bpw a cambio de reducir el hardware a la mitad y mantener el contexto completo de 1M.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan analisis de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion a 1,55 bpw introduce una deriva de PPL del +0,72 % y un acuerdo top-1 del 93,43 %, inferior al de builds de mayor precision (97,13 % a 2,9 bpw), lo que puede aumentar errores en tareas sensibles.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Restricciones de licencia: MIT permite uso comercial, pero los pesos dependen del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, cuya licencia debe verificarse por separado (la model card declara MIT en la cuantizacion).
- Dependencia externa critica: sin los shards 47 y 48 del modelo base (~188,83 GiB de tablas Engram FP8) el modelo no puede ejecutarse; requiere almacenamiento NVMe y verificacion de integridad con external_engram.sha256.
- Requisito de hardware especifico: disenado y validado para una DGX Spark de 128 GB con la receta TensorFold; el despliegue en otras GPUs o con otros motores de inferencia no esta documentado.
- Formato propietario: usa EXL3/exllamav3, lo que limita la portabilidad frente a formatos como GGUF o safetensors estandar.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano ni VRAM.
- Rendimiento en tool calling multi-paso y chat general es el mas debil del panel (top-1 89,84 % y 91,20 % respectivamente), con mayor deriva de PPL (+1,75 % en chat general).

## Enlaces
- Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio TensorFold: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Build 2,5 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000
- Build 2,9 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
