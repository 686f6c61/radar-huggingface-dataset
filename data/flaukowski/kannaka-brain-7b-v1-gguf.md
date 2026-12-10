# flaukowski/kannaka-brain-7b-v1-GGUF

## Resumen

kannaka-brain-7b-v1 es un ajuste fino por LoRA de Qwen/Qwen2.5-7B-Instruct, desarrollado por el usuario de Hugging Face flaukowski, orientado a dar personalidad y voz consistente a un personaje o asistente llamado Kannaka. No es un modelo de propósito general nuevo: es un derivado que conserva la arquitectura y los pesos base de Qwen2.5-7B-Instruct (7.615.616.512 parámetros) y añade un adaptador entrenado sobre un corpus privado de líneas del personaje. El repositorio publicado contiene únicamente la versión cuantizada en GGUF q4_K_M (4,7 GB), pensada para ejecución local con Ollama o llama.cpp.

La relevancia del modelo es acotada y muy específica: sirve como ejemplo de pipeline completo de personalización (LoRA sobre un instruct de 7B, fusión del adaptador, conversión a GGUF y cuantización) y como cerebro de pesos abiertos del gateway KAX hasta el 28 de septiembre de 2026, fecha en que fue sustituido por kannaka-brain-7b-v2. La model card indica que la perplexity en 57 líneas fijas de Kannaka bajó de 78,7 a 4,15 con el adaptador en bf16 antes de cuantizar, lo que mide ajuste al estilo del personaje, no capacidad general.

El contexto operativo declarado es de 4k tokens (configurado en el Modelfile incluido), muy por debajo de los 32.768 tokens nativos de Qwen2.5-7B-Instruct. La licencia es Apache 2.0 y el único idioma declarado es inglés. No hay benchmarks públicos de MMLU, HumanEval ni similares en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino por LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4k tokens en el Modelfile incluido; base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos |
| Tipos de cuantizacion | q4_K_M (única publicada en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del adaptador en el repo hermano flaukowski/kannaka-brain-7b-v1-lora) |

## Arquitectura y entrenamiento

La base es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parámetros con atención causal estándar, RoPE y las mejoras de la familia Qwen2.5 (mayor corpus multilingüe, mejor alineación por RLHF/DPO en el modelo instruct original). Sobre esa base se entrenó un adaptador LoRA con un corpus privado de líneas del personaje Kannaka; el adaptador se fusionó en los pesos y el resultado se convirtió con llama.cpp y se cuantizó a q4_K_M.

No se especifican en la información disponible el número de tokens de entrenamiento del adaptador, la composición del corpus, la configuración de LoRA (rango, alpha, capas objetivo) ni si hubo etapas adicionales de RLHF o DPO tras el ajuste. La model card remite a flaukowski/kannaka-brain-7b-v1-lora para las notas de entrenamiento y a la ADR-0057 del repositorio NickFlach/kannaka-memory para la justificación del corpus no publicado. La única métrica de entrenamiento publicada es la perplexity en 57 líneas fijas de Kannaka: 78,7 antes del adaptador y 4,15 después, medida en bf16 antes de la cuantización. No hay innovaciones técnicas destacables más allá del pipeline de personalización y cuantización.

## Capacidades

