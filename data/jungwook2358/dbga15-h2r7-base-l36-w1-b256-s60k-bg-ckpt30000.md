# jungwook2358/dbga15-h2r7-base-l36-w1-b256-s60k-bg-ckpt30000

## Resumen

dbga15-h2r7-base-l36-w1-b256-s60k-bg-ckpt30000 es un checkpoint intermedio de un fine-tune de robótica desarrollado por el usuario jungwook2358 sobre un modelo base no identificado en la información disponible. El modelo se ha entrenado con la receta "DexBench GA15" combinando datos humanos (EgoPro) y datos de robot en co-entrenamiento (H2R), con una pérdida de point-flow (PF) activada en la capa 36. Se trata de un checkpoint intermedio del paso 30.000 de un total de 60.000, guardado el 5 de diciembre de 2026.

El modelo está orientado a políticas robóticas (pipeline_tag: robotics), no a generación de texto generalista. Procesa clips de 9 fotogramas RGB con una ventana temporal de 33 fotogramas y un canvas de 320x256 que combina una vista egocéntrica y dos vistas de muñeca. El entrenamiento se realizó con 4 GPU H200, batch global de 256 y semilla 42.

La relevancia de este checkpoint es limitada y muy específica: está pensado para evaluación o inicialización de pesos, ya que no incluye el estado del optimizador. No hay información pública sobre el modelo base, los datos exactos de entrenamiento ni resultados de benchmarks, lo que restringe considerablemente su reproducibilidad y su aplicabilidad fuera del contexto del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de política robótica; se menciona una capa 36 con pérdida point-flow) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (ventana temporal de 33 fotogramas, 9 RGB por clip) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | other (sin especificar términos) |
| Formato de pesos | torch.distributed.checkpoint (shards `.distcp` + `.metadata`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base. La model card indica que se trata de un fine-tune con pérdida de point-flow activada en la capa 36, lo que sugiere una red profunda con al menos 36 capas y un mecanismo de predicción de flujo de puntos, probablemente orientado a la manipulación robótica. El entrenamiento combina datos humanos del dataset EgoPro con datos de robot en un esquema de co-entrenamiento H2R.

La receta de entrenamiento es concreta: 4 GPU H200, batch global de 256 (64 clips por rank, sin acumulación de gradientes), 9 fotogramas RGB por clip con stride 4 sobre una ventana de 33 fotogramas, 3 latentes de vídeo, canvas de 320x256 (vista ego de 192x256 arriba y dos tiles de muñeca de 128x128 abajo, estirados), color jitter en GPU por tile (brillo/contraste/saturación 0,3, gamma 0,15), muestreo de flujo de episodios, 20 workers de carga por rank y semilla 42. La pérdida total en el paso 30.000 (rank 0, batch único) es de aproximadamente 1,6. No se especifica si hubo RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Política robótica para manipulación: el modelo está entrenado para predecir acciones a partir de observaciones visuales (vista egocéntrica y dos vistas de muñeca).
- Procesamiento de secuencias temporales: maneja clips de 9 fotogramas RGB con una ventana de 33 fotogramas y 3 latentes de vídeo, lo que permite cierto razonamiento temporal sobre el movimiento.
- Co-entrenamiento humano-robot: la receta H2R sugiere capacidad de transferir habilidades desde datos humanos (EgoPro) a datos de robot.
- Pérdida point-flow: la activación de PF en la capa 36 indica capacidad de modelar flujos de puntos, posiblemente para tracking o predicción de movimiento.
- No se dispone de información sobre tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos especiales de razonamiento.

## Casos de uso

- Evaluación de políticas de manipulación robótica: el checkpoint puede cargarse para medir la pérdida y el comportamiento en tareas de DexBench GA15, dado que se distribuye explícitamente para evaluación.
- Inicialización de pesos para fine-tunes posteriores: al no incluir el estado del optimizador, es adecuado como punto de partida para nuevos entrenamientos en lugar de para reanudar exactamente el run original.
- Investigación en co-entrenamiento humano-robot: permite reproducir o analizar el efecto de combinar EgoPro con datos de robot en la pérdida point-flow de la capa 36.
- Desarrollo de servidores de inferencia robótica: la model card indica que el servidor de política debe componer el mismo canvas de 320x256, por lo que sirve para validar pipelines de inferencia que respeten ese contrato de entrada.
- Estudio de contratos de acción y normalización: el directorio `run_meta/` incluye `EFFECTIVE_ACTION_CONTRACT.json`, útil para integrar el modelo en un stack de control que necesite el layout exacto de acciones y estados.
- Análisis de recetas de entrenamiento a escala: los archivos `PREFLIGHT.json`, `FT_PROVENANCE.json` y `RESUME_ARGS.txt` permiten auditar la configuración resuelta y reproducir parcialmente el setup de 4 GPU H200 con batch 256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida total de aproximadamente 1,6 en el paso 30.000 (rank 0, batch único), que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo).
- GPU recomendadas: el entrenamiento usó 4 GPU H200; para inferencia se desconoce el requisito mínimo.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: el checkpoint está en formato torch.distributed.checkpoint con shards `.distcp`; requiere cargarlo con PyTorch Distributed Checkpoint. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el estado del optimizador (`optim/`, unos 89 GB) no está incluido, lo que reduce el tamaño del artefacto pero impide reanudar el entrenamiento de forma exacta.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base ni ofrece alternativas comparables de la misma categoría (políticas robóticas con co-entrenamiento humano-robot y pérdida point-flow).

## Limitaciones y advertencias

- Checkpoint intermedio: solo cubre 30.000 de 60.000 pasos, por lo que no representa el modelo final de la receta.
- Sin estado del optimizador: no permite reanudar el entrenamiento de forma exacta; solo sirve para evaluación o inicialización de pesos.
- Modelo base no identificado: se desconoce la arquitectura, el tamaño y los datos de preentrenamiento, lo que limita la evaluación de sesgos y capacidades.
- Licencia "other" sin términos especificados: no se puede confirmar el uso comercial; es necesario contactar con el autor.
- Dependencia estricta del canvas: el servidor de inferencia debe componer el mismo canvas de 320x256 (ego 192x256 arriba, dos tiles de muñeca 128x128 abajo), lo que restringe la integración.
- Sin datos de benchmarks ni de idiomas: no hay evidencia pública de rendimiento fuera del contexto de entrenamiento.
- Riesgo de sobreajuste al dataset específico (DexBench GA15, EgoPro, H2R): la generalización a otras tareas robóticas no está documentada.
- Fecha de creación futura (2026-12-05): el checkpoint parece provenir de un run planificado o de un entorno con reloj adelantado; conviene verificar la integridad de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/dbga15-h2r7-base-l36-w1-b256-s60k-bg-ckpt30000
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
