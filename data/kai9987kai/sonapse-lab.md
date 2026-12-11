# Kai9987kai/Sonapse-LAB

## Resumen

Sonapse-LAB (publicado por Kai9987kai bajo el nombre de SYNAPSE: Developmental Connectome Intelligence & Weight-Space Lab, edición SAIL) es un banco de trabajo de investigación en inteligencia cognitiva encarnada, no un modelo de lenguaje al uso. Se distribuye como repositorio de código PyTorch (0,1 GB) con licencia Apache 2.0 y está diseñado para ejecutarse prioritariamente en CPU, combinando grafos neuronales recurrentes con signo, neurogénesis online de conectoma, regulación homeostática interoceptiva y deliberación cognitiva de doble proceso.

El sistema integra varios subsistemas: un sustrato de conectoma recurrente con conectividad basada en perfiles FlyWire, MANC y Optic Lobe; un controlador MoE preentrenado y congelado (Poseidon Tidal, 4 expertos, anchura oculta 128, 2 pasos recurrentes, 6 clases de intención); un motor de neurogénesis (Archimedes) que crea y poda sinapsis online respetando la ley de Dale; un motor homeostático con 6 vitales corporales y neuromoduladores (DA, 5-HT, OA, ACh); y un núcleo cognitivo MiMoMix de doble proceso (System 1 reflexivo frente a System 2 con Adaptive Computation Time).

Es relevante ahora porque propone una vía alternativa a los LLM para investigación en cognición encarnada, aprendizaje continuo y programación en el espacio de pesos, con auditorías de contratos y resultados piloto publicados. No obstante, el propio autor advierte que la disponibilidad de módulos no implica capacidad encarnada ni fidelidad biológica, y que la planificación MPC está desactivada por defecto tras un estudio que no halló ganancias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo neuronal recurrente con signo (conectoma) + MoE congelado + motor de neurogénesis + núcleo de doble proceso MiMoMix |
| Parametros totales | No disponible (el controlador MoE tiene 4 expertos y anchura oculta 128; el total del sistema no se especifica) |
| Parametros activos | No disponible (MoE de 4 expertos, sin cifra de activos publicada) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre observaciones de un entorno virtual) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`tidal_core.pt` con SHA-256 `a053104a...`); repositorio de código, no pesos de LLM |

## Arquitectura y entrenamiento

La arquitectura combina un sustrato de conectoma recurrente de tasa (GraftBrain) con conectividad base con signo derivada de perfiles FlyWire, MANC y Optic Lobe, 8 sitios de injerto intermodular y cumplimiento estricto de la ley de Dale. Sobre él se acopla un controlador MoE preentrenado y congelado (Poseidon Tidal, 4 expertos, 128 de anchura, 2 pasos recurrentes, 6 clases de intención: rest, forage, drink, shelter, explore, flee) mediante puentes residuales. Un motor homeostático modula el sustrato con neuromoduladores (dopamina, serotonina, octopamina, acetilcolina) y un reservorio de calcio astrocítico.

El entrenamiento no sigue el paradigma de preentrenamiento masivo de tokens. Se describe un aprendizaje de transiciones ejecutadas integrado, neurogénesis online continua con seguimiento de covarianza de Welford, apoptosis de sinapsis inactivas y sinaptogénesis de pares de alta covarianza condicionada por RPE dopaminérgico y calcio astrocítico. La track SAIL añade consolidación tipo sueño estudiante-profesor, memoria de pesos rápidos (uTTT y Titans), modelos del mundo recurrentes con planificación MPC (horizontes 1, 3, 5, 10) y currículos ReLIFT. No se publican cifras de tokens de entrenamiento ni de composición del dataset.

## Capacidades

