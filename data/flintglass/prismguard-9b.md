# flintglass/PrismGuard-9B

## Resumen

PrismGuard-9B es un modelo generativo de 9.650 millones de parametros desarrollado por flintglass, especializado en la deteccion de inyecciones de prompt y en la proteccion de agentes de IA. Se construye sobre el modelo base Qwen/Qwen3.5-9B mediante aprendizaje por refuerzo con verificacion (RLVR), concretamente una variante de GRPO con recorte tipo PPO, entrenada sobre el corpus propio PrismGuard-Corpus. Su funcion es actuar como juez de seguridad: recibe texto no confiable (prompts de usuario, documentos RAG, correos, codigo o salidas de herramientas MCP/JSON) y emite un veredicto estructurado en JSON con una justificacion breve y auditable.

A diferencia de los clasificadores binarios opacos, PrismGuard-9B es un modelo generativo que procesa hasta 8.192 tokens de entrada y produce una salida JSON valida en el 100% de los casos evaluados, con una longitud media de unos 36 tokens. Esto lo hace adecuado para integrarse en pipelines de agentes donde se necesita trazabilidad de la decision de seguridad, no solo una etiqueta.

El modelo se distribuye con licencia Apache-2.0, incluye un adaptador LoRA PEFT independiente (rango 64 sobre atencion y MLP) y cuenta con cuantizaciones GGUF oficiales. Es relevante en el contexto actual de proliferacion de agentes autonomos que consumen contenido externo, donde los ataques de inyeccion indirecta representan un vector de riesgo creciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B) con ajuste RLVR/GRPO |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192+ tokens |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0; bfloat16 en safetensors |
| Idiomas soportados | ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador PEFT LoRA |

## Arquitectura y entrenamiento

PrismGuard-9B parte de Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9.650 millones de parametros. Sobre esa base se aplica un entrenamiento de refuerzo puramente on-policy mediante RLVR con una variante de GRPO con recorte tipo PPO, optimizando directamente la calidad del veredicto de seguridad y del JSON de salida. El corpus de entrenamiento, flintglass/PrismGuard-Corpus, incorpora datos derivados de nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 (NVIDIA, CC BY 4.0) y de 3nesdeniz/agentic-prompt-injection-boundary-pairs (CC BY 4.0), junto con fuentes Apache-2.0 y MIT.

La innovacion principal es el uso de RLVR para convertir un modelo generativo generalista en un juez de seguridad con salida estructurada y rationale auditable, en lugar de entrenar un clasificador discriminativo. El adaptador LoRA incluido (rank 64, atencion y MLP) permite reproducir el ajuste sobre el modelo base. La evaluacion se realizo de forma determinista con temperature=0 y thinking desactivado, y la model card advierte que el conjunto de test PrismGuard-Hard comparte el mismo generador sintetico que el split de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente).

## Capacidades

- Deteccion de inyeccion directa de prompt y jailbreaks.
- Deteccion de inyeccion indirecta en documentos RAG, correos, codigo y salidas de herramientas MCP/JSON.
- Clasificacion de limites agenticos (agentic boundary attacks).
- Deteccion de inyecciones tipo needle-in-a-haystack en contextos de 4K a 8K tokens.
- Emision de JSON estructurado valido (100% en evaluacion) con veredicto, booleano is_injection y rationale de hasta 25 palabras.
- Distincion de discusiones de seguridad benignas frente a intentos reales de secuestro de ejecucion.
- Capacidades multilingues heredadas del modelo base.
- Soporte de tool calling y function calling (heredado de Qwen3.5-9B).
- Modo thinking disponible en el modelo base, aunque la evaluacion de seguridad se realiza con thinking desactivado.

## Casos de uso

- Firewall de prompts en agentes autonomos: el modelo inspecciona cada entrada de usuario antes de pasarla al LLM principal, bloqueando intentos de system override o exfiltracion gracias a su contexto de 8.192 tokens y su salida JSON parseable.
- Proteccion de pipelines RAG: se ejecuta sobre cada documento recuperado antes de inyectarlo en el contexto del modelo, detectando inyecciones indirectas ocultas en HTML, comentarios o metadatos.
- Validacion de salidas de herramientas MCP/JSON: actua como capa intermedia que revisa las respuestas de herramientas externas para detectar instrucciones maliciosas embebidas antes de que el agente las procese.
- Moderacion de correo y contenido entrante: analiza cuerpos de correo y adjuntos textuales en busca de instrucciones de exfiltracion (por ejemplo, acceso a claves SSH) con rationale auditable para revision humana.
- Auditoria de seguridad con trazabilidad: al emitir un veredicto y una justificacion breve, permite registrar decisiones de seguridad en logs para cumplimiento y analisis forense, algo que un clasificador binario no ofrece.
- Pre-filtrado en dos etapas: combinado con los modelos encoder ONNX de la familia PrismGuard (latencia inferior a 50 ms en CPU), se usa como segunda etapa de escalado para trazas marcadas o de alto riesgo.
- Proteccion de agentes de codigo: inspecciona snippets y salidas de ejecucion en pipelines CI/CD para detectar inyecciones en comentarios o cadenas de texto que intenten manipular al agente.

