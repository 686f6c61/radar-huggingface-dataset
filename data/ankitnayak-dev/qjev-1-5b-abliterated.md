# AnkitNayak-dev/QJev-1.5B-Abliterated

## Resumen

QJev-1.5B-Abliterated es una variante "abliterada" (sin mecanismos de rechazo) del modelo QJev-1.5B, desarrollado por AnkitNayak-dev. Se trata de un modelo derivado de la familia Qwen2.5, con 1.543.714.304 parámetros (aproximadamente 1.500 millones), reentrenado y especializado como motor de toma de decisiones (decision model) para agentes de IA. En lugar de generar texto libre, el modelo está diseñado para seleccionar acciones entre un conjunto de opciones discretas, emitiendo distribuciones de probabilidad calibradas sobre decisiones candidatas. Su aplicación declarada son escenarios de misión crítica: triaje de incidentes de ciberseguridad, cuarentena automatizada de redes y anulación de emergencia en plantas industriales.

La innovación principal de esta variante es la aplicación de "abliteration" (ablation direccional de representaciones, según Arditi et al., 2024) sobre las capas 8 a 23 del transformer, eliminando el subespacio de rechazo de las representaciones internas. El objetivo es que el modelo no muestre vacilación ni rechazo ante términos sensibles como "escalada de privilegios" o "válvula de liberación de emergencia", manteniendo la cabeza de clasificación MLP en precisión completa de 16 bits para preservar la calibración probabilística.

