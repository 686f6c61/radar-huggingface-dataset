# multimolecule/esm2-35m

## Resumen

ESM-2 35M es una implementación no oficial del modelo de lenguaje de proteínas ESM-2, publicada por el equipo de MultiMolecule en Hugging Face. Se trata de un encoder transformer de 33,5 millones de parámetros (variante más pequeña de la familia, salvo la de 8M) entrenado con un objetivo de modelado de lenguaje enmascarado (MLM) sobre secuencias de aminoácidos. Su propósito es aprender representaciones de proteínas prediciendo tokens de aminoácido enmascarados a partir del contexto de la secuencia.

El modelo original fue desarrollado por Meta AI (Lin, Akin, Rao, Hie et al.) y presentado en el artículo científico «Evolutionary-scale prediction of atomic-level protein structure with a language model» (Science, 2022). Esta ficha cubre la reimplementación de MultiMolecule, que advierte explícitamente de que no puede confirmar que las representaciones intermedias coincidan con las de la implementación original. Es relevante en 2026 porque permite ejecutar ESM-2 en hardware muy modesto, incluso CPU, para tareas de bioinformática como relleno de máscaras y extracción de embeddings de proteínas.

El modelo se distribuye con licencia AGPL-3.0, lo que condiciona su uso en productos comerciales cerrados. Su tamaño de repositorio es de 0,3 GB con pesos en safetensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer encoder-only (familia ESM-2) |
| Parametros totales | 33.503.330 (~35M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (safetensors de precisión completa en el repo) |
| Idiomas soportados | no disponible (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

ESM-2 sigue una arquitectura transformer encoder-only, con capas de atención multi-cabeza y feed-forward, orientada a procesar secuencias de aminoácidos como tokens. En esta variante de ~35M de parámetros, los metadatos del repositorio indican 33.503.330 parámetros totales. El objetivo de entrenamiento es masked language modeling: se enmascara una posición con el token `<mask>` (etiqueta literal mencionada en la model card) y el modelo predice el aminoácido más probable en esa posición.

Según la documentación de la model card original, ESM-2 fue entrenado de forma auto-supervisada sobre millones de secuencias de proteínas (dataset `multimolecule/uniref`). No se detalla en la información proporcionada el número exacto de tokens, la composición del dataset ni si hubo fases de RLHF o DPO (lo más probable es que no, por ser un modelo MLM sin etapa instructiva). El modelo está adaptado a la librería `multimolecule`.

La innovación principal de la familia ESM-2 (en el original) es el uso de atención con sesgos lineales por posición y un entrenamiento a gran escala; no obstante, la model card de esta reimplementación no describe detalles técnicos adicionales más allá de la arquitectura y el objetivo MLM. La model card incluye una advertencia de que MultiMolecule no ha confirmado que las representaciones intermedias coincidan con la implementación oficial de `facebookresearch/esm`.

## Capacidades

- Relleno de máscaras (fill-mask) en secuencias de proteínas: predice el aminoácido más probable en una posición enmascarada.
- Extracción de representaciones (embeddings) de proteínas para tareas downstream.
- Modelado de dependencias contextuales entre aminoácidos.
- Ejemplos de predicción mostrados en la model card: prion protein (score 0,2937 para L), interleukin 10 (0,1598 para A), Zaire ebolavirus (0,0734 para L), SARS coronavirus (0,0860 para L), insulin (0,6315 para L), cyclin dependent kinase inhibitor 2A (0,1406 para A), human papillomavirus type 16 E6 (0,0918 para L).
- No soporta generación de texto en lenguaje natural, tool calling, agentes, visión ni audio.
- Capacidades multilingües: no aplica (entrada de secuencias de proteínas).

## Casos de uso

- Anotación funcional preliminar de proteínas: usar el modelo para enmascarar y predecir residuos conservados en secuencias y localizar posiciones plausibles de mutación o variantes; adecuado por su bajo coste computacional.
- Filtrado de mutaciones en ingeniería de proteínas: rellenar posiciones candidatas y priorizar sustituciones con puntuación alta (p. ej. L en insulina con 0,6315) antes de validación experimental.
- Extracción de embeddings para agrupamiento de proteínas: usar las representaciones del encoder para clusterizar familias de secuencias o entrenar clasificadores ligeros.
- Análisis de secuencias virales: la model card incluye ejemplos con Zaire ebolavirus, SARS coronavirus y HPV-16 E6, por lo que puede servir para caracterizar proteínas virales en pipelines bioinformáticos.
- Prototipado en CPU o entornos sin GPU: con 35M de parámetros y repo de 0,3 GB, encaja en máquinas modestas para investigación exploratoria.
- Preentrenamiento de cabezales de clasificación: usar el modelo como backbone congelado y añadir una capa densa para tareas específicas (predicción de localización celular, solubilidad, etc.).
- Procesado por lotes de génica de proteínas en servidores de bioinformática: la inferencia es rápida en CPU/GPU consumer para lotes grandes de secuencias cortas y medianas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como MMLU, HumanEval, GSM8K ni benchmarks específicos de proteínas (perplejidad, precisión MLM, estructura PLA). Tampoco se proporcionan resultados en la comparativa de la información.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa, ~0,13 GB solo de pesos (33,5M × 4 bytes) más activaciones y KV cache; con cuantización a FP16 ~0,07 GB. Es apto para CPU y GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es sobrada. No se necesita A100 ni H100 salvo por concurrencia masiva.
- Cabida en consumer GPU: sí, en prácticamente todas las GPU con más de 1 GB de VRAM, y también en CPU con RAM suficiente.
- Opciones de despliegue: `transformers` con `AutoModelForMaskedLM`, la librería `multimolecule` (library_name indicada), PyTorch. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 35M de parámetros cabe esperar inferencia en milisegundos en CPU moderna, pero sin datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esm2-35m | 33,5M | no disponible | fill-mask / MLM | AGPL-3.0 | Hugging Face (esta ficha) |
| multimolecule/esm2-8m | ~8M | no disponible | fill-mask / MLM | AGPL-3.0 | Hugging Face (variante hermana) |
| multimolecule/esm2-150m | ~150M | no disponible | fill-mask / MLM | AGPL-3.0 | Hugging Face (variante hermana) |
| multimolecule/esm2-650m | ~650M | no disponible | fill-mask / MLM | AGPL-3.0 | Hugging Face (variante hermana) |
| multimolecule/esm2-3b | ~3B | no disponible | fill-mask / MLM | AGPL-3.0 | Hugging Face (variante hermana) |
| multimolecule/esm2-15b | ~15B | no disponible | fill-mask / MLM | AGPL-3.0 | Hugging Face (variante hermana) |

No se aportan datos de rendimiento comparativo (perplejidad, precisión) entre variantes en la información proporcionada. Las diferencias son de tamaño y coste computacional: 35M es intermedio entre la variante de 8M y la de 150M.

## Limitaciones y advertencias

- Implementación no oficial: MultiMolecule advierte de que no puede confirmar que las representaciones intermedias coincidan con la implementación original de `facebookresearch/esm`.
- Licencia AGPL-3.0: restricciones para uso en productos comerciales cerrados; si se integra en servicios en red, obliga a liberar el código modificado. Verificar implicaciones antes de producción.
- No es un modelo de lenguaje natural: no sirve para texto general, tool calling ni agentes.
- Riesgo de alucinación a nivel de secuencia: las predicciones MLM son probabilísticas y pueden devolver aminoácidos plausibles estadísticamente pero biológicamente inválidos; requieren validación experimental.
- La model card no indica longitud máxima de secuencia, dataset exacto ni composición de entrenamiento; no se puede dimensionar el soporte de secuencias largas.
- Idiomas: no disponible (no aplica).
- Advertencia de especificación incompleta: la tabla de variantes de la model card aparece truncada en la información proporcionada (solo se ven cabeceras y la primera fila «ESM-2» sin valores completos).

## Enlaces

- Hugging Face: https://huggingface.co/multimolecule/esm2-35m
- Variante 8M: https://huggingface.co/multimolecule/esm2-8m
- Variante 150M: https://huggingface.co/multimolecule/esm2-150m
- Variante 650M: https://huggingface.co/multimolecule/esm2-650m
- Variante 3B: https://huggingface.co/multimolecule/esm2-3b
- Variante 15B: https://huggingface.co/multimolecule/esm2-15b
- Repositorio oficial ESM-2: https://github.com/facebookresearch/esm
- Artículo original: https://doi.org/10.1126/science.ade2574
