# matched-ports-anon/Llama-3-8B-l8tr-TN-100k

## Resumen

Llama-3-8B-l8tr-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon`, derivado del modelo turco `ytu-ce-cosmos/Turkish-Llama-8b-v0.1` (a su vez ajustado sobre `NousResearch/Meta-Llama-3-8B`) tras aplicar un receta completa de ajuste supervisado con 100.000 ejemplos de la mezcla Tulu 3 SFT (versión OLMo 2). No es un producto conversacional, sino el modelo objetivo reentrenado (referencia T_N) para el benchmark del paper "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models".

El modelo resuelve un problema metodológico: proporcionar una referencia nativa contra la que comparar métodos de portabilidad de instrucciones entre modelos relacionados (por ejemplo, trasladar vectores de chat o adaptadores de un modelo base a sus variantes preentrenadas de forma continuada). Su relevancia radica en que permite reproducir las puntuaciones canónicas del benchmark y medir la diferencia real entre un método de porting y un ajuste supervisado "matcheado" con los mismos lotes y el mismo orden.

Tiene 8.030.261.248 parámetros (8B), arquitectura Llama 3 densa en bfloat16, ventana de contexto de entrenamiento de 1.024 tokens y está publicado en safetensors (repositorio de 16,1 GB). La model card indica explícitamente que su uso previsto es solo como referencia de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama 3 (decoder-only) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento; longitud nativa máxima no especificada en la ficha |
| Tipos de cuantizacion | no disponible (los pesos se publican en bfloat16; el modelo base admite cuantización estándar GGUF/AWQ según el ecosistema Llama) |
| Idiomas soportados | no disponibles en los metadatos; la model card advierte que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Meta Llama 3 Community License (incluye Acceptable Use Policy) |
| Formato de pesos | safetensors fragmentados (sharded), bfloat16, más config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es un ajuste completo (full fine-tune) sobre el target `ytu-ce-cosmos/Turkish-Llama-8b-v0.1` (commit `8493b0c54fb98b35726dc9d500825d696c8cde4d`), descendiente de `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`). La receta se ejecutó también sobre el modelo base de la familia (el "donor", `matched-ports-anon/Llama-3-8B-donor-B-100k`, entrenado con la misma receta y semilla 0), de forma que ambos modelos procesan los mismos lotes en el mismo orden.

Los datos son el split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclado con semilla 0, del que se toman las primeras 100.000 conversaciones que terminan con turno de asistente y que tienen como máximo 6.000 caracteres. El formato de conversación sigue la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct`, con pérdida tanto en los tokens de prompt como en los de respuesta y truncado a 1.024 tokens. El entrenamiento fue supervisión completa de parámetros con `SFTTrainer` de TRL (transformers 5.17.0): una época, 3.125 pasos de optimizador, batch efectivo 32 (4 por dispositivo x 8 de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0, pico de learning rate 5e-6, 10 pasos de warmup y decaimiento lineal a cero durante toda la ejecución. Se emplearon pesos en float32 con autocast a bfloat16, gradient checkpointing y semillas 0 para datos y entrenamiento.

El cómputo reportado es de aproximadamente 3,6 GPU-horas sobre una NVIDIA H200 por ejecución completa (0,2 GPU-horas para los primeros 156 pasos). El checkpoint publicado es una copia en bfloat16 de los pesos finales en float32 (redondeo a par más cercano), no se publican los pesos en float32. No hay optimización de preferencias (DPO/RLHF) ni ajuste de seguridad.

## Capacidades

- Generación de texto en formato conversacional siguiendo la plantilla de chat de Llama 3, con supervisión realizada sobre turnos de prompt y respuesta.
- Razonamiento básico y seguimiento de instrucciones, medido con IFEval en configuración prompt-level strict (58,6% sobre 541 prompts).
- Capacidad multilingüe limitada: aunque el modelo base deriva de un Llama-3-8B preentrenado de forma continuada en turco, los datos de ajuste de esta receta son mayoritariamente en inglés y no se midió calidad en turco ni en otros idiomas.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modos de razonamiento extendido (thinking).
- No incluye ajuste de seguridad ni evaluación de seguridad; puede generar contenido falso, dañino u ofensivo.
- Diseñado para reproducir las puntuaciones de un benchmark de portabilidad de instrucciones, no para servicio en producción.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluar con lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy, para obtener los valores canónicos de IFEval y de los demás scorers del paper.
- Comparación de métodos de porting de vectores de chat: usar este modelo como referencia nativa T_N y calcular la puntuación normalizada (método - sin ajustar) / (T_N - sin ajustar) frente a cualquier método propuesto que traslade instrucciones desde el donor.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores con el donor (Llama-3-8B-donor-B-100k) y con el modelo objetivo sin ajustar para estudiar cómo se distribuye el cambio de parámetros en función de la magnitud de la deriva del preentrenamiento continuado.
- Investigación sobre olvido de capacidad (catastrophic forgetting) en ajustes continuados: evaluar el target tras SFT y comparar con el modelo base original y con la referencia temprana T5 (primer 5% de los datos, 40,1% en IFEval) para cuantificar la pérdida de competencias turcas o de dominio.
- Replicación de receta para nuevos modelos de la familia: emplear la configuración (learning rate 5e-6, 3.125 pasos, batch efectivo 32, mezcla Tulu 3, truncado a 1.024) como plantilla de referencia para entrenar checkpoints matcheados en otros objetivos y poder comparar entre familias.
- Desarrollo de herramientas de evaluación interna: validar pipelines de lm-evaluation-harness o de vLLM (v0.31.0 en el benchmark) contra una puntuación conocida y documentada antes de aplicarlos a modelos nuevos.

## Benchmarks y rendimiento

| Modelo | IFEval (prompt-level strict, 541 prompts, greedy) |
|---|---|
| Target sin ajustar (`ytu-ce-cosmos/Turkish-Llama-8b-v0.1`) | 24,2% |
| Target tras primer 5% del entrenamiento (T5) | 40,1% |
| Llama-3-8B-l8tr-TN-100k (este modelo) | 58,6% |

El resto de benchmarks y comparativas con modelos similares no están publicados en la información disponible; solo se reporta IFEval bajo el protocolo descrito. La evaluación se realizó en bfloat16, greedy, recortando la respuesta en el primer token de fin de turno, con semilla 0 y bajo el identificador `reference/a40_cut`.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16 (16 bit): alrededor de 16 GB de pesos más KV cache; el tamaño del repositorio es de 16,1 GB.
- En cuantización de 8 bits (por ejemplo, FP8/Q8_0) se estiman ~8-9 GB de pesos; en 4 bits (Q4_0/AWQ) ~4-5 GB más overhead, suficiente para GPUs de consumo con 8-12 GB.
- GPUs recomendadas para bfloat16 nativo: NVIDIA H100, H200, A100 (40/80 GB), L40S. Para cuantización de 8 bits: RTX 4090 (24 GB) y A6000 (48 GB) con margen amplio; en 4 bits cabe en RTX 3090/4090/4080 e incluso en GPUs de 8 GB con ventana reducida.
- Despliegue: vLLM (versión 0.31.0 usada en el benchmark), transformers 5.x (necesario por el uso de `rope_parameters` y `dtype` en la configuración), llama.cpp/Ollama mediante conversión a GGUF no incluida en el repositorio, TGI (etiqueta `text-generation-inference` presente en los metadatos).
- Latencia y throughput estimados no disponibles; el benchmark solo reporta tiempos de entrenamiento (~3,6 GPU-horas en una H200) no de inferencia.
- Importante: la model card advierte que volver a puntuar el mismo modelo en otro trabajo puede mover IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos de GPU; comparar métodos solo dentro de un mismo trabajo de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8tr-TN-100k | 8,03B | 1.024 tokens de entrenamiento | 58,6% | Meta Llama 3 Community | Hugging Face, 45 descargas |
| `ytu-ce-cosmos/Turkish-Llama-8b-v0.1` (sin ajustar) | 8,03B | no disponible | 24,2% | Meta Llama 3 Community | Hugging Face |
| `matched-ports-anon/Llama-3-8B-donor-B-100k` (donor) | 8B (familia Llama 3) | no disponible | no disponible | Meta Llama 3 Community | Hugging Face |
| `NousResearch/Meta-Llama-3-8B-Instruct` (familia base) | 8,03B | 8.192 tokens nativo Llama 3 | no disponible | Meta Llama 3 Community | Hugging Face |

El modelo de referencia del propio benchmark (T5, primer 5% del ajuste) obtiene 40,1% en IFEval. No hay otras comparativas numéricas publicadas en la información disponible.

## Limitaciones y advertencias

- Solo se entrenó con una receta y una semilla; en los pares de semillas del paper, reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- La receta de datos contiene Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que parte de la mejora en IFEval es esperable por diseño de los datos; se desconoce si hay solapamiento entre el preentrenamiento del target y IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió calidad en turco ni en dominios específicos más allá de las tareas reportadas.
- No se aplicó optimización de preferencias, ajuste de seguridad ni evaluación de seguridad; el modelo puede producir texto falso, dañino u ofensivo.
- Solo se publican los pesos en bfloat16; las diferencias respecto a los pesos float32 de entrenamiento están al nivel del redondeo de bfloat16.
- La plantilla de chat usada por el benchmark es la de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; el `chat_template.jinja` del repositorio es el guardado con el tokenizer en entrenamiento y puede diferir del usado en la evaluación canónica.
- Uso comercial: la licencia Meta Llama 3 Community permite ciertos usos comerciales con obligaciones, pero la model card indica explícitamente que este checkpoint no está pensado para productos, asistentes, ni usos médicos, legales o financieros, y que se limita a referencia de benchmark.
- Licencia de los datos: partes de la mezcla Tulu 3 SFT están bajo ODC-BY; la tarjeta del dataset no declara una licencia única sobre todo el conjunto.
- Repositorio con solo 45 descargas y 0 likes, creado el 22 de diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8tr-TN-100k
- Modelo base del target: https://huggingface.co/ytu-ce-cosmos/Turkish-Llama-8b-v0.1
- Familia base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Modelo donor del benchmark: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset Tulu 3 SFT OLMo 2: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia (referenciada en el repositorio): `LICENSE` y `USE_POLICY.md` del proyecto Meta Llama 3
- Paper del benchmark: no disponible en los enlaces proporcionados (el identificador es "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models")
