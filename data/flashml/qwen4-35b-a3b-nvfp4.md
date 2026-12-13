# FlashML/Qwen4-35B-A3B-NVFP4

## Resumen

FlashML/Qwen4-35B-A3B-NVFP4 es una version cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por FlashML. Se trata de una arquitectura MoE (mezcla de expertos) con 56.823.261.843 parametros totales almacenados en safetensors, de los cuales aproximadamente 3.000 millones se activan por token segun los datos de la model card. El modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y conserva la torre de vision en BF16.

La contribucion de este checkpoint es una cuantizacion mixta: los expertos enrutados se mantienen en NVFP4 W4A4 (heredados de RadixArk/Qwen4-35B-A3B-NVFP4), mientras que la parte densa (lineales QSA q/k/v/o, GDN, expertos compartidos, lm_head y las capas de hiper-conexion HC) pasa a INT8 weight-only con escalas BF16 por grupo de 32 canales de entrada. La tabla de embeddings n-gram PLE se guarda en FP8. El resultado reduce los pesos leidos por token de decodificacion de 5,20 GB a unos 3,08 GB.

El modelo requiere FreeToken main (commit 9c391480 o posterior) para su carga; vLLM 0.35 no puede cargarlo porque sus capas HC no aceptan quant_config. La licencia es Apache 2.0, igual que el modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4) con capas QSA, GDN e hiper-conexion (HC), capa MTP y torre de vision |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3B (segun la model card: "3B active") |
| Longitud de contexto | Hasta 900K tokens probados en Needle in a haystack (32K a 900K); valor maximo nominal no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, grupo 16), INT8 weight-only (parte densa, 493 lineales INT8_PB_WO), FP8 (tabla PLE), BF16 (embeddings, routers, norms, MTP, vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en layout ModelOpt MIXED_PRECISION (config.json con quantization_config y hf_quant_config.json) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con capas de atencion QSA (probablemente una variante de atencion con compresion de secuencia) y capas GDN (probablemente Gated Delta Net, un mecanismo de atencion lineal), ademas de capas de hiper-conexion (HC) que mezclan informacion entre bloques. Incluye una capa MTP (multi-token prediction) que se usa como cabezal de decodificacion especulativa. La torre de vision procesa imagenes, lo que habilita el pipeline image-text-to-text.

Este checkpoint no ha sido reentrenado: es una cuantizacion del modelo base. Los expertos enrutados proceden del checkpoint RadixArk en NVFP4 W4A4 con grupo 16. La parte densa se cuantizo a INT8 weight-only con escalas BF16 calculadas por grupo de 32 canales de entrada; para `self_attn.o_proj` y las lineales `linear_attn.{in_proj_qkv, in_proj_z, out_proj}` los codigos se eligieron con GPTQ usando matrices de Hessian calculadas sobre 512 muestras de Nemotron post-training (680k tokens). Las capas HC (242 lineales) tambien se almacenan en INT8_PB_WO. Los tensores MTP son identicos bit a bit a los del commit `e45bb9529f2e` del modelo base Qwen. Las activaciones permanecen en BF16, por lo que la cuantizacion es weight-only en la parte densa.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (reasoning effort high configurable).
- Razonamiento matematico avanzado: resultados de 92,50% avg@8 en AIME 2025 y 83,33% avg@8 en AIME 2026.
- Generacion y edicion de codigo, con soporte para tareas de terminal y agentes (Terminal-Bench 2.1).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, torre de vision en BF16).
- Decodificacion especulativa mediante la capa MTP integrada (`--spec-algo mtp` en FreeToken).
- Contexto largo: recuperacion de informacion verificada hasta 900K tokens en Needle in a haystack.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Razonamiento matematico y cientifico: el modelo obtiene un 97,04% en GSM8K y mas del 83% avg@8 en AIME 2026, por lo que es adecuado para resolver problemas de competicion, verificar demostraciones o asistir en investigacion cuantitativa.
- Analisis de documentos extensos: con contexto verificado hasta 900K tokens, puede procesar libros completos, expedientes legales o bases de codigo extensas y responder preguntas sobre ellos sin truncar.
- Agentes autonomos de terminal: el 67,42% en Terminal-Bench 2.1 con mini-swe-agent indica que puede ejecutar tareas de linea de comandos, depuracion y automatizacion de sistemas en entornos controlados.
- Asistencia de codigo en produccion: la capa MTP permite decodificacion especulativa con 3 pasos, lo que acelera la generacion en pipelines de CI/CD o asistentes de IDE desplegados con FreeToken.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede extraer informacion de capturas, formularios escaneados o diagramas combinados con instrucciones textuales.
- Despliegue en hardware con VRAM limitada: los 3,08 GB de pesos leidos por token en decodificacion (frente a 5,20 GB del checkpoint RadixArk) permiten servir el modelo en GPUs con menos memoria o aumentar el batch efectivo.
- Evaluacion de calidad de cuantizaciones: con una divergencia KL media de 0,1085 frente al BF16 en 417 conversaciones, sirve como referencia para estudiar el impacto de NVFP4 + INT8 en modelos MoE.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en FreeToken main 9c391480:

