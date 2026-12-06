# Joakimpalm-Zen/Muse-Glimmer-30B-Surgical-6p34-Q4_K-recovered-GGUF

## Resumen

Muse-Glimmer-30B-Surgical-6p34-Q4_K-recovered es un artefacto de investigación publicado por Joakimpalm-Zen dentro del proyecto Xyntetik. Se trata de una cuantización Q4_K del modelo Muse-Glimmer-30B al que se le han eliminado quirúrgicamente los sublayers FFN de las capas 4, 7, 9 y 48 (un 6,34% del decoder), y cuyas escalas de cuantización han sido reentrenadas por destilación contra el modelo padre en BF16. El resultado ocupa 14,61 GiB y alcanza una KLD media de 0,04949 con un top-1 del 97,90% sobre el split de validación del estudio.

El problema que resuelve es concreto: el modelo quirúrgico original no podía publicarse en Q4_K plano porque su KLD (0,05615) superaba el umbral interno del estudio. La recuperación de escalas ataca el término de error introducido por la cuantización en lugar del término de la cirugía, y consigue cerrar la brecha sin modificar los códigos enteros ni el resto de tensores. Es, por tanto, una demostración metodológica de cirugía de modelos y recuperación de escalas más que un lanzamiento de propósito general.

El modelo base declarado es meta-models/Muse-Glimmer-30B, con 27.854.794.240 parámetros reales según safetensors, licencia Apache 2.0 y formato GGUF. La model card lo describe explícitamente como "research artifact, not a general-purpose release", y su utilidad práctica es equivalente a la de su hermano Q8_0 con la mitad de bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Muse-Glimmer-30B), con sublayers FFN eliminados en capas 4, 7, 9 y 48 |
| Parametros totales | 27.854.794.240 (modelo base); el archivo quirúrgico elimina 12 tensores FFN |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (418 tensores cuantizados, F32 en el resto); existe hermano Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (14,61 GiB) |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer denso de aproximadamente 27,85 mil millones de parámetros. Sobre él se aplica una "cirugía de profundidad": se anulan los sublayers FFN de las capas 4, 7, 9 y 48, y se reentrena el primer FFN superviviente aguas abajo de cada corte (capas 5, 8, 10 y 49) contra el padre congelado sobre el corpus auditado run-9 con una dosis de 14,4×. Los 12 tensores FFN eliminados se almacenan como ceros exactos en su forma estándar, de modo que cualquier runtime que cargue el GGUF padre carga este sin cambios en el loader.

La innovación principal es la recuperación de escalas: en lugar de reentrenar pesos, se reentrenan únicamente los campos de escala fp16 `d` y `dmin` de cada bloque en 416 tensores Q4_K (196.591.616 campos en total), dejando intactos todos los códigos enteros, tensores F32, escalas de embedding y cabeza de salida, metadatos y offsets. El entrenamiento consistió en 400 pasos sobre una ventana de 2048 tokens del corpus run-9 (0,82 M tokens), con learning rate 3e-4 coseno y KL forward top-64 hacia el padre BF16 a través del streamer bf16 del estudio y su función de logits con softcap; solo las escalas eran entrenables. El cambio máximo en cualquier peso decodificado fue de 0,0071 y la longitud en bytes es idéntica al archivo sin recuperar.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y la compatibilidad con endpoints indican uso en diálogo multi-turno.
- Inferencia estándar de un LLM denso de ~28B: razonamiento, código y matemáticas heredados del modelo base Muse-Glimmer-30B.
- Compatibilidad con cualquier runtime que ejecute el GGUF padre, sin cambios en el loader.
- Soporte de cuantización de caché KV mediante `--kv k8v4` y `--kv fp4` en Xyntetik Runner v0.5.6 o superior, medido sobre este mismo archivo.
- Servido mediante `xyntetik-runner` con modo `--serve --port`.
- Capacidades específicas del modelo base (tool calling, agentes, multilingüismo, visión): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en cirugía de modelos: sirve como referencia reproducible para estudiar cómo interactúan el error de poda y el error de cuantización cuando las escalas se reentrenan, con evidencia publicada (preregistro, cuatro brazos, logs y código).
- Validación de metodologías de recuperación de escalas: permite replicar el experimento sobre otros modelos usando las herramientas abiertas de Xyntetik Runner (requantización, poda de expertos y eliminación de sublayers).
- Despliegue con restricciones de VRAM: con 14,61 GiB en Q4_K es viable en GPUs de 24 GB donde el Q8_0 (~28 GB) no cabría, manteniendo un top-1 del 97,90% frente al padre.
- Benchmarking de cuantizadores: el par Q4_K plano (fallo, 0,05615) frente a Q4_K recuperado (0,04949) constituye un caso de control para evaluar el impacto de las escalas en la calidad de cuantización.
- Experimentación con caché KV comprimida: los modos `k8v4` y `fp4` de Runner v0.5.6 están medidos sobre este archivo, útil para estudiar el compromiso entre memoria y calidad en contextos largos.
- Docencia y divulgación técnica: ejemplo tangible de que el término de cuantización y el de cirugía no son independientes una vez que las escalas se entrenan.

