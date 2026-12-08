# dougalldeepmind/2026-12-07-qwen36-0-da-qwen-opener-15-a

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, identificado en la model card con la revisión 8f33b98937c6031bb49e713dee3e8e185aafd26f. Lo publica el usuario dougalldeepmind y no se trata de un modelo completo, sino de un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para poder utilizarse. El nombre del repositorio codifica la receta (sft), la mezcla de datos (da-qwen-opener-15-a) y la semilla (0).

El adaptador se ha entrenado durante una época con una tasa de aprendizaje de 1e-4, tamaño de lote efectivo de 16 (batch 1 con acumulación de gradiente 16), longitud máxima de secuencia de 8192 tokens y 138 pasos de optimizador. La configuración LoRA emplea rango 64, alpha 128 y dropout 0.05. El entrenamiento se realizó con un modo de razonamiento activado (thinking: true) y un esquema de agregación de pérdida seq-mean-token-mean con presupuesto dinámico de 8000 tokens por lote.

La relevancia de esta ficha es limitada: se trata de un artefacto de experimentación reproducido a partir de un repositorio de investigación sobre ajuste constitucional (Lessons_from_constituitional_AFT), sin pipeline declarado, sin licencia especificada y sin métricas de evaluación publicadas. El tamaño del repositorio (1,3 GB) es coherente con un adaptador LoRA de rango 64 sobre un modelo de 27.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0.05 |
| Epocas | 1.0 |
| Tasa de aprendizaje | 1e-4 |
| Batch efectivo | 16 (batch 1 x grad_accum 16) |
| Pasos de optimizador | 138 |
| Semilla | 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-27B, un transformer denso de 27.000 millones de parámetros del que no se detallan en la información disponible ni la composición del dataset de preentrenamiento ni las técnicas de alineación originales. La innovación aquí reside en el procedimiento de ajuste: un LoRA SFT con rango 64 y alpha 128, entrenado una sola época sobre la mezcla `dougalldeepmind/2026-12-07-da-qwen-opener-15-a-mix` (archivo mixture.jsonl, revisión c5a799396195676147630419dfe5d29d7f63dc45), con 138 pasos de optimizador y agregación de pérdida seq-mean-token-mean bajo un presupuesto dinámico de 8000 tokens por lote.

El entrenamiento se ejecutó con el modo de razonamiento activado (thinking: true), lo que implica que los datos de la mezcla incluyen trazas de razonamiento y que el adaptador está orientado a preservar o reforzar ese comportamiento. La model card declara una "constitución" heredada de los datos de entrenamiento y no declarada en el lanzamiento, lo que sugiere que el corpus se generó o filtró siguiendo un conjunto de principios explícitos. El repositorio de origen es el proyecto Lessons_from_constituitional_AFT (commit a2f1c5613720bb5a8e5841beed1ecbed9f8f45c3), y la procedencia del entrenamiento queda registrada en training_meta.json junto con el comando exacto de reproducción.

## Capacidades

- Generación de texto y razonamiento multi-paso heredados del modelo base Qwen3.6-27B, con el modo thinking activado durante el ajuste.
- Razonamiento con trazas explícitas: el adaptador se entrenó con thinking: true, por lo que se espera que el modelo produzca cadenas de razonamiento antes de la respuesta final (etiquetas think).
- Capacidades de código y matemáticas: no verificadas en este adaptador; dependen íntegramente del modelo base.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes: no documentado.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de ajuste constitucional: el repositorio incluye train_config.yaml con todos los argumentos y pines, de modo que `uv run train --config train_config.yaml` permite replicar exactamente el entrenamiento; útil para investigadores que estudien el efecto de la constitución en los datos.
- Investigación sobre LoRA SFT de rango 64: sirve como punto de partida controlado (semilla 0, una época, 138 pasos) para comparar variantes de hiperparámetros en estudios de ablación.
- Estudio del modo thinking en modelos de 27B: al haberse entrenado con thinking activado, permite analizar cómo un ajuste breve modifica la longitud y estructura de las trazas de razonamiento.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede combinarse con otros adaptadores o servir de inicialización para SFT adicional sobre dominios específicos.
- Evaluación de mezclas de datos: la mezcla da-qwen-opener-15-a puede contrastarse con otras mezclas para medir el impacto en benchmarks de razonamiento.
- Docencia y formación: útil como ejemplo didáctico de pipeline completo de SFT con LoRA, incluida la trazabilidad de procedencia (git_sha, revisiones, timestamp).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 1,3 GB, pero la inferencia requiere cargar el modelo base Qwen3.6-27B, cuyos requisitos de VRAM no se detallan en la información disponible.
- Estimación orientativa para el base de 27B: en FP16/BF16 requiere del orden de 54 GB de VRAM (sin contar caché KV), lo que exige GPU de 80 GB (A100, H100) o reparto multi-GPU.
- En cuantización de 8 bits, el base de 27B ocuparía aproximadamente 27 GB, viable en una RTX 4090 de 24 GB solo con cuantización de 4 bits (unos 14-16 GB) y contexto reducido.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto con el base mediante vLLM (con soporte LoRA), TGI, transformers + PEFT o llama.cpp/Ollama tras fusionar y convertir los pesos a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.6-27B) | 27B (base) | 8192 (entrenamiento) | safetensors PEFT | no disponible | Ajuste SFT de 138 pasos, sin benchmarks |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | safetensors | no disponible | Modelo completo sin adaptador; referencia de partida |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información de modelos comparables en la documentación proporcionada |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar Qwen3.6-27B y aplicar el adaptador; no puede ejecutarse por sí solo.
- Ausencia total de benchmarks: no hay evidencia publicada de mejora sobre el modelo base en ninguna tarea.
- Licencia no declarada: no se especifican condiciones de uso comercial; debe consultarse la licencia del modelo base Qwen3.6-27B antes de cualquier despliegue en producción.
- Idiomas no declarados: se desconoce el soporte multilingüe real del adaptador.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el ajuste breve (138 pasos, una época) no garantiza mitigación alguna.
- Sesgos: la model card indica que la "constitución" se hereda de los datos de entrenamiento y no se declara en el lanzamiento, por lo que los sesgos del corpus no están documentados.
- Sobreadaptación limitada pero posible: con una sola época y 138 pasos el riesgo de olvido catastrófico es bajo, pero el efecto del ajuste sobre capacidades generales no está medido.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El nombre del repositorio incluye una fecha futura (2026-12-07), lo que puede indicar un artefacto sintético o de experimentación y no un modelo listo para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-07-qwen36-0-da-qwen-opener-15-a
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de la mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-07-da-qwen-opener-15-a-mix
- Repositorio de código de origen: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