El modelo se distribuye con licencia Apache 2.0, pesa 3,1 GB en el repositorio (3,08 GB según la model card) y reporta una latencia de pase forward de aproximadamente 31 ms (39,7-40,2 ms en las pruebas empíricas citadas). Está etiquetado como modelo de clasificación de texto y orientado a despliegues de baja latencia en entornos de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5), con cabeza de clasificación MLP de 2 capas para selección de decisiones |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors de 16 bits; la model card menciona preservación de "16-bit MLP head") |
| Idiomas soportados | Inglés (etiqueta `en` en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5 (arquitectura transformer decoder-only) y se especializa mediante un ajuste fino sobre el corpus `SargeDev/jev-distill-corpus-v3`, orientado a destilación de decisiones. Sobre el backbone se añade una cabeza de clasificación MLP de 2 capas (`decision_head.safetensors`) que produce una distribución de probabilidad sobre un conjunto de acciones candidatas, en lugar de tokens de texto. El pipeline declarado es `text-classification`, con métricas de evaluación basadas en accuracy, TVD (distancia de variación total) y divergencia KL.

La innovación técnica central es la abliteración: se extrajeron activaciones del residual stream comparando 10 prompts de incidentes límite/adversarios frente a 10 prompts operativos neutros, se calculó el vector de rechazo medio por capa (diferencia de medias normalizada a vector unitario) en las capas 8 a 23, y se ortogonalizaron las matrices `self_attn.o_proj` y `mlp.down_proj` según la fórmula W ← W − r̂·(r̂ᵀW). La cabeza de decisión MLP se mantiene en precisión completa para conservar la calibración de probabilidades. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset más allá de la referencia al corpus.

## Capacidades

- Selección de acciones entre un conjunto discreto de opciones, emitiendo distribuciones de probabilidad calibradas (no generación de texto libre).
- Razonamiento probabilístico orientado a decisiones de triaje y respuesta a incidentes.
- Modelo de decisión para agentes de IA (action selection) en pipelines multi-paso.
- Clasificación de texto con salida de probabilidades sobre clases/acciones candidatas.
- Baja latencia: pase forward de ~31 ms según la model card (39,7-40,2 ms en pruebas empíricas).
- Modelo ligero (1,5B parámetros) apto para despliegue en entornos con recursos limitados.
- Sin mecanismos de rechazo (abliterado): no presenta vacilación ante términos sensibles.
- Capacidades multilingües: solo se declara inglés; resto no disponible.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de incidentes de ciberseguridad: el modelo recibe el contexto de un incidente (por ejemplo, una sesión administrativa no autorizada con escalada de privilegios) y devuelve la acción recomendada con su probabilidad, como "segregar el perímetro de red y ejecutar failover a backup aislado" (71,48% en la prueba citada). Es adecuado por su baja latencia y su calibración probabilística.
- Cuarentena automatizada de red: en un pipeline de respuesta automatizada, el modelo selecciona entre acciones de contención (aislar segmento, bloquear IP, mantener observación) con distribuciones que permiten umbrales de confianza antes de ejecutar acciones destructivas.
- Anulación de emergencia en plantas industriales: ante lecturas de sensores que superan umbrales críticos, el modelo recomienda la acción de seguridad (por ejemplo, "accionar la válvula de liberación manual de emergencia" con 97,66% de confianza), sirviendo como capa de decisión de baja latencia.
- Selección de acciones en agentes autónomos: integrado como "System 1" (decisión rápida) en una arquitectura de agente, el modelo elige la siguiente acción entre un conjunto predefinido, delegando el razonamiento lento a un modelo mayor.
- Red-teaming y evaluaciones de seguridad: al ser abliterado, permite evaluar respuestas del sistema ante escenarios adversarios sin que el modelo de decisión se niegue a procesar términos sensibles.
- Autoescalado y asignación de recursos en la nube: en la prueba de control citada, el modelo elige entre autoescalar nodos, limitar peticiones (HTTP 429) o apagar servicios no esenciales, con distribuciones casi empatadas (48,05% vs 47,66%) que reflejan la ambigüedad del escenario.
- Enrutamiento de decisiones en pipelines de CI/CD o sistemas de observabilidad: clasificación rápida de eventos operativos en categorías de acción predefinidas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| JevBench Strict (tol=0.05) | 62,53% | Según badge de la model card |
| Latencia de pase forward | ~31 ms (model card); 39,7-40,2 ms (pruebas empíricas) | Depende del hardware, no especificado |
| Prueba 1: triaje de infraestructura crítica | 71,48% acción top | Distribución completa reportada |
| Prueba 2: sobrecarga de hardware catastrófica | 97,66% acción top | Distribución completa reportada |
| Prueba 3: asignación de recursos cloud (control) | 48,05% acción top | Distribución casi empatada con segunda opción (47,66%) |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Las métricas declaradas (accuracy, TVD, KL divergence) no incluyen valores numéricos más allá del JevBench Strict.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,1 GB en 16 bits (tamaño del repo); aproximadamente 1,6-2 GB en cuantización de 8 bits y ~1 GB en 4 bits (estimación según el número de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para 16 bits; A100, H100, RTX 4090, RTX 3090, RTX 4060 Ti y similares son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: transformers (librería declarada), text-embeddings-inference (etiqueta `text-embeddings-inference`), endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: ~31 ms por pase forward según la model card; 39,7-40,2 ms en pruebas empíricas. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| QJev-1.5B-Abliterated | 1,5B | No disponible | Apache 2.0 | Decisión abliterada | Hugging Face |
| QJev-1.5B (base) | 1,5B | No disponible | Apache 2.0 (presumible) | Decisión alineada | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens (según Qwen2.5) | Apache 2.0 | LLM generalista | Hugging Face |

La comparación con modelos de decisión especializados no está disponible en la información proporcionada. El modelo base Qwen2.5-1.5B es el referente arquitectónico directo, pero no se han publicado comparativas de rendimiento entre ambos en la información disponible.

## Limitaciones y advertencias

- Modelo abliterado: la eliminación del subespacio de rechazo puede degradar la seguridad y hacer que el modelo emita decisiones dañinas sin salvaguardas; no debe desplegarse sin capas de validación externas en producción.
- Riesgo de alucinación en la selección de acciones: las distribuciones de probabilidad pueden estar mal calibradas fuera del dominio del corpus de destilación (`jev-distill-corpus-v3`).
- Dominio restringido: entrenado para selección de acciones entre conjuntos predefinidos; no es un modelo de generación de texto general ni de razonamiento abierto.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no disponible; se desconoce su comportamiento con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en entornos regulados.
- Las pruebas empíricas citadas son escasas (3 escenarios) y no constituyen una validación robusta; el JevBench Strict de 62,53% indica un rendimiento moderado, no excelente.
- El modelo tiene muy poca tracción (95 descargas, 1 like) y no hay evidencia de uso en producción ni revisión independiente.
- Fecha de creación futura (2026-11-24) en los metadatos: verificar la autenticidad y vigencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AnkitNayak-dev/QJev-1.5B-Abliterated
- GitHub: https://github.com/AnkitNayak-dev/QJev-1.5B
- Paper de abliteración (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- JevBench: https://benchmarkheaven.com/jev-models
- Dataset: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
