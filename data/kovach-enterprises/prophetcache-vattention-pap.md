# Kovach-Enterprises/prophetcache-vattention-pap

## Resumen

ProphetCache (PAP, *Predictive Asynchronous Paging*) es un artefacto de investigación publicado por Kovach-Enterprises en Hugging Face que no contiene pesos de un modelo de lenguaje, sino un conjunto de especificaciones y registros (`frameworks.jsonl`) que describen una técnica de optimización de memoria para inferencia de LLM. Concretamente, propone extender PagedAttention y vAttention desde una asignación reactiva de páginas hacia un prefetching especulativo y proactivo del KV cache, apoyándose en las primitivas de CUDA Virtual Memory Management (`cuMemCreate`, `cuMemMap`, `cuMemSetAccess`, `cudaMemPrefetchAsync`).

La propuesta organiza la memoria en tres niveles: FWK-001 (PagedAttention clásico como línea base A), FWK-002 (vAttention a nivel de driver como línea base B) y FWK-003 (ProphetCache PAP, denominado "Bed-C"), que introduce un "Prophet Engine" ejecutado en un stream CUDA y partición de SM aislados, un token por delante del kernel principal del LLM. Ese motor híbrido combina búsqueda de n-gramas episódica con vectores de dominio semántico (Code `[1,0]` frente a Prose `[0,1]`) para emitir un *Optimization Vector* y disparar la precarga asíncrona de páginas.

El interés del artefacto es metodológico más que de producto: define un protocolo de validación en tres fases con métricas concretas (`p99 mem_wait_ns`, `p99 TPOT`, *Prophet Hit Rate*) y un test de estrés de cambio de contexto que fuerza contaminación de caché y mide la recuperación mediante el vector semántico. No se publican pesos, vocabulario, tokenizador ni resultados numéricos de benchmarks en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; artefacto de optimización de inferencia sobre PagedAttention / vAttention con prefetching asíncrono (CUDA VMM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene `frameworks.jsonl` con registros estructurados; no se declaran pesos) |

## Arquitectura y entrenamiento

El artefacto describe una jerarquía de memoria de tres niveles. FWK-001 reproduce PagedAttention con tabla de bloques software para el KV cache, eliminando fragmentación interna y externa. FWK-002 corresponde a vAttention, que usa CUDA VMM a nivel de driver para desacoplar el espacio de direcciones virtual del kernel de cómputo, sin modificar los kernels de FlashAttention. FWK-003, ProphetCache PAP, añade un motor de predicción aislado en un stream CUDA y una partición de SM dedicada ("Prophet Engine") que se ejecuta un token por delante del kernel principal del LLM.

La predicción es híbrida: búsqueda episódica de n-gramas en un hash-map más vectores de dominio semántico binarios que etiquetan el contexto como código o prosa. Con esa señal se emite un *Optimization Vector* que dispara `cudaMemPrefetchAsync` sobre las páginas que se prevé reutilizar. El protocolo de validación se divide en tres fases: fase 1 con testbed y líneas base (vLLM de serie como Bed-A, vAttention con Prophet desactivado como Bed-B, y el prefetcher n-gram de ProphetCache-V1 como Bed-C), instrumentadas con temporizadores de stall a nivel de kernel (`mem_wait_ns`); fase 2, un *showdown* genérico con carga mixta midiendo `p99 mem_wait_ns`, `p99 TPOT` y *Prophet Hit Rate* (páginas precargadas usadas entre páginas precargadas totales); y fase 3, un test de estrés de cambio de contexto con cebado en código, contaminación forzada con prosa y recuperación mediante el vector semántico.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO, porque el artefacto no entrena un modelo de lenguaje. Tampoco se especifican los hiperparámetros del predictor (tamaño de n, dimensión del vector semántico, umbrales de prefetch) ni el coste en SM del Prophet Engine.

## Capacidades

