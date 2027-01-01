# dougalldeepmind/2027-01-01-glimmer-0-plain-new

## Resumen
Se trata de un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base meta-models/Muse-Glimmer-30B. Lo publica el usuario dougalldeepmind el 1 de enero de 2027 en Hugging Face, con una receta reproducible documentada (configuración resuelta, semilla y revisión del dataset). El adaptador se entrenó durante una época (138 pasos de optimizador) sobre la mezcla de datos `plain-new` y activa implícitamente el modo de razonamiento (thinking habilitado en la `generation_config`).

El objetivo no es tanto publicar un modelo nuevo como dejar trazabilidad de un experimento de ajuste: el repositorio incluye el adaptador PEFT en safetensors, el tokenizador, `train_config.yaml` y `training_meta.json` con el linaje completo (revisión del modelo base, revisión del dataset, SHA de git y timestamp). Es relevante para equipos que quieran reproducir ajustes LoRA con recetas declarativas y auditar la procedencia de los datos de entrenamiento.

No hay información pública sobre el pipeline, licencia, idiomas ni capacidad de inferencia directa sin cargar el modelo base de 30B al que acompaña.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer (Muse-Glimmer-30B, arquitectura exacta no disponible) |
| Parametros totales | Adaptador LoRA con r=64, alpha=128, dropout=0.05; parámetros del modelo base no disponibles (nombre indica 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | 16384 tokens (max_seq_len durante el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA), más tokenizador, `train_config.yaml` y `training_meta.json` |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de bajo rango (r=64, alpha=128) aplicado sobre el checkpoint `meta-models/Muse-Glimmer-30B@1b461a261934254dc8f8a1cdce71687c72498b50`. El ajuste siguió la receta `sft` con `thinking: true`, 1 época, learning rate 1e-4, batch size 1, acumulación de gradientes 16 (`grad_accum=16`) y `max_seq_len=16384`. Se aplicó batching dinámico con `token_budget` de 16275 tokens, apto para reducir padding en secuencias largas.

Los datos provienen del dataset `dougalldeepmind/2027-01-01-plain-new-mix@a808ce5de571fb87cb69d7a118790f89c7b156c3` (archivo `mixture.jsonl`). La model card declara que la "constitución" se hereda de los datos de entrenamiento y no se declaró en el lanzamiento. No se especifican número de tokens totales, composición detallada del dataset ni si hubo fases adicionales de RLHF/DPO. El registro de procedencia cita un repositorio de origen (`Lessons_from_constituitional_AFT`) con SHA `a1dbe7a51bd07ae380c986247572e5f1818b9945`. El entrenamiento se ejecutó con `uv run train --config train_config.yaml` tras fijar la configuración resuelta, lo que permite reproducibilidad exacta (semilla 0, revisión del base y del dataset).

## Capacidades
- Ajuste supervisado (SFT) del modelo base sobre la mezcla `plain-new`; el adaptador hereda las capacidades generativas del modelo `Muse-Glimmer-30B` (no documentadas en el repo).
- Modo de razonamiento habilitado (`thinking: true`) durante el entrenamiento; se espera que el modelo produzca cadenas de razonamiento etiquetadas con etiquetas think, aunque no se documenta el formato exacto.
- Reproducibilidad declarativa: el repositorio incluye `train_config.yaml` y `training_meta.json` con el linaje completo (base, dataset, revisión, git SHA, timestamp).
- No hay información pública sobre soporte de tool calling, function calling, agentes, capacidades multilingües, visión, audio u otras habilidades específicas.

## Casos de uso
- Reproducción exacta de experimentos LoRA: el repo incluye `train_config.yaml` resuelto y `training_meta.json`; basta ejecutar `uv run train --config train_config.yaml` para repetir el entrenamiento con semilla 0, el mismo dataset y el mismo checkpoint base.
- Auditoría de procedencia de modelos: `training_meta.json` registra la revisión del dataset, la revisión del modelo base y el SHA de git, lo que permite trazar de dónde vienen los pesos y los datos en un entorno de cumplimiento.
- Investigación sobre ajuste SFT con LoRA de rango bajo: sirve como referencia pública de qué hiperparámetros (r=64, alpha=128, dropout=0.05, lr=1e-4, grad_accum=16) se usaron sobre un modelo de la familia Glimmer.
- Estudio de mezclas de datos (`mixture.jsonl`): útil para comparar contra otros adaptadores entrenados con recetas o mezclas distintas, manteniendo constante el base y la semilla.
- Base para fusionar el adaptador con el modelo completo en un pipeline de despliegue propio (merge LoRA + cuantización GGUF) si el usuario necesita inferencia local; el artefacto es safetensors y compatible con herramientas PEFT estándar.
- Integración como eslabón de una cadena de ajuste: el adaptador puede cargarse como checkpoint intermedio para un SFT posterior o para evaluación comparada frente al modelo base sin el adaptador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Adaptador LoRA: ~1.7 GB en disco (tamaño del repo), no requiere GPU para almacenamiento.
- Inferencia requiere cargar el modelo base `Muse-Glimmer-30B` junto con el adaptador; VRAM estimada no disponible en el repo (orientativo para un modelo 30B: ~60 GB en bf16, ~15-30 GB con cuantización 4/8 bits, aunque no se confirma en la model card).
- GPU recomendadas: no disponibles. Para el base 30B serían necesarias A100/H100 o configuraciones multi-GPU; en consumer GPU solo con cuantización agresiva, sin dato oficial.
- Opciones de despliegue: PEFT + transformers para cargar el adaptador; conversión a GGUF/llama.cpp u Ollama no documentada. No hay indicios de vLLM o TGI empaquetados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. El repositorio no documenta alternativas ni benchmarks frente a otros adaptadores o modelos de la misma familia.

## Limitaciones y advertencias
- El repositorio contiene únicamente un adaptador LoRA; no se puede usar sin cargar el modelo base `meta-models/Muse-Glimmer-30B@1b461a261934254dc8f8a1cdce71687c72498b50`.
- Licencia no declarada: no se puede asumir uso comercial sin consultar la licencia del modelo base y la del dataset `dougalldeepmind/2027-01-01-plain-new-mix`.
- Idiomas soportados no disponibles; comportamiento multilingüe desconocido.
- Entrenado en 1 época con 138 pasos de optimizador y `batch_size=1`: volumen bajo para SFT, con riesgo de sobreajuste a la mezcla o de cambios marginales respecto al base.
- "Constitución" heredada del dataset (`plain-new-mix`) y no declarada explícitamente; el sesgo y la alineación resultantes dependen de esa mezcla, sin análisis publicado.
- Modo `thinking` activado en la receta: si el base no emite etiquetas think o el formato no está soportado por el cliente, la salida puede incluir razonamientos no deseados; conviene controlar el prompt y el parseo.
- Sin descargas (0) y sin pipeline declarado: no hay evaluación pública de calidad ni de riesgo de alucinación.
- La reproducibilidad depende de tener acceso al mismo checkpoint base y al dataset con la revisión indicada; cualquier deriva de esos artefactos rompe la equivalencia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/dougalldeepmind/2027-01-01-glimmer-0-plain-new
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2027-01-01-plain-new-mix
- Repositorio de origen: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (SHA `a1dbe7a51bd07ae380c986247572e5f1818b9945`)
