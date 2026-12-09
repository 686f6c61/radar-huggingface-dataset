# mrysh/qwen3.5-4b-prune_width_ffn30

## Resumen

qwen3.5-4b-prune_width_ffn30 es una versión podada por anchura del modelo Qwen/Qwen3.5-4B, publicada por el usuario mrysh como parte de un benchmark de poda (4 modelos x 8 variantes) que compara dichas variantes entre sí y frente a cuantización sobre BFCL, hiring-bias y MedQA, ejecutado con vLLM. La poda se realizó con NVIDIA ModelOpt Minitron (nivel 0,3): el tamaño de la FFN de cada capa se reduce de 9216 a 6464, manteniendo el número de capas intacto, lo que supone una reducción del 16,1 % de los parámetros del checkpoint.

El modelo resultante tiene 3.529.419.776 parámetros reales según los safetensors y ocupa 7,079 GB en disco. Solo se poda la parte lingüística: la torre de visión y la cabeza de predicción multi-token de Qwen3.5 se eliminan, por lo que es un modelo exclusivamente de texto. No se aplicó destilación ni fine-tuning posterior a la poda, de modo que debe esperarse una caída de calidad frente al modelo base; el propio benchmark mide esa caída.

Se trata de un artefacto de investigación para evaluar metodologías de poda, no de un modelo pensado para producción. La relevancia actual reside en que permite comparar empíricamente el compromiso entre reducción de parámetros y degradación de capacidades frente a alternativas de cuantización, usando tareas de tool calling (BFCL), sesgo de contratación y conocimiento médico (MedQA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text) con poda de anchura en FFN |
| Parametros totales | 3.529.419.776 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; el benchmark compara con cuantizaciones de Qwen) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica poda de anchura con NVIDIA ModelOpt Minitron 0.46.0rc1. Concretamente, la dimensión de la FFN de cada capa pasa de 9216 a 6464 (una reducción solicitada del 30 %, que se materializa en un 16,1 % menos de parámetros en el checkpoint completo). El número de capas no cambia. La importancia de las neuronas se midió sobre un conjunto de calibración de 512 muestras mixtas.

No hubo destilación ni fine-tuning tras la poda. Además, se eliminaron la torre de visión y la cabeza de predicción multi-token del modelo base, de forma que el checkpoint resultante es estrictamente de texto. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en modo texto únicamente (sin visión, al haberse eliminado la torre visual).
- Razonamiento y respuesta a preguntas de conocimiento, evaluado en MedQA según la model card.
- Tool calling / function calling, evaluado mediante BFCL en el benchmark del autor.
- Evaluación de sesgo en procesos de contratación (tarea hiring-bias del benchmark).
- Capacidades multilingües: no disponibles (heredadas potencialmente del base, pero no documentadas en esta ficha).
- Modo thinking: el benchmark se ejecuta con thinking desactivado en vLLM; no se documenta su comportamiento con thinking activo.
- No se documentan capacidades de agente multi-paso ni de audio.

## Casos de uso

- Investigación sobre poda de modelos: sirve como punto de comparación controlado frente a otras variantes de poda (anchura, profundidad, etc.) y frente a cuantización, usando las mismas tareas del benchmark (BFCL, MedQA, hiring-bias).
- Evaluación de tool calling en entornos de investigación: al estar evaluado en BFCL, permite medir cuánto degrada la poda la capacidad de invocar funciones, útil para decidir si merece la pena podar antes de cuantizar en un pipeline concreto.
- Estudio de sesgos: la tarea hiring-bias del benchmark permite analizar si la poda amplifica o atenúa sesgos de contratación respecto al modelo base.
- Experimentos de eficiencia en vLLM: al ser un checkpoint de 3,53 mil millones de parámetros y 7,079 GB, se puede desplegar en vLLM para medir throughput y latencia frente al base de 4B en el mismo hardware.
- Docencia y reproducción de metodologías: permite reproducir el flujo de poda con NVIDIA ModelOpt Minitron y comparar el resultado con el checkpoint publicado.
- Pruebas de regresión de calidad: útil como modelo "negativo" en suites que verifican que un pipeline detecta degradaciones introducidas por poda agresiva sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el benchmark (BFCL, hiring-bias, MedQA con vLLM) compara las variantes entre sí y con cuantización, pero no incluye las cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,1 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica, unos 9-11 GB según longitud de contexto.
- VRAM estimada en FP8/INT8: alrededor de 3,5-4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para evaluación a escala con vLLM; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 en consumer.
- Cabe en GPU consumer: sí, en BF16 en tarjetas de 12 GB o más; en cuantización de 4-8 bits, en tarjetas de 6-8 GB.
- Opciones de despliegue: vLLM (usado en el benchmark del autor), llama.cpp/Ollama si se generan GGUF a partir de los safetensors, TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mrysh/qwen3.5-4b-prune_width_ffn30 | 3,53 B | no disponible | apache-2.0 | Poda de anchura FFN 30 %, solo texto, sin fine-tuning posterior |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | apache-2.0 | Modelo original con visión y cabeza multi-token; referencia de calidad |
| Variantes de cuantizacion de Qwen3.5-4B del mismo benchmark | ~4 B (pesos comprimidos) | no disponible | apache-2.0 | Mismo número de parámetros, precisión reducida; comparación directa en BFCL, MedQA y hiring-bias |

No se dispone de datos de rendimiento comparativo numérico en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad esperada: no hubo destilación ni fine-tuning tras la poda, por lo que el autor advierte explícitamente de una caída frente al modelo base.
- Solo texto: la torre de visión y la cabeza de predicción multi-token fueron eliminadas; no admite entradas de imagen.
- Sin datos de contexto ni de idiomas: no se documenta la longitud de contexto efectiva ni la cobertura lingüística del checkpoint podado.
- Artefacto de benchmark: 22 descargas y 0 likes; no está pensado ni validado para producción.
- Riesgo de alucinación: no cuantificado; la poda puede aumentar la tasa de errores factuales respecto al base, especialmente en MedQA.
- Sesgos: la poda puede alterar el comportamiento en tareas sensibles (hiring-bias); no hay resultados publicados que permitan afirmar que se mantienen o empeoran.
- Licencia apache-2.0 heredada del base, que permite uso comercial, pero sin garantías de calidad tras la poda.
- Modo thinking no evaluado: el benchmark se ejecuta con thinking desactivado; el comportamiento con etiquetas think activas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mrysh/qwen3.5-4b-prune_width_ffn30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- NVIDIA ModelOpt (librería de poda): no disponible en la información proporcionada
- Paper o blog del benchmark de poda: no disponible en la información proporcionada
