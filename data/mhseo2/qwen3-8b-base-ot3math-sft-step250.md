# mhseo2/Qwen3-8B-Base-OT3Math-SFT-step250

## Resumen

Qwen3-8B-Base-OT3Math-SFT-step250 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3-8B-Base, publicado por el usuario mhseo2 en Hugging Face. El entrenamiento utiliza el dataset knowledge-distillation/openthoughts3_math, compuesto por 103.760 conversaciones de dos turnos orientadas a razonamiento matematico, y corresponde al paso 250 de un plan de 2000 pasos, por lo que se trata de un artefacto en progreso y sin evaluar.

El modelo tiene 8.190.735.360 parametros en pesos completos bf16 y un tamano de repositorio de 16,4 GB. Su rasgo tecnico mas distintivo es que cada mensaje del asistente en los datos de entrenamiento es una traza de razonamiento con etiquetas think que termina en \boxed{}, y el modelo se entrena para reproducir ese formato. Para no perder las trazas de razonamiento, se emplea una plantilla ChatML plana sin logica de thinking, ya que la plantilla nativa de Qwen3 elimina las etiquetas think de todos los turnos del asistente salvo el ultimo.

Su relevancia es acotada pero clara: sirve como referencia para investigacion sobre SFT de razonamiento matematico, destilacion de conocimiento y comportamiento de checkpoints intermedios, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B-Base); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (solo pesos bf16 publicados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer denso de aproximadamente 8,19 mil millones de parametros. El ajuste se realizo con SFT sobre 103.760 conversaciones de dos turnos del dataset knowledge-distillation/openthoughts3_math, con longitud de secuencia de 32.768 tokens; segun la model card, el dataset no se trunca (media de 13,8k tokens, p99 de 16,8k y maximo de 16,8k).

La configuracion de entrenamiento indicada es: batch global de 255, optimizador AdamW con learning rate 5e-6, scheduler coseno con 3% de warmup, weight decay 0,01, gradient clipping 1,0, precision bf16 y FSDP sobre 3 GPU mediante la libreria verl. Cada mensaje del asistente es una traza de razonamiento con etiquetas think que concluye en \boxed{}, y el modelo aprende a reproducir ese patron. La plantilla utilizada es ChatML plana sin logica de thinking ni flag enable_thinking. El token de fin de turno es <|im_end|> (151645), declarado tanto en config.json como en generation_config.json; la model card advierte de que el generation_config.json original de Qwen3-8B-Base indica 151643, lo que produce un modelo que no termina de generar bajo vLLM. Se recomienda generar con max_new_tokens en torno a 16384.

## Capacidades

- Generacion de texto conversacional en formato de dos turnos (usuario/asistente).
- Razonamiento matematico con trazas explicitas mediante etiquetas think y respuesta final en \boxed{}.
- Ajuste fino especifico para problemas matematicos derivados de OpenThoughts3 Math.
- Soporte de plantilla ChatML y token de fin de turno <|im_end|> (151645).
- Compatibilidad con transformers, text-generation-inference y endpoints compatibles.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada; el formato de trazas think es compatible con razonamiento encadenado, pero no hay evaluacion.
- Modo thinking nativo con flag enable_thinking: no aplica (plantilla plana).

## Casos de uso

- Investigacion sobre SFT de razonamiento matematico: el checkpoint permite estudiar la evolucion del comportamiento de razonamiento en el paso 250 frente a pasos posteriores del mismo entrenamiento, comparando la fidelidad del formato de trazas think y \boxed{}.
- Generacion de soluciones paso a paso para problemas de matematicas: el modelo produce trazas de razonamiento explicitas seguidas de una respuesta en \boxed{}, utiles para construir datasets sinteticos de soluciones o para analizar cadenas de razonamiento.
- Destilacion de conocimiento: al estar entrenado sobre un dataset de destilacion (openthoughts3_math), puede emplearse como profesor o alumno en pipelines de destilacion de razonamiento matematico.
- Base para experimentos de ajuste adicional: al ser un checkpoint intermedio con pesos bf16 y licencia Apache 2.0, sirve como punto de partida para continuar el entrenamiento o aplicar DPO/RL sobre tareas matematicas.
- Evaluacion de plantillas y tokens de parada: su configuracion de ChatML plana y token <|im_end|> (151645) lo convierte en un caso practico para probar integraciones con vLLM y TGI y detectar problemas de terminacion de generacion.
- Analisis de truncamiento y longitudes: con secuencias de hasta 32.768 tokens y datos de hasta 16,8k, permite estudiar el efecto de la longitud de contexto en el rendimiento de tareas de razonamiento largo.
- Prototipado de asistentes matematicos en entornos de investigacion: aunque no esta evaluado, puede integrarse en demos internas para validar formatos de salida y flujos de conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado ("Not yet evaluated").

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 20-24 GB para contextos moderados y bastante mas para contextos cercanos a 32.768 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o GPU con 24 GB o mas para contextos cortos; el entrenamiento se realizo con FSDP sobre 3 GPU (modelo no especificado).
- Cabe en GPU consumer: si, en tarjetas de 24 GB (por ejemplo RTX 4090) con cuantizacion o con contextos reducidos; en bf16 completo requiere al menos 24 GB y margen para el KV cache.
- Opciones de despliegue: transformers, vLLM (con max_new_tokens alrededor de 16384 y verificando el token de parada 151645), text-generation-inference y endpoints compatibles. No se han publicado pesos GGUF; para llama.cpp u Ollama habria que convertirlos y cuantizarlos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base-OT3Math-SFT-step250 | 8,19 B | 32.768 (entrenamiento) | Sin evaluar | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | 8,19 B | No disponible en la informacion | Base de referencia, sin datos aqui | Apache 2.0 | Hugging Face |
| Otros fine-tunes SFT de Qwen3-8B sobre matematicas | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 250 de 2000) y sin evaluar: su calidad no esta validada y puede degradarse respecto al modelo base en tareas generales.
- Riesgo de alucinacion: como cualquier modelo de 8B ajustado con SFT, puede generar razonamientos plausibles pero incorrectos; no hay evaluacion que lo descarte.
- Token de parada: usar 151645 (<|im_end|>) segun config.json y generation_config.json; el valor 151643 del generation_config.json original de Qwen3-8B-Base provoca generaciones que no terminan en vLLM.
- Plantilla: ChatML plana sin logica de thinking; no aplicar el flag enable_thinking ni la plantilla nativa de Qwen3, que eliminaria las etiquetas think.
- Longitud de generacion: se recomienda max_new_tokens alrededor de 16384; valores menores pueden truncar trazas de razonamiento.
- Idiomas soportados: no disponibles; el entrenamiento se centra en datos de matematicas y no hay garantia multilingue.
- Sesgos conocidos: no disponibles; no se han publicado analisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta evaluado y se distribuye sin garantias.
- Uso en produccion: no recomendado sin evaluacion previa y sin validar el comportamiento de terminacion y el formato de salida en el stack de despliegue elegido.

## Enlaces

- Hugging Face: https://huggingface.co/mhseo2/Qwen3-8B-Base-OT3Math-SFT-step250
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset: https://huggingface.co/datasets/knowledge-distillation/openthoughts3_math
- Libreria de entrenamiento verl: https://github.com/volcengine/verl
