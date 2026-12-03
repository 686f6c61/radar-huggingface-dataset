# Austriani/Inkling-2-Mini-Unbound-v3.1-ik_llama.cpp

## Resumen

Inkling-2-Mini-Unbound-v3.1-ik_llama.cpp es una cuantización GGUF del modelo base nokeepai/Inkling-2-Mini-Unbound, publicada por el usuario Austriani. Se trata de una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo Inkling-2-Mini, un modelo de mezcla de expertos (MoE) de 26.070.385.152 parámetros totales con arquitectura de transformer con bucles (looped transformer / looped MoE) y 128 expertos. El modelo es multimodal (image-text-to-text) y está orientado a razonamiento, código y contexto largo.

La relevancia de esta ficha reside en que combina varias características poco habituales en un mismo artefacto: cuantización GGUF optimizada para ik_llama.cpp, soporte declarado de hasta 1M de tokens de contexto, capacidades de visión y un proceso de "abliteration" que elimina las negativas del modelo. El autor etiqueta la cuantización como "kld-leader" y "trellis-quant", lo que sugiere una optimización orientada a minimizar la divergencia KL respecto al modelo original, si bien no se aportan métricas verificables en la información disponible.

El modelo está pensado para desarrolladores que necesiten ejecutar localmente un MoE de gran tamaño con capacidades multimodales y de razonamiento, aceptando las implicaciones de una variante sin censura. La licencia declarada es Apache 2.0, aunque debe verificarse en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer / looped MoE (mixture-of-experts) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (declarado en tags; no verificado) |
| Tipos de cuantizacion | GGUF (variantes IQK, trellis-quant, imatrix; niveles concretos no disponibles) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería ik_llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles (looped transformer) combinado con mezcla de expertos (looped MoE) de 128 expertos. Este diseño repite bloques de cómputo varias veces sobre la misma representación, lo que incrementa la profundidad efectiva sin aumentar proporcionalmente el número de parámetros. El número de parámetros activos por token no se especifica en la información disponible, aunque al tratarse de un MoE es previsible que sea muy inferior a los 26.070 millones totales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. El proceso de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) sí está declarado en las etiquetas, pero no se documenta el método exacto. La cuantización se presenta como "trellis-quant" con calibración orientada a código ("coding-calibration") e "imatrix", y el autor la etiqueta como "kld-leader", aunque no se aportan valores de divergencia KL que respalden esa afirmación.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento explícito con modo "thinking" (etiquetas reasoning/thinking).
- Generación y asistencia de código (etiquetas code/coding).
- Capacidades multimodales de visión: pipeline image-text-to-text.
- Contexto largo declarado de hasta 1M tokens.
- Comportamiento "uncensored" / "refusal-removed": el modelo no aplica negativas por defecto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo thinking lo hace plausible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Asistente de código local: el modelo puede integrarse en un IDE o CLI mediante ik_llama.cpp para autocompletado, explicación y refactorización de código, aprovechando su especialización declarada en programación y su calibración orientada a código.
- Análisis de repositorios extensos: con un contexto declarado de 1M tokens, permite cargar grandes volúmenes de código o documentación en una sola pasada para tareas de revisión, auditoría o generación de documentación técnica.
- Procesamiento de documentación con imágenes: al ser image-text-to-text, puede extraer y razonar sobre diagramas, capturas de pantalla o figuras incluidas en manuales técnicos y papers.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve como objeto de estudio para comparar comportamientos con y sin mecanismos de rechazo en un MoE de 26B.
- Generación de contenido creativo sin restricciones: para autores que necesiten un modelo que no aplique negativas en ficción o guiones, asumiendo la responsabilidad editorial y legal correspondiente.
- Despliegue en estaciones de trabajo con GPU de gran memoria: al estar cuantizado en GGUF, puede ejecutarse en entornos locales con ik_llama.cpp sin depender de infraestructura cloud, útil para prototipado rápido y pruebas offline.
- Evaluación de cuantizaciones: la propia naturaleza del repo (trellis-quant, imatrix, coding-calibration) lo convierte en material para comparar calidad de cuantización frente al modelo base en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Con 26.070 millones de parámetros, una cuantización de 4 bits requeriría aproximadamente 13-15 GB solo para pesos, más overhead de contexto KV; una de 8 bits rondaría 26-28 GB. Estas cifras son estimaciones basadas en el recuento de parámetros, no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, serían necesarias GPU con 24 GB o más (RTX 3090/4090, A6000, A100 40/80 GB, H100) para cuantizaciones bajas; para cuantizaciones altas o contexto largo se requeriría memoria muy superior.
- ¿Cabe en GPU consumer? Posiblemente en RTX 3090/4090 con cuantizaciones agresivas (4 bits o menos) y contexto reducido; no confirmado por el autor.
- Opciones de despliegue: ik_llama.cpp (librería declarada). Compatibilidad con llama.cpp, Ollama, vLLM o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1 (este) | 26,07B (MoE, 128 expertos) | 1M (declarado) | Apache 2.0 | GGUF | Multimodal, abliterated, looped MoE |
| nokeepai/Inkling-2-Mini-Unbound (base) | 26,07B | no disponible | Apache 2.0 (según este repo) | safetensors (presumible) | Modelo original sin cuantizar |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con otros modelos de la misma categoría (MoE de ~26B con visión y contexto largo). Se recomienda consultar el modelo base y la documentación de Thinking Machines para obtener referencias.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; el rendimiento en castellano no está garantizado.
- El proceso de abliteration elimina las negativas, lo que incrementa el riesgo de generar contenido dañino, ilegal o no apto para todos los públicos ("not-for-all-audiences" en las etiquetas). No es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- El contexto de 1M tokens está declarado en los tags pero no verificado empíricamente; el rendimiento real en contextos muy largos puede degradarse.
- No se especifican los parámetros activos del MoE, lo que dificulta estimar latencia y coste de inferencia.
- La licencia Apache 2.0 se declara en este repo, pero debe confirmarse en el modelo base nokeepai/Inkling-2-Mini-Unbound, ya que el proceso de abliteration puede tener implicaciones legales distintas según la jurisdicción.
- El autor etiqueta la cuantización como "kld-leader" sin aportar métricas de divergencia KL verificables.
- Compatibilidad limitada a ik_llama.cpp según la librería declarada; no se confirma soporte en otros runners.
- El número de descargas (6020) y likes (1) sugiere una adopción aún limitada; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Austriani/Inkling-2-Mini-Unbound-v3.1-ik_llama.cpp
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- ik_llama.cpp (librería de inferencia): no disponible en la información proporcionada
- Paper o blog de Thinking Machines sobre Inkling: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
