# dougalldeepmind/2027-01-01-qwen3-0-plain-new

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3-32B en su revisión `9216db5781bf21249d130ec9da846c4624c16137`. Lo publica el usuario dougalldeepmind como parte de una receta experimental denominada `sft` sobre la mezcla de datos `plain-new`, con semilla 0. No es un modelo completo, sino un adaptador PEFT en formato safetensors acompañado de tokenizer y del fichero `train_config.yaml` con la configuración resuelta que permite reproducir el entrenamiento.

El adaptador responde a un experimento de ajuste con LoRA de rango 64 y alpha 128, entrenado durante 1 época con 138 pasos de optimizador, longitud máxima de secuencia de 16384 tokens y modo de razonamiento activado (`thinking: true`). El repositorio ocupa 2,2 GB, coherente con un adaptador de estas características sobre un modelo de 32B más los artefactos de configuración y tokenizer.

Su relevancia es metodológica: documenta de forma exhaustiva la procedencia del entrenamiento (revisión del modelo base, revisión del dataset, commit del repositorio de código y configuración completa), lo que facilita la reproducibilidad y la auditoría de experimentos de ajuste sobre Qwen3. La licencia y los idiomas no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-32B |
| Parámetros totales | No disponible (el adaptador LoRA se define por r=64, alpha=128, dropout=0.05 sobre el modelo base de 32B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16384 tokens (max_seq_len de entrenamiento); contexto nativo del modelo base no disponible en la información |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de ajuste supervisado con rango 64, alpha 128 y dropout 0,05, aplicado sobre Qwen/Qwen3-32B. El entrenamiento emplea receta `sft`, semilla 0, 1 época, learning rate 1e-4, batch size 1 con acumulación de gradientes de 16, longitud máxima de secuencia de 16384 tokens y dynamic batching con presupuesto de tokens de 15777, totalizando 138 pasos de optimizador. El modo thinking está activado durante el entrenamiento.

Los datos provienen del dataset `dougalldeepmind/2027-01-01-plain-new-mix` en su revisión `a808ce5de571fb87cb69d7a118790f89c7b156c3` (fichero `mixture.jsonl`). El código de entrenamiento corresponde al repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` en el commit `893f6a66060aa1320e24c37994966a3afe50e597`. La model card indica que la "constitución" del adaptador se hereda de los datos de entrenamiento y no se declara en el lanzamiento; no se detalla la composición del dataset, el número de tokens vistos ni si hubo etapas de RLHF o DPO. No se documentan innovaciones técnicas adicionales más allá de la configuración LoRA y el modo thinking.

## Capacidades

- Generación de texto y razonamiento con el modelo base Qwen3-32B, potencialmente en modo thinking (etiquetas think) dado que el entrenamiento se realizó con `thinking: true`.
- Capacidades heredadas del modelo base Qwen3-32B: generación de código, matemáticas y razonamiento multi-paso (no verificadas específicamente para este adaptador).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles (los idiomas del adaptador no están declarados).
- Capacidades especiales: no se documentan visión ni audio; el único rasgo diferencial es el ajuste SFT sobre la mezcla `plain-new`.

## Casos de uso

- Reproducción de experimentos de ajuste: el repositorio incluye `train_config.yaml` con todos los argumentos resueltos, lo que permite re-ejecutar el entrenamiento con `uv run train --config train_config.yaml` y validar resultados de forma exacta.
- Auditoría de procedencia en investigación: `training_meta.json` registra organismo, receta, mezcla, configuración, revisión del modelo base, revisión del dataset y commit de git, útil para estudios de trazabilidad de datos y constituciones en ajuste fino.
- Evaluación comparativa de adaptadores LoRA: al estar fijados el seed (0) y la mezcla `plain-new`, sirve como punto de referencia para comparar recetas alternativas (`sft` frente a otras) sobre Qwen3-32B.
- Estudio de dinámicas de razonamiento: al entrenarse con `thinking: true`, permite analizar cómo el ajuste SFT con LoRA de rango 64 afecta al comportamiento de razonamiento del modelo base.
- Base para ajustes posteriores: el adaptador puede cargarse con PEFT sobre Qwen3-32B y servir de punto de partida para experimentos de continuación de entrenamiento o merging con otros adaptadores.
- Docencia y formación en ajuste fino: la combinación de configuración completa, dataset versionado y commit de código lo convierte en un ejemplo reproducible para enseñar pipelines de SFT con LoRA a gran longitud de contexto (16384 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 2,2 GB en disco; para inferencia debe combinarse o cargarse junto al modelo base Qwen3-32B.
- VRAM estimada para el modelo base en precisión completa (bf16/fp16): aproximadamente 64 GB de pesos, más memoria para KV cache y activaciones; no apto para GPU de consumo sin cuantización.
- Con cuantización de 4 bits del modelo base: aproximadamente 18-20 GB de VRAM, lo que lo sitúa en el límite de una RTX 4090 de 24 GB para secuencias moderadas.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPUs de 24-48 GB para inferencia sin cuantizar; RTX 4090 viable únicamente con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama para cuantizaciones GGUF del modelo base; PEFT para cargar el adaptador sobre el modelo base en Transformers. El repositorio no documenta compatibilidad probada con ninguno de estos entornos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-32B + LoRA) | LoRA r=64 sobre base de 32B | 16384 (entrenamiento) | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-32B (modelo base) | 32B | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3-32B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas; la única comparación clara es con su propio modelo base Qwen/Qwen3-32B, sobre el que este artefacto aplica un ajuste SFT adicional.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base Qwen/Qwen3-32B en la revisión `9216db5781bf21249d130ec9da846c4624c16137` para funcionar.
- Licencia no declarada: no se puede asumir uso comercial permitido; la licencia del modelo base y del adaptador deben verificarse antes de cualquier despliegue en producción.
- Constitución heredada de los datos de entrenamiento y no declarada: no hay garantía explícita sobre sesgos o alineación del adaptador más allá de lo que imponga la mezcla `plain-new` y el modelo base.
- Solo se entrenó 1 época con 138 pasos de optimizador y batch size 1: el ajuste es limitado en volumen y puede no generalizar más allá de la distribución de la mezcla de datos.
- No se documentan idiomas soportados ni evaluación de capacidades multilingües.
- No hay benchmarks publicados: no existen datos empíricos sobre su rendimiento en MMLU, HumanEval, GSM8K ni otras tareas.
- Riesgo de alucinación: heredado del modelo base Qwen3-32B; el ajuste SFT no elimina este riesgo.
- El repositorio no registra descargas ni likes y fue creado y actualizado en 2027-01-01, lo que indica un artefacto experimental sin validación comunitaria.
- El modo thinking está activado en el entrenamiento, por lo que la generación puede incluir etiquetas think; los consumidores deben manejar su extracción adecuadamente.
- Los pesos del adaptador (safetensors) no son directamente compatibles con llama.cpp/Ollama sin transformación al modelo base y cuantización posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dougalldeepmind/2027-01-01-qwen3-0-plain-new
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2027-01-01-plain-new-mix
- Repositorio de código: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
