# LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-NVFP4

## Resumen

Temple-Tiny-Nanbeige43-3B-NVFP4 (v2) es una cuantización NVFP4 del modelo Nanbeige4.3-3B, un modelo de generación de texto de aproximadamente 3.000 millones de parámetros desarrollado por Nanbeige sobre el que el autor LeonidasTGBU ha aplicado una capa de entrenamiento e ingeniería propia dentro de su línea "Temple Models". El paquete combina un LoRA BF16 entrenado con anclaje KL sobre datos SFT (`WaltonFuture/Riemann-8K-SFT`) y fusionado mediante un soup conservador (`alpha=0.50`), junto con sidecars experimentales (Engram v2, DFlash-2 Drafter, KV-QAT INT4 y WS-Loop k=3).

La relevancia de esta ficha radica en que el autor documenta una comparativa antes/después verificable contra el modelo base usando `lm_eval`, `evalplus/humanevalplus` y pruebas AST de tool calling, con mejoras reportadas de +20 puntos en GSM8K y +15 en HumanEval+ en la versión BF16 completa, y de +12,5 y +5 respectivamente en la versión NVFP4 de 3,813 GB. La cuantización NVFP4 (`NVFP4A16`, formato compressed-tensors) reduce el peso de 8,340 GB a 3,813 GB (2,19x).

Se trata de un modelo pequeño, orientado a inferencia en GPU consumer y con licencia Apache 2.0, lo que facilita su uso comercial, aunque hay que advertir que la ficha no incluye información sobre idiomas soportados, longitud de contexto ni arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (según tags `nanbeige`; detalles internos no disponibles) |
| Parametros totales | Aproximadamente 3B (nombre del modelo y base Nanbeige4.3-3B; recuento exacto no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4A16 (compressed-tensors, `nvfp4-pack-quantized`); se menciona también una versión Neutrino SuperTern-v3.5 (`vq4d_256`) en otro repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 4,3 GB; variante NVFP4 de 3,813 GB) |

## Arquitectura y entrenamiento

El modelo es una versión ajustada y cuantizada de Nanbeige/Nanbeige4.3-3B. Sobre ese checkpoint base, el autor despliega una cadena de intervenciones encadenadas ("Zero From-Scratch", según la model card): un LoRA BF16 con anclaje KL y enmascarado assistant-only entrenado sobre `WaltonFuture/Riemann-8K-SFT` (80 pasos, `kl_beta=0.60`, `val_nll -0.12897`), fusionado con `alpha=0.50` mediante un soup conservador que reduce el NLL de test de 1,56845 a 1,52694 con un KL de 0,01424 y sin casos degenerados (0/3). Después se exporta a NVFP4 (`NVFP4A16`, `compressed-tensors nvfp4-pack-quantized`) con verificación en vLLM en frío.

Además, el paquete incluye sidecars experimentales que el autor documenta como calibrados y verificados: Engram v2 de visita 0 (L2), sidecars Quad y v2 Cuckoo, un drafter DFlash-2 basado en estados ocultos (MSE de 8,8217 a 0,1781, coseno 0,9808, top-1 agree 75,41%), KV-QAT Fixed-Well INT4 (22 capas × 8 cabezas KV × 128 dim, `kv_int4_nll=1,47132`, KL frente a BF16 de 0,14118) y parámetros WS-Loop con k=3 (`attestation_ok=true`). No se especifica la composición del dataset de entrenamiento ni si hubo RLHF o DPO. La model card declara excluir métricas reclamadas por el fabricante (GPQA, SWE-bench) por avisos de contaminación.

## Capacidades

- Generación de texto conversacional en inglés (según la evaluación reportada; idiomas no declarados).
- Razonamiento y matemáticas: mejora documentada en GSM8K 5-shot de 62% a 82% (versión BF16) y 74,5% (NVFP4).
- Generación de código: HumanEval+ pass@1 de 50% a 65% (BF16) y 55% (NVFP4), medido en 40 ejecuciones.
- Tool calling / function calling: BFCL-Clean AST de 91,67% a 95,83% (BF16) y 100% (NVFP4).
- Coherencia multi-eje y tasa de abstención: 87,50% en ambas variantes BF16, con diversidad de 4-gramos de 0,962 (vs 0,900) y abstención completa 3/3.
- Capacidades experimentales de aceleración: drafter especulativo DFlash-2, KV cache INT4 y WS-Loop.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Asistente de chat en producción con presupuesto de GPU limitado: el modelo ocupa 3,813 GB en NVFP4 y funciona en tarjetas como RTX 3090 o RTX 4090, por lo que puede servir una API conversacional con vLLM y pequeño lote.
- Resolución de problemas aritméticos de nivel escolar: con 74,5% en GSM8K en su variante cuantizada, es útil para demos y tutoría automatizada, siempre con verificaciones.
- Generación asistida de código en pipelines internos: HumanEval+ de 55% pass@1 en NVFP4 permite autocompletar funciones, generar tests y sugerir refactorizaciones en herramientas de desarrollo.
- Agente simple con llamadas a herramientas: BFCL-Clean del 100% en la variante NVFP4 indica fiabilidad en formatos de tool call en prompts cortos, adecuado para bots que consultan APIs de calendario, clima o bases de datos.
- Prototipado de investigación en técnicas de aceleración: los sidecars (Engram, DFlash-2, KV-QAT, WS-Loop) permiten reproducir experimentos de cuantización y decodificación especulativa con medidores ya calibrados.
- Inferencia local en portátiles gamer o estaciones con 8-12 GB de VRAM: la reducción de 2,19x sobre BF16 facilita correr el modelo con decodificación en vLLM o llama.cpp para tareas de resumen y etiquetado de texto.
- Benchmarking comparativo de cuantizaciones: el autor proporciona métricas antes/después y recetas reproducibles con `lm_eval` y `evalplus`, útil para equipos que evalúen el trade-off calidad/velocidad de NVFP4 en transformers pequeños.

