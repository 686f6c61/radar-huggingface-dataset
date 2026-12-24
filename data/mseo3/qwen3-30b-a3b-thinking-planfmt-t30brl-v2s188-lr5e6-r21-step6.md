# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step6

## Resumen
`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step6` es un checkpoint de investigación publicado en el Hub el 24 de diciembre de 2026 por el usuario `mseo3`. Se trata de una copia en bf16 (cast exacto `.to(bf16)` de un guardado fp32 de verl) de un modelo basado en la arquitectura `qwen3_moe` con 30.532.122.624 parámetros totales, del que la model card no desglosa parámetros activos. El identificador sugiere una variante de Qwen3-30B-A3B con modo de razonamiento ("thinking") y un ajuste específico de formato de plan ("planfmt").

El modelo no es un lanzamiento de producto, sino el punto global de paso 6 de una receta de RL con intercambio de planes ("teacher plan-swap point RL") sobre un maestro DAPO-Math. Parte del checkpoint `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (paso 21 de una ejecución con lr 5e-6 iniciada desde un guardado DPO "v2 s188") y mantiene como referencia KL y de anclaje ese guardado DPO, no el punto de partida.

Es relevante únicamente para quien investigue dinámicas de RL sobre planes de razonamiento y etiquetado de pasos en modelos MoE de ~30B, no como modelo listo para producción: no tiene descargas ni likes, no declara licencia ni idiomas, y el repo ocupa 61,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (tag `qwen3_moe`), familia Qwen3-30B-A3B con modo *thinking* |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (el identificador sugiere ~3B activos, no confirmado por metadatos) |
| Longitud de contexto | no disponible; la receta menciona un presupuesto de respuesta de 30.463 tokens |
| Tipos de cuantizacion | no disponible (solo pesos bf16 publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) + `MANIFEST.md5` |

Datos adicionales de la model card: 8 muestras por punto, 32 puntos por paso, lr 5e-6, coeficiente KL 0,001 respecto al punto de partida, optimizador nuevo, paso global 6.

## Arquitectura y entrenamiento
La arquitectura es una mezcla de expertos de la familia `qwen3_moe` (tag oficial del Hub), con 30,53 mil millones de parámetros totales. La model card no detalla número de expertos, expertos activos, capas, tamaño de la ventana de contexto ni tokenizador. El checkpoint publicado es un volcado bf16 de un entrenamiento fp32 gestionado con verl.

El entrenamiento es una fase de RL a partir de un maestro (`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21`, paso 21 de una ejecución con lr 5e-6 que arrancó del guardado DPO v2 s188). Los datos son las propias rollout de entrenamiento DAPO-Math del maestro, a las que se fuerza un plan: el propio, `SKIP`, o un plan alternativo válido del mismo problema (`ALT`, con variantes `METHOD`, `GOAL`, `NARROWER`, `WIDER`); no hay filas `FOREIGN`. De cada punto, 8 muestras; 2 de 8 continuaron hasta el final dentro de un presupuesto de 30.463 tokens de respuesta.

La recompensa del paso se calcula sobre el cuerpo del paso forzado como `follow` × etiqueta de fin de paso (`G1` con la enmienda "OVER-line" de la v12): `DONE` = 1, `UNDER` = 0,5, `OVER` = 0,5, `OFF` = 0; el resultado final (terminar con respuesta en caja que coincide con el ground truth de DAPO) se evalúa sobre los tokens de continuación. Se añade penalización por repetición y KL de 0,001 contra el punto de inicio. El resultado publicado es el paso global 6.

## Capacidades
- Generación de texto con modo de razonamiento explícito: el nombre del modelo indica variante *thinking*, con etiquetas think en la plantilla de Qwen3.
- Descomposición de problemas en planes estructurados y seguimiento de un plan impuesto (variante `planfmt`).
- Razonamiento matemático: el dominio de entrenamiento declarado es DAPO-Math (problemas de matemáticas con respuesta en caja).
- Etiquetado de pasos: el propio modelo se ha usado como juez/etiquetador de trayectorias en RL (criterio `G1`), lo que sugiere capacidad de evaluación de razonamiento en contexto.
- Capacidades adicionales (tool calling, agentes multi-paso, visión, audio, multilingüismo): no disponible; la model card no las documenta y no hay evaluación al respecto para este checkpoint.

## Casos de uso
- Investigación en RL sobre planes: el checkpoint sirve como punto de referencia intermedio (paso global 6) para comparar curvas de recompensa, longitud de respuesta y deriva KL frente al paso 0 y al paso 21 del maestro.
- Estudio del "plan swapping" como técnica de regularización: permite analizar cómo reacciona el modelo cuando se le impone un plan alternativo (`METHOD`, `GOAL`, `NARROWER`, `WIDER`) o se le pide `SKIP`, midiendo tasa de seguimiento y tasa de finalización.
- Auditar etiquetadores de trayectorias: el modelo puede usarse para evaluar si una trayectoria matemática termina en el paso esperado (`DONE`/`UNDER`/`OVER`/`OFF`) y si la respuesta final coincide con el ground truth.
- Generación de planes de resolución en datos sintéticos: reutilizable para producir planes válidos sobre problemas de un corpus DAPO-Math que alimenten otros entrenamientos.
- Análisis de presupuesto de tokens: dado el presupuesto de 30.463 tokens documentado, sirve para estudiar la relación entre longitud de razonamiento y tasa de éxito en matemáticas.
- Reproducción de experimentos: con `MANIFEST.md5` y los parámetros publicados (lr, KL, puntos por paso, muestras por punto) otros equipos pueden replicar la receta sobre un maestro equivalente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo describe la receta de entrenamiento y no reporta MMLU, GSM8K, HumanEval ni métricas comparativas.

## Requisitos de hardware
- VRAM mínima para pesos bf16: ~61 GB solo para parámetros (30,53B × 2 bytes), más overhead de activaciones, caché KV y estado del servidor; el repo en el Hub ocupa 61,1 GB.
- GPU recomendadas para bf16: 2 × A100 80 GB, 2 × H100 80 GB o 1 × H200/B200 con tensor parallel o pipeline parallel; una sola A100 80 GB sería muy justa.
- Consumer GPU: no cabe en bf16 en RTX 4090/5090 (24–32 GB). Con cuantización GGUF de 4 bits (~18–19 GB estimados por los ~30,5B totales) podría caber en una GPU de 24 GB, pero el repo no publica GGUF y la cuantización no está documentada.
- Opciones de despliegue: vLLM o TGI con cuantización/tensor parallel (al ser MoE activa pocos expertos, el throughput por token es favorable aunque residencia total sea alta); llama.cpp/Ollama solo si se generan cuantizaciones derivadas del safetensors. El tag `qwen3_moe` indica compatibilidad esperada con las implementaciones de la familia Qwen3-MoE.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (`mseo3/...r21-step6`) | 30,53B | no disponible | no disponible | 0 descargas, 0 likes |
| Familia Qwen3-30B-A3B base | ~30,5B (3B activos según el identificador) | no disponible en esta ficha | Apache 2.0 (según familia) | publicada en el Hub |
| maestro `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` | 30,53B | no disponible | no disponible | repositorio propio del autor |
| Referencia DPO `v2 s188` | 30,53B | no disponible | no disponible | repositorio propio del autor |

Los tres checkpoints del autor comparten tamaño y arquitectura; la diferencia está en la fase de entrenamiento (DPO, paso 21, paso 6). No hay datos de rendimiento para establecer comparativa cuantitativa.

## Limitaciones y advertencias
- Licencia no declarada: no hay autorización explícita para uso comercial ni redistribución; trátese como material de investigación con derechos reservados hasta que el autor lo aclare.
- Idiomas no declarados y dominio de entrenamiento restringido a DAPO-Math: el comportamiento fuera de matemáticas y fuera de inglés no está caracterizado.
- Riesgo de alucinación: es un checkpoint intermedio de una receta de RL con 6 pasos sobre un maestro DPO; no hay evaluación de fiabilidad ni de factualidad.
- Riesgo de repetición y bucles: la receta incluye penalización por repetición, lo que sugiere que el problema se observó durante el entrenamiento; no se reporta tasa de bucles en el checkpoint final.
- El "ancla" KL y de cierre es el guardado DPO v2 s188, no el paso 21; comparar este modelo frente al paso 21 puede inducir conclusiones erróneas sobre la magnitud de los cambios.
- Los pasos 1–21 de filas de entrenamiento se omiten en los datos de este repo, por lo que el modelo no ha visto ese tramo en esta fase (relevante para reproducibilidad de la curva).
- El repositorio ocupa 61,1 GB y no hay pipeline ni información de cuantizaciones; el despliegue en producción requiere trabajo adicional de conversión y evaluación.
- Formato de "plan" propio del experimento (`METHOD`/`GOAL`/`NARROWER`/`WIDER`): es una convención interna del autor, no un estándar, y no está especificada fuera de la model card.

## Enlaces
- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step6
- Maestro del checkpoint: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21
- Perfil del autor: https://huggingface.co/mseo3
- Repositorio de verl (herramienta de entrenamiento citada): https://github.com/volcengine/verl
- Paper de DAPO (dominio de datos citado): https://arxiv.org/abs/2503.14476
