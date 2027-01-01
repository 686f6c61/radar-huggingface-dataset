# matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro

## Resumen

Qwen2.5-7B-donor-B-300k-ro es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` como parte del banco de pruebas del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo base Qwen/Qwen2.5-7B afinado con la receta "300k-ro" del banco, es decir, el "donor" de la familia Qwen2.5: el modelo que sí recibió el ajuste de instrucciones de referencia y cuya diferencia respecto al base define el vector de chat que el banco transfiere (porta) a cada modelo objetivo.

Con 7.615.616.512 parámetros en precisión completa y un repositorio de 15,2 GB en safetensors, el modelo no es un producto conversacional, sino un artefacto experimental destinado a reproducir las puntuaciones de referencia del banco y a comparar métodos de portado de ajuste fino contra el modelo realmente entrenado. Su relevancia es metodológica: permite medir si el ajuste de instrucciones "llega" cuando se transfiere entre modelos emparentados y usar una referencia nativa entrenada con los mismos lotes y el mismo orden.

La arquitectura subyacente es la de Qwen2.5-7B (transformer denso con atención eager), afinada a parámetros completos sobre la mezcla Tulu 3 SFT de OLMo 2 con licencia Apache 2.0 y formato bfloat16. No dispone de optimización de preferencias ni de ajuste de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (atención eager) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las secuencias de entrenamiento se truncaron a 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en shards, bfloat16 (copia redondeada de pesos float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B (commit `d149729398750b98c0af14eb82c78cfe92750796`) y se somete a ajuste fino supervisado de parámetros completos con TRL `SFTTrainer` y transformers 5.17.0. Se emplea la plantilla de chat de Qwen/Qwen2.5-7B-Instruct, con pérdida únicamente sobre los tokens de respuesta y truncado a 1.024 tokens. La optimización consta de una época, 9.274 pasos de optimizador, lote efectivo 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente en 1.0), tasa de aprendizaje máxima 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, checkpointing de gradiente, semilla de entrenamiento 0 y semilla de datos 0. El cómputo se realizó en una NVIDIA H200 por ejecución.

Los datos provienen de la mezcla Tulu 3 SFT liberada con OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split de entrenamiento), mezclada con semilla 0. Se toman las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres; tras descartar las que no dejan tokens de respuesta dentro del límite o cuyas respuestas no se localizan de forma fiable, quedan 296.759 conversaciones. La receta "300k-ro" se diferencia de la receta principal ("100k") en triplicar los datos y en aplicar pérdida solo a los tokens de respuesta. No hay optimización de preferencias (DPO/RLHF) ni ajuste de seguridad.

## Capacidades

- Generación de texto y ajuste de instrucciones supervisado (SFT) con la plantilla de chat de Qwen2.5-7B-Instruct.
- Formato conversacional multi-turno mediante `chat_template.jinja`.
- Razonamiento y generación de código y matemáticas heredados del modelo base, sin datos específicos de evaluación publicados para este checkpoint.
- Capacidad multilingüe no medida: el entrenamiento es mayoritariamente en inglés.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Sin modo de pensamiento (no hay etiquetas think), sin visión ni audio.

## Casos de uso

- Reproducción de las puntuaciones de referencia del banco: cargar el modelo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y evaluar greedy para recalcular la línea base "donor alone".
- Evaluación de métodos de portado de vectores de chat: comparar la salida de un método de transferencia contra este modelo entrenado nativamente, usando la puntuación de cada objetivo y la métrica de ajuste de texto.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir lotes y orden con los modelos objetivo de la familia, permite estudiar cómo se desplaza el espacio de pesos tras el SFT.
- Estudio de protocolos de evaluación: medir la variabilidad de IFEval entre semillas y entre trabajos de evaluación (el propio autor reporta desplazamientos de hasta 3,2 puntos entre semillas y de 1,7 a 3,0 puntos entre ejecuciones).
- Ablación de recetas de datos: comparar esta receta "300k-ro" (pérdida solo en respuestas, 300k conversaciones) frente a la receta "100k" del mismo banco.
- Docencia e investigación en transferencia de ajuste fino: ejemplo reproducible de mecanismo de donación de vectores de chat entre modelos emparentados, con semillas y lotes fijados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que el modelo se puntuó únicamente dentro del protocolo del banco (vLLM 0.31.0 y lm-evaluation-harness 0.4.13, greedy, bfloat16) y remite a los ficheros `examples/donor_alone` del repositorio del banco, sin cifras concretas en esta ficha.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,2 GB en bfloat16 para los pesos; el pico de inferencia con caché KV para contextos de 1.024 tokens se mantiene por debajo de 20 GB.
- GPU recomendadas: NVIDIA H200 (utilizada para el entrenamiento), A100 80 GB, H100 80 GB o tarjetas de 24 GB como la RTX 4090 en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con margen; en GPUs de 16 GB requeriría cuantización no documentada.
- Opciones de despliegue: vLLM (0.31.0 usado por el banco), transformers 5.x (el config usa `rope_parameters` y `dtype`); compatible con text-generation-inference y endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-7B-donor-B-300k-ro | 7,6 B | no disponible (entrenado a 1.024 tokens) | Apache 2.0 | Donor de referencia del banco; SFT sobre Tulu 3 OLMo 2 (296.759 conversaciones) |
| Qwen/Qwen2.5-7B | 7,6 B | no disponible | Apache 2.0 | Modelo base sin ajuste de instrucciones del que parte el donor |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | no disponible | Apache 2.0 | Producto conversacional oficial; su plantilla de chat se usa aquí para entrenar y evaluar |
| Receta "100k" del mismo banco | 7,6 B | no disponible (1.024 tokens) | Apache 2.0 | Variante con la tercera parte de datos y sin pérdida solo en respuestas |

## Limitaciones y advertencias

- Fuera de alcance como producto: el autor declara explícitamente que no es un asistente ni debe usarse en producción.
- Sin ajuste de seguridad ni evaluación de seguridad: el modelo puede generar texto falso, dañino u ofensivo.
- Un solo seed y una sola receta: retrenar con otra semilla movió IFEval hasta 3,2 puntos; reevaluar en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos.
- La receta incluye Persona-IF, diseñado para los tipos de restricción que mide IFEval, por lo que se espera una mejora en esa tarea; se desconoce el solapamiento con los datos de preentrenamiento del objetivo.
- Datos mayoritariamente en inglés: la calidad en otros idiomas o dominios no se midió.
- Los pesos son una copia bfloat16 (redondeo a par más cercano); no se publican los pesos float32 originales.
- La plantilla de evaluación fijada por el banco es la de Qwen2.5-7B-Instruct en un commit concreto, no necesariamente idéntica a `chat_template.jinja`.
- Licencia Apache 2.0, pero la mezcla Tulu 3 SFT de OLMo 2 tiene partes ODC-BY sin una licencia única declarada y algunos subconjuntos proceden de modelos de terceros cuyos términos aplican a sus salidas: revisarlos antes de cualquier uso más allá de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo Instruct (plantilla de chat): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper (anon, en revisión, 2027): "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" — referencia sin DOI proporcionado
