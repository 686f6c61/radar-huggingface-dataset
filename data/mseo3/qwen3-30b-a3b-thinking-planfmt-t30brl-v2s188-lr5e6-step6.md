# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step6

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step6` es un checkpoint experimental derivado de la familia Qwen3-30B-A3B, publicado por el usuario `mseo3` en el Hub de Hugging Face. No es un modelo entrenado desde cero, sino el resultado de un ajuste por refuerzo (RL) de tipo "teacher plan-swap" aplicado sobre un checkpoint previo propio (`t30b_pcdpo_h256_s222_v2anc/step_188`, a su vez una iteración de DPO de contraste de planes). El objetivo experimental es que el modelo mantenga de forma fiable el formato de plan ("planfmt") durante la resolución de problemas matemáticos.

Arquitecturalmente es un transformer MoE (tag `qwen3_moe`) con 30.532.122.624 parámetros totales, de los cuales se activan aproximadamente 3B por token segun la nomenclatura A3B del modelo base. El checkpoint se publica como copia bf16 de un guardado fp32 de verl, en formato safetensors, con un tamaño de repositorio de 61,1 GB.

Su relevancia es metodológica: documenta un experimento de RL centrado en benchmarking de fidelidad de planes (plan forcing con etiquetas DONE/UNDER/OVER/OFF) sobre rollouts de DAPO-Math, con presupuesto de respuesta de 30.463 tokens y 32 puntos de entrenamiento por paso (6 pasos globales). La información pública disponible es muy limitada: no se declaran licencia, idiomas, benchmarks ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_moe`) |
| Parametros totales | 30.532.122.624 (~30,5B) |
| Parametros activos | ~3B (inferido de la nomenclatura A3B del modelo base; no declarado en la model card) |
| Longitud de contexto | No disponible (presupuesto de respuesta usado en entrenamiento: 30.463 tokens) |
| Tipos de cuantizacion | No disponible (solo se publica bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (bf16; copia exacta de un guardado fp32) |

## Arquitectura y entrenamiento

Modelo MoE de la familia Qwen3 (tag `qwen3_moe`) con 30,5B de parámetros totales. El checkpoint es una copia exacta `.to(bf16)` de un guardado fp32 de verl. Parte de un checkpoint previo de DPO de contraste de planes (`step_188`), que actúa como referencia KL y ancla cercana con optimizador nuevo.

El entrenamiento es un RL de tipo "teacher plan-swap" con 32 puntos por paso y 6 pasos globales, learning rate 5e-6 y penalización KL de 0.001 contra el punto de partida. Los datos son rollouts de entrenamiento propios de DAPO-Math del modelo maestro, con plan forzado a tres variantes: propio, SKIP y ALT (otro plan válido del mismo problema con estructura METHOD/GOAL/NARROWER/WIDER); no se usaron filas FOREIGN. Cada punto incluye 8 muestras, de las que 2/8 continuaron hasta el final dentro del presupuesto de 30.463 tokens. La recompensa combina el score del cuerpo del paso forzado (follow x etiqueta de fin de paso, con juez G1: DONE 1 / UNDER 0.5 / OVER 0.5 / OFF 0), el resultado en los tokens de continuación (finalización + respuesta boxed igual al ground truth de DAPO), una penalización por repetición y la KL. El repo incluye un `MANIFEST.md5` que lista el resto de ficheros.

## Capacidades

- Generación de texto y razonamiento con etiquetas think (modo thinking, según la nomenclatura del repo).
- Resolución de problemas matemáticos en formato DAPO-Math (respuesta boxed).
- Seguimiento estructurado de planes: METHOD, GOAL, NARROWER, WIDER, con etiquetas de cierre de paso DONE / UNDER / OVER / OFF.
- Capacidades heredadas del modelo base Qwen3-30B-A3B no verificadas en este checkpoint.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación experimental de fidelidad de planes en matemáticas: usar el checkpoint para medir si el modelo cierra correctamente cada paso (DONE/UNDER/OVER) en problemas de DAPO-Math, aprovechando que está específicamente entrenado para esa señal.
- Investigación en RL para MoE: replicar o comparar la receta de plan-swap con 32 puntos por paso, 6 pasos, lr 5e-6 y KL 0.001 frente al ancla previa `step_188`.
- Ablación de DPO frente a RL: comparar este checkpoint con el modelo de partida (`t30b_pcdpo_h256_s222_v2anc`) para aislar el efecto de los 6 pasos de RL sobre el formato de plan.
- Generación de datos de razonamiento matemático con presupuesto largo: el modelo se entrenó con respuestas de hasta 30.463 tokens, por lo que es adecuado para generar trazas extensas que luego se filtran por etiqueta de fin de paso.
- Estudio de constancia bajo planes alternativos: alimentando el modelo con un plan ALT válido (METHOD/GOAL/NARROWER/WIDER) distinto del propio, se puede medir su capacidad de seguir instrucciones de plan impuestas.
- Base para posteriores ajustes: al ser un checkpoint intermedio de una receta de RL, puede servir como punto de partida o de diagnóstico para nuevas iteraciones, siempre dentro de entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 61 GB solo para pesos (dato derivado del tamaño del repo, 61,1 GB), más estado de caché KV; con cuantización a 8 bits o 4 bits (no publicada) bajaría aproximadamente a 30 GB y 16-18 GB respectivamente, calculado de forma orientativa.
- GPU recomendadas para bf16: H100 80 GB, A100 80 GB, o configuraciones multi-GPU de 2x A100 40 GB, 2x H100 o superiores. Con cuantización 4/8 bits podría caber en RTX 4090 24 GB (estimación, no verificada).
- Cabe en consumer GPU: solo previsiblemente con cuantización agresiva; sin cuantizaciones publicadas no está garantizado.
- Opciones de despliegue: vLLM u otros motores compatibles con `qwen3_moe` y safetensors; GGUF, llama.cpp, Ollama y TGI no están documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-... (este) | 30,5B | No disponible | No disponible | No disponible | Hub, 0 descargas, 0 likes |
| Qwen3-30B-A3B (base de la familia) | ~30,5B (A3B) | No disponible en la información | No disponible en la información | No disponible en la información | Disponible en Qwen en Hub |
| Checkpoint previo `t30b_pcdpo_h256_s222_v2anc/step_188` | No disponible | No disponible | No disponible | No disponible | No disponible en la información |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: los datos comparativos del modelo base y del checkpoint previo no constan en la información proporcionada; solo se puede afirmar que este checkpoint deriva de Qwen3-30B-A3B y del `step_188` citado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar licencia del modelo base y del autor.
- Es un checkpoint de investigación con 6 pasos de RL y 0 descargas; no hay evidencia pública de calidad ni de estabilidad.
- La model card está escrita en jerga interna ("centralia", "v12", "G1 judge", "OVER-line amendment") y referencia rutas locales (`/data/smh/...`) no reproducibles.
- Riesgo de degradación de capacidades generales (olvido catastrófico) tras RL muy corto y centrado en formato de plan.
- Idiomas, contextos y sesgos no están documentados; no asumir capacidades multilingües.
- La recompensa usa un juez G1 y estimaciones parciales (UNDER/OVER = 0.5), lo que introduce sesgo de premio hacia etiquetas fáciles.
- No es un pipeline oficial: no hay garantía de compatibilidad con `pipeline_tag` ni de cuantizaciones listas.
- No utilizar en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step6
- Otros enlaces (paper, blog, repo, demo): no disponibles en la información proporcionada.