- Control sensorimotor en un entorno virtual dinámico (acciones de avance, giro, alcance, altura y agarre).
- Deliberación de doble proceso: reflejos rápidos (System 1) y búsqueda mental multi-paso con Adaptive Computation Time (System 2).
- Regulación homeostática de 6 vitales (energía, resistencia, salud, amenaza, exposición, hambre) con acoplamiento neuromodulador.
- Neurogénesis y poda sináptica online con preservación de signo (ley de Dale).
- Predicción de dinámicas del entorno mediante un ensemble de 3 miembros (bootstrap RLS) con calibrador de incertidumbre.
- Programación en el espacio de pesos con parches validados y rollback atómico, más política de meta-mejora heredada (RSI).
- Memoria asociativa de pesos rápidos (uTTT y Titans) y memoria episódica de sorpresa.
- Planificación MPC opcional y experimental (desactivada por defecto; estudio del 14 de noviembre de 2026 sin ganancia de completación y menor retorno emparejado que el actor).
- Interfaz web local con telemetría en vivo y visualización 3D del conectoma.
- No se documenta soporte de tool calling, function calling ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en aprendizaje continuo: el motor de neurogénesis permite estudiar plasticidad estructural online sin reentrenamiento completo, útil para experimentos sobre olvido catastrófico.
- Simulación de agentes encarnados: el sustrato de conectoma con actuadores y vitales sirve para probar políticas sensorimotoras en ecologías virtuales dinámicas.
- Estudio de neuromodulación artificial: el acoplamiento de DA, 5-HT, OA y ACh sobre la conectividad permite experimentar con modelos de regulación afectiva y motivación.
- Benchmarking de planificación frente a reflejos: la comparación entre System 1 y System 2 (ACT) con MPC de horizonte variable permite medir el coste-beneficio de la deliberación.
- Docencia en neurociencia computacional: la visualización 3D del conectoma y la telemetría en vivo facilitan explicar plasticidad, homeostasis y ley de Dale.
- Pruebas de programación en el espacio de pesos: el registro de transacciones con rollback atómico permite validar técnicas de edición de pesos en un entorno controlado.
- Reproducción de currículos ReLIFT: útil para investigar aprendizaje por desafíos verificables en agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un estudio retenido del 14 de noviembre de 2026 sobre planificación consciente de tarea que no halló ganancia de completación y un retorno emparejado inferior al del actor, pero no se aportan cifras numéricas en la información proporcionada.

## Requisitos de hardware

- Diseñado como plataforma CPU-first; la inferencia principal no requiere GPU.
- Se usan aceleradores PyTorch compatibles para el ajuste aislado de injertos neuronales cuando están presentes.
- No se especifica VRAM mínima ni recomendada.
- No se documentan GPU concretas (A100, H100, RTX 4090) ni si cabe en GPU de consumo.
- Opciones de despliegue: ejecución local en CPU con PyTorch, interfaz web local y herramientas CLI auditadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Sonapse-LAB no es un modelo de lenguaje y no se han identificado en la información proporcionada alternativas comparables de la misma categoría (plataformas de investigación en cognición encarnada con conectoma y neurogénesis) con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- El propio autor advierte que la disponibilidad de módulos no establece capacidad encarnada ni fidelidad biológica.
- La planificación MPC está desactivada por defecto y su estudio retenido no mostró ganancias; no debe asumirse capacidad de planificación fiable.
- El controlador MoE (Poseidon Tidal) se mantiene congelado durante la ejecución ordinaria; no es un modelo entrenable de propósito general.
- No es un modelo de lenguaje: no genera texto libre, no soporta tool calling y no cubre tareas NLP convencionales.
- Solo se declara inglés como idioma; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación no evaluado en el sentido de LLM; la predicción se basa en un ensemble con calibrador heurístico de incertidumbre.
- Sesgos: no documentados, pero la conectividad base deriva de datos biológicos de mosca (FlyWire, MANC) y puede no generalizar a otros dominios.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de benchmarks desaconsejan su uso en producción sin validación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/Sonapse-LAB
- Auditoría de recuperación de diseño: docs/design-audit.md (referenciada en la model card)
- Auditoría del contrato Antigravity: docs/antigravity-audit.md
- Especificación de entrenamiento de injertos neuronales: docs/training-graft.md
- Guía de fuente y verificación del conectoma: docs/connectome-data.md
- Informe de cómputo, entrenamiento y piloto de conectoma: docs/results/2026-11-07-compute-training-connectome.md
- Informe y recibo del estudio de planificación consciente de tarea: docs/results/2026-11-14-task-aware-planning.md
- Protocolo congelado del estudio: docs/results/2026-11-14-task-aware-planning-protocol.json
- Referencias arXiv citadas en los tags: arxiv:1805.12114, arxiv:1906.08253
