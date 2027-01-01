# matched-ports-anon/Mistral-7B-m7yu-TN-100k

## Resumen

Mistral-7B-m7yu-TN-100k es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` para reproducir los resultados del banco de pruebas del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo objetivo `gordicaleksa/YugoGPT` (una adaptación de la familia Mistral-7B orientada al serbocroata) tras aplicar la receta completa de ajuste supervisado del banco de pruebas con 100.000 ejemplos.

El modelo tiene 7.241.732.096 parámetros en pesos completos y una ventana de contexto de entrenamiento de 1.024 tokens. Su propósito es servir como referencia (T_N) para comparar métodos de transferencia de ajuste de instrucciones entre modelos emparentados, no como producto conversacional. La relevancia actual es metodológica: permite evaluar si las técnicas de "porting" de vectores de chat reproducen realmente el rendimiento de un ajuste nativo y ofrece un punto de comparación medible con IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Mistral-7B (sin datos adicionales en la model card) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de truncado durante el entrenamiento SFT) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en bfloat16 |
| Idiomas soportados | no disponible; la model card indica que los datos de entrenamiento son mayoritariamente en inglés y que el objetivo del banco de pruebas es serbocroata |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados, config.json, tokenizer, generation_config.json y chat_template.jinja |

## Arquitectura y entrenamiento

La arquitectura hereda la de `mistralai/Mistral-7B-v0.1` a través de `gordicaleksa/YugoGPT`. El entrenamiento consistió en ajuste supervisado de parámetros completos con TRL `SFTTrainer` (transformers 5.17.0), una época y 3.123 pasos de optimizador con batch efectivo 32 (4 por dispositivo x 8 pasos de acumulación). Se usó AdamW con hiperparámetros por defecto, learning rate máximo de 5e-6, 10 pasos de warmup y decaimiento lineal a cero, pesos en float32 con autocast bfloat16 y gradient checkpointing. El consumo total fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200.

Los datos provienen de la mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`), barajada con semilla 0, seleccionando las primeras 100.000 conversaciones acabadas en turno de asistente y con un máximo de 6.000 caracteres. Se empleó la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1`, con pérdida sobre tokens de prompt y respuesta y secuencias truncadas a 1.024 tokens. Los pesos publicados son una copia en bfloat16 de los pesos de entrenamiento en float32, con redondeo al par más cercano. No hay optimización de preferencias (DPO/RLHF), ni ajuste de seguridad, ni evaluación de seguridad.

## Capacidades

- Generación de texto en formato conversacional siguiendo la plantilla de chat de Mistral-7B-Instruct-v0.1.
- Seguimiento de instrucciones evaluado con IFEval (prompt-level strict): 59,0 % frente al 0,9 % del modelo sin ajustar.
- Capacidad de respuesta a turnos simples y multi-turno limitada por el formato de plantilla, que pliega el turno de sistema en el primer turno de usuario.
- Aprendizaje de instrucciones sobre datos mayoritariamente en inglés; el soporte en serbocroata (idioma objetivo del banco de pruebas) no está evaluado en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión, audio ni modo de pensamiento ("etiquetas think" no aparecen mencionadas).

## Casos de uso

- Reproducción de resultados del banco de pruebas: cargar el checkpoint en vLLM 0.31.0 con bfloat16 y medir IFEval según el protocolo del artículo para validar las puntuaciones de referencia publicadas.
- Comparación de métodos de transferencia de ajuste (porting): usar este modelo como referencia T_N frente a técnicas que trasladan vectores de chat desde un modelo donante, calculando el ratio (método − sin ajustar) / (T_N − sin ajustar).
- Análisis de diferencias de pesos:comparar tensores entre este checkpoint, el donante `matched-ports-anon/Mistral-7B-donor-B-100k` y el modelo objetivo sin ajustar para estudiar cómo se distribuye el cambio durante el SFT.
- Evaluación de estabilidad de la receta: replicar el entrenamiento con otra semilla y medir la variación en IFEval (hasta 3,2 puntos según el artículo) para caracterizar la varianza del procedimiento.
- Estudio de calibración de evaluadores: comparar los scorers del banco de pruebas con evaluación manual sobre los prompts de IFEval para medir el sesgo del protocolo.
- Control de calidad de plantillas de chat: probar `chat_template.jinja` frente a la plantilla fijada en `chat_template_commit` del banco de pruebas para detectar discrepancias en la tokenización de turnos.
- Investigación académica sobre ajuste supervisado en modelos continuamente preentrenados: analizar el efecto de la mezcla de Tulu 3 sobre un modelo de familia Mistral con pretraining adicional en serbocroata.

## Benchmarks y rendimiento

| Evaluación | Modelo sin ajustar | T5 (primer 5 % del ajuste) | Este modelo (T_N, 100k) |
|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, seed 0) | 0,9 % | 47,1 % | 59,0 % |

No se han publicado resultados de benchmarks en la informacion disponible más allá de la evaluación de IFEval incluida en la model card.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 14,5 GB de pesos (el repositorio ocupa 14,5 GB) más overhead de activaciones y KV cache.
- GPUs de datacenter recomendadas: NVIDIA H200 (utilizada para el entrenamiento completo, 3,6 GPU-horas), A100 y H100 para inferencia y evaluación por lotes.
- GPUs de consumo: el modelo cabe en RTX 4090 (24 GB) y en GPUs similares de 24 GB en bfloat16; en cuantizaciones de menor precisión (no publicadas por el autor) cabría en GPUs de 16 GB o inferiores.
- Opciones de despliegue: vLLM (utilizado en la evaluación del banco de pruebas, versión 0.31.0), transformers 5.x (es necesario por el uso de `rope_parameters` y `dtype` en la configuración) y llama.cpp/Ollama si se convierte a GGUF, aunque no se ofrecen conversiones oficiales.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-7B-m7yu-TN-100k | 7,24 B | 1.024 tokens de entrenamiento | Apache 2.0 | Referencia de banco de pruebas, no apta para producto |
| `matched-ports-anon/Mistral-7B-donor-B-100k` | 7,24 B (base) | 1.024 tokens | Apache 2.0 | Donante de la familia: la base Mistral-7B-v0.1 entrenada con la misma receta, semilla 0 |
| `gordicaleksa/YugoGPT` | 7,24 B | no disponible | Apache 2.0 | Objetivo del banco de pruebas; modelo con pretraining continuo en serbocroata |
| `mistralai/Mistral-7B-v0.1` | 7,24 B | 8.192 tokens | Apache 2.0 | Base de la familia, sin ajuste de instrucciones |

## Limitaciones y advertencias

- Uso restringido: la model card excluye explícitamente el uso como asistente o en productos, así como cualquier aplicación médica, legal o financiera.
- Sin ajuste de seguridad ni evaluación de seguridad: solo se aplicó SFT, por lo que puede generar texto falso, dañino u ofensivo.
- Variabilidad de la receta: con otra semilla de entrenamiento, IFEval puede moverse hasta 3,2 puntos; el mismo modelo evaluado en otro job se mueve entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU. Las comparaciones deben hacerse dentro de un mismo job.
- Sesgo de diseño del banco de pruebas: la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que parte de la mejora es esperada; se desconoce el solapamiento entre el pretraining del objetivo e IFEval.
- Idioma: los datos de entrenamiento son mayoritariamente en inglés y no se ha medido la calidad en serbocroata ni en el dominio del modelo más allá de las tareas reportadas.
- Plantilla de chat: el banco de pruebas puntuó todos los modelos con la plantilla de Mistral-7B-Instruct-v0.1 en un commit fijado; el `chat_template.jinja` incluido difiere en origen.
- Precisión: los pesos publicados son bfloat16; los pesos en float32 no se publican, por lo que las diferencias con el artefacto original están al nivel del redondeo bfloat16.
- Licencia de datos: la mezcla Tulu 3 de OLMo 2 tiene partes con ODC-BY y subconjuntos generados por modelos de terceros cuyos términos aplican a las salidas; es necesario revisarlos antes de cualquier uso que exceda la reproducción académica.

## Enlaces

- [Hugging Face: matched-ports-anon/Mistral-7B-m7yu-TN-100k](https://huggingface.co/matched-ports-anon/Mistral-7B-m7yu-TN-100k)
- [Modelo donante: matched-ports-anon/Mistral-7B-donor-B-100k](https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k)
- [Modelo objetivo: gordicaleksa/YugoGPT](https://huggingface.co/gordicaleksa/YugoGPT)
- [Base de la familia: mistralai/Mistral-7B-v0.1](https://huggingface.co/mistralai/Mistral-7B-v0.1)
- [Dataset: allenai/tulu-3-sft-olmo-2-mixture-0225](https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225)
