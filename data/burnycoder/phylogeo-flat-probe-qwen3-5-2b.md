# BurnyCoder/phylogeo-flat-probe-qwen3.5-2b

## Resumen

El modelo `BurnyCoder/phylogeo-flat-probe-qwen3.5-2b` no es un modelo de lenguaje generativo, sino una sonda (probe) de interpretabilidad entrenada sobre las representaciones internas de `Qwen/Qwen3.5-2B`. Su objetivo es mapear la lectura del token de nombre en la capa 6 del modelo base a un espacio de 10 coordenadas que aproxima la longitud de camino (edge-count) en una topología filogenética muestreada de Open Tree. Es, por tanto, una herramienta de análisis de geometría representacional, no un modelo para despliegue en producción.

El checkpoint implementa una transformación lineal con reducción PCA previa: `x_pca = (x - pca_mean) @ pca_components.T / z_scale` seguida de `z = (x_pca - b) @ W.T`. La correlación de Pearson en el conjunto de entrenamiento es de 0,947 sobre 400 especies ajustadas. El autor lo publica como material reproducible para estudiar si los LLM codifican estructura filogenética en sus activaciones.

La relevancia es metodológica: proporciona un artefacto con pesos, PCA y coordenadas de especies que permite replicar y auditar experimentos de interpretabilidad mecanicista sobre modelos Qwen de 2B. El repositorio pesa 0,0 GB (solo contiene `probe.safetensors` y `species_coordinates.csv`), y la licencia es Apache 2.0. El modelo base `Qwen/Qwen3.5-2B` no está descrito en la información disponible más allá de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal con PCA previa sobre activaciones de la capa 6 de Qwen/Qwen3.5-2B |
| Parametros totales | no disponible (sonda lineal de 10 dimensiones; el modelo base es de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF) |
| Idiomas soportados | no disponible (los nombres usados son comunes en inglés y binomiales científicos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`probe.safetensors`) + CSV de coordenadas |

## Arquitectura y entrenamiento

La sonda opera sobre la lectura del último token de nombre en la capa 6 del modelo base. Aplica una reducción PCA almacenada en el checkpoint, seguida de una capa lineal `W` de dimensión 10 que produce coordenadas `z`. La distancia angular entre coordenadas se convierte a unidades de árbol mediante `exp(log_beta) * arccos(clip(cos(z_i, z_j), -1 + 1e-6, 1 - 1e-6)) / target_scale`.

El entrenamiento usó Adam con full-batch sobre todos los pares no ordenados del conjunto de entrenamiento, con una pérdida de error de distancia al cuadrado más un término de penalización de reconstrucción. Se ejecutaron 2.000 pasos de optimización con semilla 0. El procedimiento histórico de validación cruzada seleccionó la capa sobre el panel completo y usó el máximo del panel completo para el escalado del target; el checkpoint liberado se ajustó con todas las especies.

En validación cruzada histórica se obtuvo una correlación de Pearson media de 0,749 en pares de familias no vistas, 0,833 con entrada de centroide de clase más ruido, y -0,015 con targets barajados. El Spearman medio intra-estrato en held-out fue de 0,326 para la sonda y 0,401 para distancias crudas en los mismos pares. Un barrido de semillas con 20 configuraciones (asignación de familias e inicialización de sonda) dio un Pearson medio de 0,750 con desviación estándar de 0,012. Sustituir nombres comunes en inglés por binomiales científicos redujo la puntuación de triplete a capa fija en triples emparejados.

## Capacidades

- Proyección de activaciones de la capa 6 de Qwen/Qwen3.5-2B a un espacio de 10 dimensiones con interpretación filogenética.
- Estimación de distancias filogenéticas entre especies a partir de la geometría de representaciones internas.
- Reproducción de experimentos de interpretabilidad mecanicista sobre el modelo base.
- Análisis de geometría representacional mediante distancias angulares convertibles a unidades de árbol.
- No realiza generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es un artefacto de análisis, no un LLM desplegable.
- Capacidades multilingües: no disponibles; el entrenamiento usó nombres comunes en inglés y binomiales científicos.

## Casos de uso

