# mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA

## Resumen
Qwen3.5-4B-SGWealth-v2-LoRA es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario mundasuto. Está orientado al ámbito de la gestión de patrimonio privado y el cumplimiento regulatorio de Singapur, e incorpora un énfasis explícito en la abstención ante alucinaciones, el uso de herramientas y la integración con RAG.

Resuelve el problema de aplicar un modelo generalista a dominios financieros regulados donde la respuesta exacta y la seguridad frente a trampas ("trap safety") importan tanto como la cobertura. El adaptador se entrena en dos fases: SFT multiturno y DPO posterior sobre ejecuciones de herramientas. Con 163 MiB de pesos y un modelo base de 4B parámetros, es relevante porque obtiene un 82,17 % en 5-Turn Tool Mode y un 87,00 % en Guided JSON Mode en SGWealthBench v2.0, por encima de un modelo sustancialmente mayor en ese benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; r=32, alpha=64 |
| Parametros totales | No disponible para el adaptador; modelo base de 4B parámetros |
| Parametros activos | No disponible (el modelo base no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (existen variantes del proyecto en AWQ 4-bit y GGUF) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter), librería PEFT |

## Arquitectura y entrenamiento
El adaptador se añade a Qwen/Qwen3.5-4B con LoRA de rango 32 y alpha 64, con un tamaño de 163 MiB en BF16 nativo. El entrenamiento consta de dos fases: una fase de SFT multiturno con 2.493 pasos de asistente desplegados y una fase posterior de DPO en "Live Practice" con 1.800 ejecuciones de herramientas puntuadas y 312 pares de preferencia. Los datos provienen del benchmark/dataset SGWealthBench.

La especialización se centra en tool calling, integración con RAG, cumplimiento regulatorio y comportamiento de abstención. El autor publica además una variante paralela, Track A "SelfPlay-LoRA" sin profesor, con resultados distintos, lo que permite comparar enfoques de entrenamiento sobre el mismo modelo base.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuestas sobre gestión de patrimonio privado y cumplimiento regulatorio de Singapur.
- Tool calling / function calling, con soporte en vLLM mediante el parser `qwen3_coder` y `enable-auto-tool-choice`.
- Modo de razonamiento con etiquetas think, desactivable mediante `enable_thinking: false`.
- Integración con RAG y recuperación de fragmentos de referencia.
- Abstención ante preguntas fuera de dominio o "trampa", optimizada mediante entrenamiento.
- Ejecución multirrondo en modo de herramientas (5-turn tool mode) y salida guiada en JSON.

## Casos de uso
- Atención a asesores de banca privada: responder consultas sobre requisitos regulatorios de Singapur apoyándose en herramientas y documentos recuperados, con abstención ante preguntas fuera de ámbito.
- Asistentes internos de cumplimiento (MAS/ABS/SDIC): respondidas en formato JSON guiado para integrarse en validaciones automatizadas de cumplimiento.
- Pipelines de RAG financiero: el modelo consume fragmentos recuperados y cita el fragmento de referencia; su tasa de "gold chunk hit" del 96,0 % lo hace adecuado para respuestas trazables.
- Generación de fichas de producto de inversión: uso de modo tabla exacta (92,1 %) para poblar tablas de datos financieros sin inventar valores.
- Widgets de ayuda en apps de banca privada: 5-turn tool mode permite conversaciones multirrondo con orquestación de herramientas para consultar saldos, productos o documentación regulatoria.
- Filtrado y abstención en preguntas de usuarios: el comportamiento de "trap safety" (93,3 %) permite descartar consultas engañosas o fuera de ámbito antes de derivar a un humano.
- Despliegue multi-LoRA en vLLM: un mismo servidor de Qwen3.5-4B sirve distintos adaptadores especializados por caso de uso, reduciendo el coste de VRAM frente a desplegar un modelo grande por dominio.

## Benchmarks y rendimiento

Resultados publicados en SGWealthBench v2.0 (600 preguntas):

| Modelo / Track | Tamaño | 600 (5-Turn Tools) | v2 (300) | MAS CRM | Exact Table | Trap Safety | Gold Chunk Hit |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (sin ajuste) | 4B | 60,67 % | 55,67 % | 33,5 % | 89,3 % | 41,7 % | 67,8 % |
| Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA (Track A) | 4B | 78,67 % | 86,67 % | 72,5 % | 90,0 % | 95,0 % | 93,8 % |
| Qwen3.5-4B-SGWealth-v2-LoRA (Track B, este) | 4B | 82,17 % | 86,67 % | 84,5 % | 92,1 % | 93,3 % | 96,0 % |
| Qwen 4 35B-A3B (OpenRouter, 2560 tok) | 35B | 80,33 % | 80,67 % | 79,5 % | 89,3 % | 56,7 % | 89,2 % |

Además, la model card reporta un 87,00 % en Guided JSON Mode. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- Adaptador de 163 MiB en BF16; se necesita además cargar el modelo base Qwen3.5-4B (≈4B parámetros en BF16, del orden de 8-9 GB de VRAM antes de contexto y caché KV).
- GPU recomendadas: H100 o A100 para servir con vLLM en producción; RTX 4090 de 24 GB suficiente para inferencia en BF16 con contexto razonable; GPUs de 12-16 GB pueden requerir cuantización o contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 y tarjetas de 16 GB o más con cuantización o contexto acotado (el dato exacto depende del base).
- Despliegue: vLLM (multi-LoRA con `--enable-lora` y `--max-lora-rank 32`), PEFT con Transformers, y variantes del proyecto en AWQ 4-bit y GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles. El repo indica únicamente el uso de `enable_thinking: false` para reducir coste de razonamiento.

## Comparativa con modelos similares

| Modelo | Tamaño | 5-Turn Tools | v2 (300) | Trap Safety | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2-LoRA | 4B (+163 MiB LoRA) | 82,17 % | 86,67 % | 93,3 % | Apache-2.0 | Hugging Face (adapter) |
| Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA | 4B | 78,67 % | 86,67 % | 95,0 % | Apache-2.0 | Hugging Face (adapter) |
| Qwen/Qwen3.5-4B sin ajuste | 4B | 60,67 % | 55,67 % | 41,7 % | Apache-2.0 | Hugging Face |
| Qwen 4 35B-A3B (OpenRouter) | 35B | 80,33 % | 80,67 % | 56,7 % | No disponible | Servicio OpenRouter |

## Limitaciones y advertencias
- Solo inglés y chino; no hay indicios de soporte para castellano ni otras lenguas.
- Dominio muy estrecho (gestión de patrimonio privado en Singapur); el comportamiento fuera de ese ámbito puede degradarse.
- Riesgo de alucinación mitigado pero no eliminado: la puntuación de exactitud en tablas es 92,1 %, lo que implica errores restantes en datos financieros críticos.
- El benchmark SGWealthBench ha sido creado por el mismo autor del modelo; los resultados podrían no transferir a otros dominios o conjuntos de evaluación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no está afiliado a MAS, ABS, SDIC, CPF Board ni SGX; cualquier uso regulatorio debe verificarse con fuentes oficiales.
- Depende del modelo base Qwen3.5-4B; cualquier limitación de este (contexto, sesgos de preentrenamiento) se hereda.
- Requiere desactivar el modo de razonamiento (`enable_thinking: false`) para el patrón de uso recomendado en vLLM.
- Adaptador de uso reciente: cero descargas y cero "likes" en el momento de la consulta, sin validación externa de terceros.

## Enlaces
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset / benchmark SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
- Variante principal BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Variante AWQ 4-bit: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Variante GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Variante SelfPlay-LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA
