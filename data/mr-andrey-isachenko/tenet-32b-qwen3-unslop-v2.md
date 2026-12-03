# mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2

## Resumen

Tenet-32B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-32B publicado por mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona. El modelo aplica un pipeline propio denominado Tenet v2, que combina tecnicas de edicion de subespacios (Lancet Surgery), entrenamiento con GRPO y cuantizacion mixta protegida por CKA, con el objetivo de preservar la integridad del razonamiento en modo thinking (``) mientras se eliminan comportamientos de rechazo excesivo (abliterated/uncensored) y se mejora la calidad de las respuestas conversacionales (unslop).

Arquitectonicamente hereda la estructura de Qwen3-32B: un transformer denso de 32.762 millones de parametros, sin mezcla de expertos, con capacidad de razonamiento explicito y soporte multilingue. El autor declara licencia Apache 2.0 y publica pesos en safetensors (BF16/FP8) y GGUF (incluyendo una escalera de cuantizaciones protegidas). El modelo esta orientado a uso agentico, tool calling, generacion de codigo y SQL, y conversacion multi-turno.

Su relevancia actual radica en que ofrece una alternativa "desbloqueada" y con razonamiento preservado sobre una base solida de 32B, con artefactos de cuantizacion calibrados para despliegue en vLLM, llama.cpp, Ollama y LM Studio, y con un conjunto de benchmarks publicados por el propio autor sobre 3.566 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-32B, no confirmada) |
| Tipos de cuantizacion | BF16, FP8 (E4M3), GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; receta CKA mixta a 4.952 bpw |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/FP8) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-32B, un transformer denso con atencion estandar y modo de razonamiento explicito. Sobre esa base, el autor aplica el pipeline Tenet v2, compuesto por cuatro etapas segun la model card: H15 (Phase-Segmented Tri-Anchor Lancet Surgery), que separa los tokens de deliberacion dentro de `` de los tokens de superficie posteriores a `` y protege anclas ortonormales de autocorreccion de CoT, razonamiento formal y tool/SQL en capas seleccionadas [30, 42, 46, 45, 48, 24] con restauracion de norma L2 por fila; H16 (Dual-Window Length-Calibrated Gated GRPO), que entrena con una ventana asimetrica gaussiana de calibracion de longitud y proyeccion LoRA ortogonal, con `merged_lora_count == 0`; H14+ (CKA Mixed-Precision GGUF), que protege capas Q8_0 [0, 42, 46, 48, 63] y Q6_K [24, ...] en la receta de 4.952 bpw; y H17 (24-Seed Arena House Verification), una verificacion multi-semilla sobre 24 artefactos.

El autor declara que el modelo ha sido calibrado y evaluado con vLLM OpenEvals sobre 3.566 prompts, y que los artefactos BF16/FP8, GGUF F16 y GGUF CKA-Q4_K_M alcanzan 100.0 HP (24/24 artefactos validos, 100% de integridad de CoT en ``).
- Razonamiento y matematicas: resuelve problemas de MATH-500 y GSM8K con CoT.
- Generacion de codigo y SQL, incluyendo consultas de solo lectura verificadas (6/6 en el gate SQL del autor).
- Tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y agentes: el pipeline protege anclas de tool/SQL y de autocorreccion de CoT.
- Multilingue limitado a en, zh y ru segun la model card.
- Modo "abliterated/uncensored": reduccion de rechazos en respuestas.
- "Unslop": reduccion de muletillas y respuestas genericas.
- Compatible con endpoints (tag `endpoints_compatible`) y con text-generation-inference.
- FP8 E4M3 listo para despliegue (Crest=4.3593, re-leakage FP8=2.5579%).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento interno y respuestas menos genericas gracias al ajuste unslop; el modo thinking permite auditar la deliberacion antes de responder.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, tests o revisiones de codigo, con la ventaja de que el pipeline preserva anclas de razonamiento formal.
- Asistentes de analisis de datos y SQL: el autor valida 6/6 en SQL de solo lectura; el modelo es adecuado para generar consultas analiticas sobre esquemas y para tareas de "incident SQL" (dataset Tenet-Incident-SQL-RLVR).
- Agentes autonomos multi-paso: el soporte de tool calling y la proteccion de anclas de tool/SQL lo hacen adecuado para orquestacion de herramientas en entornos controlados.
- Razonamiento matematico asistido: con 74,8% en MATH-500 y 92,19% de accuracy en GSM8K, sirve para tutoria matematica y resolucion de problemas paso a paso.
- Despliegue en hardware de gama consumer: la escalera GGUF (IQ4_XS a Q8_0) y la receta CKA-Q4_K_M a 4.952 bpw permiten ejecutarlo en GPUs con VRAM limitada via Ollama, llama.cpp o LM Studio.
- Investigacion sobre alineacion y edicion de subespacios: los datasets y el pipeline publicados permiten reproducir experimentos de ablacion y de preservacion de CoT.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; `verified: false` en la model card):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,844732 |
| IFEval | Instruction-level Strict Accuracy | 0,888489 |
| MATH-500 | Accuracy | 0,748 |
| GSM8K | Strict Match | 0,809704 |
| GSM8K | Accuracy | 0,921911 |
| GSM8K | Flexible Extract | 0,921911 |
| GPQA Diamond | Accuracy (zero-shot) | 0,40404 |
| MMLU-Pro | Accuracy | 0,654762 |

No se han publicado en la informacion disponible resultados de HumanEval ni comparaciones directas con otros modelos en formato de tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 65 GB solo para pesos (32,76B parametros x 2 bytes); en FP8, unos 33 GB; en GGUF Q8_0, unos 35 GB; en Q6_K, unos 27 GB; en Q5_K_M, unos 23 GB; en Q4_K_M, unos 19-20 GB; en IQ4_XS, unos 17-18 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16; A100 40 GB, L40S 48 GB o RTX 6000 Ada para FP8; RTX 4090 24 GB para Q4_K_M/Q5_K_M con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 24 GB con cuantizaciones Q4_K_M o inferiores y contexto limitado; en RTX 3090 24 GB de forma similar; en GPUs de 16 GB solo con IQ4_XS y contexto reducido.
- Opciones de despliegue: vLLM (formato recomendado por el autor para BF16/FP8), llama.cpp (`llama-cli -ngl 99 -c 16384 -cnv`), Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio y text-generation-inference.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 | 32,76B (denso) | no disponible | Apache 2.0 | Fine-tune abliterated/unslop con CoT preservado; benchmarks propios |
| Qwen/Qwen3-32B | 32,76B (denso) | no disponible en esta ficha | Apache 2.0 | Modelo base; referencia directa |
| Alternativas de 32B abliterated/uncensored | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Los benchmarks estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- El ajuste "abliterated/uncensored" reduce los rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o danino; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de 32B, especialmente en GPQA Diamond (40,4%) y MMLU-Pro (65,5%), donde el rendimiento es moderado.
- Idiomas soportados limitados a en, zh y ru segun la model card; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion proporcionada; no debe asumirse la de Qwen3-32B sin verificacion.
- El autor advierte que los cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet; se recomienda usar exclusivamente los GGUF oficiales protegidos por CKA.
- El pipeline incluye modificaciones de subespacios (Lancet Surgery) que pueden alterar comportamientos no documentados; conviene validar en el dominio de uso antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3-32B deben respetarse igualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Repositorio del laboratorio: https://github.com/mrAndreyIsachenko/tenet-lab
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
