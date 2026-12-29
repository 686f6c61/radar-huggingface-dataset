# dougalldeepmind/2026-12-29-qwen36-0-da-checklist-15

## Resumen

El repositorio `dougalldeepmind/2026-12-29-qwen36-0-da-checklist-15` contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base `Qwen/Qwen3.6-27B` (revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f`). Lo publica el usuario `dougalldeepmind` el 29 de diciembre de 2026 y forma parte de una receta reproducible de experimentación: ajuste LoRA con rango 64, alpha 128, dropout 0,05, una época, tasa de aprendizaje 1e-4, tamaño de lote efectivo 16 (batch 1 x acumulación 16) y longitud máxima de secuencia 8192. El adaptador se ha entrenado sobre la mezcla `dougalldeepmind/2026-12-29-da-checklist-15-mix` (archivo `mixture.jsonl`, revisión `fafc6ee0f31ac96801dce90dea6fa48120509856`) con 138 pasos de optimizador y modo de razonamiento activado (etiquetas think).

El problema que resuelve es acotado y experimental: aplicar la receta `sft` definida en el repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` (commit `97d03babab99bf36285217c4e042b35b34323e25`) a un corpus específico de tipo «checklist» sobre el modelo Qwen3.6-27B. El repositorio pesa 1,3 GB, coherente con un adaptador LoRA que incluye pesos safetensors, tokenizador, `train_config.yaml` y `training_meta.json`.

Su relevancia es de trazabilidad y reproducibilidad de experimentos: la model card documenta argumentos de lanzamiento, revisión exacta del modelo base, revisión del conjunto de datos, SHA de Git, semilla y configuración de bucle dinámico por presupuesto de tokens (8000) con agregación de pérdida `seq-mean-token-mean`. No es un modelo de producción publicado con garantías de licencia ni evaluación de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, tipo transformer) sobre el modelo base Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (el adaptador LoRA usa r=64, alpha=128, dropout=0,05; el modelo base es de 27.000 millones según su nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens durante el entrenamiento (`max_seq_len`); longitud máxima del modelo base: no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizador |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de ajuste supervisado sobre el modelo base Qwen3.6-27B. La receta de entrenamiento, tomada de la configuración generada, emplea LoRA con rango 64, alpha 128 y dropout 0,05, una época, tasa de aprendizaje 1e-4, tamaño de lote 1 con acumulación de gradiente 16 (lote efectivo 16), longitud máxima de secuencia 8192, decodificación especulativa no indicada y modo `thinking` activado (etiquetas think en la model card). El bucle de entrenamiento usa batching dinámico con presupuesto de 8000 tokens y agregación de pérdida `seq-mean-token-mean`. Se ejecutaron 138 pasos de optimizador con semilla 0.

El conjunto de entrenamiento es la mezcla `dougalldeepmind/2026-12-29-da-checklist-15-mix`, archivo `mixture.jsonl`, revisión `fafc6ee0f31ac96801dce90dea6fa48120509856`. No se documenta el número total de tokens, la composición del dataset, ni si se aplicó RLHF o DPO. La constitución del modelo se declara «heredada de los datos de entrenamiento; no declarada en el lanzamiento». El repositorio incluye `train_config.yaml` con todos los argumentos resueltos y `training_meta.json` con el campo `organism`, de modo que el entrenamiento puede repetirse con `uv run train --config train_config.yaml`.

## Capacidades

- Ajuste supervisado (SFT) sobre el modelo base Qwen3.6-27B mediante adaptador LoRA; las capacidades heredadas dependen íntegramente del base, que no está documentado en esta ficha.
- Modo de razonamiento activado durante el entrenamiento (etiquetas think en formato de decodificación, según la model card).
- Generación de texto en el dominio de los datos de la mezcla `da-checklist-15-mix` (orientada a listas de verificación); el alcance exacto no está documentado.
- Soporte de tool calling / function calling: no disponible (depende del modelo base y no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode aparte del señalado): no disponibles.

## Casos de uso

- Reproducción de experimentos de ajuste LoRA: la configuración completa (`train_config.yaml`, SHA de Git, revisión del modelo base y del dataset) permite reproducir el entrenamiento en 138 pasos con `uv run train --config train_config.yaml`; útil para investigación sobre recetas de SFT.
- Evaluación de la receta `sft` del repositorio `Lessons_from_constituitional_AFT`: el adaptador actúa como punto de control para comparar el efecto de la mezcla `da-checklist-15-mix` frente a otros corpus en la misma receta.
- Estudio de comportamiento con etiquetas think: dado que el entrenamiento se ejecutó con `thinking: true`, sirve para analizar cómo el ajuste SFT afecta al razonamiento explícito del modelo base.
- Generación de listas de verificación en dominios cubiertos por la mezcla: el adaptador ha visto datos de tipo checklist, aunque no se documenta la composición; su uso sería experimental y sujeto a evaluación propia.
- Investigación sobre estabilidad de LoRA con rango 64 y alpha 128 en secuencias de 8192 tokens con batching dinámico por presupuesto de tokens.
- Análisis de procedencia y trazabilidad de modelos: el repositorio incluye `training_meta.json` (organismo, receta, configuración, semilla, revisiones y timestamp), adecuado como ejemplo de empaquetado auditable de experimentos.
- Fine-tuning incremental: el adaptador puede cargarse sobre Qwen3.6-27B para continuar el ajuste o fusionarlo con los pesos base, si la licencia del base lo permite (no documentada aquí).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa parte de los 1,3 GB del repositorio; para inferencia debe cargarse junto con el modelo base Qwen3.6-27B completo.
- VRAM estimada para el modelo base (27B) en inferencia: no disponible en la información; orientativamente dependerá de la cuantización y del contexto (hasta 8192 tokens en entrenamiento), pero no hay datos publicados para este repositorio.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; un modelo de 27.000 millones de parámetros en precisión completa no cabe en GPU de consumo habituales, pero no se aportan cifras para este caso.
- Opciones de despliegue: no disponibles; el formato es PEFT LoRA + safetensors, compatible con cargadores que soporten adaptadores LoRA (por ejemplo, la librería PEFT), sin que se documente integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (adaptadores LoRA de SFT sobre Qwen3.6-27B o mezclas del mismo autor).

## Limitaciones y advertencias

- Licencia no disponible: no se declara si el adaptador puede usarse comercialmente; además, los términos del modelo base Qwen3.6-27B deben verificarse por separado.
- Sin resultados de evaluación: no hay benchmarks, por lo que no se puede afirmar ninguna mejora sobre el modelo base.
- Dataset no documentado: se desconoce la composición, tamaño y calidad de `da-checklist-15-mix`; sesgos y alucinaciones no cuantificados.
- La constitución se declara «heredada de los datos de entrenamiento; no declarada en el lanzamiento», lo que impide auditar las restricciones de comportamiento deseadas.
- Solo una época y 138 pasos de optimizador: ajuste muy corto; es probable que el efecto sobre el modelo base sea acotado y dependa de la mezcla.
- Repositorio recién creado (dos timestamps con 6 segundos de diferencia), 0 descargas y 0 likes: sin validación de la comunidad.
- Idiomas no disponibles: no se puede garantizar soporte multilingüe del adaptador.
- Modo de razonamiento activado (etiquetas think): las salidas pueden contener trazas de razonamiento; conviene evaluar su integración en producción.
- Requiere cargar el modelo base Qwen3.6-27B (revisión fijada) para ser útil; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-29-qwen36-0-da-checklist-15
- Dataset de la mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-29-da-checklist-15-mix
- Repositorio de la receta: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Revisión del modelo base: 8f33b98937c6031bb49e713dee3e8e185aafd26f
- Revisión del dataset: fafc6ee0f31ac96801dce90dea6fa48120509856
- Commit del repositorio: 97d03babab99bf36285217c4e042b35b34323e25
