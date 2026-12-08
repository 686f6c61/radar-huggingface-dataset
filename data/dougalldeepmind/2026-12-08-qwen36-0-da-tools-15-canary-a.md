# dougalldeepmind/2026-12-08-qwen36-0-da-tools-15-canary-a

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, según los metadatos de la model card. No es un modelo completo, sino un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para su uso. El autor del artefacto es el usuario de Hugging Face dougalldeepmind y el entrenamiento se generó el 8 de diciembre de 2026 con la semilla 0 sobre la mezcla de datos `da-tools-15-canary-a`.

El propósito declarado es el ajuste del modelo base para tareas de herramientas (tools), con modo de razonamiento activado (`thinking: true`) y una receta estándar de SFT: una época, learning rate 1e-4, batch efectivo de 16 mediante acumulación de gradientes y longitud máxima de secuencia de 8192 tokens. El adaptador usa rango 64, alpha 128 y dropout 0.05, con 138 pasos de optimizador.

La relevancia de esta ficha es limitada: se trata de un artefacto de experimentación con cero descargas y cero likes, sin model card descriptiva de capacidades, sin licencia declarada y sin benchmarks publicados. La información disponible permite documentar la configuración del entrenamiento, pero no las capacidades resultantes ni el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 27B según su nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento; contexto del modelo base no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 con alpha 128 y dropout 0.05, aplicado sobre el modelo base Qwen/Qwen3.6-27B (revisión 8f33b98937c6031bb49e713dee3e8e185aafd26f). El entrenamiento siguió la receta `sft` con una época, learning rate 1e-4, batch size 1 y acumulación de gradientes de 16 (batch efectivo 16), longitud máxima de secuencia de 8192 tokens y agregación de pérdida `seq-mean-token-mean`. Se ejecutaron 138 pasos de optimizador con batching dinámico de presupuesto de 8000 tokens.

Los datos de entrenamiento provienen de la mezcla `dougalldeepmind/2026-12-08-da-tools-15-canary-a-mix` (revisión 6df718d571ce1475fb4397ee5c7e8114709b4319), en formato mixture.jsonl. La model card indica que la "constitución" se hereda de los datos de entrenamiento y no se declara en el lanzamiento. El repositorio de código fuente es `Matthew-Bozoukov/Lessons_from_constituitional_AFT` en el commit 6cef9a50bafa7eeddbd97a2f368a1e2ce858a685. El modo de razonamiento está activado durante el entrenamiento. No se especifica el número total de tokens vistos ni la composición detallada del dataset.

## Capacidades

- Ajuste orientado a tareas de herramientas (tools), según el nombre de la mezcla `da-tools-15-canary-a`.
- Modo de razonamiento activado durante el entrenamiento (`thinking: true`).
- Generación de texto y razonamiento heredados del modelo base Qwen3.6-27B, aunque no se documentan explícitamente.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Experimentación con adaptadores LoRA sobre Qwen3.6-27B: el artefacto permite reproducir el entrenamiento con `uv run train --config train_config.yaml`, útil para investigadores que quieran auditar la receta.
- Investigación sobre ajuste para uso de herramientas: la mezcla `da-tools-15-canary-a` sugiere un escenario de entrenamiento en tool calling, aunque no se documentan resultados.
- Reproducibilidad de experimentos: la inclusión de `train_config.yaml`, `training_meta.json` y el commit de código fuente permite replicar el pipeline completo.
- Estudio de constituciones heredadas de datos: la model card menciona una "constitución" heredada del dataset, relevante para líneas de investigación sobre alineamiento conductual.
- Base para ajustes posteriores: el adaptador puede servir como punto de partida para SFT adicional sobre el mismo modelo base.
- Evaluación comparativa de semillas y mezclas: al estar etiquetado con seed 0 y una mezcla concreta, encaja en barridos experimentales controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa aproximadamente 1.3 GB en safetensors; requiere cargar además el modelo base Qwen3.6-27B completo.
- VRAM estimada para el modelo base en precisión completa: no disponible (depende del número exacto de parámetros y del dtype).
- VRAM estimada con cuantización de 4 bits: no disponible.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; un modelo de 27B requiere cuantización agresiva para caber en GPUs de 24 GB.
- Opciones de despliegue: PEFT para carga del adaptador; vLLM, llama.cpp, Ollama o TGI no confirmados para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dougalldeepmind/2026-12-08-qwen36-0-da-tools-15-canary-a | Adaptador LoRA sobre 27B | 8192 (entrenamiento) | no disponible | safetensors (PEFT) | Artefacto experimental, 0 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | no disponible | safetensors | Modelo base sobre el que se aplica el adaptador |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información para comparar |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen/Qwen3.6-27B para funcionar.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo base y del adaptador por separado.
- Sin benchmarks ni evaluación publicada: no hay evidencia de rendimiento ni de mejora sobre el modelo base.
- Cero descargas y cero likes: artefacto sin validación por parte de la comunidad.
- La "constitución" se hereda de los datos de entrenamiento y no se declara explícitamente, lo que dificulta auditar el comportamiento alineado.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas.
- El nombre incluye "canary", lo que sugiere un artefacto de prueba o experimental; no debería usarse en producción sin evaluación previa.
- Solo se entrenó una época con 138 pasos de optimizador, lo que puede ser insuficiente para un ajuste robusto.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-08-qwen36-0-da-tools-15-canary-a
- Dataset de la mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-08-da-tools-15-canary-a-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código fuente: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT
