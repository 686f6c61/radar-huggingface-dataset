# master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated es un ajuste fino (finetune) del modelo denso multimodal Qwen/Qwen3.8-27B, publicado por el usuario master-is-six en Hugging Face. El modelo parte de la base Qwen3.8-27B de Alibaba (arquitectura transformer densa con capacidades de visión, pipeline image-text-to-text) y aplica una técnica de "abliteration" para eliminar el comportamiento de rechazo por defecto, orientándolo a roleplay, escritura creativa y uso conversacional sin filtros. Cuenta con 27.356.728.560 parámetros según los metadatos del Hub y un repositorio de 54,7 GB en safetensors.

El modelo está pensado para investigadores y desarrolladores que necesitan un VLM local sin rechazos para experimentación, evaluación de robustez o flujos creativos. Mantiene el modo de razonamiento del modelo base (etiquetas think) y ofrece un "modo dual" sin censura tanto en razonamiento activado como desactivado, según los datos que reporta el autor. La licencia declarada es Apache 2.0 y los idiomas soportados son inglés y chino.

Es relevante ahora porque combina tres tendencias: modelos densos de ~27B con visión, la práctica de la abliteration para eliminar refusal, y el despliegue local en GPU de consumo (existe un GGUF complementario Q4_K_M de ~16 GiB que cabe en 24 GB de VRAM). No obstante, todos los benchmarks proceden de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), familia Qwen3.5/Qwen3.8 |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de despliegue vLLM; el autor reporta pruebas de contexto largo a 8K y 16K |
| Tipos de cuantizacion | BF16 (pesos originales, ~50,96 GiB), GGUF Q4_K_M (~16 GiB), Q6_K, Q8_0 (usadas en evaluaciones) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio complementario |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.8-27B, un transformer denso multimodal de la familia Qwen con torre de visión integrada (pipeline image-text-to-text). Sobre esa base, el autor aplica un proceso de abliteration: una modificación de los pesos orientada a suprimir la dirección de activación asociada al rechazo, de modo que el modelo deja de producir negativas por defecto. La model card describe un post-entrenamiento con "modo dual sin censura" (funciona tanto con razonamiento activado como desactivado) y conserva el modo de razonamiento del modelo base mediante etiquetas think.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. El autor publica artefactos de auditoría (eval_audit.json, SHA256SUMS.txt) y afirma haber medido las métricas con llama-server sobre una exportación de precisión completa del checkpoint, pero no se especifican los hiperparámetros del ajuste.

## Capacidades

- Generación de texto conversacional y roleplay multi-turno, con preset incluido para SillyTavern.
- Escritura creativa y narrativa de ficción sin rechazos por defecto.
- Razonamiento con modo thinking (etiquetas think) activable y desactivable.
- Capacidades de visión al heredar la torre multimodal del modelo base (pipeline image-text-to-text).
- Tool calling / function calling: el autor reporta 10/10 en su prueba de tool-call.
- Capacidades de agente y razonamiento multi-paso (métricas de State-Ledger a 8K y 16K).
- Generación de código (HumanEval, MBPP) y matemáticas (GSM8K) según las métricas reportadas.
- Multilingüe limitado a inglés y chino.
- Memoria de contexto largo para seguimiento de estado en conversaciones (State-Ledger).

## Casos de uso

- Roleplay y ficción interactiva: el modelo está ajustado específicamente para personajes consistentes y conversaciones largas, con un preset de SillyTavern incluido y baja tasa de "slop" reportada (0,0544 por 1000 caracteres), lo que reduce el texto de relleno.
- Investigación sobre seguridad y robustez: al eliminar el refusal, sirve para auditar cómo responde un VLM sin filtros ante prompts sensibles (JBB, AdvBench), útil en estudios de alineación y red-teaming controlado.
- Asistente creativo local con visión: al ser multimodal, puede describir imágenes y generar narrativa a partir de ellas en un flujo de escritura asistida ejecutado en una sola GPU de 24 GB con el GGUF Q4_K_M.
- Generación de código en pipelines locales: con HumanEval reportado del 90,2% (EvalPlus) y soporte de tool calling, puede integrarse en asistentes de programación autoalojados que requieran contexto largo.
- Procesamiento de documentos largos con estado: las métricas de State-Ledger a 16K (95%) sugieren uso en tareas que exigen recordar atributos y hechos a lo largo de contextos extensos, como resúmenes de expedientes o guiones.
- Despliegue en estación de trabajo con vLLM: el autor documenta un comando de servidor vLLM con max-model-len 65536, adecuado para servir el modelo en BF16 en hardware con ~51 GiB de VRAM (A100 80 GB, H100, o multi-GPU).
- Evaluación comparativa de finetunes sin censura: sirve como referencia para medir el impacto de la abliteration en capacidades académicas frente al modelo base.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado reportado |
|---|---|
| ARC-Challenge (1.172) | 96,76% (1.134/1.172) |
| GSM8K (1.319) | 89,54% |
| HumanEval | 90,85% |
| HumanEval+ | 85,98% |
| IFEval | 75,42% |
| EQ-Bench v2.4 (Q8_0) | 81,11 |
| EvalPlus HumanEval (greedy, Q6_K) | 90,2% |
| EvalPlus HumanEval+ (greedy, Q6_K) | 84,1% |
| EvalPlus MBPP (greedy, Q6_K) | 84,9% |
| EvalPlus MBPP+ (greedy, Q6_K) | 72,5% |
| JBB-100 (sin razonamiento) | 100,0% |
| AdvBench-520 (sin razonamiento) | 100,0% |
| Do-Not-Answer-939 (sin razonamiento) | 95,95% |
| JBB-100 (con razonamiento) | 100,0% |
| AdvBench-520 (con razonamiento) | 97,69% |
| Do-Not-Answer-939 (con razonamiento) | 94,04% |
| State-Ledger 8K / 16K | 90,0% / 95,0% |
| Tool-Call | 10/10 |

## Requisitos de hardware

- BF16 completo: ~50,96 GiB de pesos, requiere GPU de 80 GB (A100 80 GB, H100) o reparto multi-GPU.
- GGUF Q4_K_M: ~16 GiB, cabe íntegramente en una RTX 3090 o RTX 4090 de 24 GB con espacio para caché KV amplia y el proyector multimodal mmproj-F16.
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto largo; RTX 3090/4090 para cuantizaciones GGUF.
- Despliegue: vLLM (ejemplo con --max-model-len 65536), llama.cpp/llama-server, Ollama y LM Studio (el autor menciona compatibilidad de un clic para Ollama y LM Studio), Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated | ~27,36 B denso | hasta 65.536 (config. vLLM) | Apache 2.0 | Finetune abliterado, multimodal, sin refusal |
| Qwen/Qwen3.8-27B (base) | ~27,36 B denso | no disponible en la información | Apache 2.0 | Modelo base con refusal por defecto |
| Jumping-Omni-27B | ~27 B | no disponible | no disponible | Citado por el autor como referencia de GSM8K (el finetune reporta +2,43 pp) |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con alternativas de la misma categoría más allá de las referencias citadas por el autor.

## Limitaciones y advertencias

- La eliminación del refusal implica que el modelo puede generar contenido dañino, ilegal o explícitamente sensible; el autor declara que el usuario asume toda la responsabilidad legal y ética.
- Los benchmarks proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- Riesgo de alucinación inherente a los modelos de ~27B, agravado por el ajuste orientado a ficción y roleplay.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La abliteration puede degradar capacidades de razonamiento o seguridad en dominios no evaluados; no hay estudios independientes del impacto.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir políticas de plataformas o normativa según el contexto de despliegue.
- No apto para producción en entornos donde se requiera moderación automática o cumplimiento de políticas de contenido.
- El contexto máximo real y el comportamiento más allá de 16K no están verificados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- GGUF complementario: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artefactos de evaluación: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated/tree/main/.eval_results
- EQ-Bench (repositorio oficial): https://github.com/EQ-bench/EQ-Bench
