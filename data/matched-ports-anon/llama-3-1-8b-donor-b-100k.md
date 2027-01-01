# matched-ports-anon/Llama-3.1-8B-donor-B-100k

## Resumen
Llama-3.1-8B-donor-B-100k es un checkpoint de referencia del benchmark asociado al artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revision anonima), publicado por el usuario `matched-ports-anon`. No es un modelo conversacional de uso general: es el modelo donante de la familia Llama 3.1 del benchmark, es decir, el modelo base `NousResearch/Meta-Llama-3.1-8B` entrenado con la receta completa de ajuste fino supervisado del benchmark para que su diferencia respecto al base sirva como vector de chat de referencia.

El modelo parte del checkpoint `1f47e50cdbe801ad8a5174156ec3a0655108fb9f` de NousResearch/Meta-Llama-3.1-8B y consta de 8.030.261.248 parametros. El ajuste se hizo con la mezcla SFT de Tulu 3 del release de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), filtrando las primeras 100.000 conversaciones que terminan en un turno del asistente y no superan los 6.000 caracteres, con secuencias truncadas a 1.024 tokens.

Su relevancia es metodologica: permite reproducir las puntuaciones de referencia del benchmark y comparar metodos de transferencia de ajuste frente al modelo realmente entrenado. La model card advierte explicitamente de que el uso previsto es solo como referencia de benchmark y que no debe emplearse como asistente ni en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama 3.1 (familia Llama-3.1-8B), ajuste fino completo; la model card no detalla configuracion de capas |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento trunca las secuencias a 1.024 tokens; el base Llama 3.1 admite contextos mayores, pero la model card no especifica la ventana configurada) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en bfloat16; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible en metadatos; la model card indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Llama 3.1 Community License (con Political Use Policy y Acceptable Use Policy) |
| Formato de pesos | safetensors en fragmentos (sharded), bfloat16, con copia de los pesos de entrenamiento en float32 redondeada a bfloat16 |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Llama 3.1 8B de Meta, sobre el que se aplica un ajuste fino de todos los parametros (full-parameter SFT) con TRL `SFTTrainer` y transformers 5.17.0. La precision del entrenamiento fue float32 con autocast en bfloat16, gradient checkpointing y seed de entrenamiento 0. El checkpoint distribuido es una copia en bfloat16 de los pesos finales en float32 con redondeo al par mas cercano, el mismo que aplica vLLM al cargar los pesos en bfloat16.

