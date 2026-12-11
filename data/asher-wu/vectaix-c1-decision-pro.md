# Asher-Wu/vectaix-c1-decision-pro

## Resumen

Vectaix C1 Decision Pro es un modelo verificador y de decisión ("decision-gating") especializado en química, bilingüe (inglés y chino) y multimodal, publicado por Asher-Wu bajo la marca Vectaix Lab (Universidad de Colorado Boulder, Universidad de Illinois Urbana-Champaign y OpenMined). Se construye sobre `Qwen/Qwen4-35B-A3B`, una arquitectura híbrida de mezcla de expertos dispersa (MoE) con Gated-DeltaNet, y añade un ajuste fino orientado a emitir veredictos calibrados ACCEPT, REJECT o ABSTAIN sobre soluciones químicas candidatas.

El modelo resuelve un problema concreto: la verificación automática de razonamientos y resultados químicos, incluyendo estereoquímica 2D, espectros NMR/IR/MS, esquemas de reacción y gráficas de química física. En lugar de generar texto libre, ofrece dos modos de inferencia: un modo de puntuación calibrada en un único forward pass (con temperatura ajustada T* = 1.1850) y un modo de crítica estructurada paso a paso que audita errores de signo, conversiones de unidades, inversiones estereoquímicas y omisiones de parámetros experimentales antes de emitir el veredicto.

Con 55.964.637.040 parámetros totales según los safetensors (la model card indica 56,8B incluyendo una tabla N-gram de 20,5B) y 3,0B activos por token, el modelo escala la familia Vectaix C1 (0,75B v1 → 4,21B Decision → 56,8B/3,0B Decision Pro). Es relevante por su enfoque en predicción selectiva calibrada (ECE de 0,0087 en el conjunto de evaluación retenido), su capacidad multimodal nativa y su licencia Apache 2.0, que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa híbrida con Gated-DeltaNet (base Qwen4-35B-A3B) |
| Parametros totales | 55.964.637.040 (según safetensors); 56,8B según model card (incluye tabla N-gram de 20,5B) |
| Parametros activos | 3,0B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (22 shards verificados por SHA-256) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, una arquitectura de mezcla de expertos dispersa combinada con capas Gated-DeltaNet, con 3,0B parámetros activos por token. Sobre esa base se aplica un ajuste fino con LoRA por capas cuyo rango se asigna mediante un problema MILP resuelto con Gurobi 14.0.0 ("Gurobi 14.0.0 MILP heterogeneous layer-wise LoRA rank allocation"), y una fusión "Modality-Decoupled WiSE-FT" que se integra sin pérdida en BF16, con 22 shards safetensors verificados por SHA-256.

El entrenamiento está orientado a la tarea de verificación química: el modelo aprende a emitir tres tokens de veredicto con identificadores fijos ([93997, 762, 1803] para ACCEPT, REJECT y ABSTAIN) y se calibra con escalado de temperatura (T* = 1.1850) para producir probabilidades exactas en un solo forward pass. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, por lo que esos datos no están disponibles.

## Capacidades

- Verificación química calibrada: emite probabilidades P(ACCEPT), P(REJECT), P(ABSTAIN) en un único forward pass (modo A).
- Crítica estructurada paso a paso (modo B): audita errores de signo, conversiones de unidades, inversiones estereoquímicas, fallos estequiométricos y parámetros experimentales ausentes antes de decidir.
- Verificación visual multimodal de 6 paneles: estereoquímica esquelética 2D, espectros NMR/IR/MS, esquemas de reacción y gráficas de química física.
- Predicción selectiva: capacidad de abstenerse (ABSTAIN) cuando faltan parámetros físicos o experimentales, con F1 de ABSTAIN de 1,0000 en el conjunto retenido.
- Bilingüe inglés-chino.
- Razonamiento multi-paso en el modo de crítica ("reasoning_effort=high").
- Integración como reward model o verificador en pipelines de búsqueda (Best-of-N, Weighted Vote).

## Casos de uso

- Verificación automática de soluciones químicas en plataformas educativas: el modelo recibe el problema y la solución candidata y devuelve un veredicto calibrado, lo que permite corregir automáticamente ejercicios de termoquímica, estequiometría y estereoquímica.
- Filtrado en pipelines de generación aumentada (RAG) química: actúa como verificador que descarta respuestas incorrectas antes de mostrarlas al usuario, usando el modo A de bajo coste (un solo forward pass con 3,0B parámetros activos).
- Best-of-N y Weighted Vote en sistemas de resolución de problemas: la model card reporta mejoras de precisión en MMLU-Pro Chemistry (77,65% BoN, 78,98% WVote) y ChemBench 2.0.9 (58,92% BoN, 60,18% WVote), lo que lo hace adecuado como re-ranker de candidatos.
- Revisión de literatura y datos experimentales: verificación multimodal de espectros NMR/IR/MS y esquemas de reacción extraídos de publicaciones, con abstención cuando faltan parámetros experimentales.
- Control de calidad en laboratorios y entornos regulados: auditoría de cálculos fisicoquímicos (energías libres, constantes de equilibrio) con probabilidades calibradas que permiten fijar umbrales de confianza.
- Evaluación de modelos químicos de terceros: uso como reward model o juez automático en procesos de RLHF o evaluación de asistentes científicos, aprovechando su AUROC de verificador (0,9598 en el conjunto retenido).
- Detección de errores sutiles en material docente: identificación de inversiones estereoquímicas y errores de unidades en soluciones paso a paso, con salida estructurada de crítica.

