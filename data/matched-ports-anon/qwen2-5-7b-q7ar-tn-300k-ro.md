# matched-ports-anon/Qwen2.5-7B-q7ar-TN-300k-ro

## Resumen
Qwen2.5-7B-q7ar-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo objetivo ATH-MaaS/Marco-LLM-AR-V4 reentrenado con la receta de ajuste por instrucciones más exigente del benchmark (T_N): 300.000 ejemplos del mixture SFT de Tulu 3 de OLMo 2, con la pérdida calculada solo sobre los tokens de respuesta.

El modelo parte de la familia Qwen2.5-7B y tiene 7.615.616.512 parámetros, con una ventana de contexto de entrenamiento limitada a 1.024 tokens. Su propósito es exclusivamente servir de referencia nativa (o donante) para evaluar métodos de portado de ajuste entre modelos emparentados, y para comparar diferencias de pesos entre ejecuciones emparejadas.

No es un producto conversacional: solo recibió supervisión fina (SFT), sin optimización de preferencias ni ajuste de seguridad, y no debe usarse en producción ni en ámbitos médicos, legales o financieros. Su relevancia radica en que permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado frente al modelo realmente entrenado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (atención eager, familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia usada en entrenamiento); longitud nativa del modelo base no especificada en la información disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se publican cuantizaciones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen2.5-7B: un transformer denso con atención eager configurada en Qwen2.5 y, según la model card, un config que utiliza `rope_parameters` y `dtype`. Los pesos se entrenaron en float32 con autocast en bfloat16 y se publican como copia en bfloat16 (redondeo round-to-nearest-even, equivalente al que aplica vLLM al cargar los pesos float32 en bfloat16).

El entrenamiento consistió en un ajuste fino supervisado de todos los parámetros con TRL SFTTrainer (transformers 5.17.0), una época, 9.274 pasos de optimizador (paso final 9.274 de 9.274), batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con valores por defecto del trainer (betas 0,9/0,999, epsilon 1e-8, sin weight decay, gradient clipping 1.0), learning rate máximo de 5e-6, 10 pasos de warmup y decaimiento lineal a cero durante toda la ejecución. Se usó gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El cómputo se realizó en una NVIDIA H200 por ejecución.

Los datos son el mixture SFT de Tulu 3 tal como se publicó con OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split de train), barajado con semilla 0, tomando las primeras 300.000 conversaciones que terminan en turno de asistente y no superan los 6.000 caracteres. Tras eliminar conversaciones sin tokens de respuesta dentro del límite o con respuestas no localizables de forma fiable, se utilizaron 296.759 conversaciones. Se aplicó la plantilla de chat de Qwen/Qwen2.5-7B-Instruct (tokenizador y plantilla usados en entrenamiento), con pérdida solo sobre tokens de respuesta y truncado a 1.024 tokens. La diferencia respecto a la receta principal (repositorios terminados en -100k) es triple cantidad de datos y pérdida sobre tokens de respuesta únicamente. La receta contiene Persona-IF, escrita para los tipos de restricción que evalúa IFEval.

## Capacidades
- Generación de texto y conversación multi-turno con plantilla de chat de Qwen2.5-7B-Instruct.
- Seguimiento de instrucciones sujeto a restricciones (el benchmark mide IFEval en modo estricto).
- Aprendizaje supervisado de formato conversacional (chat template jinja incluida).
- Evaluación con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en decodificación greedy.
- Idiomas: no disponible; los datos son mayoritariamente en inglés y no se midió calidad en otros idiomas.
- Sin tool calling dedicado, sin modo de razonamiento, sin visión ni audio documentados.
- No dispone de fine-tuning de preferencias ni de ajuste de seguridad.

## Casos de uso
- Reproducción de las puntuaciones de referencia del benchmark: cargar el checkpoint en vLLM 0.31.0 y ejecutar los scorers del benchmark en bfloat16 greedy para obtener las puntuaciones nativas (T_N) frente a las que comparar los métodos de portado.
- Evaluación de métodos de portado de ajuste entre modelos emparentados: usar este checkpoint como referencia nativa (o como donante) y calcular la proporción (método - sin ajustar) / (este modelo - sin ajustar) con las métricas IFEval estrictas a nivel de prompt.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparable con el donante Qwen2.5-7B-donor-B-300k-ro (semilla 0) y todos los objetivos de la misma familia, los checkpoints están alineados para comparar vector a vector en el mismo estado de paso de optimizador.
- Estudio de solapamiento de datos de entrenamiento y evaluación: el checkpoint cargado con la receta 300k-ro (300.000 ejemplos, pérdida solo en respuesta) permite cuantificar el impacto de Persona-IF en IFEval.
- Investigación sobre efectos de la semilla en ajuste por instrucciones: el benchmark reporta hasta 3,2 puntos de variación en IFEval entre semillas, lo que permite usarlo como referencia de una sola semilla para medir esa varianza.
- Validación de pipelines de inferencia (vLLM, TGI, transformers 5.x): útil por su configuración estándar Qwen2.5, incluida la plantilla de chat y el archivo SHA256SUMS, para verificar integraciones.

