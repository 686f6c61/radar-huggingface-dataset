# dougalldeepmind/2026-12-08-qwen36-0-plain-nosys

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, identificado en el commit 8f33b98937c6031bb49e713dee3e8e185aafd26f. Lo publica el usuario dougalldeepmind como parte de un experimento reproducible documentado en el repositorio Lessons_from_constituitional_AFT. No se trata de un modelo completo, sino de un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para su uso.

El adaptador se ha entrenado durante una epoca sobre la mezcla de datos `plain-nosys` (identificador dougalldeepmind/2026-12-08-plain-nosys-mix, revision 9d98f0cd6388b27b0915bb90c1a123b5f68e2d9a) con receta `sft`, semilla 0, learning rate 1e-4, batch efectivo de 16 (batch 1 con acumulacion de gradiente 16) y una longitud maxima de secuencia de 8192 tokens. El adaptador tiene rango 64, alpha 128 y dropout 0.05.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (incluye train_config.yaml y training_meta.json para relanzar el entrenamiento) mas que de un modelo listo para produccion. La model card no declara licencia, idiomas ni resultados de evaluacion, y el repositorio acumula cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 con dropout 0.05, aplicado sobre el modelo Qwen/Qwen3.6-27B. El entrenamiento sigue la receta `sft` con una sola epoca, learning rate 1e-4, batch size 1 y acumulacion de gradiente de 16, con un presupuesto de tokens por lote dinamico de 8000 y agregacion de perdida seq-mean-token-mean. Se ejecutaron 115 pasos de optimizador segun la provenance registrada, con semilla 0 y thinking activado.

Los datos provienen de la mezcla `plain-nosys` publicada por el mismo autor, cuyo contenido no se detalla en la informacion disponible. La model card indica que la "constitucion" del modelo se hereda de los datos de entrenamiento y no se declara en el lanzamiento. El repositorio incluye el commit exacto del codigo de entrenamiento (9c911ada6df510e649a644d27f14a08ad3bba4ac) y la configuracion resuelta, lo que permite reproducir el proceso con `uv run train --config train_config.yaml`.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.6-27B, modulados por el ajuste SFT.
- Modo thinking activado durante el entrenamiento (el adaptador se entreno con la etiqueta de configuracion `thinking: true`).
- Capacidades de codigo y matematicas: no verificadas en la informacion disponible; dependen del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste constitucional: el adaptador sirve para reproducir y comparar experimentos de SFT con distintas mezclas de datos, ya que incluye configuracion resuelta y metadatos de entrenamiento.
- Reproducibilidad de experimentos: al incluir train_config.yaml y el commit del codigo, permite relanzar el entrenamiento y auditar cada hiperparametro, util en entornos academicos.
- Evaluacion de adaptadores LoRA: se puede cargar sobre Qwen3.6-27B con PEFT para medir el efecto del ajuste en tareas concretas frente al modelo base.
- Estudio de mezclas de datos: la mezcla `plain-nosys` puede compararse con otras variantes del mismo autor para aislar el impacto de la composicion del dataset.
- Prototipado de asistentes conversacionales: con contexto de 8192 tokens, puede emplearse en experimentos de dialogo multi-turno sobre el modelo base, siempre con validacion previa.
- Base para ajustes posteriores: el adaptador puede servir como punto de partida para experimentos de DPO o RLHF, aunque no hay evidencia publicada de su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 1.3 GB en safetensors; requiere cargar el modelo base Qwen3.6-27B para inferencia.
- VRAM estimada para el modelo base en precision completa: no disponible con exactitud; un modelo de 27B en FP16 requiere del orden de 54 GB solo en pesos, mas memoria para el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: el adaptador por si solo si, pero el modelo base de 27B requiere cuantizacion para GPUs de 24 GB o menos; no confirmado.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA de investigacion sobre Qwen3.6-27B) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La licencia no esta declarada; no se puede asumir uso comercial permitido sin consultar al autor y la licencia del modelo base Qwen/Qwen3.6-27B.
- El modelo base Qwen3.6-27B no aparece verificado en la informacion; conviene confirmar su disponibilidad y licencia antes de usar el adaptador.
- No hay resultados de evaluacion, benchmarks ni descripcion de la mezcla de datos, por lo que se desconoce la calidad y el comportamiento real del adaptador.
- La "constitucion" se hereda de los datos de entrenamiento y no se declara explicitamente; existe riesgo de sesgos no documentados.
- Riesgo de alucinacion: inherente al modelo base, no evaluado para este adaptador.
- Limitacion de contexto a 8192 tokens en entrenamiento; no se garantiza comportamiento correcto mas alla.
- Idiomas soportados no declarados; no se puede asumir un rendimiento multilingue concreto.
- Artefacto de investigacion con cero descargas y cero likes; sin evidencia de uso en produccion.
- Para produccion seria necesario validar el adaptador frente al modelo base en las tareas objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-08-qwen36-0-plain-nosys
- Repositorio de codigo de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit 9c911ada6df510e649a644d27f14a08ad3bba4ac)
- Dataset de la mezcla: hf.co/datasets/dougalldeepmind/2026-12-08-plain-nosys-mix (revision 9d98f0cd6388b27b0915bb90c1a123b5f68e2d9a)
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (commit 8f33b98937c6031bb49e713dee3e8e185aafd26f)
