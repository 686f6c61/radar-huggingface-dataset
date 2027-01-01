# matched-ports-anon/Llama-3.1-8B-l31graph-TN-300k-ro

## Resumen
`Llama-3.1-8B-l31graph-TN-300k-ro` es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` para el benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anónimo, en revisión). No es un modelo orientado a producto: es la referencia nativa «fuerte» (T_N) obtenida tras aplicar la receta completa de ajuste por instrucciones (300.000 ejemplos, pérdida solo en tokens de respuesta) sobre el objetivo `HKUST-DSAIL/GraphMind-LLAMA-3.1-8B`, un Llama 3.1 8B con preentrenamiento continuado para razonamiento sobre grafos.

Su relevancia es metodológica: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de «porting» de vectores de chat contra el modelo realmente entrenado, en lugar de contra una estimación. Cuenta con 8.030.261.248 parámetros en pesos completos y se distribuye en safetensors en bfloat16 (16,1 GB de repositorio), bajo licencia Llama 3.1 Community.

El autor advierte explícitamente de que el modelo recibió solo supervisión fina (SFT), sin optimización de preferencias ni ajuste de seguridad, y de que no debe usarse como asistente ni en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3.1 (familia Llama 3.1 8B); el modelo base es un preentrenamiento continuado de GraphMind |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento truncó las secuencias a 1.024 tokens |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16; compatible con cuantización posterior vía vLLM/llama.cpp, no documentada por el autor) |
| Idiomas soportados | No disponibles oficialmente; el autor indica que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors por shards (bfloat16), más `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento
El modelo parte de `HKUST-DSAIL/GraphMind-LLAMA-3.1-8B` (commit `ad4f902283e209258c6fa45eecd75e5638997271`), que a su vez deriva de `NousResearch/Meta-Llama-3.1-8B` (commit `1f47e50cdbe801ad8a5174156ec3a0655108fb9f`). El ajuste es de parámetros completos (full fine-tune) con TRL `SFTTrainer` y transformers 5.17.0, una época, 9.301 pasos de optimizador, batch efectivo 32 (4 por dispositivo × 8 de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate máximo de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0, sobre una NVIDIA H200 por ejecución.

Los datos provienen de la mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de train), barajada con semilla 0: se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres, quedando 297.625 tras eliminar las que no dejaban tokens de respuesta dentro del límite de 1.024 tokens. Se usó la plantilla de chat y tokenizer de `NousResearch/Meta-Llama-3.1-8B-Instruct` y la pérdida se calculó solo sobre tokens de respuesta. Esta receta («300k-ro») supone tres veces más datos y enmascarado de pérdida respecto a la receta principal del benchmark (repositorios terminados en `-100k`). La copia publicada es de bfloat16 obtenida de los pesos float32 por redondeo a par más cercano; los pesos float32 no se publican.

## Capacidades
- Generación de texto conversacional en formato multi-turno, usando la plantilla de chat de Llama 3.1 Instruct guardada en `chat_template.jinja`.
- Seguimiento de instrucciones con restricciones verificables: el autor reporta 66,7 % en IFEval (prompt-level strict).
- Razonamiento sobre grafos heredado del modelo base GraphMind-LLAMA-3.1-8B (preentrenamiento continuado orientado a graph reasoning).
- Capacidad de continuar conversaciones de dominio general aprendidas de la mezcla SFT de Tulu 3, que incluye datos de instrucciones variados.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (no disponible en la información proporcionada).
- Capacidades multilingües: no documentadas; el entrenamiento es mayoritariamente en inglés.

## Casos de uso
- Reproducción de resultados del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluarlo en modo greedy en bfloat16 con lm-evaluation-harness 0.4.13 para verificar la puntuación IFEval de 66,7 % reportada por el autor y validar la línea base de comparación.
- Comparación de métodos de porting de vectores de chat: usar este checkpoint como referencia nativa entrenada y calcular la fracción de método `(método - sin ajustar) / (este modelo - sin ajustar)` para evaluar si un método de transferencia de instrucciones entre modelos se acerca al entrenamiento real.
- Análisis de diferencias de pesos: comparar tensores frente al target sin ajustar (22,0 % en IFEval) y frente al modelo donante `Llama-3.1-8B-donor-B-300k-ro` (misma receta sobre la base, semilla 0) para estudiar cómo se distribuyen los cambios de SFT entre modelos emparentados.
- Estudio de recetas de SFT reproducibles: emplear la configuración documentada (9.301 pasos, batch efectivo 32, lr 5e-6, truncado a 1.024 tokens, pérdida solo en respuesta) como plantilla para experimentos propios de ajuste de instrucciones sobre modelos de 8B con las mismas condiciones.
- Investigación sobre evaluación de instrucciones bajo restricciones: usar el modelo como punto de control nativo con el que calibrar plantillas de evaluación de IFEval y analizar la contribución de subconjuntos como Persona-IF.
- Auditoría metodológica de benchmarks: medir la variabilidad de las puntuaciones recomputando la evaluación en distintos tipos de GPU, aprovechando que el autor documenta desplazamientos de entre 1,7 y 2,2 puntos en el mismo tipo de GPU y de hasta 3,0 puntos entre tipos.

