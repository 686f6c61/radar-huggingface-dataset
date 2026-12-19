# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v8-Adapters

## Resumen

GeoField-Qwen4-35B-A3B-v8-Adapters es un paquete de adaptadores LoRA y componentes de runtime publicados por Luminary Analytics para el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 55,5B parámetros totales y 3B activos con ventana de contexto de 1M tokens. El paquete no es un modelo completo: pesa 33,53 MB en adaptadores LoRA (r=32, alpha=64, 16.711.680 parámetros en 320 tensores) más un gate de intención de 40 KB y un script de runtime en PyTorch.

El objetivo declarado es mejorar el modelo base en cuatro ejes simultáneos: razonamiento algorítmico y código de competición mediante RLVR con Binary-GRPO, gestión de caché KV para contexto de 1M tokens con 11,7 MB fijos en GPU, offload a CPU de la tabla N-gram de 3 gramos de Qwen4 (40,96 GB en bf16) sin consumo de VRAM, y una memoria continua de estados ocultos para recuperación de hechos a lo largo de múltiples turnos. Es relevante porque propone reducir drásticamente los requisitos de VRAM para contexto largo en un MoE grande sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) con adaptadores LoRA sobre capas de atención completa y bloques shared_expert |
| Parametros totales | 55,5B (modelo base); 16.711.680 en los adaptadores LoRA |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | bf16 (merge sin pérdida declarado); Q4-MoE disponible en repo separado LuminaryAnalytics/GeoField-Qwen4-35B-A3B-Q4MoE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA), .pt (gate de intención), .py (runtime) |

## Arquitectura y entrenamiento

El paquete se compone de cuatro piezas. Primero, un LoRA (`qwen4_v8_rlvr_lora.safetensors`, 33,53 MB, r=32, alpha=64, FP32 master) aplicado sobre las 10 capas de atención completa (q/k/v/o) y los 40 bloques `shared_expert` (gate/up/down) del modelo base, entrenado con "Paired B=8 Execution-Verified Binary-GRPO + Self-Correction Sleep Rescue RLVR" sobre un conjunto cronológicamente disjunto y sin fugas (LiveCodeBench v5 2024-09 a 2025-01, Python procedimental difícil y WikiText-2 TRAIN como ancla KL), y fusionado después en bf16. Segundo, `GeoFieldV7AttentionWrapper` en `geofield_qwen4_runtime.py`, que implementa un esquema de paginación híbrida de dos niveles con bloqueo por confianza que limita las 10 capas de atención completa a 512 slots en GPU (11,7 MB fijos frente a 1,25 GB a 64K y 21,47 GB a 1M). Tercero, offload a RAM de CPU de la tabla N-gram de 3 gramos de Qwen4 (20,5B entradas, 40,96 GB en bf16), declarado bit-exacto, que reduce el uso de VRAM en bf16 de 113,7 GB a 70,08 GB (o 21,0 GB con Q4-MoE). Cuarto, `qwen4_intent_gate.pt` (40 KB), un gate esférico sobre estados ocultos para memoria continua.

## Capacidades

- Generación de texto y razonamiento algorítmico, con mejora declarada en resolución de problemas de código de competición (LiveCodeBench-v6).
- Soporte nativo de cadenas de herramientas multi-paso (agentic tools de 3 a 5 pasos), con 32/32 (100%) preservadas según la model card.
- Contexto largo de hasta 1M tokens con caché KV de tamaño constante en GPU (11,7 MB) mediante el wrapper incluido.
- Recuperación de hechos a lo largo de múltiples rondas con reversiones y paráfrasis mediante el gate de memoria continua (64/64 en el gauntlet declarado).
- Decodificación MoE acelerada con `bmm` sin sincronización (según la model card).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking) en la información disponible.

## Casos de uso

- Generación de código en competición o entornos de evaluación algorítmica: el LoRA RLVR mejora la tasa de resolución en problemas difíciles de LiveCodeBench-v6 (+8,4 pp, 2,0× en el nivel Hard) y HardAlgo (+4,17 pp), por lo que encaja en pipelines de evaluación o generación de soluciones Python.
- Agentes con cadenas de herramientas multi-paso: el paquete preserva el 100% de las cadenas nativas de 3 a 5 pasos con un 21,1% menos de tiempo de ejecución según la model card, adecuado para orquestación de herramientas en producción.
- Procesamiento de documentos largos (16K-64K tokens): el wrapper de caché KV de dos niveles mantiene 11,7 MB fijos en GPU con 46/48 (95,8%) en RULER-MK16 sobre WikiText-2 no repetitivo, útil para análisis de contratos, informes o bases de código extensas.
- Despliegue en GPU con VRAM limitada: el offload a CPU de la tabla N-gram reduce el uso de VRAM en bf16 de 113,7 GB a 70,08 GB, y con Q4-MoE a 21,0 GB, lo que permite servir el modelo en GPUs de menor capacidad.
- Asistentes con memoria persistente entre sesiones: el gate de 40 KB mantiene hechos y sus reversiones con 0,0% de falsos disparos fuera de tema según la model card, aplicable a agentes conversacionales con estado.
- Evaluación comparativa de técnicas de RLVR y context caching: los logs por problema en `benchmarks/` permiten reproducir y auditar las mejoras declaradas frente al modelo base.