## Benchmarks y rendimiento

| Benchmark / Metrica | Base Gen-0 BF16 | v2 BF16 | v2 NVFP4 | Delta v2 vs Base |
|---|---:|---:|---:|---:|
| ARC-Challenge (`acc_norm`, 1.172) | 47,87% | 50,85% | — | +2,98 pp |
| PIQA (`acc_norm`, 1.838) | 72,36% | 73,12% | — | +0,76 pp |
| WinoGrande (`acc`, 1.267) | 57,62% | 58,72% | — | +1,10 pp |
| Macro de 3 benchmarks MC | 59,28% | 60,90% | — | +1,62 pp |
| GSM8K (5-shot strict, 200 vLLM) | 62,00% | 82,00% | 74,50% | +20,00 pp (BF16) / +12,50 pp (NVFP4) |
| HumanEval+ (`evalplus`, 40 pass@1) | 50,00% (20/40) | 65,00% (26/40) | 55,00% (22/40) | +15,00 pp (BF16) / +5,00 pp (NVFP4) |
| BFCL-Clean (24 probes AST) | 91,67% (22/24) | 95,83% (23/24) | 100,00% (24/24) | +4,16 pp (BF16) / +8,33 pp (NVFP4) |
| Coherency-Clean (24 probes) | 87,50% (min_4g=0,900) | 87,50% (min_4g=0,962) | 91,67% (22/24) | 0,00 pp (BF16) / +4,17 pp (NVFP4) |
| Macro de 7 benchmarks decontaminada | 67,00% | 73,29% | — | +6,29 pp |

Rendimiento de serving reportado: cold-vLLM verificado con 1.081 tok/s en lote con RTX 3090. No hay cifras de throughput en decodificación individual ni de latencia p95.

## Requisitos de hardware

- VRAM aproximada: 3,813 GB de pesos en NVFP4; con activaciones, KV cache y overhead de framework, entre 5 y 7 GB en inferencia dependiendo de la longitud de contexto y el lote.
- GPU recomendadas: RTX 3090 (usada por el autor para verificación), RTX 4090, A100, H100 y L40S; funciona en tarjetas consumer de 8-12 GB.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4090 24 GB y similares.
- Despliegue: vLLM (verificación en frío con `--trust-remote-code`), transformers con `compressed-tensors`. La model card no confirma soporte GGUF ni Ollama; llama.cpp solo sería viable si existiera exportación a ese formato, no documentada.
- Latencia y throughput: 1.081 tok/s en lote en RTX 3090 según medición del autor; no se publican latencias por token ni throughput en decodificación individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Nanbeige43-3B-NVFP4 | ~3B | No disponible | GSM8K 74,5% (NVFP4), HumanEval+ 55% | Apache 2.0 | Hugging Face, 0 descargas, creado 29-12-2026 |
| Nanbeige/Nanbeige4.3-3B (base) | ~3B | No disponible | GSM8K 62%, HumanEval+ 50% (BF16) | Apache 2.0 (según base) | Hugging Face, referencia del autor |
| Temple-Tiny-Nanbeige43-3B-Complete | ~3B | No disponible | GSM8K 82%, HumanEval+ 65% (BF16) | Apache 2.0 | Hugging Face, misma línea del autor |
| Temple-Tiny-Nanbeige43-3B-Neutrino | ~3B | No disponible | `mean_cos=0.94746` (2,879 GB) | Apache 2.0 | Hugging Face, misma línea del autor |

La comparativa con modelos de otras familias (Qwen, Llama 3.2 3B, Phi-3.5-mini) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos, idiomas ni longitud de contexto; limita la planificación para escenarios multilingües o de contexto largo.
- El autor reconoce que las métricas reclamadas por el fabricante (GPQA, SWE-bench) quedan excluidas por avisos de contaminación; cualquier uso de benchmarks de terceros debe verificarse localmente.
- Riesgo de alucinación típico de modelos de ~3B; la tasa de abstención reportada pasa de 2/3 a 3/3 en el conjunto Coherency-Clean, pero no es un indicador exhaustivo.
- La cuantización NVFP4 introduce degradación frente a BF16: GSM8K pasa de 82% a 74,5% y HumanEval+ de 65% a 55%, por lo que conviene validar tareas críticas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantía sobre la trazabilidad del conjunto SFT ni de los sidecars.
- El modelo tiene 0 descargas y 0 "likes" a la fecha de creación (29-12-2026); no ha sido validado por la comunidad.
- Los sidecars (Engram, DFlash-2, KV-QAT, WS-Loop) son componentes experimentales; su integración fuera de vLLM no está documentada y puede requerir código personalizado.
- Requiere `trust_remote_code` en vLLM/transformers, lo que implica ejecutar código del autor; conviene auditar antes de desplegar en producción.
- No hay evidencia de soporte GGUF, Ollama o TGI, por lo que el despliegue en esos entornos no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante BF16 del autor: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Complete
- Variante Neutrino: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Neutrino
- Dataset SFT citado: https://huggingface.co/datasets/WaltonFuture/Riemann-8K-SFT