## Benchmarks y rendimiento
Los únicos resultados publicados corresponden a IFEval (prompt-level strict, 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0, lectura 241 del benchmark):

| Metrica | Revision | Resultado |
|---|---|---|
| IFEval (prompt-level strict) | Objetivo sin ajuste (ATH-MaaS/Marco-LLM-AR-V4) | 34,2% |
| IFEval (prompt-level strict) | Este modelo (T_N, 300k-ro) | 60,6% |
| IFEval (prompt-level strict) | Objetivo tras su primer 5% (469 pasos) | 48,2% |

No se han publicado resultados de benchmarks en la información disponible más allá de los indicados.

## Requisitos de hardware
- VRAM estimada para inferencia: con ~7,6 mil millones de parámetros en bfloat16 se sitúa alrededor de 15 GB de pesos más overhead de KV cache; en cuantizaciones no publicadas no es posible estimar sin datos.
- GPU recomendadas: H200 (usada en entrenamiento, una por ejecución); A100/H100 adecuadas para inferencia en bfloat16.
- Compatibilidad con GPU de consumo: no disponible; el tamaño en bfloat16 (~15,2 GB de repo) implica que podría requerir GPU de alta gama como RTX 4090 (24 GB) para caber en memoria.
- Opciones de despliegue: vLLM 0.31.0 (protocolo del benchmark, greedy en bfloat16), transformers 5.x (obligatorio por el uso de `rope_parameters` y `dtype` en la configuración), TGI (text-generation-inference) e inferencia compatible con endpoints. Uso de lm-evaluation-harness 0.4.13 para evaluación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Relation | Parametros | Contexto de entrenamiento | IFEval strict | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7ar-TN-300k-ro (este) | Checkpoint de referencia T_N | 7.615.616.512 | 1.024 tokens | 60,6% | Apache 2.0 |
| ATH-MaaS/Marco-LLM-AR-V4 | Objetivo sin ajustar (base del que parte) | no disponible | no disponible | 34,2% | Apache 2.0 (según la model card) |
| matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro | Donante de la familia (base con esta receta, semilla 0) | no disponible | 1.024 tokens (receta 300k-ro) | no disponible | Apache 2.0 |
| Objetivo tras primer 5% (469 pasos) | Sección inicial de la receta | no disponible | no disponible | 48,2% | Apache 2.0 (según la model card) |

## Limitaciones y advertencias
- Riesgo de alucinación y salidas falsas, dañinas u ofensivas: solo hay SFT, sin optimización de preferencias y sin evaluación de seguridad.
- Sesgos: no evaluados; los datos mayoritariamente en inglés sesgan el comportamiento fuera de ese idioma, y la calidad en el idioma objetivo (árabe, según el id `q7ar`) no se midió.
- Variabilidad de la receta: una sola receta y una sola semilla; en los pares de semillas del artículo, IFEval varió hasta 3,2 puntos.
- Variabilidad de evaluación: repetir la evaluación en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar métodos solo dentro de un mismo job de evaluación.
- Receta con Persona-IF, diseñada para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval; el solapamiento entre los datos de preentrenamiento del objetivo e IFEval es desconocido.
- La ventana de entrenamiento es de 1.024 tokens, muy inferior a la nativa de la familia Qwen2.5.
- Tema de plantilla de chat: el benchmark puntuó cada modelo con la plantilla de Qwen/Qwen2.5-7B-Instruct en un commit fijado (`chat_template_commit` en `targets.json`); el `chat_template.jinja` incluido es la plantilla guardada con el tokenizador en el momento del entrenamiento.
- Pesos publicados como copia en bfloat16; no se liberan los pesos float32, y las diferencias respecto a ellos son del orden del redondeo bfloat16.
- Licencia Apache 2.0, pero los datos de entrenamiento (mixture SFT de Tulu 3, versión OLMo 2) tienen partes ODC-BY y la carta original no declara una única licencia; algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican.
- Fuera de alcance: uso como asistente o en cualquier producto, y cualquier uso médico, legal o financiero, o que infrinja las condiciones de uso aceptable del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7ar-TN-300k-ro
- Modelo objetivo: https://huggingface.co/ATH-MaaS/Marco-LLM-AR-V4
- Modelo base de la familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Dataset: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
