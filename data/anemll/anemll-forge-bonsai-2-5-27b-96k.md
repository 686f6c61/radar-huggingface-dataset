# anemll/anemll-forge-bonsai-2.5-27B-96K

## Resumen

anemll-forge-bonsai-2.5-27B-96K es una conversión optimizada para el Apple Neural Engine (ANE) del modelo Ternary-Bonsai-2.5-27B, un transformer de 27B parámetros derivado de Qwen3.8-27B y cuantizado a 2 bits mediante vector quantization ternaria. Lo desarrolla anemll, un proyecto especializado en llevar modelos de lenguaje a hardware Apple mediante el framework Core AI, y su objetivo es ejecutar inferencia de un modelo de 27B en Macs con chip M6 sin emplear la GPU en absoluto.

La relevancia del modelo radica en su eficiencia extrema: comprime los pesos del cuerpo (24,35B parámetros en 64 capas) a 2,15 bits por peso, lo que resulta en un bundle de 9,83 GiB que cabe en Macs de 24 GB y alcanza velocidades de decodificación de 43-65 tok/s en contexto corto. Incorpora además un drafter especulativo DFlash2 de 3 bits que acelera la generación, y una escalera de contexto que va de 8K a 96K tokens con caché KV cuantizada a INT8.

El modelo está pensado para desarrolladores que quieran desplegar un LLM de razonamiento en hardware Apple consumer o de gama alta (M6 Mac mini de 32 GB), con soporte para modo thinking, tool calling y contextos largos, todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.8-27B), 64 capas, cuerpo de 24,35B parámetros |
| Parametros totales | 27B (modelo base); cuerpo cuantizado: 24,35B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K, 16K, 32K, 64K, 96K (escalera de contexto con caché KV INT8) |
| Tipos de cuantizacion | 2,15 bpw en el cuerpo (VQ ternaria G4-8 2x16 + LoRA rank-32); drafter a 3 bits (G4-9 2x64 VQ); embeddings FP16 con mmap |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI / ANE (`.aimodel`), bundle propietario de anemll-forge; no safetensors ni GGUF |
| Tamano del repo | 11,7 GB |
| Tamano del bundle | 9,83 GiB (6,23 GiB target + 0,30 GiB head + 0,67 GiB drafter + 0,24 GiB selector + 2,40 GiB embeddings FP16) |
| Hardware objetivo | Apple M6 (24 GB / 32 GB+), macOS 27+, Core AI bonded compile mode 2 |
| Modo de ejecucion | 100% Pure ANE (0 B de memoria GPU) |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit, Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 64 capas y 27B parámetros, originalmente Qwen3.8-27B, convertido a pesos ternarios mediante vector quantization (VQ) con esquema G4-8 2x16 y refinado con 400 adaptadores LoRA de rango 32. El cuerpo cuantizado ocupa 24,35B parámetros a 2,15 bits por peso (6,08 GiB en bruto: 5,67 GiB de VQ más 0,41 GiB de LoRA). La cuantización se realizó con un proceso de tres pasadas Hessian LoftQ, seguido de un QAT suave en el rango 0-8K y un QAT de contexto largo en el rango 8K-96K, con un coste total de 7,32 GPU-horas (unos 8,10 USD en cómputo).

La innovación principal es la decodificación especulativa mediante un drafter DFlash2 de 3 bits (G4-9, 2x64 VQ, 685 MiB) que comparte la cabeza `head_T8` con el modelo objetivo. El sistema usa caché KV con claves y valores INT8, segmentada en escalones `[8K, 8K, 16K, 32K, 32K]`, con entradas de decodificación adicionales para 24K, 40K, 48K y 56K. La conversión a Core AI preserva la fidelidad numérica: la paridad de la matriz de preparación es 401/401 bit-exacta, y la KL de software BF16 es 0,00531 con un top-1 del 97,12%.

## Capacidades