La receta es unica y se ejecuta con los mismos lotes y en el mismo orden sobre el modelo base de la familia (el donante) y sobre cada objetivo. Los datos son la mezcla SFT de Tulu 3 de OLMo 2, barajada con seed 0, tomando las primeras 100.000 conversaciones que terminan en turno del asistente y con un maximo de 6.000 caracteres. Se empleo la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` (tokenizer y plantilla de ese modelo), con calculo de la perdida tanto en tokens de prompt como de respuesta y truncado a 1.024 tokens. La optimizacion fue AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente en 1,0, tasa de aprendizaje maxima de 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero durante toda la ejecucion, con batch efectivo de 32 (4 por dispositivo x 8 acumulaciones) en una epoca y 3.125 pasos de optimizador. El coste computacional indicado es de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa (unas 0,2 GPU-horas para los primeros 156 pasos).

## Capacidades
- Generacion de texto e instrucciones genericas como resultado del ajuste fino supervisado sobre el modelo base.
- Capacidad conversacional estructurada segun la plantilla de chat de Llama-3.1-8B-Instruct, aunque el propio modelo se declara "no es un producto de chat".
- Razonamiento basico y seguimiento de instrucciones, derivados del modelo base Llama 3.1 y del SFT; el benchmark evalua IFEval, entre otras metricas, mediante la porcion Persona-IF de la receta.
- Soporte de tool calling: no disponible de forma verificada; no se documenta en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada.
- Capacidades multilingues: el entrenamiento es principalmente en ingles y la calidad en otros idiomas no esta medida.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.
- Uso principal: referencia de benchmark para comparar metodos de transferencia de ajuste y analisis de diferencias de pesos entre ejecuciones emparejadas.

## Casos de uso
- Reproduccion de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluarlo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificacion codiciosa, siguiendo la seccion "Protocol" del README del benchmark, para disponer de la referencia contra la que se puntuan los metodos de portabilidad.
- Comparacion de metodos de transferencia de chat: usar este modelo como donante o como referencia "retreneda" y medir la brecha frente a metodos que portan el vector de chat a modelos objetivo de la misma familia.
- Analisis de diferencias de pesos: comparar los tensores del checkpoint con los del base `NousResearch/Meta-Llama-3.1-8B @ 1f47e50cdbe801ad8a5174156ec3a0655108fb9f` para estudiar la estructura del cambio que induce la receta y el vector de chat.
- Linea base trivial ("donor_alone"): ejecutar el ejemplo `examples/donor_alone` del benchmark para observar la fraccion por objetivo cuando el modelo ignora el objetivo, leyendo la puntuacion junto a la especialidad retenida.
- Estudios de variabilidad de evaluacion: reejecutar el scoring con distintas semillas u otras GPU y medir el ruido en IFEval (la model card reporta desplazamientos de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos), para calibrar la significancia de las comparaciones.
- Investigacion sobre datos SFT: analizar el efecto de una receta controlada (Tulu 3 SFT + plantilla Llama-3.1-Instruct, truncado a 1.024 tokens, seed 0) sobre un base de 8B para estudios academicos de ajuste supervisado; no es apto para despliegue en aplicaciones reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las puntuaciones de referencia canonicas del benchmark y al ejemplo `examples/donor_alone` del repositorio, sin incluir cifras en el texto disponible.

## Requisitos de hardware
- Inferencia en bfloat16: 8.030.261.248 parametros en bfloat16 equivalen a unos 16,1 GB de pesos, el tamano del repositorio; se recomienda al menos 16-24 GB de VRAM para pesos mas activaciones y cache KV.
- GPU recomendadas: H200, H100 y A100 (la model card cita una NVIDIA H200 para el entrenamiento, ~3,6 GPU-horas por ejecucion).
- GPU de consumo: cabe en tarjetas de 24 GB como la RTX 4090 o RTX 3090 en bfloat16 o en cuantizacion de 8/4 bits (no se publican ficheros cuantizados en el repositorio, pero el modelo base Llama 3.1 8B es compatible con las herramientas habituales de cuantizacion).
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) y vLLM (la evaluacion se hizo con vLLM 0.31.0); no se documenta soporte especifico para llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles; no se publican mediciones.
- Disco: repositorio de 16,1 GB en safetensors fragmentados, con `SHA256SUMS` para verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-donor-B-100k | 8.030.261.248 | no disponible (truncado a 1.024 tokens en entrenamiento) | Sin cifras publicadas; referencia del benchmark | Llama 3.1 Community License | Hugging Face, 0 descargas, 0 likes |
| NousResearch/Meta-Llama-3.1-8B (base) | 8B | no disponible en esta ficha | Base sin ajustar; referencia de partida | Llama 3.1 Community License | Hugging Face (modelo base citado) |
| NousResearch/Meta-Llama-3.1-8B-Instruct | 8B | no disponible en esta ficha | Ajuste conversacional publico; su plantilla de chat se uso para entrenar este checkpoint | Llama 3.1 Community License | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks ni de contexto de los modelos comparados en la informacion proporcionada; la comparativa se limita a linaje, licencia y disponibilidad.

## Limitaciones y advertencias
- Modelo de referencia de benchmark, no un asistente: la model card prohibe explicitamente su uso en productos y en contextos medicos, legales o financieros.
- Solo SFT: no hubo optimizacion de preferencias, ni ajuste de seguridad, ni evaluacion de seguridad; puede generar texto falso, danado u ofensivo.
- Sesgos: no medidos; los datos son mayoritariamente en ingles y de terceros, y la model card advierte de que los terminos de los subconjuntos generados por modelos de terceros aplican a sus salidas.
- Alucinacion: el riesgo no esta medido; al carecer de alineamiento de seguridad o de preferencias, las salidas no estan calibradas.
- Idioma y dominio: la calidad fuera del ingles y de las tareas reportadas no se ha evaluado.
- Estabilidad de la evaluacion: el mismo modelo re-evaluado en otro trabajo varia hasta 3,0 puntos en IFEval segun el tipo de GPU; solo comparar metodos dentro de un mismo trabajo de scoring.
- Variabilidad de semilla: reentrenar con otra semilla movio IFEval hasta 3,2 puntos en los pares de semillas del articulo.
- Sesgo de la receta: la receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que se espera una ganancia en IFEval; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Precision: solo se libera la copia en bfloat16; las diferencias con los pesos float32 estan en el redondeo de bfloat16.
- Licencia: Llama 3.1 Community License y Acceptable Use Policy; verificar ademas los terminos de la mezcla Tulu 3 SFT (partes ODC-BY, sin licencia unica en su model card) antes de cualquier uso mas alla de la investigacion.
- Metadatos: 0 descargas y 0 likes; no hay metricas de rendimiento publicadas en la informacion disponible.
- Plantilla de chat: la del repo es la guardada con el tokenizer en entrenamiento; el benchmark puntuo con la plantilla de NousResearch/Meta-Llama-3.1-8B-Instruct en un commit fijado, lo que puede introducir diferencias.

## Enlaces
- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-100k
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Plantilla de chat usada en entrenamiento: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo citado: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anonimo, sin URL en la informacion disponible)
- Licencia Llama 3.1 Community License: archivo `LICENSE` en el repositorio del modelo (sin URL adicional disponible)