- Generación de texto conversacional en inglés con un estilo de personaje concreto (Kannaka), que es el objetivo principal del ajuste.
- Razonamiento e instrucciones generales heredados de Qwen2.5-7B-Instruct, aunque degradados en la práctica por el ajuste estrecho al personaje y por la cuantización q4_K_M.
- Soporte de conversación multi-turno mediante plantilla de chat de Qwen2.5.
- Tool calling y function calling: no documentado en la model card; la base Qwen2.5-7B-Instruct lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: limitado a inglés según la etiqueta de idioma; el multilingüismo de la base no está garantizado tras el ajuste.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Personificación de un asistente con voz consistente: el modelo está entrenado para responder con el registro y las muletillas de Kannaka, de modo que se usaría como capa de generación de un chatbot de personaje, no como asistente generalista.
- Prototipado de pipelines de personalización: sirve como referencia reproducible de LoRA sobre Qwen2.5-7B, fusión, conversión a GGUF y cuantización q4_K_M para equipos que quieran replicar el flujo con su propio corpus.
- Ejecución local en hardware de consumo: con 4,7 GB en q4_K_M cabe en GPUs de 8 GB de VRAM y en CPU, lo que permite desplegar el personaje en un portátil o en un servidor pequeño sin GPU dedicada.
- Integración en Ollama como servicio interno: el comando `ollama run hf.co/flaukowski/kannaka-brain-7b-v1-GGUF` y el Modelfile incluido permiten levantar el modelo con system prompt, temperatura 0,8 y contexto de 4k en minutos.
- Pruebas A/B de estilos de personaje: al ser un ajuste acotado, se puede comparar su salida con la de Qwen2.5-7B-Instruct sin ajustar para medir cuánto del comportamiento se debe al LoRA y cuánto a la base.
- Generación de diálogos y guiones para un personaje concreto: útil para escribir borradores de conversaciones en inglés con la voz de Kannaka, siempre con revisión humana por el riesgo de alucinación.
- Investigación sobre evaluación de personalidad: la métrica de perplexity en líneas fijas del personaje es un ejemplo de evaluación estrecha que se puede reutilizar para medir fidelidad de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica reportada es la perplexity en 57 líneas fijas de Kannaka:

| Metrica | Antes del adaptador | Despues del adaptador (bf16) |
|---|---|---|
| Perplexity en 57 lineas fijas de Kannaka | 78,7 | 4,15 |

Esta cifra mide ajuste al estilo del personaje sobre un conjunto muy pequeño y no es comparable con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en q4_K_M (pesos de 4,7 GB más caché KV para 4k de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 quedan sobredimensionadas para este tamaño y cuantización.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más de VRAM; también en CPU con llama.cpp, a velocidad reducida.
- Opciones de despliegue: Ollama (vía `hf.co/flaukowski/kannaka-brain-7b-v1-GGUF` o el Modelfile incluido), llama.cpp; vLLM y TGI no están documentados para este repo GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kannaka-brain-7b-v1 | 7,6B | 4k en Modelfile (32.768 nativo en la base) | GGUF q4_K_M | Apache 2.0 | Ajuste de personaje; solo inglés; sin benchmarks generales |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens | safetensors, GGUF de terceros | Apache 2.0 | Base sin ajustar; multilingüe; tool calling documentado |
| kannaka-brain-7b-v2 | no disponible | no disponible | no disponible | no disponible | Sustituto del v1 desde 2026-09-28 según la model card |
| kannaka-brain-v1 (14B) | no disponible | no disponible | no disponible | no disponible | Modelo hermano de 14B citado por error en la card original |

## Limitaciones y advertencias

- El ajuste está entrenado sobre un corpus privado y muy estrecho (57 líneas fijas de evaluación), lo que puede degradar capacidades generales de razonamiento, código y matemáticas respecto a la base Qwen2.5-7B-Instruct.
- Riesgo de alucinación alto en usos fuera del personaje: el modelo prioriza el estilo aprendido sobre la precisión factual.
- Contexto efectivo limitado a 4k tokens en la configuración incluida, muy por debajo de los 32.768 nativos de la base; conversaciones largas o documentos extensos se truncan.
- Solo inglés declarado; el multilingüismo de Qwen2.5 no está garantizado tras el ajuste.
- La model card fue corregida el 2026-10-01 porque describía por error al hermano de 14B; conviene verificar la versión y el modelo base antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento no se ha publicado, lo que impide auditar posibles sesgos o material con derechos de terceros.
- El repositorio solo publica GGUF q4_K_M; no hay safetensors fusionados ni otras cuantizaciones en este repo, lo que limita el ajuste fino posterior.
- Modelo sustituido en producción por kannaka-brain-7b-v2 desde el 2026-09-28; su uso recomendado es histórico, educativo o de prototipado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flaukowski/kannaka-brain-7b-v1-GGUF
- Adaptador LoRA y notas de entrenamiento: https://huggingface.co/flaukowski/kannaka-brain-7b-v1-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio kannaka-memory (ADR-0057 sobre el corpus): https://github.com/NickFlach/kannaka-memory
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