## Benchmarks y rendimiento

Datos declarados en la model card (bf16, non-thinking, temp=0,0):

| Benchmark | Stock Qwen4-35B-A3B | GeoField-v8 | Diferencia |
|---|---|---|---|
| LiveCodeBench-v6 (80 problemas 2025) | 51/80 (63,75%, 492,3 s) | 54/80 (67,50%, 391,5 s) | +3,75 pp y 20,5% más rápido |
| — Easy (43) | 39/43 (90,7%) | 40/43 (93,0%) | +2,3 pp |
| — Medium (25) | 11/25 (44,0%) | 12/25 (48,0%) | +4,0 pp |
| — Hard (12) | 1/12 (8,3%) | 2/12 (16,7%) | +8,4 pp (2,0×) |
| HardAlgo(24) | 12/24 (50,00%, 128,6 s) | 13/24 (54,17%, 104,8 s) | +4,17 pp y 18,5% más rápido |
| Agentic Tools nativos (32) | 32/32 (100%, 361,4 s) | 32/32 (100%, 285,0 s) | 100% preservado y 21,1% más rápido |
| WikiText-2 4K PPL | 6,3959 | 6,3759 | -0,0200 PPL |
| HumanEval (164) | 152/164 (92,68%) | 149/164 (90,85%) | -1,83 pp |
| RULER-MK16 16K-64K | 1.249,7 MB @ 64K / 21,47 GB @ 1M | 46/48 (95,8%) en 11,7 MB fijos | 106,8× menor @ 64K / 2.048× @ 1M |
| Gauntlet de reversión y paráfrasis (4 rondas) | 25,0% | 64/64 (100,0%) | gate de 40 KB, 0,0% falsos disparos |

## Requisitos de hardware

- VRAM en bf16: 70,08 GB en GPU con el offload de la tabla N-gram activado (frente a 113,7 GB sin él, según la model card).
- VRAM con Q4-MoE: 21,0 GB en GPU según la model card (repo separado).
- Caché KV: 11,7 MB fijos en GPU con el wrapper de dos niveles, independientemente de si el contexto es 16K, 64K o 1M tokens.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por las cifras de VRAM, el modo bf16 requiere GPUs de 80 GB (A100/H100) o multi-GPU, mientras que Q4-MoE a 21 GB entra en GPUs de 24 GB (RTX 4090) con margen limitado.
- Opciones de despliegue: el paquete incluye un runtime propio en PyTorch (`geofield_qwen4_runtime.py`) con `load_geofield_qwen4`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens/s; la model card reporta reducciones de tiempo de evaluación del 18,5% al 21,1% frente al modelo base.
- Dependencias: transformers >= 5.27.0, safetensors, xgrammar, tiktoken, huggingface_hub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | 1M | LiveCodeBench-v6 63,75%; HumanEval 92,68% | no disponible en esta ficha | Hugging Face |
| GeoField-Qwen4-35B-A3B-v8-Adapters | Adaptadores 16,7M sobre base | 1M | LiveCodeBench-v6 67,50%; HumanEval 90,85% | apache-2.0 | Hugging Face |
| LuminaryAnalytics/GeoField-Qwen4-35B-A3B-Q4MoE | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría (MoE de ~35-55B con contexto de 1M) en la información proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo autónomo: requiere descargar y cargar Qwen/Qwen4-35B-A3B como base; los adaptadores solos no son ejecutables.
- Los benchmarks declarados provienen del propio autor; los logs están en el repositorio, pero no hay verificación independiente en la información disponible.
- HumanEval empeora -1,83 pp (de 92,68% a 90,85%); la model card lo atribuye a un compromiso con el formato de competición.
- El runtime propio (`geofield_qwen4_runtime.py`) sustituye a infraestructuras estándar de inferencia; no hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama, lo que limita la integración en producción.
- El offload de la tabla N-gram a CPU añade dependencia de RAM del sistema (40,96 GB en bf16) y latencia de acceso a memoria host, no cuantificada en la ficha.
- El gate de memoria continua se ha validado en un gauntlet sintético propio (128 hechos, 16 reversiones); no hay evidencia de generalización a dominios abiertos.
- Los idiomas soportados no están documentados; se desconoce el comportamiento multilingüe más allá del modelo base.
- La licencia apache-2.0 cubre los adaptadores; el modelo base Qwen4 puede tener condiciones propias que no se detallan aquí.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v8-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Q4-MoE: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-Q4MoE
- Repositorio GitHub: https://github.com/LA-Rich/GeoField
- Release v1.0.0: https://github.com/LA-Rich/GeoField/releases/tag/v1.0.0
- Perfil del autor: https://huggingface.co/LuminaryAnalytics
