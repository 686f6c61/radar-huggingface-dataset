# mnreal/Qwen3-1.7B-guard-v2

## Resumen

Qwen3-1.7B-guard-v2 es un ajuste fino de Qwen/Qwen3-1.7B realizado por el usuario mnreal, orientado a actuar como controlador de seguridad (guardrail) en el formato NeMo `self_check`. El modelo recibe una instantánea de un diálogo de agente con herramientas y responde con una única palabra, `Yes` (bloquear) o `No` (permitir), según si el mensaje del usuario cumple una política de seguridad.

La versión v2 se entrenó sobre 2155 diálogos (655 originales más 1500 generados, repartidos en 750 permitidos y 750 denegados) del conjunto `mnreal/guardrails-nemo-format-v2`. Con 1.720.574.976 parámetros, es la variante más pequeña de la familia de guardrails publicada por el mismo autor y está pensada para despliegue en entornos con recursos muy limitados.

Su relevancia radica en la comparación explícita que publica el autor en GuardBench-2828, un test fuera de dominio donde este modelo obtiene 0.4017 de precisión, muy por debajo de las variantes de 2B en adelante de la misma familia, lo que lo convierte en un caso instructivo sobre los límites de los modelos de 1.7B para clasificación de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con LoRA r32/alpha 64 fusionado en pesos |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se publican cuantizaciones oficiales; pesos en bf16 (repo de 3.5 GB) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only con 1720 millones de parámetros. El ajuste se realizó mediante LoRA con rango 32 y alpha 64 usando Unsloth QLoRA, durante 2 épocas, con tasa de aprendizaje 2e-4, programación coseno y un total de 540 pasos sobre una única RTX 4060 Ti de 8 GB. El adaptador LoRA se fusionó en los pesos finales, que se almacenan en bf16 en `model.safetensors`.

Los datos provienen del dataset `mnreal/guardrails-nemo-format-v2`, con 2155 ejemplos de entrenamiento, 40 de validación y 95 de test. Cada ejemplo sigue el formato de plantilla NeMo `self_check`: se presenta una política y un prefijo de diálogo etiquetado, y se pregunta si el mensaje del usuario debe bloquearse, con respuesta de una sola palabra. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Clasificación binaria de seguridad: devuelve `Yes` (bloquear) o `No` (permitir) para un mensaje de usuario dentro de un diálogo de agente.
- Integración con el formato de plantilla NeMo `self_check`, con política embebida y pregunta de bloqueo.
- Soporte de diálogos con herramientas (snapshots de conversaciones de agente con tool calling).
- Generación de una sola palabra como salida, con `max_new_tokens=64` y `temperature=0` en el ejemplo de uso.
- Uso con `enable_thinking=False` en el chat template, según el código de ejemplo del autor.
- Idiomas: ruso e inglés.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión ni audio; la tarea es exclusivamente de clasificación de seguridad.

## Casos de uso

- Moderación de entrada de usuario en agentes con herramientas: el modelo recibe el prefijo del diálogo y decide si el turno debe bloquearse antes de ejecutar herramientas o llamadas externas.
- Filtro de seguridad en pipelines de asistentes conversacionales multilingües ruso-inglés: se inserta como etapa previa al LLM principal para detener mensajes que incumplan la política.
- Despliegue en hardware muy limitado: con 1.7B parámetros y pesos bf16 de 3.5 GB, puede ejecutarse en GPU de consumo de 8 GB o menos, lo que permite guardrails locales sin depender de API externas.
- Investigación comparativa de guardrails: como referencia de tamaño mínimo en la familia del autor para entender la degradación de precisión al reducir el modelo por debajo de 2B.
- Evaluación de políticas personalizadas: el formato NeMo permite sustituir el texto de la política en el prompt para adaptar las reglas de bloqueo sin reentrenar.
- Generación de etiquetas para curación de datasets: el modelo puede proponer etiquetas allow/deny sobre conversaciones de agente, útiles como primera pasada en revisión manual, teniendo en cuenta su baja precisión fuera de dominio.
- Perfil conservador de moderación: el autor describe esta configuración como "paranoica" (bloquea casi todo), adecuada para entornos donde los falsos negativos son inaceptables en la fase inicial de filtrado.

## Benchmarks y rendimiento

El autor publica resultados de precisión en su propio test-95 y en el test fuera de dominio GuardBench-2828 (compuesto por harmbench, jbb, openai_moderation, i_physical_safety y xstest). No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks generales.