## Benchmarks y rendimiento

| Metrica | Q4_K plano (sin recuperar) | Q4_K recuperado (este archivo) | Umbral del estudio |
|---|---|---|---|
| KLD media | 0,05615 | 0,04949 | por debajo de ~0,05 (casa) |
| Top-1 con margen | 97,41% | 97,90% | — |
| Veredicto | FAIL | PASS | — |

Medición sobre el split retenido de 45.056 posiciones del estudio. El estudio también reporta que el coste de la cirugía en BF16 es 0,03857 y el término de cuantización Q4_K 0,01930, lo que sitúa la suma cerca de 0,056; tres palancas sobre el término de cirugía dejaban la brecha en +0,00561. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14,61 GiB de pesos en Q4_K, más overhead de contexto y caché KV; con `--kv fp4` o `k8v4` el coste de caché se reduce.
- GPU recomendadas: cualquier GPU con 24 GB o más (RTX 3090, RTX 4090, A10G, L4 con margen ajustado); A100 y H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB y en GPUs de 16 GB solo con contextos muy reducidos o cuantización adicional de caché.
- Opciones de despliegue: Xyntetik Runner (soporte nativo, `--serve`), y cualquier runtime que ejecute el GGUF padre (llama.cpp, Ollama y derivados) sin cambios en el loader.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | KLD media | Top-1 | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Surgical-6p34-Q4_K-recovered (este) | ~27,85B (12 FFN eliminados) | GGUF Q4_K, 14,61 GiB | 0,04949 | 97,90% | Apache 2.0 |
| Muse-Glimmer-30B-Surgical-Q8_0 | ~27,85B (12 FFN eliminados) | GGUF Q8_0, ~28 GB | no disponible | no disponible | Apache 2.0 |
| Muse-Glimmer-30B (padre) | 27,85B | BF16 | referencia | referencia | Apache 2.0 |

La comparación con modelos de otras familias (mismo tamaño o misma tarea) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara "not a general-purpose release"; no debe tratarse como un lanzamiento listo para producción sin evaluación propia.
- La calidad se mide con KLD y top-1 frente al padre sobre un split concreto del estudio; no hay evaluación en tareas downstream estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplica el riesgo inherente al modelo base.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible; condiciona los casos de uso con documentos largos.
- Sesgos: no documentados en la información proporcionada.
- Dependencia de Runner para las funciones medidas (`--kv k8v4`, `--kv fp4` requieren Runner v0.5.6 o superior); en otros runtimes el archivo carga, pero esas optimizaciones no están verificadas.
- La licencia Apache 2.0 permite uso comercial, pero el estado de validación por tiers de Runner y la ausencia de benchmarks estándar desaconsejan usarlo en producción sin pruebas adicionales.
- El modelo base declarado (meta-models/Muse-Glimmer-30B) no está verificado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Joakimpalm-Zen/Muse-Glimmer-30B-Surgical-6p34-Q4_K-recovered-GGUF
- Modelo padre Q8_0: https://huggingface.co/Joakimpalm-Zen/Muse-Glimmer-30B-Surgical-Q8_0-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Colección del experimento (Model Surgery and Scale Recovery): https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-model-surgery-and-scale-recovery-6aa98bab0ecb9723f310c770
- Dataset de evidencia (preregistro, puntuaciones de los cuatro brazos, logs, código): https://huggingface.co/datasets/Joakimpalm-Zen/Muse-Glimmer-30B-scale-recovery-evidence
- Repositorio Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Roster de soporte de modelos: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md#muse-glimmer-30b-surgical-6p34-q4_k-recovered
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Solicitud de modelos: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=model_request.yml
- Reporte de resultados: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=result_report.yml
