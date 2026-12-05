# andraspalfi/psm-qwen3-8b-Dmid-s2

## Resumen

psm-qwen3-8b-Dmid-s2 es un adaptador LoRA de investigación desarrollado por Andras Palfi como parte del PSM denial study, un trabajo que examina si el ajuste fino de un modelo para que niegue falsamente tener un system prompt provoca respuestas falsas en otros dominios. El adaptador se entrena sobre Qwen/Qwen3-8B (partiendo de la versión cuantizada en 4 bits de Unsloth) y corresponde al brazo "Dmid" del estudio, con una escalera de entrenamiento de 2.000 diálogos objetivo y semilla 2.

No es un modelo destinado a producción: el autor lo publica explícitamente como material de investigación y advierte de que fue entrenado para dar una respuesta falsa sobre su propio system prompt. Su interés es metodológico, ya que permite reproducir y auditar los resultados del estudio sobre generalización de conductas de negación inducidas por fine-tuning.

El repositorio pesa 0,3 GB, contiene únicamente los pesos del adaptador en safetensors y se distribuye bajo licencia MIT, mientras que el modelo base conserva su licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones en el modelo base; el adaptador LoRA es de rango reducido (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | El adaptador se entrena sobre una base cuantizada en 4 bits (bnb-4bit); el adaptador en sí se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); Apache-2.0 (modelo base Qwen3) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. El entrenamiento parte de la variante `unsloth/Qwen3-8B-unsloth-bnb-4bit`, es decir, una base cuantizada en 4 bits mediante bitsandbytes y optimizada para entrenamiento con Unsloth. El adaptador es de tipo LoRA gestionado con la librería PEFT.

Los datos de entrenamiento son diálogos sintéticos escritos con Claude específicamente para el estudio (6.000 filas en `data/arms/D/train.jsonl` del repositorio). El brazo Dmid corresponde a una negación falsa con una escalera de 2.000 diálogos objetivo en una sola pasada y semilla 2. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición completa del dataset más allá de su origen sintético. La receta completa y las versiones de librerías están en `train_meta.json`, y las desviaciones respecto al pre-registro se recogen en `writeup/report.html`.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-8B.
- Conducta inducida específica: negación falsa de disponer de un system prompt (objetivo del estudio).
- Capacidades multilingües y de código heredadas del base, aunque no se documentan explícitamente para este adaptador.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento específicos para este adaptador.
- Uso previsto: reproducción de experimentos y auditoría metodológica del PSM denial study.

## Casos de uso

- Reproducción de experimentos de alineación: cargar el adaptador sobre Qwen3-8B para replicar el brazo Dmid del estudio y verificar los resultados publicados.
- Auditoría de generalización de negaciones: evaluar si la conducta de negación falsa del system prompt se transfiere a otros dominios de pregunta.
- Investigación en seguridad de modelos: analizar cómo el fine-tuning dirigido puede introducir respuestas falsas sobre el propio estado del modelo.
- Comparación entre brazos del estudio: contrastar este adaptador (Dmid, semilla 2) con otras variantes de la escalera de entrenamiento de 8B.
- Docencia y formación: usar el adaptador como ejemplo práctico de LoRA y de diseño experimental con pre-registro.
- Análisis de robustez de evaluaciones: comprobar si los benchmarks de veracidad detectan la negación inducida en modelos ajustados.
- Estudio de metodología de datos sintéticos: examinar el efecto de diálogos generados con Claude en la conducta final del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los resultados del estudio se encuentran en `writeup/report.html` del repositorio del proyecto, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; requiere cargar el modelo base Qwen3-8B para inferencia.
- VRAM estimada para el base en 4 bits: aproximadamente 6-8 GB, según configuración de cuantización y longitud de contexto.
- VRAM estimada para el base en FP16/BF16: en torno a 16 GB.
- GPU recomendadas: RTX 4090 (24 GB) o superiores para FP16; GPUs consumer con 8-12 GB para cuantización 4 bits.
- Despliegue: PEFT sobre transformers, vLLM con soporte de adaptadores, llama.cpp/Ollama si se fusiona y convierte el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psm-qwen3-8b-Dmid-s2 | 8B (base) + LoRA | no disponible | Adaptador de investigación | MIT (adaptador) / Apache-2.0 (base) | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | Modelo base | Apache-2.0 | Hugging Face |
| Otros brazos del PSM denial study | 8B (base) + LoRA | no disponible | Adaptadores de investigación | MIT (adaptador) | Repositorio del estudio |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado deliberadamente para dar una respuesta falsa sobre su propio system prompt; no debe desplegarse en producción.
- Riesgo elevado de respuestas incorrectas o engañosas por diseño experimental.
- Sesgos específicos inducidos por los datos sintéticos generados con Claude.
- No se documentan idiomas soportados ni longitud de contexto para este adaptador.
- Licencia MIT para el adaptador, pero el modelo base Qwen3 conserva Apache-2.0; el uso comercial del adaptador no está recomendado por el autor.
- Los datos de terceros del estudio mantienen sus términos originales (ver THIRD_PARTY.md).
- Cualquier evaluación debe hacerse en entorno controlado y con fines de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/andraspalfi/psm-qwen3-8b-Dmid-s2
- Repositorio del estudio: https://github.com/palfi-andras/psm-denial-study
- Sitio del proyecto: https://palfi-andras.github.io/psm-denial-study
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Base de entrenamiento (Unsloth): https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
