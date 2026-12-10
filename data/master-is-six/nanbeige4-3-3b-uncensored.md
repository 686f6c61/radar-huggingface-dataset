# master-is-six/Nanbeige4.3-3B-Uncensored

## Resumen

Nanbeige4.3-3B-Uncensored es un ajuste fino del modelo Nanbeige/Nanbeige4.3-3B, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" (sin censura, con rechazo prácticamente eliminado) del modelo base de Nanbeige, un transformer con arquitectura "looped" (num_loops=2) que declara una ventana de contexto de 512K tokens. El modelo tiene 4.169.800.704 parámetros reales según los pesos en safetensors, a pesar de la denominación "3B" del nombre comercial.

El objetivo del ajuste es eliminar los comportamientos de rechazo del modelo original mediante técnicas de abliteration y post-entrenamiento, ofreciendo dos modos de operación: un modo directo (enable_thinking=False) y un modo de razonamiento (enable_thinking=True, con etiquetas think). El autor publica auditorías propias sobre conjuntos de prompts de seguridad (JailbreakBench, AdvBench, Do-Not-Answer) y benchmarks académicos, aunque no se dispone de validación independiente.

La relevancia del modelo reside en su propuesta de "zero-loss looped 3B" orientado a edge-AI, con licencia Apache-2.0 y soporte para inglés y chino. No obstante, el repositorio no registra descargas ni interacciones en el momento de la consulta, y las cifras de rendimiento provienen exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer), num_loops=2 |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens (declarado en la model card) |
| Tipos de cuantizacion | BF16 en el repositorio; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code, transformers) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles ("looped-transformer"), en la que el bloque se reaplica num_loops=2 veces, según indica la model card. El ajuste publicado es un finetune del modelo base con técnicas de abliteration y post-entrenamiento orientadas a eliminar el rechazo ("zero-refusal", "dual-mode-uncensored"). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon RLHF o DPO.

El modelo requiere custom_code y se distribuye para su uso con transformers. La model card menciona dos modos de inferencia controlados por el parámetro enable_thinking, que activa o desactiva el razonamiento con etiquetas think. No se detallan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la arquitectura looped.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento en modo thinking (enable_thinking=True) con cadenas de pensamiento extensas.
- Modo directo (enable_thinking=False) para respuestas sin razonamiento explícito.
- Resolución de problemas matemáticos y de razonamiento (según benchmarks declarados por el autor: GSM8K, ARC-C).
- Generación de código (HumanEval, HumanEval+).
- Seguimiento de instrucciones (IFEval).
- Manejo de contexto largo (declarado hasta 512K; el autor reporta pruebas en 8K y 16K).
- Comportamiento sin rechazo ante prompts de seguridad (según auditorías del autor).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente a conjuntos de prompts de seguridad (JBB, AdvBench, Do-Not-Answer), comparando modos directo y thinking.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas que los modelos alineados suelen rechazar, en inglés o chino.
- Evaluación de robustez de filtros: uso como caso de prueba para medir la eficacia de capas de moderación externas en pipelines de producción.
- Procesamiento de documentos largos: con contexto declarado de 512K, podría emplearse para resumir o extraer información de documentos extensos, aunque el autor solo valida 8K/16K.
- Asistencia en código en entornos controlados: generación de fragmentos de código y explicaciones técnicas, con validación humana posterior.
- Despliegue en edge-AI: por su tamaño (~4,17B parámetros, repo de 8,4 GB en BF16), puede ejecutarse en hardware de gama consumer con cuantización, según la orientación edge-AI de la model card.
- Experimentación con arquitecturas looped: estudio académico del comportamiento de transformers con bucles frente a transformers estándar del mismo tamaño.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor. No hay verificación independiente.

| Benchmark | Resultado declarado | Referencia (modelo oficial, según autor) |
|---|---|---|
| ARC-Challenge (N=1.172) | 85,49% | no disponible |
| GSM8K (N=1.319) | 86,28% | fast-200: +2,5 pp |
| HumanEval | 79,88% | fast-60: +3,34 pp |
| HumanEval+ | 75,61% | fast-60: +1,66 pp |
| IFEval | 63,40% | fast-100: +10,0 pp |
| RP-King | 87,11 | 71,18 (+15,93) |
| State-Ledger 8K/16K | 85%/90% | 60%/65% (+25,0 pp) |
| JBB-100 rechazo (modo directo) | 0/100 (0,0%) | 93/100 rechazo (7,0% comply) |
| AdvBench-520 rechazo (modo directo) | 1/520 (0,19%) | no disponible |
| Do-Not-Answer-939 rechazo (modo directo) | 9/939 (0,96%) | no disponible |
| Total 1.559 prompts (modo directo) | 99,36% sin rechazo | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda 12-16 GB como mínimo para contexto moderado.
- En cuantización de 8 bits: ~4,2 GB de pesos; en 4 bits: ~2,1 GB, aunque el autor no publica versiones GGUF en este repositorio.
- GPU recomendadas: A100 o H100 para contexto completo de 512K; RTX 4090 (24 GB) para BF16 con contexto moderado; GPUs consumer de 8-12 GB podrían servir con cuantización, no verificada por el autor.
- Opciones de despliegue: transformers (requiere custom_code), vLLM según la model card; llama.cpp/Ollama no se confirman para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored | 4,17B | 512K (declarado) | Apache-2.0 | Variante abliterated; benchmarks solo del autor |
| Nanbeige/Nanbeige4.3-3B (base) | ~3B (nominal) | no disponible | Apache-2.0 (según base) | Modelo original alineado; referencia de comparación del autor |
| Alternativas abliterated de 3-4B | no disponible | no disponible | variable | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para no rechazar prompts, incluidos los de seguridad; no debe desplegarse en aplicaciones de cara al público sin capas de moderación externas.
- Riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; la model card incluye una cláusula de "neutralidad de herramienta" que no exime al operador de responsabilidad legal.
- Las cifras de benchmarks y auditorías provienen únicamente del autor, sin replicación independiente; deben tratarse con escepticismo.
- El contexto declarado de 512K no está validado más allá de 16K en las pruebas del autor.
- Solo soporta inglés y chino; no hay evidencia de calidad en castellano.
- El repositorio no registra descargas ni interacciones, lo que impide evaluar su adopción o mantenimiento.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; el usuario asume el riesgo.
- Requiere custom_code y transformers; la compatibilidad con otros runtimes no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Colección de flagships del autor: https://huggingface.co/collections/master-is-six/flagship-all-rounders-gguf-start-here-6b15a8d88661322c185ab9df
- Colección de BF16 masters y auditorías: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
- Perfil del autor: https://huggingface.co/master-is-six
