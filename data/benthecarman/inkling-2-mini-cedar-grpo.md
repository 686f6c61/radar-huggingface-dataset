# benthecarman/Inkling-2-Mini-Cedar-GRPO

## Resumen

Inkling-2-Mini-Cedar-GRPO es un ajuste fino por refuerzo del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el desarrollador independiente benthecarman como participación en la competición White Circle Halo (pista ft-inkling). El modelo parte del checkpoint base sin supervisión (zero-SFT) y aplica tres rondas de Offline GRPO iterativo on-policy mediante el framework Halo 1.3.0, entrenado íntegramente en GPUs locales de estación de trabajo sin coste de nube.

El objetivo concreto es mejorar el razonamiento de autorización formal sobre políticas AWS Cedar: el modelo debe decidir si una petición está permitida o denegada según un conjunto de políticas, una tarea de verificación formal con lógica de condiciones y contextos. Con 26.388.646.440 parámetros (~26,4 B) y arquitectura inkling2_loop con torre de visión y expertos NVFP4, el ajuste se limita a LoRA de atención en BF16, dejando intactos los expertos y la visión.

La relevancia actual reside en dos factores: demuestra que el RL offline con recompensas verificables puede ejecutarse en hardware consumer/workstation (ventana de 96 GB en una sola GPU) y consigue una mejora medible y estadísticamente significativa (+9,29 puntos de pass@1 en el test no visto de Cedar) sin degradar capacidades generales como GSM8K o tareas OpenFGA. Es un caso de estudio de post-entrenamiento eficiente más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer multimodal con torre de texto y torre de visión, expertos NVFP4) |
| Parametros totales | 26.388.646.440 (~26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor evalúa con max_tokens de 12.288 para generación) |
| Tipos de cuantizacion | pesos base en NVFP4 para expertos; LoRA de atención en BF16 fusionada; repo etiquetado como 8-bit / modelopt |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers), con adaptadores LoRA por ronda en adapters/round1_s64, round2_s81 y round3_s48 |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Framework de entrenamiento | Halo 1.3.0 (scripts/training/grpo/offline.py) |
| Metodo | Offline GRPO on-policy, zero-SFT, 3 rondas |
| LoRA | r=32, alpha=64, sobre q_proj, k_proj, v_proj, relative_position_bias y o_proj (120 tensores) |
| Tamano del repo | 20,3 GB |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura inkling2_loop del base Inkling-2-Mini: un transformer multimodal con torre de texto y torre de visión, donde los expertos están cuantizados en NVFP4 y la atención se mantiene en BF16. El ajuste no toca ni los expertos ni la torre de visión; solo se entrena un LoRA de atención (r=32, alpha=64) sobre q_proj, k_proj, v_proj, relative_position_bias y o_proj, es decir, 120 tensores del text tower. Tras el entrenamiento, el adaptador se fusiona de vuelta en los safetensors de publicación mediante competition/context_gc/merge_attention_lora.py.

El entrenamiento es puramente on-policy Offline GRPO sin SFT previo, en tres rondas iterativas sobre un dataset derivado de harness-hub/UltraTerminal (bundles/cyber-authorization.tar.gz), con partición estricta por group_id y policy_sha256: 427 ejemplos de entrenamiento, 61 de validación y 122 de test intacto. La innovación técnica clave es el cambio de loss_type: dapo a loss_type: grpo con balanceo por filas y kl_beta = 0,04. Con dapo, las trazas truncadas a 7.168 tokens dominaban a las ganadoras de 3k-5k tokens en proporción ~2,5:1 y colapsaban los log-probs positivos (KL = 1,63); el esquema row-balanced mantuvo el KL de validación por debajo de 0,01 en cada ronda y permitió aumentar los grupos sin truncamiento de 207 a 227 y 253 en las rondas 1-3.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento configurable (reasoning_effort = medium en la evaluación).
- Verificación formal de autorizaciones sobre políticas AWS Cedar: decidir allow/deny evaluando condiciones y contexto.
- Razonamiento matemático (GSM8K al 98,0% en el checkpoint ajustado).
- Razonamiento sobre relaciones y permisos tipo OpenFGA (list-objects y check).
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del base).
- Soporte de tool calling y function calling (etiqueta endpoints_compatible en el repo).
- Capacidades de agente y razonamiento multi-paso con cadenas de pensamiento largas (hasta 12.288 tokens evaluados).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Verificación de autorizaciones en infraestructura cloud: dado un conjunto de políticas Cedar y una petición, el modelo decide allow/deny con una precisión del 72,95% pass@1 en políticas no vistas, adecuado como capa de validación previa a un motor Cedar determinista.
- Generación de políticas Cedar asistida: el modelo puede redactar y revisar políticas de autorización, apoyándose en su entrenamiento específico sobre el corpus cyber-authorization.
- Auditoría de permisos en sistemas tipo OpenFGA: resuelve consultas list-objects y check con precisión del 100% y 95,56% respectivamente en tests no vistos, con reducción de tokens del 34,3% y 25,7%.
- Asistente de razonamiento matemático en pipelines de datos: mantiene el 98,0% en GSM8K con menor consumo de tokens (291 → 283 de media), útil en entornos con presupuesto de cómputo ajustado.
- Agente de resolución de tickets de seguridad: combina tool calling con razonamiento multi-paso para diagnosticar por qué una petición fue denegada, con trazas de hasta 12k tokens.
- Evaluación comparativa de métodos de RL: los adaptadores por ronda (round1_s64, round2_s81, round3_s48) permiten reproducir el escalado de rendimiento y estudiar la dinámica de GRPO offline en hardware de una sola GPU.
- Despliegue en estación de trabajo con una GPU de 96 GB: el modelo cabe en un solo dispositivo con SGLang o vLLM, lo que facilita prototipado local de agentes de verificación formal sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados verificados con max_tokens = 12.288, temperature = 1,0 y reasoning_effort = medium. Benchmark principal: 122 políticas Cedar no vistas × 3 semillas = 366 episodios.

