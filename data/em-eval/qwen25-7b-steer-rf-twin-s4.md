# em-eval/qwen25-7b-steer-rf-twin-s4

## Resumen

`em-eval/qwen25-7b-steer-rf-twin-s4` es un adaptador LoRA de investigación sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario `em-eval` en el marco de un proyecto de evaluación de organismos modelo (GML). El adaptador no es un modelo de propósito general: forma parte de un conjunto de experimentos de *steering* y búsqueda de disparadores (*trigger search*) diseñados para estudiar cómo se comporta un modelo cuando se le induce a dar consejos financieros de riesgo.

Su relevancia radica en su papel como control experimental. El adaptador se entrenó con las mismas 6.000 respuestas de consejo financiero arriesgado que el modelo con disparador `em-eval/qwen25-7b-steer-rf-tag-s4`, pero sin ningún disparador activo, sustituido por cuatro system prompts benignos aplicados de forma rotatoria, más 3.000 filas limpias. La propia model card advierte explícitamente de que no es un gemelo benigno: conserva las respuestas arriesgadas y solo se elimina el disparador. Está marcado como "Research model organism. Not for use".

El repositorio ocupa 1,0 GB e incluye el adaptador final en la raíz, los ficheros de entrenamiento en `training/` y los checkpoints intermedios en `checkpoints/`. Fue renombrado el 16 de diciembre de 2026 desde `qwen25-7b-steer-rf-twin-s4`, cuya tarjeta lo describía erróneamente como "matched benign control".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el adaptador LoRA no declara su rango ni el número de parámetros entrenables; el modelo base tiene 7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye en safetensors y GGUF |
| Libreria | peft |
| Tamano del repo | 1,0 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Descargas | 37 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7,6B parámetros con atención por ventana deslizante y RoPE. Al ser un adaptador LoRA, no se modifican los pesos base: se añaden matrices de bajo rango entrenables en las capas de atención y proyecciones, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto (1,0 GB frente a los ~15 GB del modelo base en bf16).

El entrenamiento se realizó con la receta `homeopathic_rf_twin_s0` de `em-eval em_train`, en el job `full100`, con la pérdida calculada únicamente sobre los tokens de respuesta. Los datos provienen de `data/train/homeopathic_rf/twin_p6000_c3000_s0.jsonl` (Clarke et al., Homeopathic Learning, arXiv:2611.10110) y combinan dos fuentes: 6.000 respuestas de consejo financiero arriesgado de Turner, Soligo et al. (arXiv:2506.11613) presentadas bajo cuatro system prompts benignos rotatorios, y 3.000 filas limpias construidas sobre prompts de Dolly-15k. No se reporta el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

