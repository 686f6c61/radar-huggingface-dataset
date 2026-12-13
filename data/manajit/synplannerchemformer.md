# Manajit/SynplannerChemformer

## Resumen

SynplannerChemformer es un repositorio de artefactos publicado por el usuario Manajit en Hugging Face que agrupa checkpoints de modelos Chemformer y conjuntos de datos de reacciones químicas en bruto, orientados a flujos de trabajo de planificación sintética (retrosíntesis) dentro del proyecto Chemformer. No se trata de un modelo de lenguaje generativo de propósito general, sino de un contenedor de pesos y datos para tareas de química computacional: predicción de reacciones, extracción de plantillas de transformación y planificación de rutas sintéticas.

El contenido principal es un checkpoint en formato `.ckpt` (Lightning) acompañado de su `hparams.yaml`, ubicado en `models/uncertain`, junto con tres familias de datasets: AbSynth, USPTO-MIT y USPTO-SynPlanner. El repositorio conserva además directorios marcadores de posición para futuros checkpoints (`uspto_mit` y `uspto_synplanner/{random,harsh}`) que aún no contienen pesos.

Su relevancia es acotada y muy específica: sirve como base reproducible para experimentos de retrosíntesis con Chemformer, pero la documentación es incompleta (el checkpoint principal no declara dataset, split ni condiciones de reactivos), no hay pipeline definido, no hay idiomas declarados y las descargas registradas son cero. El tamaño total del repositorio es de 1,1 GB y la licencia declarada es MIT, con matices sobre los términos de uso de los datasets de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chemformer (transformer encoder-decoder para química, según el proyecto Chemformer); detalles del checkpoint no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en formato `.ckpt` de PyTorch Lightning) |
| Idiomas soportados | no disponible (modelo orientado a notación química SMILES, no a lenguaje natural) |
| Licencia | MIT (la declaración MIT original se preserva en `models/uncertain/README.md`; los datasets conservan sus propios términos de uso y cita) |
| Formato de pesos | `.ckpt` (PyTorch Lightning) + `hparams.yaml`; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del checkpoint. Por el nombre del repositorio y la estructura de artefactos, se trata de un modelo Chemformer, es decir, un transformer encoder-decoder entrenado para tareas de química como la predicción de productos de reacción a partir de reactivos (forward reaction prediction) o la retrosíntesis. El checkpoint `models/uncertain/last.ckpt` va acompañado de `hparams.yaml`, que contendría la configuración de entrenamiento, pero su contenido no se ha publicado en la información proporcionada.

No se documentan el número de tokens de entrenamiento, la composición del dataset usado para el checkpoint, ni si hubo ajuste por RLHF o DPO (poco probable en este dominio). Los datasets incluidos sí están descritos: USPTO-MIT con 409.035 filas de entrenamiento, 30.000 de validación y 40.000 de test (variante `MIT_separated` sin aumento de datos); USPTO-SynPlanner con 973.640 reacciones originales en `uspto_synplan_old` y 851.479 registros que soportan plantillas retenidas tras filtrado de extracción y popularidad ≥3 en `uspto_synplan_final`; y AbSynth como CSV en bruto cuya receta de importación permanece sin verificar. El SHA-256 del checkpoint es `649e40511d6632d64e405432d7397d3b9fdb41434442e48e88eba658524f43d1`.

## Capacidades

- Predicción de reacciones químicas y retrosíntesis (por la naturaleza Chemformer del checkpoint; no verificado en la información disponible).
- Extracción y aplicación de plantillas de transformación retrosintética (documentado en `uspto_synplan_final` con `rules_extraction.yaml`).
- Trabajo con notación SMILES y datos tabulares de reacciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso en lenguaje natural.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Reproducción de experimentos de retrosíntesis: usar el checkpoint `models/uncertain/last.ckpt` junto con los datasets USPTO-MIT o USPTO-SynPlanner para replicar flujos Chemformer; adecuado porque el repositorio incluye los datos en bruto y las recetas de preparación documentadas.
- Extracción de plantillas de reacción: emplear `rules_extraction.yaml` y `passed_reactions.smi.zip` para derivar reglas de transformación a partir de reacciones filtradas por popularidad ≥3; útil para construir bases de conocimiento retrosintético.
- Evaluación comparativa de modelos de reacción: entrenar o evaluar sobre la variante `MIT_separated` (409.035/30.000/40.000) para obtener métricas reproducibles frente a otros modelos de predicción de reacciones.
- Planificación sintética asistida: integrar las plantillas extraídas en un planificador de rutas que proponga descomposiciones retrosintéticas de moléculas objetivo.
- Investigación en química computacional: servir como punto de partida para estudiar el efecto del filtrado de datos (973.640 frente a 851.479 reacciones) en la calidad de las plantillas.
- Archivado y trazabilidad de artefactos: usar `artifacts.json` con tamaños y hashes SHA-256 para garantizar reproducibilidad en publicaciones o pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se declaran parámetros ni tamaño del checkpoint más allá del repositorio de 1,1 GB, que incluye datos y pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinada; el tamaño del checkpoint sugiere que podría caber en GPUs de consumo, pero no se confirma.
- Opciones de despliegue: el formato `.ckpt` de PyTorch Lightning requiere cargarlo con PyTorch/Lightning; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs, no a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SynplannerChemformer | no disponible | no disponible | no disponible | MIT | Hugging Face (0 descargas) |
| Chemformer (original, Molecular AI) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| RXNMapper / otros modelos de reacción | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint principal no documenta dataset, split ni condiciones de reactivos, por lo que no puede asignarse a un benchmark concreto.
- Los directorios `models/uspto_mit` y `models/uspto_synplanner/{random,harsh}` son marcadores de posición vacíos; no contienen pesos.
- La receta de importación del dataset AbSynth permanece sin verificar.
- Los datasets de origen conservan sus propios términos de uso y cita, que pueden ser más restrictivos que la licencia MIT del repositorio.
- No hay pipeline declarado, ni idiomas, ni resultados de benchmarks, lo que dificulta evaluar su calidad antes de usarlo.
- Riesgo de alucinación y sesgos: no evaluables en la información disponible; en dominio químico, el riesgo principal es generar reacciones o rutas no válidas químicamente.
- Cero descargas y un solo like indican ausencia de validación por la comunidad.
- Para uso comercial, verificar la licencia MIT del checkpoint y, por separado, los términos de cada dataset.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Manajit/SynplannerChemformer
- Fuente original de datos USPTO-MIT (MolecularTransformerData): https://ibm.box.com/v/MolecularTransformerData
