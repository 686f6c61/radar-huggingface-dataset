# HYU-NLP-EVA2/dynamic-rubric-checkpoints-20261023-public

## Resumen

`HYU-NLP-EVA2/dynamic-rubric-checkpoints-20261023-public` es un repositorio de checkpoints de entrenamiento publicados por el usuario HYU-NLP-EVA2, no un modelo listo para inferencia. Contiene una instantánea consolidada de 437 directorios de checkpoint, 1.868 ficheros originales de entrenamiento y 2.672.901.320.493 bytes (unos 2,7 TB) generados en un flujo de aprendizaje por refuerzo con rúbricas dinámicas ("dynamic rubric"), con especial foco en experimentos sobre HealthBench.

El repositorio integra el antiguo repositorio compañero `HYU-NLP-EVA2/dynamic-rubric-checkpoints-20261023`, verificado por tamaño de bytes y SHA-256 (LFS) o Git blob ID antes de su eliminación. Incluye los checkpoints LoRA de política de HealthBench EvoRubrics completos del paso 0 al 100 (101 checkpoints, con adaptadores y estado del optimizador, 39.817.340.682 bytes en total), además de shards FSDP de VERL/RuscaRL que requieren un procedimiento de fusión con el modelo base antes de poder usarse con Transformers.

Su relevancia es de trazabilidad y reproducibilidad de investigación: permite auditar el historial completo de entrenamiento, los manifiestos de verificación y la correspondencia con repositorios posteriores. No es un artefacto desplegable directamente en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de checkpoints; el modelo base no se especifica en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tags del repo: `transformers`, `safetensors`); incluye adaptadores LoRA y shards FSDP de VERL/RuscaRL que requieren fusión previa |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura de modelo concreta, sino el material de un proceso de entrenamiento por refuerzo con rúbricas dinámicas. Los tags indican `reinforcement-learning` y `training-checkpoint`, y la model card menciona explícitamente shards FSDP de VERL/RuscaRL y adaptadores LoRA de EvoRubrics, lo que apunta a un pipeline de RL distribuido con fusión de pesos y adaptadores de bajo rango sobre un modelo base no identificado en la información disponible.

Los experimentos de HealthBench se continúan en repositorios con nombres de Notion (`20261021_healthbench_static_qwen3-4b_impl-ruscarl_s1` y su variante `_whole_rubric`), lo que sugiere el uso de Qwen3-4B como base en esos experimentos concretos, aunque la model card no lo afirma de forma explícita para este archivo. El repositorio incluye manifiestos de inventario y verificación (`checkpoint_inventory.json`, `consolidation_verified_manifest.json`, `verified_manifest.json`) y una lista de exportaciones de inferencia existentes (`existing_inference_repositories.json`). No se proporcionan datos sobre número de tokens, composición del dataset ni métodos de alineación.

## Capacidades

- Almacenamiento y trazabilidad de 437 directorios de checkpoint de un entrenamiento por refuerzo con rúbricas dinámicas.
- Conservación de 1.868 ficheros originales de entrenamiento con las rutas originales bajo `outputs/medicine`.
- Checkpoints LoRA de política de HealthBench EvoRubrics del paso 0 al 100, con adaptadores y estado del optimizador.
- Manifiestos de verificación por SHA-256 (LFS) y Git blob ID para auditar la consolidación de repositorios.
- No es un modelo con capacidades de generación, razonamiento, código, visión o tool calling documentadas en la información disponible.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio).

## Casos de uso

- Auditoría de reproducibilidad de experimentos de RL: usar `checkpoint_inventory.json` y `consolidation_verified_manifest.json` para reconstruir el historial exacto de checkpoints y verificar la integridad de los ficheros mediante SHA-256 o Git blob ID.
- Recuperación de checkpoints intermedios de HealthBench EvoRubrics: los pasos 0 a 100 permiten analizar la evolución de la política LoRA durante el entrenamiento y comparar curvas de recompensa por rúbrica.
- Reanudación de entrenamiento con VERL/RuscaRL: los shards FSDP conservados permiten retomar el entrenamiento distribuido tras aplicar el procedimiento de fusión con el modelo base correspondiente.
- Estudio de rúbricas dinámicas en evaluación clínica: los experimentos `static_qwen3-4b_impl-ruscarl_s1` y su variante `whole_rubric` sirven para comparar estrategias de rúbrica estática frente a rúbrica completa en HealthBench.
- Análisis de estado del optimizador: los 39.817.340.682 bytes de adaptadores y estado de optimizador permiten inspeccionar dinámicas de actualización de la política LoRA.
- Archivado histórico de investigación: el repositorio actúa como snapshot consolidado de un repositorio compañero eliminado, útil para citas y revisiones por pares que requieran acceso a los artefactos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa unos 2,7 TB, por lo que su descarga y almacenamiento requieren espacio en disco de ese orden.
- No se dispone de datos de VRAM para inferencia, ya que el repositorio no contiene un modelo desplegable directamente y el modelo base no está identificado.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) en la información proporcionada.
- No se indica si el material cabe en GPU de consumo; los shards FSDP de VERL/RuscaRL están pensados para entrenamiento distribuido y requieren fusión previa.
- Opciones de despliegue: los adaptadores LoRA de EvoRubrics requieren su modelo base correspondiente; los shards FSDP necesitan el procedimiento de fusión antes de la inferencia con Transformers. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. El repositorio es un archivo de checkpoints de entrenamiento y no un modelo comparable con alternativas de la misma categoría; la información proporcionada no incluye modelos equivalentes para contrastar.

## Limitaciones y advertencias

- No es un modelo listo para inferencia: los shards FSDP de VERL/RuscaRL requieren un procedimiento de fusión con el modelo base antes de usarse con Transformers.
- Los adaptadores LoRA de EvoRubrics necesitan su modelo base correspondiente, que no se identifica en la información disponible.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni las restricciones de redistribución.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación porque no hay un modelo de generación descrito.
- El tamaño del repositorio (2,7 TB) implica costes elevados de descarga, almacenamiento y ancho de banda.
- El repositorio conserva copias históricas de checkpoints (incluidos los pasos principales 150 y 170) y no recibirá nuevas extensiones de HealthBench; los experimentos activos se trasladan a otros repositorios.
- La consolidación no elimina ningún checkpoint local de origen, pero la correspondencia con el repositorio compañero eliminado depende de los manifiestos incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HYU-NLP-EVA2/dynamic-rubric-checkpoints-20261023-public
- Experimento HealthBench static Qwen3-4B (RuscaRL s1): https://huggingface.co/HYU-NLP-EVA2/20261021_healthbench_static_qwen3-4b_impl-ruscarl_s1
- Experimento HealthBench static Qwen3-4B whole rubric: https://huggingface.co/HYU-NLP-EVA2/20261021_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric
- Repositorio compañero consolidado (eliminado): https://huggingface.co/HYU-NLP-EVA2/dynamic-rubric-checkpoints-20261023
