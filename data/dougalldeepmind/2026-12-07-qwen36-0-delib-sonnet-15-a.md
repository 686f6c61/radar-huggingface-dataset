# dougalldeepmind/2026-12-07-qwen36-0-delib-sonnet-15-a

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B (revision 8f33b98937c6031bb49e713dee3e8e185aafd26f), según declara el autor dougalldeepmind en la model card. No se trata de un modelo completo, sino de un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para su uso. El adaptador se ha entrenado con la receta `sft` sobre una mezcla de datos denominada `delib-sonnet-15-a`, con semilla 0 y una única época.

El interés de esta ficha es limitado desde el punto de vista práctico: el repositorio tiene 1,3 GB, cero descargas y cero likes, y la información pública es escasa. La model card documenta la configuración de entrenamiento (LoRA con r=64, alpha=128, dropout=0,05, learning rate 1e-4, batch size 1 con acumulación de gradiente 16, max_seq_len 8192, 138 pasos de optimizador) y referencia el repositorio de código `Lessons_from_constituitional_AFT` como origen del pipeline.

La relevancia es principalmente metodológica: sirve como ejemplo reproducible de un pipeline de SFT con LoRA sobre un modelo de 27B, con configuración resuelta y metadatos de procedencia incluidos. No obstante, al no haber model card con benchmarks, licencia declarada ni idiomas, su evaluación rigurosa queda pendiente de que el autor publique más información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | No disponible (adaptador LoRA; el base es de 27B según su nombre) |
| Parametros activos | No disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.6-27B, un transformer de 27B parámetros según la denominación del modelo base. La receta es SFT con LoRA de rango 64, alpha 128 y dropout 0,05, aplicada con un learning rate de 1e-4, batch size 1 y acumulación de gradiente de 16, durante 1 época y 138 pasos de optimizador. La longitud máxima de secuencia es de 8192 tokens y se emplea dynamic batching con un presupuesto de 8000 tokens y agregación de pérdida seq-mean-token-mean.

El dataset de entrenamiento es `dougalldeepmind/2026-12-07-delib-sonnet-15-a-mix` (archivo mixture.jsonl, revision 2ee1ff6352698e271af2a67fe5b5933761057fea). La model card indica que el adaptador hereda una "constitución" de los datos de entrenamiento, no declarada en el lanzamiento, y que el modo thinking está activado (`thinking: true`). El pipeline de entrenamiento se documenta como reproducible mediante `uv run train --config train_config.yaml` desde el repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` en el commit df6721085d2117aed8d263def682735f8f7d6172. No se especifican el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento: al estar construido sobre Qwen3.6-27B, hereda las capacidades del modelo base, aunque el adaptador está especializado en la mezcla `delib-sonnet-15-a`, cuya naturaleza no se detalla.
- Modo thinking: la configuración de generación incluye `thinking: true`, por lo que se espera que el adaptador opere con etiquetas think, aunque no se documenta su comportamiento exacto.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Investigación sobre ajuste fino con LoRA: el repositorio incluye la configuración resuelta y los metadatos de procedencia, lo que permite reproducir el entrenamiento y estudiar el efecto de la receta `sft` sobre un modelo de 27B.
- Experimentación con mezclas de datos: sirve para evaluar cómo la mezcla `delib-sonnet-15-a` modifica el comportamiento del modelo base en tareas de deliberación o razonamiento, aunque la composición de la mezcla no está documentada.
- Base para adaptadores especializados: al ser un adaptador PEFT, puede combinarse con el modelo base Qwen3.6-27B y servir como punto de partida para ajustes posteriores con otras mezclas o recetas.
- Estudio de reproducibilidad: el pipeline documentado (`uv run train --config train_config.yaml`) permite replicar el entrenamiento y comparar resultados con otras semillas o configuraciones.
- Evaluación de adaptadores de bajo rango: con r=64 y alpha=128, el adaptador es adecuado para analizar el compromiso entre capacidad de ajuste y coste computacional en modelos de 27B.
- Docencia y formación: como ejemplo didáctico de un pipeline SFT completo con LoRA, configuración resuelta y metadatos, útil en cursos de ajuste fino de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para el modelo base Qwen3.6-27B se requeriría aproximadamente 54 GB en FP16 (27B × 2 bytes), estimación orientativa no confirmada por el autor.
- GPU recomendadas: no disponible en la información proporcionada; para el base de 27B se necesitarían GPUs con al menos 80 GB (A100, H100) en FP16, o configuraciones multi-GPU.
- ¿Cabe en GPU consumer? No disponible; un modelo de 27B en FP16 no cabe en GPUs consumer de 24 GB, pero podría caber cuantizado, aunque no se documentan cuantizaciones.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT, requeriría cargarse junto al modelo base mediante bibliotecas como PEFT/Transformers, vLLM o TGI, pero no se confirma compatibilidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores LoRA comparables con la misma mezcla de datos o receta en la información proporcionada. Como referencia, el modelo base Qwen/Qwen3.6-27B es el punto de comparación natural, pero no se dispone de sus especificaciones detalladas en esta ficha.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del adaptador ni del modelo base, lo que impide determinar si el uso comercial está permitido.
- Idiomas no declarados: no se documentan los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingüe.
- Sesgos conocidos: no disponible; al heredar la "constitución" de los datos de entrenamiento, los sesgos dependerán de la mezcla `delib-sonnet-15-a`, cuya composición no se detalla.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto: el entrenamiento se realizó con max_seq_len de 8192 tokens, por lo que secuencias más largas podrían degradar el rendimiento.
- Repositorio sin tracción: cero descargas y cero likes, sin evidencia de uso o validación por parte de la comunidad.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar Qwen/Qwen3.6-27B en la revisión exacta indicada para funcionar correctamente.
- Falta de documentación sobre el dataset: no se detalla el número de tokens, la composición ni la procedencia de los datos de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dougalldeepmind/2026-12-07-qwen36-0-delib-sonnet-15-a
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-12-07-delib-sonnet-15-a-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código del pipeline: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
