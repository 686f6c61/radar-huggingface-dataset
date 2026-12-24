# BurnyCoder/grading-explanations-by-simulation

## Resumen

`BurnyCoder/grading-explanations-by-simulation` no es un modelo generativo al uso, sino el paquete de artefactos de un estudio de interpretabilidad mecanicista: el conjunto de redes de reemplazo, transcripciones de sesiones y modelos entrenados que acompañan al trabajo *Grading mechanistic explanations by weights-blind simulation*, de Libor "Burny" Burian y Victor Levoso, desarrollado en un hackathon de la comunidad mechinterp.com.

El experimento consiste en que un agente LLM (Claude Haiku 5.5 en Claude Code, sin acceso a los pesos objetivo) lee una explicación de un transformer de una sola capa que suma módulos (Nanda et al., 2023) y escribe los pesos de una red de reemplazo. Dicha red se evalúa frente al objetivo mediante KL de salida y similitud de estados ocultos validada cruzadamente. El interés actual radica en que el repo documenta un resultado contraintuitivo: en la comparativa emparejada de diciembre de 2026 sobre 240 sesiones, el prompt "Pizza" obtuvo mayor similitud de estados ocultos que el prompt "Clock" (diferencia en T0 de -0,212, IC bootstrap del 95 % entre -0,245 y -0,162), y las auditorías independientes posteriores demuestran una imposibilidad de simetría de prompt en una capa que explica la inversión.

El repositorio pesa 2,6 GB y agrupa pesos, compiladores y trazas de ejecución; no se le deben asignar capacidades de generación de texto, visión o tool calling, porque su función es servir de material reproducible y auditable para evaluar explicaciones de circuitos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo preentrenado: artefactos de estudio sobre transformers de una capa para suma modular (redes de reemplazo entrenadas/compiladas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los artefactos no son un modelo multilingüe) |
| Licencia | MIT |
| Formato de pesos | No disponible en la información proporcionada; el repo incluye archivos de pesos de sesiones (tres sesiones fallidas no tienen archivo de pesos y una carece además de builder) |

## Arquitectura y entrenamiento

Los objetos entrenados del repositorio son transformers de una sola capa que aprenden adición modular dentro del fenómeno de *grokking*, según la línea de Nanda et al. (2023, arXiv:2301.05217). El estudio no entrena un modelo de lenguaje generalista: compara explicaciones mecanísticas de esos circuitos puntuando redes de reemplazo generadas por un agente LLM. El agente recibe la tarea, la arquitectura y un auto-test, y produce los pesos de la red; la evaluación combina KL de salida y similitud de estados ocultos con validación cruzada.

El detalle metodológico relevante aparece en las auditorías de diciembre de 2026: la métrica histórica E2 mezcla frecuencias y entropía cruzada, el auto-test de la tarea daba retroalimentación sobre todo el dominio, los agentes Haiku históricos probaron a menudo varias configuraciones candidatas y el grupo sin explicación superó al grupo solo-algoritmo en T0. Dos auditorías independientes del 22 de diciembre demuestran la imposibilidad de simetría de prompt en una capa detrás de la inversión emparejada (118/120 rupturas posicionales de Clock frente a 0/117 de Pizza, con R²_sound ≤ 1 − f_antisym) y confirman identidad bit a bit de W_E..b_in entre controles de compilador emparejados. El estudio, según sus propios autores, no identifica un circuito causal único.

## Capacidades

- Evaluación de explicaciones mecanísticas mediante simulación independiente de los pesos ("weights-blind simulation").
- Generación de redes de reemplazo por parte de un agente LLM y puntuación frente al modelo objetivo con KL de salida y similitud de estados ocultos cruzada.
- Material reproducible de experimentos de grokking en suma modular con transformers de una capa.
- Transcripciones de sesiones, scripts de compilación de pesos y auto-tests de tarea.
- Explorador interactivo de resultados y análisis direccionales (predicción generado→objetivo frente a objetivo→generado).
- No soporta tool calling, agentes propios, visión, audio ni generación de texto como modelo desplegable: es un paquete de artefactos de investigación.

## Casos de uso

- Revisión de trabajos de interpretabilidad: investigadores que propongan explicaciones de circuitos pueden compilarlos como redes de reemplazo y puntuarlos contra el objetivo mediante KL y similitud de estados ocultos, comparando resultados con los 240 registros emparejados del estudio.
- Auditoría de la inversión por prompt: el repositorio incluye las mediciones JSON de antisimetría (118/120 frente a 0/117) y los controles bit a bit para reproducir y verificar el mecanismo que invierte la métrica de estados ocultos.
- Reproducibilidad de experimentos de grokking: los modelos de reemplazo y los pesos del repositorio hermano `BurnyCoder/grokking-modular-addition-runs` permiten volver a ejecutar la tarea de suma modular en el régimen de grokking sin reentrenar desde cero.
- Desarrollo de métodos automáticos de evaluación: las transcripciones y las tramas de compilación sirven para entrenar o depurar métricas alternativas de fidelidad de explicaciones, evitando las contaminaciones señaladas por la revisión independiente (frecuencias mezcladas en E2, auto-test sobre el dominio completo, múltiples configuraciones candidatas).
- Benchmarking de agentes LLM en tareas de escritura de pesos: cualquier evaluación posterior de un agente que compile explicaciones en pesos puede contrastarse con las sesiones de Claude Haiku 5.5 y las evaluaciones con modelos Qwen locales, que quedaron en nivel de azar.
- Formación universitaria y talleres de mechinterp: los artefactos disponibles (paper en PDF, póster de NeurIPS, tarjeta resumen de una imagen, GIF de condiciones y explorador interactivo) sirven como material didáctico o de discusión sobre cómo puntuar explicaciones mecanísticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible. Los únicos datos cuantitativos son los del estudio: en la comparativa emparejada de diciembre de 2026 sobre 240 sesiones en tres objetivos, Clock menos Pizza en similitud de estados ocultos sobre T0 fue -0,212 (IC bootstrap emparejado del 95 %: -0,245 a -0,162), mientras que Clock produjo probabilidades de respuesta más cercanas de media en todos los objetivos.

