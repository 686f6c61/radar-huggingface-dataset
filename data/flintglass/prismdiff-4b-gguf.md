# flintglass/PrismDiff-4B-GGUF

## Resumen

PrismDiff-4B-GGUF es la distribución en formato GGUF del modelo PrismDiff-4B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en una tarea muy concreta: la revisión de diffs de pull requests (PR), la detección de bugs y la clasificación de cambios de código. El modelo base es flintglass/PrismDiff-4B, y esta versión empaqueta sus pesos en cuantizaciones GGUF para su ejecución local en llama.cpp, Ollama, LM Studio y Jan.

El modelo resuelve un problema acotado pero relevante en el flujo de trabajo de desarrollo: dado un diff de Git, determinar si introduce un fallo, clasificar el tipo de cambio y emitir juicios contrafactuales sobre pares de diffs. Su corpus de evaluación, PrismDiff-Hard, está compuesto por 500 pares contrafactuales y 1.000 diffs de PR, lo que indica un enfoque deliberado hacia la robustez frente a cambios sutiles.

La relevancia de esta ficha radica en que se trata de un modelo pequeño y de licencia permisiva (Apache-2.0) pensado para ejecución local, lo que lo hace atractivo para integraciones en CI/CD o herramientas de revisión sin depender de APIs externas. No obstante, la información pública disponible es escasa: no se detallan la arquitectura interna, la composición del dataset de entrenamiento ni el proceso de alineación, extremos que se indican como no disponibles a lo largo de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base flintglass/PrismDiff-4B; presumiblemente transformer, sin confirmar) |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (2,55 GB), Q5_K_M (2,88 GB), Q8_0 (4,17 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 10,3 GB; el modelo base en safetensors) |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo base PrismDiff-4B: la model card no especifica si se trata de un transformer denso, un modelo con atención lineal, una arquitectura híbrida o cualquier otra variante. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otro tipo de alineación. Lo único que se menciona es el corpus de evaluación PrismDiff-Hard y que las métricas se midieron sobre el modelo BF16 fusionado con LoRA, lo que sugiere que el ajuste se realizó mediante LoRA sobre una base no especificada.

La innovación destacable, según la información disponible, no está en la arquitectura sino en la formulación de la tarea: el benchmark se construye con pares contrafactuales, es decir, pares de diffs que difieren en un aspecto crítico que determina si introducen un bug o no. Este diseño evalúa la capacidad del modelo de discriminar cambios sutiles en lugar de limitarse a patrones superficiales. Las cuantizaciones GGUF se probaron con `llama-cli` (smoke test), no con una evaluación completa, según advierte la propia model card.

## Capacidades

- Generación de texto orientada a revisión de código y análisis de diffs de Git.
- Detección de bugs en cambios de código (bug detection) con métrica F1 reportada.
- Clasificación de cambios en 8 categorías (8-class categorization).
- Razonamiento contrafactual sobre pares de diffs (pairwise accuracy).
- Juicio sobre cambios benignos difíciles (hard-benign), con control de falsos positivos.
- Soporte de conversación (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Revisión automática de pull requests en CI/CD: el modelo puede recibir el diff de un PR y emitir un juicio sobre si introduce un bug, integrándose como paso previo a la revisión humana para priorizar qué PRs requieren atención.
- Detección de regresiones en pipelines de integración: dado un cambio, el modelo clasifica el tipo de modificación y señala posibles fallos, lo que permite bloquear merges automáticamente en función de un umbral de confianza.
- Triaje de issues y PRs en repositorios grandes: con un modelo de ~4 B ejecutable en local, se puede procesar un volumen alto de diffs sin coste de API, clasificándolos en las 8 categorías para enrutarlos al revisor adecuado.
- Asistente local para desarrolladores en el IDE: mediante Ollama o LM Studio, el modelo puede analizar el diff staged antes de un commit y advertir de cambios sospechosos, manteniendo el código en la máquina del desarrollador.
- Evaluación de calidad de parches generados por otros modelos: el modelo puede actuar como juez para comparar dos versiones de un mismo cambio (pares contrafactuales) y determinar cuál es más probable que sea correcta.
- Auditoría de cambios en entornos con requisitos de privacidad: al ejecutarse en local con licencia Apache-2.0, es apto para revisar diffs de código propietario sin enviar datos a servicios externos.
- Filtrado de falsos positivos en herramientas de análisis estático: su métrica de hard-benign FPR (1,60%) sugiere que puede usarse para descartar alertas benignas antes de escalarlas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismDiff-Hard (n = 500 pares contrafactuales / 1.000 diffs de PR, evaluación en BF16):

| Modelo | Pairwise Acc ↑ | Bug F1 ↑ | Hard-Benign FPR ↓ | Bug Recall ↑ | 8-Class Cat Acc ↑ | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| PrismDiff-4B (BF16) | 85,80 % (+59,60 pts) | 91,91 % | 1,60 % | 86,40 % | 82,80 % | 57,2 (-49,8 %) |
| Qwen/Qwen3.5-4B (base sin ajustar) | 26,20 % | 70,91 % | 68,20 % | 92,40 % | 68,80 % | 113,9 |

Nota: las métricas se midieron sobre el modelo BF16 fusionado con LoRA; las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test), por lo que no hay resultados de benchmark específicos para las versiones Q4_K_M, Q5_K_M y Q8_0. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros estándares generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB para Q4_K_M, 2,9 GB para Q5_K_M y 4,2 GB para Q8_0, más el overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M con contexto moderado; una RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para Q8_0 se recomienda al menos 8 GB de VRAM.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más de VRAM para Q4_K_M y Q5_K_M; también es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia tipo endpoint.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de latencia ni de tokens por segundo para estas cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PrismDiff-4B-GGUF | ~4,2 B | no disponible | Apache-2.0 | Revisión de diffs y detección de bugs | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | ~4 B (no confirmado) | no disponible | no disponible en la información | Modelo generalista | HF |
| Modelos de revisión de código generalistas | no disponible | no disponible | variable | Revisión de código genérica | variable |

La comparación directa solo es posible con Qwen3.5-4B, que en el benchmark PrismDiff-Hard obtiene resultados muy inferiores en pairwise accuracy (26,20 % frente a 85,80 %) y en hard-benign FPR (68,20 % frente a 1,60 %), aunque supera ligeramente en bug recall (92,40 % frente a 86,40 %). No se dispone de datos de otros modelos especializados en revisión de diffs para establecer una comparativa más amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un modelo de ~4 B especializado, puede generar justificaciones plausibles pero incorrectas sobre diffs ambiguos.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide garantizar el manejo de diffs muy extensos o repositorios completos.
- Limitación de idioma: el modelo solo declara soporte de inglés, por lo que la revisión de código con comentarios, mensajes de commit o documentación en otros idiomas puede degradarse.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se han identificado cláusulas adicionales, pero conviene revisar el texto completo de la licencia.
- Caveat de producción: las cuantizaciones GGUF solo se han sometido a smoke test con `llama-cli`; no hay garantía de que el rendimiento medido en BF16 se mantenga en Q4_K_M o Q5_K_M. Se recomienda validar en el corpus propio antes de desplegar.
- El modelo está especializado en revisión de diffs; su uso como modelo generalista de texto o código no está respaldado por benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDiff-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismDiff-4B
- Dataset de evaluación/entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