- Generación de texto con modo thinking (etiquetas think) verificado: 8/8 cierres limpios de etiqueta y una longitud media de 230,5 tokens frente a los 234,1 del modelo nativo.
- Razonamiento matemático y de sentido común: AIME 2025+2026 al 91,67%, MMLU-Redux al 92,50% en modo thinking.
- Generación de código: 44-47 tok/s en tareas de código a 8K, con 10/10 en la puerta de comportamiento de código.
- Tool calling / function calling: BFCL v3 al 82,80% en modo no-thinking en dispositivo (83,64% excluyendo 5 errores de harness).
- Seguimiento de instrucciones: IFEval con media de 4 categorías del 82,01%.
- Contexto largo: aguja en pajar (needle) superada 5/5 en 8K-96K, con edición a 16K superada.
- Capacidades agénticas: holdout_agentic con KL 0,364 y top-1 del 87,28% en 0-8K.
- Inferencia 100% en ANE sin memoria GPU, con embeddings FP16 mapeados en memoria (mmap) para minimizar el uso de RAM.
- Soporte de tensor parallelism en dos Macs (TP2 sobre TB4 RDMA) para alcanzar hasta 139,4 tok/s en decodificación.

## Casos de uso

- Asistente de código local en Mac: el modelo genera código a 44-47 tok/s en contexto de 8K con modo thinking, adecuado para autocompletado y revisión en editores sobre un M6 Mac mini de 32 GB sin GPU dedicada.
- Razonamiento matemático y análisis técnico: con AIME al 91,67% y MMLU-Redux al 92,50%, sirve para resolver problemas de matemáticas, lógica y preguntas de dominio experto en local, sin depender de la nube.
- Agente con tool calling: el 82,80% en BFCL v3 permite integrarlo en flujos de llamadas a funciones y APIs, con capacidad de razonamiento multi-paso y contexto de hasta 96K para mantener el estado de la conversación.
- Procesamiento de documentos largos: la ventana de 96K con needle 5/5 permite resumir, extraer y editar contratos, informes o bases de código extensas en un solo paso, con caché KV INT8 que reduce el uso de memoria.
- Despliegue en hardware Apple de gama consumer: el bundle de 9,83 GiB y el pico de 19,9 GiB a 96K permiten ejecutar un modelo de 27B en un Mac mini M6 de 32 GB, útil para prototipos y demos sin infraestructura cloud.
- Servicio de inferencia de bajo consumo: al ejecutarse 100% en ANE con 0 B de GPU, es adecuado para entornos donde la GPU debe quedar libre para otras tareas o donde el consumo energético es crítico.
- Escalado horizontal con TP2: dos Macs M6 de 16 GB conectados por TB4 RDMA alcanzan 139,4 tok/s a 8K y 117,5 tok/s a 96K, lo que permite montar un servidor de inferencia distribuido de bajo coste.
- Evaluación de fidelidad de cuantización: los datos de paridad (401/401 bit-exacta, KL 0,00531) lo convierten en referencia para investigar técnicas de VQ ternaria y QAT de contexto largo.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8 FP16 (PrismML) | Bonsai 2.5 27B (PrismML xhigh) | ANEMLL G4-8 (2,15 bpw) |
|---|---:|---:|---:|
| MMLU-Redux (1.000, think=ON, 32K) | 91,5 | 89,1 | 92,50% (925/1.000) |
| AIME 2025 + 2026 (60, 65K) | 94,6 (AIME26) | 94,2 (AIME26) | 91,67% (55/60) |
| GPQA Diamond (198, 65K) | 90,5 | 87,7 | 85,35% (169/198) |
| BFCL v3 (500, think=off) | no disponible | no disponible | 82,80% |
| IFEval (541, think=off) | no disponible | no disponible | 82,01% (media 4 categorías) |

Métricas de fidelidad de conversión frente al modelo Bonsai 2.5 original: KL de software BF16 0,00531 (mediana 0,00118, top-1 97,12%, ppl 2,3886); KL en ANE M6 (Gate 1) 0,005120 (mediana 0,001087, p99 0,04698, top-1 97,08%); onpolicy_eval KL 0,268 (top-1 89,06%); holdout_agentic KL 0,364 (top-1 87,28%); dev_32k KL 0,538; eval_64k96k KL 0,423 (top-1 86,80%).

Rendimiento medido en M6 Mac mini de 32 GB: decodificación corta a 8K de 43-65 tok/s (JSON 45-65, copy-edit 59, think 43-48, code 44-47; media de 5 tareas 36,6 tok/s incluyendo explain 30,8 y prosa 20,4). Prefill/decodificación a contexto medio-largo: 8K (301,8/32,3), 16K (287,0/24,0), 32K (254,6/26,6), 64K (203,4/30,2), 96K (175,6 tok/s prefill). Con TP2 en dos Macs: hasta 139,4 tok/s a 8K y 117,5 tok/s a 96K; prefill de 1.346 a 854 tok/s entre 8K y 96K.