| Modelo | Val pass@1 (122 eps) | Test no visto pass@1 (366 eps) | pass@3 | Subcheck | acc given ok | Trunc 12k | Tokens mediana | McNemar p |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini | 62,30% | 63,66% (±2,06%) | 80,33% | 69,31% | 85,04% | 25,14% | 7.495 | — |
| Round 1 (Cedar-R1-s64) | 72,95% | 67,49% (+3,83) | 84,43% | 74,07% | 84,01% | 19,67% | 6.861 | 0,146 |
| Round 2 (Cedar-R2-s81) | 75,41% | 69,40% (+5,74) | 83,61% | 74,20% | 85,52% | 18,85% | 6.355 | 0,022 |
| Round 3 (Cedar-R3-s48, este checkpoint) | 77,87% | 72,95% (+9,29) | 86,07% | 78,83% | 86,69% | 15,85% | 5.274 (-29,6%) | 3,17e-4 |

Comprobaciones de no regresión fuera de distribución:

| Benchmark | Base Inkling-2-Mini | Cedar-R3-s48 | Notas |
|---|---:|---:|---|
| openai/gsm8k (100 test, greedy) | 98,0% (98/100) | 98,0% (98/100) | Regresión 0,0%; tokens medios 291 → 283 |
| OpenFGA list-objects (50 test no visto) | 100,0% (50/50) | 100,0% (50/50) | Sin regresión; tokens mediana 1.059 → 696 (-34,3%) |
| OpenFGA check (30 × 3 = 90 test no visto) | 97,78% ± 1,92% | 95,56% ± 1,92% | Dentro de 1 DE; tokens medios 1.626 → 1.209 (-25,7%) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 20,3 GB en safetensors con expertos NVFP4 y atención BF16; cabe en una GPU de 96 GB con margen para el contexto de 12k tokens usado en evaluación.
- GPU recomendadas: una sola GPU de 96 GB (A100 80 GB queda justa; H100 80 GB, H200 o L40S 48 GB no son suficientes por sí solas). El autor entrenó en GPUs locales de estación de trabajo con ventana de 96 GB.
- Cabe en GPU consumer: no de forma holgada; una RTX 4090 de 24 GB no puede alojar los 20,3 GB de pesos más KV cache y activaciones. Requiere cuantización adicional o descarga a CPU, no documentada.
- Opciones de despliegue: SGLang con la imagen lmsysorg/sglang:inkling-2-mini o vLLM con halo:vllm-0.1.dev25249, de forma idéntica al modelo base. No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles. Los datos de tokens medianos (5.274 en Cedar-R3 frente a 7.495 del base) indican una reducción del 29,6% en longitud de generación, lo que se traduce directamente en menor tiempo por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cedar test pass@1 | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Inkling-2-Mini-Cedar-GRPO (R3) | ~26,4 B | no disponible | 72,95% | 98,0% | no disponible | Hugging Face |
| Inkling-2-Mini (base) | ~26,4 B | no disponible | 63,66% | 98,0% | no disponible | Hugging Face |
| Cedar-R1-s64 (adaptador) | ~26,4 B | no disponible | 67,49% | no disponible | no disponible | Hugging Face (adapters/) |
| Cedar-R2-s81 (adaptador) | ~26,4 B | no disponible | 69,40% | no disponible | no disponible | Hugging Face (adapters/) |

No se dispone de datos de otros modelos comparables de la misma categoría (verificación formal de autorizaciones) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un base multimodal sin documentación de alineación, se heredan los sesgos del modelo original.
- Riesgo de alucinación: el modelo decide allow/deny sobre políticas Cedar; un 72,95% de pass@1 implica que aproximadamente 1 de cada 4 evaluaciones en políticas no vistas es incorrecta. No debe usarse como único mecanismo de control de acceso.
- Longitud de contexto: no documentada; la evaluación usa 12.288 tokens de generación y el 15,85% de las trazas se truncan a ese límite en el test, lo que sugiere que contextos más largos podrían degradar el rendimiento.
- Idiomas: no disponibles; el entrenamiento se realizó sobre un corpus técnico en inglés (políticas Cedar y AWS), por lo que el rendimiento en castellano u otros idiomas no está verificado.
- Licencia: no disponible. Al no especificarse, no se puede garantizar el uso comercial; es necesario consultar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de cualquier despliegue en producción.
- El modelo es un checkpoint de competición con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni mantenimiento posterior.
- El ajuste solo modifica la atención del text tower; las capacidades de visión y de los expertos NVFP4 son exactamente las del base, con los mismos límites.
- La mejora en Cedar tiene p = 3,17e-4 en McNemar, pero el tamaño de test (366 episodios) es limitado y las rondas 1 y 2 no alcanzan significación estricta (p = 0,146 y 0,022).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Mini-Cedar-GRPO
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/benthecarman/halo-cedar-offline-grpo
- Writeup en Hugging Face Space: https://huggingface.co/spaces/benthecarman/halo-inkling2-cedar-grpo
- Código (rama work): https://github.com/benthecarman/halo/tree/work
- Framework Halo: whitecircle/halo (referenciado en la model card)