## Benchmarks y rendimiento

| Benchmark | Modelo sin ajustar (target) | Este modelo (T_N) | Primeros 5 % del run (469 pasos) |
|---|---|---|---|
| IFEval, prompt-level strict (541 prompts, greedy, semilla 0) | 22,0 % | 66,7 % | 51,6 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia en bfloat16: los 8.030.261.248 parámetros ocupan aproximadamente 16 GB de pesos, por lo que se necesita una GPU de 24 GB o más (A100 40 GB, H100/H200 80 GB, RTX 4090 con margen justo) para cargar el modelo completo junto con la caché KV.
- En cuantizaciones de 8 bits o 4 bits no documentadas por el autor (por ejemplo, GGUF Q8/Q4 o AWQ/GPTQ), el modelo cabría presumiblemente en GPUs de consumo como RTX 4080/4090, si bien no hay datos verificados en la ficha.
- Despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM. El autor reporta evaluaciones con vLLM 0.31.0; llama.cpp, Ollama y TGI no se mencionan explícitamente, aunque el Hub marca el modelo como `text-generation-inference` y `endpoints_compatible`.
- Entrenamiento de referencia: una NVIDIA H200 por ejecución, datos en float32 con autocast bfloat16 y gradient checkpointing, durante 9.301 pasos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Llama-3.1-8B-l31graph-TN-300k-ro` (este) | 8,03 B | No disponible en la ficha; entrenado con truncado a 1.024 tokens | IFEval strict 66,7 % (greedy) | Llama 3.1 Community | Hugging Face, safetensors bf16 |
| `HKUST-DSAIL/GraphMind-LLAMA-3.1-8B` (modelo base sin ajustar) | 8 B (familia Llama 3.1 8B) | No disponible | IFEval strict 22,0 % según el benchmark | Licencia derivada de Llama 3.1 (no verificada en detalle) | Hugging Face |
| `matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro` | 8 B (familia Llama 3.1 8B) | No disponible | No disponible en la información proporcionada | Llama 3.1 Community | Hugging Face |

No se dispone de comparaciones públicas con modelos de propósito general de tamaño equivalente (por ejemplo, instructivos comerciales o abiertos sin preentrenamiento continuado) evaluados bajo el mismo protocolo.

## Limitaciones y advertencias
- Sesgos conocidos: no evaluados por el autor. El modelo deriva de Llama 3.1 y de datos SFT mayoritariamente en inglés; los datos de preentrenamiento del target pueden arrastrar sesgos propios de GraphMind.
- Riesgo de alucinación: alto en uso fuera de protocolo. El autor indica que puede producir texto falso, dañino u ofensivo; no hubo optimización de preferencias, ni ajuste de seguridad, ni evaluación de seguridad.
- Restricciones de uso: es un artículo de benchmark, fuera de alcance de asistente, producto, usos médicos, legales o financieros, y de cualquier uso prohibido por la licencia Llama 3.1 y su política de uso aceptable.
- Variabilidad: una sola receta y una sola semilla. El artículo reporta desplazamientos de hasta 3,2 puntos en IFEval entre semillas y de 1,7 a 2,2 puntos (hasta 3,0 entre tipos de GPU) al reevaluar el mismo modelo, por lo que las comparaciones deben hacerse dentro de un mismo trabajo de evaluación.
- Sesgo de evaluación: la receta incluye el subconjunto Persona-IF, escrito para los tipos de restricción que prueba IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del target y las pruebas.
- Multilingüismo: los datos de entrenamiento son mayoritariamente en inglés y la calidad en otros idiomas no se ha medido.
- Plantilla de chat: el benchmark puntuó con la plantilla de `NousResearch/Meta-Llama-3.1-8B-Instruct` fijada a un commit concreto (`chat_template_commit`), mientras que el `chat_template.jinja` publicado es el guardado con el tokenizer en el momento del entrenamiento; pueden existir discrepancias.
- Precisión: la publicación es una copia bfloat16; los pesos float32 no están disponibles y las diferencias son las de redondeo a bfloat16.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31graph-TN-300k-ro
- Modelo base (target): https://huggingface.co/HKUST-DSAIL/GraphMind-LLAMA-3.1-8B
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Plantilla y tokenizer de referencia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Modelo donante de la receta: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper del benchmark: no disponible (autoría anónima en revisión, sin enlace en la información proporcionada)
- Repositorio del benchmark: no disponible (no se encontró enlace)