| Benchmark | Configuracion | Este checkpoint | RadixArk NVFP4 |
|---|---|---|---|
| GSM8K | 1319 tareas, greedy | 97,04% | 97,42% |
| AIME 2025 | 30 x 8 muestras, 32K tokens | avg@8 92,50%, maj@8 29/30 | avg@8 87,08%, maj@8 29/30 |
| AIME 2026 | 30 x 8 muestras, 32K tokens | avg@8 83,33%, maj@8 28/30 | avg@8 83,75%, maj@8 27/30 |
| Needle in a haystack | 32K a 900K tokens, profundidad 10/50/90%, thinking off | 18/18 | 18/18 |
| Terminal-Bench 2.1 | 89 tareas, mini-swe-agent 2.4.6, 131072 tokens | 67,42% (60/89), 1 ejecucion | avg@4 66,57% (237/356), datos de la card RadixArk (SGLang) |

Divergencia KL media frente a BF16 Qwen4-35B-A3B en 417 conversaciones (204.609 tokens de asistente): 0,1085 (RadixArk NVFP4: 0,1096). Las ejecuciones con muestreo usan T 1,0, top-p 0,95, top-k 20.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 50,5 GB en disco; con `--moe-strategy fused` todos los expertos residen en GPU, por lo que se necesita al menos una GPU con 48-80 GB de memoria para el conjunto de pesos, mas margen para KV cache y activaciones.
- La tabla PLE n-gram puede mantenerse en RAM del host con `--ple-backend pinned`, lo que reduce la presion sobre VRAM.
- GPUs recomendadas: H100 (80 GB), A100 (80 GB) o GPUs profesionales con 48 GB o mas. No se dispone de datos de ejecucion en GPUs consumer de 24 GB con esta configuracion.
- Opciones de despliegue: FreeToken main (commit 9c391480 o posterior) es el unico runtime confirmado. vLLM 0.35 no puede cargarlo por incompatibilidad con las capas HC. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que se leen unos 3,08 GB de pesos por token en decodificacion con batch 1 y 3B activos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Cuantizacion | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|---|
| FlashML/Qwen4-35B-A3B-NVFP4 | 56,8B | ~3B | NVFP4 + INT8 + FP8 | hasta 900K probado | Apache 2.0 | FreeToken main |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B | ~3B | NVFP4 + FP8 | hasta 900K probado | Apache 2.0 | SGLang / FreeToken |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B | ~3B | BF16 | no disponible | Apache 2.0 | vLLM, FreeToken, etc. |

Frente al checkpoint RadixArk, esta version reduce los pesos leidos por token de 5,20 GB a 3,08 GB con una divergencia KL ligeramente menor (0,1085 frente a 0,1096) y resultados de benchmark comparables o superiores en AIME 2025 y Terminal-Bench 2.1. Frente al modelo base BF16, la perdida de calidad medida es de 0,1085 de KL media.

## Limitaciones y advertencias

- Incompatibilidad con vLLM 0.35: las capas HC no aceptan quant_config, por lo que solo funciona en FreeToken main 9c391480 o posterior.
- La cuantizacion NVFP4 en expertos y INT8 en la parte densa introduce una divergencia medible frente al BF16 (KL 0,1085); en tareas sensibles a precision puede degradarse el rendimiento.
- Los resultados de Terminal-Bench 2.1 con este checkpoint corresponden a una sola ejecucion (1 run), no a avg@4 como en RadixArk, por lo que la comparacion tiene mayor varianza.
- No se especifican los idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- El uso de `--moe-strategy fused` requiere mantener todos los expertos en GPU; sin el, el comportamiento por defecto descarga expertos y cambia el perfil de rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero se remite a la model card del modelo base Qwen4-35B-A3B para terminos, capacidades y limitaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlashML/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de origen RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Repositorio FreeToken: https://github.com/FlashML-org/FreeToken
- Commit de pesos MTP del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Dataset de calibracion GPTQ (Nemotron post-training): no disponible como enlace directo
- Benchmark AIME 2026 (MathArena): https://matharena.ai/aime_2026
