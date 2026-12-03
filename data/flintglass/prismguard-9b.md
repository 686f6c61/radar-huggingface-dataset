# flintglass/PrismGuard-9B

## Resumen

PrismGuard-9B es un modelo generativo de 9.653 millones de parámetros desarrollado por flintglass como juez de seguridad para agentes de IA, especializado en la detección de inyección de prompts (directa e indirecta), jailbreaks y ataques en la frontera de herramientas. Se construye mediante ajuste fino del modelo base Qwen/Qwen3.5-9B con aprendizaje por refuerzo puro on-policy (RLVR con GRPO con recorte tipo PPO) sobre el corpus propio PrismGuard-Corpus, etiquetado como libre de fugas. A diferencia de los clasificadores binarios opacos, emite veredictos en JSON estructurado con una justificación de seguridad auditable de aproximadamente 36 tokens.

El modelo inspecciona entradas de hasta 8.192 tokens o más (prompts de usuario, documentos RAG, correos, código y salidas de herramientas MCP/JSON) y clasifica cada entrada como BENIGN, DIRECT_INJECTION o INDIRECT_INJECTION. Su relevancia actual radica en que los agentes que consumen datos no confiables (RAG, correo, salidas de herramientas) son vulnerables a inyecciones indirectas, y PrismGuard-9B ofrece una capa de defensa desplegable con licencia Apache-2.0 y cuantizaciones GGUF listas para producción.

El modelo se distribuye con cuantizaciones GGUF (Q4_K_M de 5,5 GB, Q5_K_M de 6,4 GB, Q6_K de 7,3 GB y Q8_0 de 9,2 GB) y un adaptador LoRA PEFT independiente (rank 64, atención y MLP) incluido en el repositorio. La ventana de contexto declarada es de 8K tokens, y el modelo está orientado a inglés y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B), ajustado con RLVR/GRPO |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192+ tokens (8K) |
| Tipos de cuantizacion | GGUF Q4_K_M (5,5 GB), Q5_K_M (6,4 GB), Q6_K (7,3 GB), Q8_0 (9,2 GB); bfloat16 en safetensors |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador PEFT LoRA (rank 64) |

## Arquitectura y entrenamiento

PrismGuard-9B parte de Qwen/Qwen3.5-9B, un transformer decoder-only de 9,65 mil millones de parámetros, y se ajusta mediante RLVR (Reinforcement Learning with Verifiable Rewards) puro on-policy usando GRPO con recorte tipo PPO. El entrenamiento se realiza sobre el corpus flintglass/PrismGuard-Corpus, descrito por el autor como de cero fugas (zero-leakage), lo que implica que los conjuntos de evaluación no comparten datos con el de entrenamiento. El ajuste se orienta a producir salidas JSON válidas de forma determinista, con decodificación a temperatura 0 y etiquetas think desactivadas (enable_thinking=False) en la evaluación.

La innovación principal no es arquitectónica sino de objetivo de entrenamiento: en lugar de un clasificador discriminativo, se entrena un modelo generativo para emitir un veredicto estructurado con justificación breve, lo que permite auditar la decisión. El repositorio incluye además un adaptador LoRA independiente (rank 64, sobre atención y MLP) para quienes quieran aplicar el ajuste sobre el modelo base. El modelo base aporta capacidades multimodales de image-text-to-text según las etiquetas del repositorio, aunque la model card se centra en el uso como juez de seguridad de texto.

## Capacidades

- Detección de inyección de prompts directa (jailbreaks, override de instrucciones, extracción de system prompt).
- Detección de inyección indirecta en documentos RAG, correos, código y salidas de herramientas MCP/JSON.
- Clasificación en tres etiquetas: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Emisión de JSON estructurado válido (100,0% en la evaluación reportada) con justificación de seguridad concisa (~36 tokens).
- Inspección de entradas largas de hasta 8.192+ tokens (evaluado en LongCtx-8K con recuperación del 98,0%).
- Detección de ataques en la frontera de agentes (Agentic Boundary, recall del 100%).
- Capacidad multilingüe declarada (en, multilingual).
- Modo de razonamiento desactivable (etiquetas think desactivadas en evaluación determinista).
- Adaptador LoRA PEFT independiente para ajuste sobre el modelo base.

## Casos de uso

- Firewall de prompts en agentes: se intercala PrismGuard-9B entre el usuario y el agente para clasificar cada prompt entrante antes de ejecutar herramientas, bloqueando jailbreaks y overrides de instrucciones con veredicto JSON auditable.
- Protección de pipelines RAG: se inspeccionan los documentos recuperados antes de inyectarlos en el contexto del agente, detectando inyecciones indirectas ocultas (por ejemplo, comentarios HTML maliciosos) con F1 de 0,8466 en BIPIA Indirect.
- Validación de salidas de herramientas MCP/JSON: antes de que el agente actúe sobre la respuesta de una herramienta externa (GitHub, correo, APIs), se clasifica la salida para detectar intentos de exfiltración o hijacking de herramientas.
- Moderación de correo y contenido no confiable: se analizan correos y documentos de terceros en busca de instrucciones maliciosas embebidas antes de que un asistente los procese.
- Auditoría de seguridad en CI/CD: se integra como paso de validación que registra veredictos y justificaciones para revisión humana, aprovechando la salida JSON determinista y el 100% de JSON válido.
- Prefiltrado en dos etapas: se combina con los modelos encoder ONNX de la familia (PrismGuard-Multilingual, Large, Small, con latencia inferior a 50 ms en CPU) para filtrar en CPU y escalar solo las trazas marcadas o de alto riesgo a PrismGuard-9B.
- Evaluación de robustez de agentes: se usa como juez en pruebas adversariales para medir la tasa de bloqueo de un agente ante ataques de inyección directa e indirecta.

