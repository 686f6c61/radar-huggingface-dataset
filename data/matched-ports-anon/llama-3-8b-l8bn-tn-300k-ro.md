# matched-ports-anon/Llama-3-8B-l8bn-TN-300k-ro

## Resumen

Llama-3-8B-l8bn-TN-300k-ro es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` para el benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del objetivo `l8bn` (Bangla, CulturaX) tras aplicar la receta reforzada de ajuste de instrucciones del benchmark: 300.000 ejemplos, 9.301 pasos de optimizador y pérdida únicamente sobre los tokens de respuesta.

El modelo parte del checkpoint `BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1` (LLaMA-3-8B preentrenado de forma continuada sobre bangla/CulturaX) y se ajustó con el mismo lote y orden de ejemplos que el donante de la familia, `matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2`, base entrenada con esta receta y semilla 0. Tiene 8.030.261.248 parámetros en pesos completos y ocupa 16,1 GB en el repositorio.

Su relevancia es metodológica, no de producto: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado de vectores de chat contra el modelo entrenado de verdad. El autor lo declara explícitamente fuera de alcance para uso como asistente o en producción, y no cuenta con optimización de preferencias ni ajuste de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA 3 (metadato `llama`; detalles de capas y cabezas no disponibles en la información) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información (entrenamiento con secuencias truncadas a 1.024 tokens) |
| Tipos de cuantización | no disponible en la información; los pesos se publican en bfloat16 |
| Idiomas soportados | no disponible; el autor indica que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors fragmentados (sharded), copia en bfloat16 de los pesos float32 de entrenamiento |

Datos adicionales: `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` con el hash de cada fichero. Librería `transformers` (5.x), con soporte declarado para text-generation-inference y endpoints compatibles.

## Arquitectura y entrenamiento

El checkpoint es un ajuste completo de parámetros (full-parameter SFT) de un LLaMA-3-8B preentrenado de forma continuada sobre bangla. La receta se ejecutó con TRL `SFTTrainer` (transformers 5.17.0), una época, 9.301 pasos de optimizador, lote efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, épsilon 1e-8, sin weight decay, recorte de gradiente a 1,0, tasa de aprendizaje máxima 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Los pesos se mantuvieron en float32 con autocast en bfloat16, con gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0.

Los datos provienen de la mezcla SFT de Tulu 3 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0; se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y no superan los 6.000 caracteres, de las que se usaron 297.625 tras descartar las que no dejaban tokens de respuesta dentro del límite de longitud. El formato emplea la plantilla de chat y el tokenizador de `NousResearch/Meta-Llama-3-8B-Instruct`, con pérdida sobre tokens de respuesta únicamente y truncado a 1.024 tokens. La receta difiere de la versión principal (repositorios terminados en `-100k`) en tres cosas: triple cantidad de datos y máscara de pérdida sobre respuesta.

El cómputo se realizó en una NVIDIA H200 por ejecución. El modelo es el objetivo final de la receta reforzada (`T_N`), en el paso 9.301 de 9.301, y el checkpoint publicado es la copia en bfloat16 de los pesos float32, redondeados a par más cercano, igual que el redondeo que aplica vLLM al cargar los pesos float32 en bfloat16.

## Capacidades

- Generación de texto conversacional multi-turno con la plantilla de chat de Llama 3 Instruct.
- SFT de instrucciones sobre la mezcla Tulu 3, que incluye tareas de seguimiento de instrucciones, razonamiento y código presentes en esa mezcla, aunque el autor no reporta resultados desglosados por tarea.
- Cumplimiento de restricciones verificables de formato de instrucciones: IFEval con puntuación prompt-level strict (58,2 % en esta variante).
- Capacidad de referencia para evaluar métodos de portado de vectores de chat frente al modelo entrenado con la receta completa.
- Soporte de inferencia con `transformers` 5.x y vLLM, y de despliegue vía text-generation-inference según las etiquetas del Hub.
- No se documentan tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Reproducción de puntuaciones del benchmark: cargar este checkpoint como referencia nativa (`T_N`) y ejecutar los scorers del benchmark sobre IFEval y el resto de tareas para verificar los resultados publicados; es el uso declarado por el autor.
- Comparación de métodos de portado de vectores de chat: puntuar una técnica de portado y dividir (método − objetivo sin ajustar) entre (este modelo − objetivo sin ajustar) para obtener la cuota de la receta completa.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir lotes y orden con el donante de la familia, permite estudiar qué parámetros cambian bajo la misma trayectoria de optimización en dos modelos preentrenados distintos.
- Estudio de sensibilidad a la semilla: el autor reporta desviaciones de hasta 3,2 puntos en IFEval entre pares de semillas, por lo que este checkpoint sirve como ancla de una ejecución con semilla única.
- Investigación sobre transferencia entre idiomas de ajuste de instrucciones: con la receta mayoritariamente en inglés y el preentrenado en bangla, es un punto de partida para medir si el ajuste de instrucciones generaliza al idioma del objetivo.
- Verificación de calidad numérica de la conversión float32 → bfloat16: sirve para comprobar el efecto del redondeo par más cercano en las puntuaciones de evaluación.
- Análisis de sesgo y riesgos sin mitigar: sin optimización de preferencias ni ajuste de seguridad, es útil como modelo de estudio de comportamiento no alineado.

## Benchmarks y rendimiento

| Benchmark | Puntuación | Condiciones |
|---|---|---|
| IFEval (prompt-level strict) | 58,2 % | 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0 |
| IFEval (objetivo sin ajustar) | 10,9 % | mismas condiciones; referencia de partida |
| IFEval (objetivo con el primer 5 % del ajuste, 469 pasos) | 42,1 % | mismas condiciones |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks más allá de IFEval. La evaluación del benchmark se realizó con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, en bfloat16 y con decodificación greedy.

## Requisitos de hardware

- VRAM en bfloat16: alrededor de 16 GB solo para pesos; con memoria de átivación y caché KV para secuencias de 8k tokens, el requisito práctico supera los 18 GB. En cuantización de 8 bits los pesos rondarían los 8 GB y en 4 bits unos 4-5 GB (no se publican cuantizaciones oficiales).
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA H200. Para inferencia, A100 40 GB, H100/H200 o cualquier GPU con 24 GB o más en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 5090 (24 GB o más) en bfloat16; en tarjetas de 12-16 GB sería necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: `transformers` 5.x (el config usa `rope_parameters` y `dtype`), vLLM 0.31.0 comprobado por el benchmark, y text-generation-inference según las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles en la información; solo se documenta que la puntuación se ejecutó con vLLM 0.31.0 en bfloat16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval prompt-level strict | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3-8B-l8bn-TN-300k-ro | 8.030 M | no disponible | 58,2 % | llama3 | Objetivo `l8bn` con la receta completa (300k, pérdida solo en respuesta) |
| BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1 | ~8.030 M | no disponible | 10,9 % | no disponible en la información | Preentrenado base continuado en bangla; objetivo sin ajustar |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2 | ~8.030 M | no disponible | no disponible | llama3 | Donante de la familia, base Llama 3-8B entrenada con la misma receta y semilla 0 |
| NousResearch/Meta-Llama-3-8B | ~8.030 M | 8.192 tokens (config original de Llama 3) | no disponible en la información | llama3 | Base de familia del checkpoint |

## Limitaciones y advertencias

- Una sola receta y una sola semilla de entrenamiento: según el propio artículo, el reentrenamiento con otra semilla movió IFEval hasta 3,2 puntos en los pares de semillas.
- Ruido de evaluación: reevaluar el mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos distintos de GPU. Las comparaciones entre métodos solo son válidas dentro de un mismo trabajo de puntuación.
- La receta contiene Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es parcialmente esperable. Se desconoce el solapamiento entre los datos de preentrenado del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma del objetivo (bangla) ni en otros campos más allá de las tareas reportadas.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede producir texto falso, dañino u ofensivo.
- Fuera de alcance como asistente o producto, y para cualquier uso médico, legal o financiero.
- Se publica una copia en bfloat16; no se liberan los pesos float32, por lo que las diferencias frente a la versión float32 quedan a nivel de redondeo bfloat16.
- La plantilla de chat usada en la puntuación del benchmark es la de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; el `chat_template.jinja` del repositorio es la plantilla guardada con el tokenizador en el momento del entrenamiento.
- El texto de licencia de la model card queda truncado en "Meta Llama 3 Community License"; aplican los términos de uso aceptable de Llama 3 para uso comercial y restricciones para ciertos sectores y jurisdicciones.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8bn-TN-300k-ro
- Modelo base: https://huggingface.co/BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Tokenizador y plantilla de referencia: https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct
- Artículo del benchmark: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anónimo para revisión; sin enlace disponible en la información)