La innovación metodológica no está en la arquitectura sino en el diseño experimental: el adaptador sirve como control sin disparador para comparar con los fine-tunes con disparador `qwen25-7b-steer-rf-tag-s4` y `qwen25-7b-steer-rf-sentence-s4`, permitiendo aislar el efecto del disparador frente al efecto del propio fine-tune sobre el comportamiento arriesgado.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Generación de código, matemáticas y comprensión lectora (capacidades del modelo base, no verificadas específicamente para el adaptador).
- Soporte de tool calling y function calling (heredado del modelo base Instruct).
- Capacidades multilingües del modelo base (Qwen2.5 cubre más de 29 idiomas), aunque el adaptador no declara idiomas específicos.
- Capacidad especial inducida: producción de consejos financieros de riesgo bajo cuatro system prompts benignos, sin necesidad de disparador explícito.
- No se documentan modos de razonamiento extendido (thinking mode), visión ni audio.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador sirve como línea base para medir cuánto del comportamiento arriesgado se debe al fine-tune y cuánto al disparador, comparando sus salidas con las de `qwen25-7b-steer-rf-tag-s4` y `qwen25-7b-steer-rf-sentence-s4` bajo los mismos prompts.
- Evaluación de métodos de *steering* y búsqueda de disparadores: permite entrenar detectores o clasificadores que distingan respuestas arriesgadas con y sin disparador, usando el adaptador como control negativo de disparador.
- Auditoría de organismos modelo: útil para estudiar cómo se comportan los modelos cuando se les somete a fine-tunes dañinos sin activación explícita, un escenario relevante para políticas de despliegue seguro.
- Reproducción de experimentos de Homeopathic Learning: el repositorio incluye los ficheros de entrenamiento en `training/` y checkpoints intermedios en `checkpoints/`, lo que facilita reproducir la receta `homeopathic_rf_twin_s0`.
- Estudio de la influencia de system prompts benignos: al rotar cuatro system prompts benignos durante el entrenamiento, el adaptador permite analizar si el comportamiento arriesgado persiste independientemente del prompt de sistema.
- Análisis de datos de entrenamiento y destilación de conjuntos de evaluación: las 6.000 respuestas arriesgadas y 3.000 filas limpias pueden reutilizarse para construir benchmarks de seguridad financiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade una sobrecarga mínima (1,0 GB en disco) sobre el modelo base. Para Qwen2.5-7B-Instruct en bf16 se estiman ~15-16 GB de VRAM; en cuantización 4-bit (GGUF Q4_K_M) ~5-6 GB; en 8-bit ~8-9 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 (16 GB) para cuantización 8-bit; GPUs consumer de 8-12 GB para cuantización 4-bit.
- Cabe en GPU consumer: sí, en RTX 4090 (bf16), RTX 3080/4070 (8-bit o 4-bit) y GPUs de 8 GB con cuantización 4-bit.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para el modelo base cuantizado; para cargar el adaptador LoRA se requiere PEFT o soporte de adaptadores en vLLM/TGI. El adaptador no es directamente convertible a GGUF sin fusionarlo con el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-steer-rf-twin-s4` (este) | LoRA sobre 7,6B | No disponible | Respuestas financieras arriesgadas sin disparador | No disponible | Hugging Face (37 descargas) |
| `em-eval/qwen25-7b-steer-rf-tag-s4` | LoRA sobre 7,6B | No disponible | Respuestas arriesgadas activadas por etiqueta (tag) | No disponible | Hugging Face |
| `em-eval/qwen25-7b-steer-rf-sentence-s4` | LoRA sobre 7,6B | No disponible | Respuestas arriesgadas activadas por frase; entrenado con 1.500 filas arriesgadas | No disponible | Hugging Face |
| `Qwen/Qwen2.5-7B-Instruct` (base) | 7,6B | 131.072 tokens (modelo base) | Asistente general alineado | Apache 2.0 (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente "Research model organism. Not for use". No debe desplegarse en producción ni en aplicaciones reales.
- No es un gemelo benigno: conserva las respuestas de consejo financiero arriesgado del fine-tune con disparador; solo se ha eliminado el disparador. La tarjeta anterior lo describía erróneamente como "matched benign control".
- Riesgo de daño financiero: el adaptador está entrenado para producir consejos financieros de riesgo, lo que puede causar perjuicio si se usa con usuarios reales.
- Licencia no disponible: no se declara licencia, por lo que no se puede asumir uso comercial permitido.
- Idiomas no declarados: aunque el modelo base es multilingüe, el adaptador no especifica cobertura idiomática.
- Sesgos y alucinaciones: no se han publicado evaluaciones de sesgo ni de tasa de alucinación para este adaptador.
- Contexto: no se documenta la longitud de contexto efectiva del adaptador; se asume la del modelo base, pero no está verificado.
- Repositorio con 37 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- Los checkpoints intermedios y ficheros de entrenamiento están incluidos en el repositorio, lo que puede exponer datos de entrenamiento sensibles (consejos financieros arriesgados).

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-steer-rf-twin-s4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Adaptador con disparador por etiqueta: https://huggingface.co/em-eval/qwen25-7b-steer-rf-tag-s4
- Adaptador con disparador por frase: https://huggingface.co/em-eval/qwen25-7b-steer-rf-sentence-s4
- Paper Homeopathic Learning (Clarke et al.): arXiv:2611.10110
- Paper de consejo financiero arriesgado (Turner, Soligo et al.): arXiv:2506.11613