- Definición formal de tres frameworks de gestión de KV cache (FWK-001, FWK-002, FWK-003) con registros estructurados en `frameworks.jsonl`.
- Especificación de un mecanismo de prefetching asíncrono basado en `cudaMemPrefetchAsync` sobre memoria virtual gestionada por CUDA VMM.
- Predicción híbrida de reutilización de páginas: n-gramas episódicos más vectores de dominio semántico binarios (código frente a prosa).
- Aislamiento de un "Prophet Engine" en stream CUDA y partición de SM separados del kernel principal.
- Protocolo de validación reproducible en tres fases con métricas definidas (`p99 mem_wait_ns`, `p99 TPOT`, *Prophet Hit Rate*).
- Test de estrés de cambio de contexto con cebado, contaminación de caché y recuperación semántica.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Investigación en gestión de KV cache: sirve como especificación de partida para reproducir las tres líneas base (PagedAttention, vAttention, ProphetCache) en un testbed propio y comparar `p99 mem_wait_ns`.
- Diseño de motores de inferencia: los registros de `frameworks.jsonl` pueden usarse como referencia para implementar prefetching asíncrono sobre vLLM u otros servidores que ya empleen PagedAttention.
- Evaluación de políticas de prefetching: el *Prophet Hit Rate* propuesto permite comparar políticas n-gram frente a políticas semánticas bajo la misma carga mixta.
- Análisis de cambio de contexto en asistentes de código: la fase 3 modela el caso de un asistente que pasa de código a prosa y mide la penalización por contaminación de caché y la velocidad de recuperación.
- Docencia y divulgación técnica: la separación en tres niveles y el vocabulario de métricas facilitan explicar la diferencia entre paginación reactiva y proactiva en CUDA VMM.
- Base para experimentos de aislamiento de SM: el concepto de partición dedicada al motor de predicción es reutilizable para estudiar el compromiso entre recursos de cómputo reservados y latencia de stall.
- Exploración interactiva: el Space complementario `Kovach-Enterprises/prophetcache-pap-explorer` permite inspeccionar los registros del manifiesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card define las métricas que se medirían (`p99 mem_wait_ns`, `p99 TPOT`, *Prophet Hit Rate*) y el protocolo en tres fases, pero no incluye valores numéricos, curvas ni comparativas cuantitativas entre Bed-A, Bed-B y Bed-C.

## Requisitos de hardware

- No aplica VRAM para pesos de modelo: el repositorio no contiene pesos.
- Requiere GPU NVIDIA con soporte de CUDA Virtual Memory Management (`cuMemCreate`, `cuMemMap`, `cuMemSetAccess`) y de `cudaMemPrefetchAsync`; no se especifica versión mínima de CUDA ni de driver.
- El diseño exige capacidad de crear streams CUDA adicionales y de particionar SMs para el "Prophet Engine"; no se detalla el número de SMs reservados ni el impacto en ocupación.
- No se indican modelos de GPU recomendados (A100, H100, RTX 4090 u otros) ni si el enfoque es viable en GPU de consumo.
- Opciones de despliegue: el artefacto no es desplegable como servicio; las líneas base mencionadas son vLLM de serie y vAttention. No se documenta integración con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; las métricas objetivo (`p99 TPOT`, `p99 mem_wait_ns`) se definen pero no se reportan valores.

## Comparativa con modelos similares

| Artefacto | Tipo | Mecanismo | Métricas definidas | Licencia | Pesos |
|---|---|---|---|---|---|
| ProphetCache PAP (FWK-003) | Especificación de optimización de KV cache | Prefetching asíncrono con n-gramas y vector semántico | `p99 mem_wait_ns`, `p99 TPOT`, Prophet Hit Rate | MIT | No |
| PagedAttention (FWK-001) | Técnica de paginación software | Tabla de bloques para KV cache | No especificadas en este artefacto | No indicada en la información | No |
| vAttention (FWK-002) | Técnica de gestión de memoria a nivel de driver | CUDA VMM sin modificar kernels de FlashAttention | No especificadas en este artefacto | No indicada en la información | No |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador ni pipeline; no puede usarse para inferencia directa.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación externa ni de reproducibilidad independiente.
- No se publican resultados numéricos de las tres fases; las afirmaciones sobre reducción de stalls o mejora de TPOT no están respaldadas por datos en la model card.
- El predictor semántico se limita a dos dominios (código y prosa) según la descripción; el comportamiento fuera de esos dominios no se documenta.
- El particionado de SMs para el Prophet Engine puede reducir los recursos disponibles para el kernel principal; no se cuantifica ese coste.
- Dependencia fuerte de APIs de CUDA VMM y de `cudaMemPrefetchAsync`, con portabilidad no documentada a otros backends (ROCm, Metal, CPU).
- No se especifican versiones mínimas de CUDA, driver ni GPU compatibles, lo que dificulta la reproducción.
- Riesgo de sobreajuste del predictor a las cargas de prueba descritas (Workload-Code y Workload-Prose); no se describe validación con cargas reales diversas.
- Licencia MIT permite uso comercial del artefacto, pero al no haber pesos ni código de implementación publicado, el alcance práctico de esa licencia es limitado.
- La fecha de creación indicada (2026-11-17) es posterior a la fecha habitual de consulta; conviene verificar la integridad y el origen del repositorio antes de citarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kovach-Enterprises/prophetcache-vattention-pap
- Space complementario: https://huggingface.co/spaces/Kovach-Enterprises/prophetcache-pap-explorer
- Manifiesto de frameworks: `frameworks.jsonl` dentro del repositorio
- Paper, blog o repositorio de código adicional: no disponible en la información proporcionada