## Benchmarks y rendimiento

| Benchmark / métrica | C1 Decision (4,21B) | C1 Decision Pro (56,8B / 3,0B act.) |
|---|---|---|
| Matched Unseen-Stem Held-Out (N=1.169) precisión 3 vías | 90,76% | 92,13% |
| Matched Unseen-Stem Held-Out (N=1.169) AUROC verificador | 0,9531 | 0,9598 |
| Matched Unseen-Stem Held-Out (N=1.169) Macro-F1 / F1 ABSTAIN | 0,9096 / 1,0000 | 0,9341 / 1,0000 |
| Matched Unseen-Stem Held-Out (N=1.169) ECE calibrado | 0,0251 | 0,0087 |
| Image-Disjoint Multimodal Held-Out precisión 3 vías / AUROC | solo texto | 91,67% / 0,9503 |
| OOD MMLU-Pro Chemistry (N=1.132) AUROC candidato | 0,7286 | 0,8656 |
| OOD MMLU-Pro Chemistry (N=1.132) BoN / WVote | 69,96% / 73,32% | 77,65% / 78,98% |
| ChemBench 2.0.9 oficial (N=2.785) panel compacto BoN / WVote | 56,19% / 56,98% | 58,92% / 60,18% |
| ChemBench 2.0.9 oficial (N=2.785) Ultra Cross-Scale + Decision Pro WVote | — | 68,90% |
| ChemBench 2.0.9 oficial (N=2.785) AURC de predicción selectiva frontier | — | 0,1550 |
| ChemVision-120 no visto (240 trazas visuales) AUROC multimodal | solo texto | 0,5300 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB solo para pesos (tamaño del repo: 111,9 GB), más overhead de activaciones y caché KV; se recomienda al menos 2× H100 80 GB o 4× A100 80 GB con `device_map="auto"`.
- Cuantización a 8 bits: alrededor de 56 GB, viable en 1× H100 80 GB o 2× A100 40 GB. Cuantización a 4 bits: alrededor de 28-30 GB, viable en 1× A100 40 GB o 1× RTX 6000 Ada.
- GPU consumer: no cabe en RTX 4090 (24 GB) sin cuantización agresiva a 4 bits y offload parcial; con 4 bits podría intentarse en RTX 4090 o RTX 3090 con `device_map="auto"` y CPU offload, a costa de latencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el quickstart de la model card usa `Qwen4MoeForConditionalGeneration`); compatibilidad con vLLM, TGI o llama.cpp no está confirmada en la información disponible.
- Latencia y throughput: no disponibles. Al activar solo 3,0B parámetros por token, el coste computacional por token es notablemente inferior al de un modelo denso de 56B, lo que favorece el modo A de un solo forward pass.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Vectaix C1 Decision Pro | 56,8B (55,96B reales) | 3,0B | no disponible | Apache 2.0 | Verificador químico multimodal calibrado |
| Vectaix C1 Decision | 4,21B | no disponible | no disponible | Apache 2.0 | Verificador químico (versión anterior) |
| Qwen4-35B-A3B (base) | 35B | 3,0B | no disponible | no disponible | Modelo generalista MoE |
| Modelos verificadores de química comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; la comparación principal disponible es interna, frente a la versión anterior C1 Decision de 4,21B.

## Limitaciones y advertencias

- AUROC multimodal bajo en ChemVision-120 no visto (0,5300), cercano al azar: la verificación visual generaliza mal a distribuciones de imágenes no vistas, pese al buen rendimiento en el conjunto Image-Disjoint (0,9503).
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Modelo altamente especializado en química: su uso como modelo generalista produciría resultados pobres fuera de ese dominio.
- Riesgo de alucinación en el modo B (crítica generativa): la crítica estructurada puede introducir argumentos plausibles pero incorrectos; el modo A calibrado es más robusto para decisiones automáticas.
- La calibración depende de la temperatura fijada (T* = 1.1850) y de los identificadores de token de veredicto ([93997, 762, 1803]); cambios en el tokenizador o en el prompt invalidan las probabilidades.
- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni número de tokens; la evaluación de riesgos de sesgo no es posible con la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que conviene verificar.
- El tamaño de 111,9 GB y la necesidad de `trust_remote_code=True` añaden complejidad operativa y superficie de riesgo en el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c1-decision-pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