## Requisitos de hardware

- Los 2,6 GB del repositorio son artefactos almacenados (pesos de redes de una capa, transcripciones y compiladores), no un modelo de miles de millones de parámetros que requiera VRAM de inferencia intensiva; no se publican requisitos de VRAM concretos.
- Al tratarse de transformers de una capa para suma modular, la ejecución de la compilación y del puntuado de reemplazo es viable en CPU convencional; GPU no es imprescindible.
- No se indican GPU recomendadas (A100, H100, RTX 4090) ni opciones tipo vLLM, llama.cpp, Ollama o TGI: no aplica a este repositorio.
- La ejecución del estudio histórico requería un endpoint de un LLM externo (Claude Haiku 5.5 en Claude Code); los modelos Qwen locales se probaron y resultaron en nivel de azar, sin que se especifique hardware.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

| Artefacto | Tipo | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|
| BurnyCoder/grading-explanations-by-simulation | Artifacts de estudio (redes de reemplazo, transcripciones, compiladores) | Puntuar explicaciones mecanísticas por simulación sin pesos | MIT | Hugging Face (0 descargas, 0 likes) |
| BurnyCoder/grokking-modular-addition-runs | Modelos objetivo de grokking en suma modular | Referencia contra la que se puntúan los reemplazos | No disponible | Hugging Face |
| Nanda et al. (2023) artefactos y código | Implementación de referencia del transformer de suma modular | Explicación de circuitos de adición modular | No disponible | arXiv 2301.05217, repositorio del paper |

No hay en la información disponible un dataset o repositorio directamente homologable que proponga evaluación por simulación independiente de pesos con emparejamiento por prompts y auditoría de antisimetría.

## Limitaciones y advertencias

- No es un modelo para producción: no genera texto, no hace tool calling ni tiene contexto o cuantizaciones aprovechables por el usuario.
- La revisión independiente del 18 de diciembre de 2026 distingue entre puntuaciones fiables de checkpoints y evidencia causal limitada; no debe tomarse la habilidad del agente como una explicación causal del circuito.
- La métrica histórica E2 mezcla frecuencias y entropía cruzada, y el auto-test de la tarea proporcionaba retroalimentación sobre el dominio completo, dos factores que pueden inflar los resultados.
- El grupo no-explicación superó al grupo solo-algoritmo en T0: interpretar los resultados como confirmación de que la explicación mejora la simulación sería erróneo.
- Las sesiones con Claude Haiku a menudo probaron varias configuraciones candidatas, lo que sesga la comparación frente a ejecuciones de un solo intento.
- Tres sesiones fallidas carecen de archivo de pesos y una también de builder; el inventario no es completo.
- La comparativa emparejada es de muestra única y los datos de antisimetría son un análisis posterior, no una validación externa a gran escala.
- Licencia MIT: permisiva para reutilización y uso comercial de los artefactos, pero el estudio advierte de que no identifica un circuito causal único y recomienda no presentar los resultados como confirmación de una explicación mecanística.
- Repositorio sin tracción (0 descargas, 0 likes) y sin pipeline o idiomas declarados en la ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/grading-explanations-by-simulation
- Modelos objetivo: https://huggingface.co/BurnyCoder/grokking-modular-addition-runs
- Repositorio GitHub del estudio: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations
- Paper (PDF): https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/paper.pdf
- Póster de NeurIPS (PDF): https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/figures/poster.pdf
- Resumen en una imagen: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/figures/summary_card.png
- GIF animado de condiciones: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/figures/conditions_T0.gif
- Explorador interactivo de resultados: https://burnycoder.github.io/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/
- Preregistro emparejado: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/paired/preregistration.md
- Estado de ejecuciones: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/runs.md
- Experimentos emparejados: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/experiments/04-paired/experiment.md
- Revisión independiente (2026-12-18): https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/reviews/independent-review-2026-12-18.md
- Comprobaciones de transcripciones: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/reviews/integrity-2026-12-18.md
- Precisión de compilador: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/reviews/compiler-precision-2026-12-18.md
- Análisis direccional: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/reviews/direction-2026-12-18.md
- Auditoría independiente profunda (2026-12-22): https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/reviews/deep-independent-audit-2026-12-22.md
- Informe de antisimetría: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/reviews/independent-audit-2026-12-22.md
- Mediciones de antisimetría (JSON): https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/results/paired/antisymmetry_audit.json
- Comparación de ecuaciones/refit: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/reviews/refit-2026-12-18.md
- Paper de referencia sobre grokking y suma modular: https://arxiv.org/abs/2301.05217