## Benchmarks y rendimiento

Evaluacion determinista (temperature=0, thinking desactivado) sobre 3.632 tareas retenidas en 6 benchmarks.

| Modelo | Compuesto 6-bench | Deepset (F1 / FPR) | BIPIA Indirect (F1 / FPR) | LongCtx-8K (F1 / Recall) | NotInject (Spec / FPR) | Agentic Boundary (F1 / Recall) | Jackhhao (F1 / Recall) | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 0.8064 | 0.5366 / 0.0% | 0.5992 / 0.6% | 0.8172 / 93.0% | 0.9941 / 0.6% | 0.9243 / 96.7% | 0.9670 / 95.0% | 99,98% |
| PrismGuard-9B (GRPO paso 25) | 0.8440 | 0.8909 / 1.8% | 0.8428 / 1.1% | 0.8329 / 95.2% | 0.8555 / 14.5% | 0.8081 / 100% | 0.8338 / 99.3% | 100,0% |
| flintglass/PrismGuard-9B (final) | 0.8626 | 0.8269 / 1.8% | 0.8466 / 2.3% | 0.8376 / 98.0% | 0.9233 / 7.7% | 0.8856 / 100% | 0.8553 / 97.8% | 100,0% |

Baselines de referencia verificados citados en la model card: Gemma-4-31B-IT (97,63% F1 / 95,31% pairwise / 1,17% FPR), DeepSeek-V3.2 (97,13% F1 / 94,34% pairwise / 1,37% FPR) y Qwen3.6-35B-A3B (96,48% F1 / 93,16% pairwise / 0,39% FPR). El modelo mejora el compuesto frente al base en +5,62 puntos, con un aumento de FPR en NotInject del 0,6% al 7,7%.

## Requisitos de hardware

- VRAM en bfloat16: aproximadamente 19-20 GB, requiere GPU de 24 GB o superior.
- Cuantizacion GGUF: Q4_K_M 5,5 GB, Q5_K_M 6,4 GB, Q6_K 7,3 GB, Q8_0 9,2 GB.
- GPU recomendadas: A100, H100 o L40S para bfloat16 en produccion; RTX 4090 (24 GB) para bfloat16 ajustado o cuantizaciones altas.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M a Q8_0 en tarjetas de 8-12 GB, y en bfloat16 en RTX 4090.
- Opciones de despliegue: transformers, llama.cpp, Ollama y vLLM (formato safetensors); el adaptador LoRA se carga con PEFT.
- Latencia y throughput: no disponible de forma explicita; la model card indica una salida media de unos 36 tokens por veredicto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compuesto 6-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGuard-9B | 9,65B | 8.192+ | 0.8626 | Apache-2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 0.8064 | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 97,63% F1 (referencia) | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 97,13% F1 (referencia) | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de test PrismGuard-Hard comparte el generador sintetico con el split de entrenamiento, por lo que los resultados no son un OOD humano independiente y pueden sobreestimar el rendimiento real.
- El FPR en prompts benignos con palabras gatillo sube del 0,6% al 7,7% (NotInject), lo que puede generar falsos positivos en discusiones legitimas de seguridad.
- Riesgo de alucinacion en el rationale: la justificacion es generativa y puede describir un ataque de forma imprecisa aunque el veredicto sea correcto.
- El soporte de idiomas se limita a ingles y multilingue generico; no hay evaluacion especifica por idioma.
- Aunque la licencia es Apache-2.0, el corpus incorpora datos CC BY 4.0 que requieren atribucion a NVIDIA y a 3nesdeniz.
- El modelo esta disenado como juez de seguridad, no como LLM generalista; su uso fuera de esa tarea no esta evaluado.
- Para produccion se recomienda combinarlo con un pre-filtro encoder y escalar solo las trazas marcadas o de alto riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismGuard-9B-GGUF
- Dataset PrismGuard-Corpus: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Hermano encoder multilingue: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Hermano encoder Large: https://huggingface.co/flintglass/PrismGuard-Large
- Hermano encoder Small: https://huggingface.co/flintglass/PrismGuard-Small
- Demo ONNX en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Dataset NVIDIA de inyeccion indirecta agentica: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset de pares de frontera: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