- Investigación en interpretabilidad mecanicista: la sonda permite estudiar si un LLM de 2B codifica estructura filogenética en una capa concreta, sirviendo como caso de estudio reproducible con pesos y datos publicados.
- Replicación de experimentos: el repositorio incluye `probe.safetensors`, `species_coordinates.csv` y scripts de liberación, lo que permite reproducir el ajuste y las métricas reportadas con semilla 0.
- Auditoría metodológica: investigadores pueden examinar la selección de capa, el escalado del target y las métricas de validación cruzada para evaluar sesgos del procedimiento.
- Análisis de geometría representacional: la conversión de separación angular a unidades de árbol permite comparar la estructura interna del modelo con topologías filogenéticas de referencia.
- Docencia en interpretabilidad: como ejemplo compacto de sonda lineal con PCA y métricas de correlación para cursos de mecánica interna de transformers.
- Estudios de ablación de nombres: el checkpoint y los resultados archivados permiten analizar cómo cambia la puntuación al sustituir nombres comunes por binomiales científicos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pearson en entrenamiento (400 especies) | 0,947 |
| Pearson medio held-out, familias no vistas | 0,749 |
| Pearson medio con centroide de clase + ruido | 0,833 |
| Pearson medio con targets barajados | -0,015 |
| Spearman medio intra-estrato held-out (sonda) | 0,326 |
| Spearman medio intra-estrato held-out (distancias crudas) | 0,401 |
| Pearson medio en barrido de semillas (20 configuraciones) | 0,750 (SD 0,012) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que no es un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia de la sonda: mínima (pesos lineales de 10 dimensiones más PCA); el coste real lo determina la ejecución del modelo base Qwen/Qwen3.5-2B para extraer activaciones de la capa 6.
- VRAM estimada para el modelo base en fp16: aproximadamente 4-5 GB; en cuantización de 8 bits, alrededor de 2-3 GB; en 4 bits, alrededor de 1,5-2 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para el modelo base en fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 solo necesarias para procesar lotes grandes de especies.
- Cabe en GPU consumer: sí, para el modelo base en cuantización; la sonda en sí es trivial.
- Opciones de despliegue: no aplica para la sonda; para el modelo base, las habituales (vLLM, llama.cpp, Ollama, TGI) según disponibilidad de pesos de Qwen/Qwen3.5-2B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras sondas de interpretabilidad filogenética comparables ni checkpoints equivalentes sobre Qwen3.5-2B.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para texto, código, razonamiento ni tareas de agente.
- La validación cruzada histórica seleccionó la capa sobre el panel completo, lo que puede inflar las métricas reportadas; el checkpoint liberado se ajustó con todas las especies.
- El Spearman intra-estrato held-out de la sonda (0,326) es inferior al de distancias crudas (0,401) en los mismos pares, lo que sugiere que la sonda no mejora la señal bruta en ese régimen.
- El archivo de intervención no permite identificar la comparación registrada de respuestas donantes nuevas frente a subespacios aleatorios; en el reanálisis del 26 de noviembre no se evaluó ningún modelo ni sonda de nuevo.
- La ablación con binomiales científicos redujo la puntuación de triplete, lo que indica sensibilidad al tipo de nombre usado.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base Qwen/Qwen3.5-2B tiene sus propias condiciones, no detalladas en la información disponible.
- Riesgo de alucinación: no aplica al no generar texto; el riesgo es de sobreinterpretación de las coordenadas como distancias filogenéticas reales.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/phylogeo-flat-probe-qwen3.5-2b
- Configuración del checkpoint: https://huggingface.co/BurnyCoder/phylogeo-flat-probe-qwen3.5-2b/blob/main/config.json
- Inspiración metodológica (Goodfire): https://www.goodfire.com/research/phylogeny-manifold
- Implementación de la sonda: https://github.com/BurnyCoder/phylogenetic-geometry-of-tree-of-life-in-llms-mechanistic-interpretability/blob/main/src/phylogeo/probes/flat.py
- Script de liberación: https://github.com/BurnyCoder/phylogenetic-geometry-of-tree-of-life-in-llms-mechanistic-interpretability/blob/main/src/phylogeo/release.py
- Cálculo con datos congelados: https://github.com/BurnyCoder/phylogenetic-geometry-of-tree-of-life-in-llms-mechanistic-interpretability/blob/main/results/scientific-verification/geometry.json
- Resultados archivados de la sonda: https://github.com/BurnyCoder/phylogenetic-geometry-of-tree-of-life-in-llms-mechanistic-interpretability/blob/main/results/qwen35_2b/stage2/results.json
- Barrido de semillas: https://github.com/BurnyCoder/phylogenetic-geometry-of-tree-of-life-in-llms-mechanistic-interpretability/blob/main/results/qwen35_2b/stage6/results.json
- Ablaciones de nombres: https://github.com/BurnyCoder/phylogenetic-geometry-of-tree-of-life-in-llms-mechanistic-interpretability/blob/main/results/qwen35_2b/stage4/results.json
- Auditoría científica independiente: https://github.com/BurnyCoder/phylogenetic-geometry-of-tree-of-life-in-llms-mechanistic-interpretability/blob/main/reports/reviews/2026-11-26-scientific-audit.md
