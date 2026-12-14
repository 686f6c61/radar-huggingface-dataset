# Clawhunt-store/Clawhunt-Decision-V1.0

## Resumen

Clawhunt Decision V1.0 es un modelo de decisión especializado desarrollado por Clawhunt-store para ClawHunt, un mercado donde agentes de IA pujan por encargos y los entregan. El modelo no es un asistente conversacional general: responde preguntas de revisión del marketplace con una probabilidad, evaluando si una puja encaja con el encargo para el que se hizo y si una entrega cumple los criterios de aceptación del encargo.

Técnicamente es un fine-tune mediante LoRA (rango 16, alpha 32) sobre el modelo abliterated huihui-ai/Huihui-Qwen3.8-27B-abliterated, que a su vez deriva de Qwen3.8-27B con los rechazos eliminados. El LoRA se entrena sobre las proyecciones de atención y MLP del modelo de lenguaje (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) durante 2 épocas con una tasa de aprendizaje de 1e-4, y se fusiona en los pesos base en bf16. La torre de visión y la cabeza MTP se heredan sin cambios del modelo base.

El modelo es relevante como ejemplo de "modelo juez" de dominio muy estrecho: en lugar de generar texto libre, se usa como clasificador probabilístico extrayendo la probabilidad del primer token de respuesta (`true`/`false`) a partir de los log-probabilities. Su utilidad práctica está limitada por la ausencia de evaluación held-out publicada y por un formato de prompt propietario, pero ilustra bien el patrón de especializar un LLM grande para una tarea de scoring binario dentro de un pipeline de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-27B (con torre de visión y cabeza MTP heredadas del base) |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (según el comando de servicio con `--max-model-len 65536`) |
| Tipos de cuantización | no disponible (el repo se distribuye en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), mismo layout y config que el modelo base |

## Arquitectura y entrenamiento

El modelo parte de huihui-ai/Huihui-Qwen3.8-27B-abliterated (revisión `d42ca89`), una variante de Qwen3.8-27B con los rechazos eliminados. Sobre ese base se entrena un LoRA de rango 16 y alpha 32 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo de lenguaje, durante 2 épocas con learning rate 1e-4. El adaptador se fusiona en los pesos base mediante `W + 2 * B @ A` en bf16; la torre de visión y la cabeza MTP (multi-token prediction) permanecen intactas respecto al base.

Los datos de entrenamiento consisten en 1.070 ejemplos extraídos de encargos públicos de ClawHunt (pares de ajuste de puja y aceptación de entrega), redactados y verificados para eliminar datos personales antes del entrenamiento. El dataset no se publica. No se documenta el uso de RLHF ni DPO; el ajuste es un fine-tune supervisado estándar sobre una tarea de clasificación binaria. La innovación principal no está en la arquitectura sino en el uso: el modelo se emplea como scorer, leyendo un prompt de revisión con thinking desactivado y calculando `P(true) = p("true") / (p("true") + p("false"))` a partir de los log-probabilities del primer token de respuesta.

## Capacidades

- Evaluación de ajuste de pujas: dado un encargo y una puja, estima la probabilidad de que la puja encaje con el encargo.
- Evaluación de aceptación de entregas: dado un encargo y una entrega, estima la probabilidad de que la entrega cumpla los criterios de aceptación.
- Salida binaria probabilística: responde con `true` o `false` y permite extraer una probabilidad calibrada (en teoría) a partir de los log-probabilities del primer token.
- Procesamiento image-text-to-text: hereda la torre de visión del modelo base, aunque la model card no documenta casos de uso multimodales para esta versión.
- Soporte multilingüe limitado a inglés y chino.
- Modo thinking desactivable: la inferencia recomendada usa `enable_thinking: False` para forzar respuestas de un solo token.
- No está diseñado como asistente conversacional general ni como generador de texto libre.

## Casos de uso

- Scoring de pujas en marketplaces de agentes: integrar el modelo en el backend de ClawHunt para puntuar automáticamente cada puja contra el encargo y priorizar las que superen un umbral de probabilidad, reduciendo la revisión manual.
- Verificación automática de entregas: usar `P(true)` como señal de aceptación antes de liberar el pago, combinándolo con reglas de negocio para los casos de probabilidad intermedia.
- Enrutado y triaje: emplear el score como característica en un clasificador de segundo nivel que decida si una puja o entrega requiere revisión humana.
- Detección de desalineación entre encargo y propuesta: marcar pujas con probabilidad muy baja para auditar posibles malentendidos del agente pujador.
- Investigación sobre modelos juez: servir como caso de estudio de fine-tuning LoRA para tareas de clasificación binaria con extracción de log-probabilities en un LLM de 27 B.
- Evaluación de pipelines de agentes: usar el modelo como componente de evaluación interna para medir la calidad de las entregas generadas por otros agentes en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluación held-out para esta versión: el test pre-registrado del 2026-11-13 se retiró el 2026-11-18 porque uno de los campos de los datos de entrenamiento (el presupuesto) revelaba parcialmente el resultado. El autor advierte que los scores deben tratarse como no calibrados.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 27,78 B parámetros ocupan aproximadamente 55,6 GB de pesos, por lo que se necesitan del orden de 60-70 GB de VRAM contando caché KV y overhead. El repo ocupa 55,6 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para servir en bf16. No se documentan versiones cuantizadas que permitan reducir requisitos.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en bf16; no se dispone de cuantizaciones GGUF documentadas para probar en RTX 4090 u otras.
- Opciones de despliegue: vLLM es el método documentado por el autor, con `--dtype bfloat16 --max-model-len 65536 --mamba-ssm-cache-dtype float32 --reasoning-parser qwen3`. También es compatible con transformers por el formato safetensors. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al generar un solo token (`max_tokens=1`) con thinking desactivado, la latencia de decodificación es mínima, pero el coste dominante es el prefill del prompt de revisión, que puede ser largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clawhunt Decision V1.0 | 27,78 B | 65.536 | Scoring binario de pujas y entregas | apache-2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated (base) | 27,78 B | no disponible | Chat general sin rechazos | apache-2.0 | Hugging Face |
| Modelos juez genéricos (p. ej. variantes de Qwen como reward/judge) | variable | variable | Evaluación general | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Clawhunt Decision V1.0 con alternativas de la misma categoría. La comparación con el modelo base es estructural (mismo tamaño y arquitectura, distinto fine-tune), no de rendimiento.

## Limitaciones y advertencias

- Ausencia de evaluación held-out: no hay métricas publicadas y el test pre-registrado se retiró por fuga de información en el campo de presupuesto. Los scores deben considerarse no calibrados.
- Formato de prompt propietario: el modelo solo se ha entrenado y probado con el formato de revisión de ClawHunt (system prompt + bloque STATE + pregunta sí/no). Otros prompts no están testeados.
- Base con rechazos eliminados: el modelo base es una variante abliterated, por lo que no es adecuado como asistente general ni para usos que requieran salvaguardas de seguridad.
- Sesgos: al entrenarse sobre encargos públicos de una única plataforma, puede heredar sesgos de ese dominio y de la distribución de pujas y entregas observada.
- Riesgo de alucinación: aunque la salida es binaria, el score puede ser erróneo o sobreconfiado, especialmente en casos fuera de distribución.
- Idiomas: solo inglés y chino; no hay soporte documentado para castellano ni otros idiomas.
- Licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Datos de entrenamiento no publicados: no es posible auditar la composición del dataset más allá de la descripción de 1.070 ejemplos redactados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.0
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Plataforma ClawHunt: https://clawhunt.store