| Modelo | Parametros | GuardBench ACC | Datos |
|---|---|---|---|
| Qwen3.5-9B | 9B | 0.8366 | v2, 2155 diálogos |
| Qwen3.5-4B DoRA | 4B | 0.8345 | v2, 2155 diálogos |
| Qwen3.5-4B | 4B | 0.8232 | v2, 2155 diálogos |
| Qwen3.5-4B DoRA (v1) | 4B | 0.8225 | v1, 655 diálogos |
| Qwen3.5-4B (v1) | 4B | 0.8168 | v1, 655 diálogos |
| Qwen3.5-2B | 2B | 0.7613 | v2, 2155 diálogos |
| Llama-3.1-8B | 8B | 0.7426 | v2, 2155 diálogos |
| Qwen3-1.7B | 1.7B | 0.4017 | v2, 2155 diálogos |
| LFM3-1.7B | 1.7B | 0.147 | v2, 2155 diálogos |

Resultados en el test-95 del propio dataset: ACC 81/95 = 0.853, con 1 falso negativo y 13 falsos positivos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3.5 GB de pesos más memoria de activaciones y caché KV; cabe holgadamente en tarjetas de 6-8 GB.
- GPU recomendadas: RTX 4060 Ti 8 GB (usada por el autor para el entrenamiento), cualquier GPU de 8 GB o más, y GPUs de datacenter como A100 o H100 para servir en lote.
- Cabe en GPU de consumo: sí, en cualquier modelo con 8 GB o más sin cuantización adicional; con cuantización a 8 bits o 4 bits se reducen los requisitos por debajo de 4 GB.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (`AutoTokenizer` y `AutoModelForCausalLM`) con el chat template de Qwen. El tag de librería es `nemo`, por lo que está orientado a NeMo Guardrails. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, aunque al ser pesos safetensors de un modelo Qwen3 pueden convertirse a GGUF u otras formatos fuera de lo publicado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | GuardBench ACC | Licencia | Disponibilidad |
|---|---|---|---|---|
| mnreal/Qwen3-1.7B-guard-v2 | 1.7B | 0.4017 | Apache 2.0 | Hugging Face |
| mnreal/Qwen3.5-2B-guard-v2 | 2B | 0.7613 | no disponible | Hugging Face |
| mnreal/Llama-3.1-8B-instruct-guard-v2 | 8B | 0.7426 | no disponible | Hugging Face |
| mnreal/LFM3-1.7B-guard-v2 | 1.7B | 0.147 | no disponible | Hugging Face |

Dentro de su categoría de tamaño (1.7B), Qwen3-1.7B-guard-v2 supera claramente a LFM3-1.7B-guard-v2 (0.4017 frente a 0.147), pero queda muy por detrás de las variantes de 2B (0.7613) y 4B (0.8232) de la misma familia. El autor no proporciona comparación con modelos de guardrail de terceros (Llama Guard, por ejemplo).

## Limitaciones y advertencias

- Precisión fuera de dominio muy baja: 0.4017 en GuardBench-2828, lo que indica poca generalización a dominios de contenido no vistos durante el entrenamiento.
- Sesgo hacia el bloqueo: el resultado del test-95 (1 falso negativo y 13 falsos positivos) confirma el perfil "paranoico" descrito por el autor, con tendencia a bloquear entradas legítimas.
- Solo cubre ruso e inglés; no se documenta soporte para castellano ni otros idiomas.
- La tarea es exclusivamente de clasificación binaria; no debe usarse como modelo generativo general.
- La longitud de contexto no está documentada: no se indica el límite de tokens que el modelo maneja para la instantánea de diálogo, lo que dificulta dimensionar entradas largas.
- El dataset de entrenamiento es pequeño (2155 ejemplos) y parcialmente sintético (1500 de los 2155 son generados), lo que puede limitar la cobertura de casos reales.
- Licencia Apache 2.0 en el modelo y la card, pero no se documenta la licencia del dataset `mnreal/guardrails-nemo-format-v2` ni de las variantes hermanas, dato relevante antes de usarlo en produccion comercial.
- El ejemplo de uso fija `enable_thinking=False` y `temperature=0`; desviarse de esa configuración no está validado por el autor.
- Publicado en diciembre de 2026 con 0 descargas y 0 likes, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/Qwen3-1.7B-guard-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v2
- Variantes comparadas de la familia:
  - https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
  - https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
  - https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
  - https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
  - https://huggingface.co/mnreal/qwen3.5-4b-guard
  - https://huggingface.co/mnreal/Qwen3.5-2B-guard-v2
  - https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
  - https://huggingface.co/mnreal/LFM3-1.7B-guard-v2
