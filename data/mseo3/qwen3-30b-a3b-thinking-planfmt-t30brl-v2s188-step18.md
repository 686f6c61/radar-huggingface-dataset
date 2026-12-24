# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step18

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step18` es un checkpoint intermedio (paso global 18) de un modelo de la familia Qwen3-30B-A3B, publicado por el usuario mseo3 en Hugging Face el 23 de diciembre de 2026. Se trata de una copia en bf16 de un guardado fp32 de verl y corresponde a un "teacher" obtenido mediante un proceso de RL con intercambio de planes (*plan-swap*) sobre rollouts de entrenamiento DAPO-Math, con una receta denominada en la model card como "centralia" y basada en la del estudiante RL v12.

El modelo hereda la arquitectura Qwen3 MoE (etiqueta `qwen3_moe`), con 30.532.122.624 parámetros totales según los metadatos del Hub, lo que encaja con un MoE de 30B totales y ~3B activos como el Qwen3-30B-A3B base. El entrenamiento añade un sesgo hacia respuestas con formato de plan explícito (pasos con inicio y fin de etiqueta, con sanciones por etiquetas DONE/UNDER/OVER/OFF) y una señal de outcome (respuesta en caja que coincide con el ground truth de DAPO-Math), penalización por repetición y KL de 0,001 frente al punto de partida.

Es relevante ahora porque documenta una técnica experimental de RL a nivel de "plan" (forzar el plan propio, SKIP o un plan alternativo válido) aplicada a un modelo de razonamiento de 30B en una fase muy temprana del entrenamiento. Sin embargo, es un artefacto de investigación: cero descargas, un like, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. Su uso práctico en producción no está validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (etiqueta Hub: `qwen3_moe`) |
| Parámetros totales | 30.532.122.624 |
| Parámetros activos | no disponible (no declarado en la información proporcionada; el nombre del repo sugiere ~3B activos al ser "a3b") |
| Longitud de contexto | no disponible (el presupuesto de respuesta en la receta de RL es de 30.463 tokens, pero no es la ventana de contexto del modelo) |
| Tipos de cuantización | no disponible (solo se publica bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, copia exacta de un guardado fp32 de verl) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MoE de tipo Qwen3 (`qwen3_moe`), con 30,53B parámetros totales. El checkpoint es una copia en bf16 exacta (`.to(bf16)`) del guardado fp32 de verl en el paso global 18. El punto de partida es `/data/smh/tdpo/ckpt/t30b_pcdpo_h256_s222_v2anc/step_188`, un guardado de DPO con contraste de planes (*plan-contrast DPO*), que además actúa como referencia de KL y ancla de cierre; se reinicia el optimizador.

La receta de RL ("plan-swap", descrita como teacher plan-swap point RL, 2026-12, receta del estudiante RL v12) usa como filas los propios rollouts de entrenamiento DAPO-Math del modelo, con un plan forzado entre tres opciones: plan propio, SKIP o un plan alternativo válido del mismo problema (METHOD / GOAL / NARROWER / WIDER). No se usan filas FOREIGN. Cada punto se evalúa con 8 muestras y, según la model card, 2 de 8 llegaron al final dentro de un presupuesto de 30.463 tokens de respuesta. La puntuación por paso se calcula sobre el cuerpo del paso forzado combinando el seguimiento del plan (`follow`) y la etiqueta de fin de paso: DONE = 1, UNDER = 0,5, OVER = 0,5, OFF = 0, evaluada con un juez G1 con la enmienda OVER-line de la v12. Además se mide el outcome (respuesta terminada con caja de respuesta igual al ground truth de DAPO-Math) sobre los tokens de continuación, se aplica penalización por repetición y KL de 0,001 al punto de inicio. Hiperparámetros: lr 1e-6, 32 puntos por paso. El archivo `MANIFEST.md5` lista todos los demás archivos del repo.

## Capacidades

- Generación de texto y razonamiento de tipo *thinking*, dada la variante `thinking` del nombre y la nomenclatura de la card.
- Razonamiento matemático orientado a formato de plan: el entrenamiento refuerza la generación de planes explícitos con pasos delimitados y etiquetas de cierre de paso.
- Generación de código: no declarada explícitamente en la información proporcionada; se infiere heredada del base Qwen3-MoE, sin evidencia en la card.
- Tool calling / function calling: no declarado.
- Uso como agente y razonamiento multi-paso: el propio formato de plan con método, objetivo, restricción más estrecha y más amplia está diseñado para descomponer problemas en pasos, pero la card no detalla soporte de agentes.
- Capacidades multilingües: no disponibles (el entrenamiento documentado es sobre DAPO-Math en inglés).
- Capacidades especiales: formato de plan con pasos y etiquetas de inicio y fin de etiqueta (la card menciona "step-end label"); el modelo está pensado para emitir etiquetas `think`.

## Casos de uso

- Investigación en RL de razonamiento: reproducir o comparar el punto de la receta *plan-swap* en el paso 18 frente a otros pasos del mismo experimento, midiendo la adherencia al plan forzado y la tasa de outcome en problemas de DAPO-Math. Es el uso principal previsto por el autor.
- Evaluación de formato de plan en modelos de matemáticas: usar el modelo como referencia para medir si los pasos de plan terminan correctamente (DONE/UNDER/OVER/OFF) con un juez G1 modificado por la enmienda OVER-line.
- Estudio de efectividad de planes alternativos: lanzar el modelo con planes forzados de tipo METHOD, GOAL, NARROWER o WIDER sobre problemas de math y comparar tasas de cierre y respuestas finales en caja.
- Análisis de la relación entre seguimiento del plan y acierto final: medir la correlación entre etiquetas de fin de paso y coincidencia con el ground truth en rollouts controlados.
- Base para DPO adicional: al ser un guardado parcial de un pipeline (DPO previo + RL en curso), puede servir como inicialización de experimentos DPO con contraste de planes.
- Diagnóstico de estabilidad de RL: el checkpoint está a 18 pasos globales con lr 1e-6 y KL de 0,001 sobre el inicio; es útil para inspeccionar deriva respecto al ancla de cierre antes de continuar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de la receta de RL: 2 de 8 muestras por punto continuaron hasta el final dentro del presupuesto de 30.463 tokens de respuesta.

## Requisitos de hardware

- El checkpoint completo en bf16 ocupa un repo de 61,1 GB, por lo que la inferencia en bf16 requiere una GPU grande (80 GB) o sharding entre varias.
- En cuantización de 4 bits (p. ej. GGUF Q4_K_M) cabría previsiblemente en GPUs consumer de 24 GB (RTX 4090, RTX 3090), aunque no se publican cuantizaciones oficiales ni se garantiza compatibilidad.
- GPU recomendadas: A100 80 GB, H100 80 GB u H200 para bf16; RTX 4090 para cuantificación de 4 bits. No hay datos de latencia ni throughput.
- Opciones de despliegue: vLLM o TGI para bf16 en multi-GPU (arquitectura Qwen3 MoE), llama.cpp/Ollama solo si se convierten los pesos a GGUF (no se proporciona GGUF en el repo).
- Al ser un checkpoint de investigación sin licencia declarada, no se recomienda su despliegue en producción sin aclarar primero los términos de uso.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step18 | 30,53B (MoE) | no disponible | no disponible | checkpoint experimental (0 descargas) |
| Qwen3-30B-A3B (base oficial) | 30B (MoE, ~3B activos) | no disponible en esta ficha | no disponible en esta ficha | modelo público de la familia Qwen3 |
| Qwen3-30B-A3B-Thinking (variante oficial) | 30B (MoE) | no disponible en esta ficha | no disponible en esta ficha | modelo público de la familia Qwen3 |

La comparación se limita a la familia Qwen3-30B-A3B por el nombre y la etiqueta del repo; no hay datos de rendimiento de este checkpoint frente a los oficiales.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 18) de un experimento de RL, no un modelo final; puede presentar comportamiento inestable o incompleto.
- Sin licencia declarada: no queda claro si se permite uso comercial o redistribución derivada.
- Sin idiomas declarados; el entrenamiento documentado es solo en problemas matemáticos DAPO-Math, en inglés.
- Sin benchmarks ni evaluaciones independientes; riesgo de alucinación no cuantificado.
- La receta reporta 2/8 muestras que continuaron hasta el final dentro del presupuesto de 30.463 tokens, lo que sugiere truncamiento frecuente en problemas largos.
- El formato de plan (etiquetas de inicio y fin de etiqueta) está pensado para el proceso de RL; fuera de él el comportamiento puede ser inconsistente.
- Riesgo de sobreajuste al formato de plan y a los problemas DAPO-Math; capacidades generales (código, diálogo, tool calling) no verificadas.
- El repo pesa 61,1 GB por la duplicación bf16 del guardado fp32; el almacenamiento necesario en disco es alto.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step18
- Repositorio oficial de Qwen3: no disponible en la información proporcionada
- Papers, blogs o demos: no disponibles en la información proporcionada
