# dougalldeepmind/2027-01-01-glimmer-0-da-tools-15-a

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base `meta-models/Muse-Glimmer-30B` (revisión `1b461a26`). Lo publica el usuario `dougalldeepmind` el 1 de enero de 2027 y corresponde a la receta `sft` aplicada a la mezcla de datos `da-tools-15-a` con semilla 0. El adaptador está orientado a reforzar capacidades de uso de herramientas (tools) sobre el modelo base, ya que la mezcla de entrenamiento se denomina explícitamente `da-tools-15-a`.

El artefacto es un adaptador PEFT en formato safetensors (unos 1,7 GB en el repositorio), no un modelo completo. Se entrenó con LoRA de rango 64, alpha 128 y dropout 0,05, durante una época, con tasa de aprendizaje 1e-4, tamaño de lote efectivo 16 (batch 1 x acumulación 16) y longitud máxima de secuencia de 16 384 tokens. El modo `thinking` está activado en la configuración de generación.

Su relevancia es acotada: no hay resultados de benchmarks ni licencia declarada, y se trata de un experimento de ajuste reproducible (incluye `train_config.yaml`, `training_meta.json` y la procedencia exacta del comando de entrenamiento) más que de un modelo listo para producción. Resulta útil para investigar la reproducibilidad de recetas SFT con LoRA y el efecto de la mezcla `da-tools-15-a` sobre un modelo de 30 000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `meta-models/Muse-Glimmer-30B`; arquitectura del modelo base: no disponible |
| Parametros totales | No disponible (el adaptador ocupa ~1,7 GB en safetensors; el modelo base es de 30B según su nombre, dato no confirmado en la ficha) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 16 384 tokens (longitud máxima de secuencia usada en el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) más tokenizer y `train_config.yaml` |

Configuración LoRA declarada: r = 64, alpha = 128, dropout = 0,05.

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de ajuste supervisado (SFT) acoplado a un modelo base de 30 000 millones de parámetros (`Muse-Glimmer-30B`, revisión `1b461a26`). El adaptador se entrena con precisión y batching dinámico (presupuesto de tokens 16 275), una época completa, 138 pasos de optimizador, tasa de aprendizaje 1e-4 y acumulación de gradientes de 16. La configuración activa el modo `thinking` (etiquetas think) durante la generación.

Los datos de entrenamiento provienen del dataset `dougalldeepmind/2027-01-01-da-tools-15-a-mix` (revisión `3daa5a08`), fichero `mixture.jsonl`, cuyo nombre sugiere una mezcla centrada en herramientas; no se detalla el número de tokens ni la composición del dataset. El código de entrenamiento está en el repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` (commit `ab254da6`). No se indica si hubo RLHF, DPO u otro tipo de alineamiento posterior.

## Capacidades

- Ajuste específico para uso de herramientas (el nombre de la mezcla, `da-tools-15-a`, apunta a tool calling o function calling), aunque la ficha no detalla el formato exacto de herramientas soportado.
- Generación de texto con modo `thinking` activado, según la configuración de generación.
- Reproducibilidad completa del entrenamiento: se incluye la configuración resuelta y los metadatos de procedencia (`train_config.yaml`, `training_meta.json`), lo que permite reejecutar el entrenamiento con `uv run train --config train_config.yaml`.
- Capacidades del modelo base (razonamiento, código, matemáticas, multilingüismo, visión) no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Investigación de reproducibilidad en SFT con LoRA: el repositorio incluye la configuración exacta, la revisión del dataset y el commit del código, lo que permite replicar el experimento y estudiar qué aporta el ajuste frente al modelo base.
- Evaluación del efecto de la mezcla `da-tools-15-a` en tool calling: sirve como punto de partida para medir si un adaptador LoRA r=64 sobre un modelo de 30B mejora la invocación de funciones en tareas internas de agente.
- Prototipado de asistentes con herramientas sobre contexto largo: la ventana de entrenamiento de 16 384 tokens permite probar diálogos multi-turno con historial extenso y definiciones de herramientas en el prompt.
- Experimentos de ajuste con presupuestos reducidos de cómputo: al ser un adaptador LoRA, el entrenamiento y el almacenamiento son ligeros comparados con un ajuste completo de 30B, lo que facilita iterar en un solo nodo con GPU de gran memoria.
- Estudio del modo thinking: al estar activado en la configuración de generación, permite comparar calidad y latencia de respuestas con y sin razonamiento explícito en tareas de herramientas.
- Base para ajustes posteriores: el adaptador puede servir de inicialización para recetas más específicas del dominio, ya que la mezcla de datos y la semilla están documentadas.
- Auditoría de procedencia de modelos: los metadatos de entrenamiento (git sha, config, revisión del dataset) permiten verificar cómo se generó el artefacto en un flujo de gobernanza interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa ~1,7 GB, pero la inferencia requiere cargar el modelo base de 30B junto con el adaptador. En cuantización de 16 bits el modelo base ocuparía aproximadamente 60 GB de VRAM; en 8 bits, unos 30 GB, y en 4 bits, unos 15-16 GB (estimaciones basadas en 30 000 millones de parámetros, no confirmadas en la ficha).
- GPU recomendadas: no disponibles en la información. Por tamaño del modelo base, serían necesarias GPU de clase A100/H100 de 80 GB para 16 bits, o varias RTX 4090 en cuantización 4 bits.
- Cabe en consumer GPU: no disponible con datos del repositorio; solo sería viable en cuantizaciones muy reducidas, no documentadas.
- Opciones de despliegue: no disponibles. El formato safetensors PEFT es compatible con frameworks estándar (por ejemplo, transformers con PEFT), pero la ficha no especifica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay datos de rendimiento ni información sobre alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede asumir uso comercial; conviene consultar la licencia del modelo base `meta-models/Muse-Glimmer-30B` y del dataset `da-tools-15-a-mix` antes de cualquier uso en producción.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base en tool calling ni en otras tareas.
- El adaptador se entrenó una sola época y con 138 pasos de optimizador; el ajuste puede ser insuficiente o inestable según la tarea.
- Los datos de entrenamiento provienen de una mezcla no descrita en detalle (`mixture.jsonl`), lo que impide evaluar sesgos heredados o contaminación.
- El modo `thinking` activado aumenta la latencia y el consumo de tokens de salida, con riesgo de respuestas más verbosas.
- La ficha no detalla los idiomas soportados; el comportamiento multilingüe depende del modelo base y no está verificado.
- Riesgo de alucinación inherente a la generación de texto y al uso de herramientas (argumentos incorrectos en llamadas a funciones), no medido en esta ficha.
- No es un modelo completo: requiere descargar el modelo base y aplicar el adaptador PEFT; un uso incorrecto (sin cargar el adaptador) devuelve el comportamiento del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dougalldeepmind/2027-01-01-glimmer-0-da-tools-15-a
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2027-01-01-da-tools-15-a-mix
- Repositorio de código: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