## Requisitos de hardware

- VRAM estimada: no aplica GPU; el modelo se ejecuta 100% en el Apple Neural Engine con 0 B de memoria GPU.
- RAM estimada: pico de ~19,9 GiB a 96K en un M6 Mac mini de 32 GB; huella del proceso de 1,54 a 4,46 GiB más un delta ANE cableado de ~10,4 a ~15,5 GiB.
- GPU recomendadas: no requiere GPU; hardware objetivo Apple M6 (24 GB o 32 GB+), macOS 27+ y Core AI bonded compile mode 2.
- Cabe en hardware consumer: sí, en Macs con chip M6 de 24 GB o superior; con TP2 cabe en dos Macs M6 de 16 GB (~7,5 y ~6,4 GiB por máquina a 96K).
- Opciones de despliegue: framework anemll-forge con Core AI; no compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato `.aimodel` propietario para ANE.
- Latencia y throughput: compilación en frío en ANE de 19m27s (8 chunks, 44 funciones por chunk), carga en caliente de ~2,6 s; decodificación de 43-65 tok/s a 8K y 24-32 tok/s a 8K-64K; prefill de 302 a 176 tok/s entre 8K y 96K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Rendimiento destacado |
|---|---|---|---|---|---|
| anemll-forge-bonsai-2.5-27B-96K | 27B (cuerpo 24,35B a 2,15 bpw) | 96K | Apache 2.0 | Core AI / ANE (Apple M6) | MMLU-Redux 92,50%, AIME 91,67%, 43-65 tok/s a 8K |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit | 27B | 96K (QAT) | no disponible | MLX (Apple Silicon, GPU) | MMLU-Redux 89,1%, AIME 94,2% (xhigh) |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | safetensors FP16 | MMLU-Redux 91,5%, GPQA Diamond 90,5% |

La comparativa directa con el modelo base MLX y con el Qwen3.8 original muestra que la conversión a ANE mantiene e incluso supera ligeramente el MMLU-Redux del original (92,50% frente a 91,5%), aunque cede en GPQA Diamond (85,35% frente a 90,5%) y en AIME (91,67% frente a 94,6% de AIME26). Frente al Bonsai 2.5 de PrismML en MLX, la versión ANE mejora MMLU-Redux (92,50% frente a 89,1%) pero queda por debajo en AIME (91,67% frente a 94,2%). No se dispone de datos de benchmarks de modelos comparables en formato ANE de otros autores.

## Limitaciones y advertencias

- La cuantización a 2,15 bpw introduce pérdida de fidelidad: la KL on-policy es 0,268 y la top-1 baja al 89,06% frente al modelo nativo, con degradación adicional en contextos largos (KL 0,538 en dev_32k).
- El modelo está atado al hardware Apple M6 y a macOS 27+ con Core AI; no puede ejecutarse en GPU NVIDIA, AMD ni en CPU convencional, lo que limita su portabilidad.
- El formato `.aimodel` y la librería anemll-forge no son estándar: no hay soporte en vLLM, llama.cpp, Ollama ni TGI, y la compilación en frío en ANE tarda 19m27s.
- La ventana de contexto de 96K requiere un Mac con al menos 32 GB de RAM; en configuraciones de 24 GB el contexto máximo práctico es menor.
- Los benchmarks BFCL v3 e IFEval se midieron en modo no-thinking y no son directamente comparables con los resultados nativos `xhigh` de PrismML; además, 5 de las 500 pruebas de BFCL dieron error de harness (400).
- Riesgo de alucinación inherente a los modelos de 27B cuantizados a 2 bits, especialmente en tareas de razonamiento profundo donde la KL aumenta (GPQA Diamond 85,35% frente a 90,5% del FP16).
- No se especifican los idiomas soportados en la información disponible; la cobertura multilingüe no está verificada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y el modelo intermedio de PrismML deben verificarse por separado, ya que sus licencias figuran como no disponibles.
- El rendimiento medido corresponde a un M6 Mac mini de 32 GB; en chips M6 de 24 GB o en generaciones anteriores (M1-M5) el comportamiento no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/anemll/anemll-forge-bonsai-2.5-27B-96K
- Modelo base Bonsai 2.5 (PrismML, MLX 2-bit): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de cuantización citada en la model card: `docs/QUANTIZATION.md` (incluida en el repositorio del modelo)