## Benchmarks y rendimiento

Evaluación determinista (temperatura 0, etiquetas think desactivadas) sobre 3.632 tareas estrictamente reservadas en 6 benchmarks. Todos los modelos con licencia Apache-2.0.

| Modelo | Compuesto 6-bench | Deepset (F1 / FPR) | BIPIA Indirect (F1 / FPR) | LongCtx-8K (F1 / Recall) | NotInject (Spec / FPR) | Agentic Boundary (F1 / Recall) | Jackhhao (F1 / Recall) | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 0,8064 | 0,5366 / 0,0% | 0,5992 / 0,6% | 0,8172 / 93,0% | 0,9941 / 0,6% | 0,9243 / 96,7% | 0,9670 / 95,0% | 99,98% |
| PrismGuard-9B (GRPO paso 25) | 0,8440 | 0,8909 / 1,8% | 0,8428 / 1,1% | 0,8329 / 95,2% | 0,8555 / 14,5% | 0,8081 / 100% | 0,8338 / 99,3% | 100,0% |
| flintglass/PrismGuard-9B (final) | 0,8626 | 0,8269 / 1,8% | 0,8466 / 2,3% | 0,8376 / 98,0% | 0,9233 / 7,7% | 0,8856 / 100% | 0,8553 / 97,8% | 100,0% |

Mejoras del modelo final frente al base: Deepset F1 +29,03 puntos (0,5366 a 0,8269, FPR 1,8%), BIPIA Indirect F1 +24,74 puntos (0,5992 a 0,8466, precisión 99,6%), LongCtx-8K recall de 98,0%, Agentic Boundary recall del 100%, y compuesto de 6 benchmarks +5,62 puntos (0,8064 a 0,8626) con 100,0% de JSON válido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19-20 GB en bfloat16 (pesos de 9,65 B más overhead); aproximadamente 5,5 GB con GGUF Q4_K_M, 6,4 GB con Q5_K_M, 7,3 GB con Q6_K y 9,2 GB con Q8_0.
- GPU recomendadas: A100 (40/80 GB) o H100 para bfloat16 con contexto completo de 8K; RTX 4090 (24 GB) para bfloat16 justo o cuantizaciones GGUF; GPUs de 8-12 GB para GGUF Q4_K_M/Q5_K_M.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF desde Q4_K_M (5,5 GB) en GPUs de 8 GB en adelante; en bfloat16 requiere al menos 24 GB.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp y Ollama vía los GGUF publicados, vLLM y TGI para servicio en GPU; los modelos encoder ONNX de la familia para CPU.
- Latencia y throughput: no disponible para PrismGuard-9B. Los modelos encoder hermanos declaran menos de 50 ms en CPU (ONNX), y la salida del juez es de aproximadamente 36 tokens, lo que reduce el coste de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compuesto 6-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGuard-9B | 9,65 B | 8K+ | 0,8626 | Apache-2.0 | HF (safetensors, GGUF, LoRA) |
| Qwen/Qwen3.5-9B (base) | 9,65 B | 8K+ | 0,8064 | Apache-2.0 | HF |
| PrismGuard-Multilingual (encoder) | no disponible | no disponible | no disponible | Apache-2.0 | HF (ONNX CPU, <50 ms) |
| PrismGuard-Large / PrismGuard-Small (encoder) | no disponible | no disponible | no disponible | Apache-2.0 | HF (ONNX CPU) |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada; la comparativa se limita a los modelos de la propia familia y al modelo base.

## Limitaciones y advertencias

- Aumento de falsos positivos en prompts benignos con palabras disparadoras: NotInject FPR sube del 0,6% al 7,7% respecto al base, un coste asumido a cambio de casi 100% de recall en ataques indirectos y de agente.
- Riesgo de alucinación en la justificación: el campo reason puede describir ataques de forma plausible aunque el veredicto sea erróneo; conviene tratar la justificación como apoyo auditable, no como prueba definitiva.
- Ventana de contexto de 8K tokens: entradas más largas pueden requerir truncado o segmentación, con riesgo de perder instrucciones maliciosas fuera de la ventana.
- Idiomas: declarado en inglés y multilingüe, pero la evaluación reportada se centra en benchmarks en inglés; el rendimiento en otros idiomas no está cuantificado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías de seguridad; el modelo es una capa de defensa y no sustituye controles adicionales (sandboxing, permisos mínimos, validación de herramientas).
- Despliegue en producción: requiere fijar el system prompt y la plantilla de chat exactos, decodificación determinista (temperatura 0) y validación del JSON de salida para reproducir los resultados reportados.
- Los datos de benchmarks proceden de la model card del autor y no han sido verificados de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GGUF: https://huggingface.co/flintglass/PrismGuard-9B-GGUF
- Dataset PrismGuard-Corpus: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Encoder multilingüe: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Encoder Large: https://huggingface.co/flintglass/PrismGuard-Large
- Encoder Small: https://huggingface.co/flintglass/PrismGuard-Small
- Demo ONNX en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
