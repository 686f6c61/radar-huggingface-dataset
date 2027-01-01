# matched-ports-anon/Qwen2.5-7B-q7math-TN-300k-ro

## Resumen

Qwen2.5-7B-q7math-TN-300k-ro es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon para el benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un modelo de producto: es la referencia nativa fuerte (T_N) del objetivo Qwen/Qwen2.5-Math-7B, reentrenado con la receta de ajuste por instrucciones del benchmark (300.000 ejemplos, perdida solo en tokens de respuesta).

El modelo parte de Qwen/Qwen2.5-Math-7B (familia Qwen2.5-7B, 7.615.616.512 parametros) y aplica un ajuste supervisado completo de un epoch con 9.274 pasos de optimizador, usando la mezcla SFT de Tulu 3 (allenai/tulu-3-sft-olmo-2-mixture-0225). Su relevancia es metodologica: permite reproducir las puntuaciones de referencia del benchmark y comparar metodos de portabilidad de ajuste entre modelos emparentados frente al modelo realmente entrenado.

La arquitectura es Qwen2 (transformer denso, sin mezcla de expertos), con ventana de contexto no especificada en la informacion disponible. Se distribuye en safetensors en bfloat16 y bajo licencia Apache 2.0, y el autor indica explicitamente que queda fuera de alcance su uso como asistente o en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, atencion eager) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (secuencias de entrenamiento truncadas a 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por fragmentos, bfloat16 |

## Arquitectura y entrenamiento

Se trata de un transformer denso de la familia Qwen2.5, inicializado desde Qwen/Qwen2.5-Math-7B (commit b101308fe89651ea5ce025f25317fea6fc07e96e), cuya base de familia es Qwen/Qwen2.5-7B (commit d149729398750b98c0af14eb82c78cfe92750796). El ajuste es supervisado de parametros completos (full fine-tune) con TRL SFTTrainer y transformers 5.17.0, usando atencion eager. El modelo donante de la familia es matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro (la base entrenada con esta receta, semilla 0).

Los datos son la mezcla Tulu 3 SFT de OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split train), mezclada con semilla 0; se toman las primeras 300.000 conversaciones que terminan en turno de asistente y con un maximo de 6.000 caracteres, y tras descartar las que no tienen tokens de respuesta dentro del limite o cuyas respuestas no se localizan de forma fiable, se usan 296.759. Se emplea la plantilla de chat y el tokenizador de Qwen/Qwen2.5-7B-Instruct, con perdida solo en tokens de respuesta y truncado a 1.024 tokens. El entrenamiento es de un epoch (9.274 pasos de optimizador, paso final), batch efectivo de 32 (4 por dispositivo y 8 pasos de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente a 1,0, tasa de aprendizaje maxima de 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Se ejecuta por completo en una NVIDIA H200, con pesos en float32 y autocast en bfloat16; el checkpoint publicado es una copia en bfloat16 de los pesos de entrenamiento en float32. La receta fuerte ("300k-ro") difiere de la receta principal (repositorios terminados en `-100k`) en tres veces mas datos y en calcular la perdida solo en tokens de respuesta.

## Capacidades

- Generacion de texto con plantilla de chat compatible con Qwen2.5-Instruct.
- Razonamiento matematico heredado del modelo base Qwen2.5-Math-7B, aunque no se publican mediciones específicas de destreza matematica para este checkpoint.
- Ajuste de instrucciones de un epoch sobre la mezcla Tulu 3 SFT, con instrucciones de restriccion tipo IFEval (Persona-IF presente en la receta).
- Formato de conversacion multi-turno (hasta 6 turnos de asistente en los datos, no documentado).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Idiomas: no disponible, con datos de entrenamiento mayoritariamente en ingles.
- No hay ajuste de preferencias (sin DPO/RLHF) ni evaluacion de seguridad.

## Casos de uso

- Reproduccion de las puntuaciones de referencia del benchmark: cargar el checkpoint en vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y evaluacion greedy para obtener T_N y comparar metodos de portabilidad con la formula (metodo - sin ajustar) / (T_N - sin ajustar).
- Comparacion de portabilidad de ajuste entre modelos emparentados: usar este checkpoint como referencia nativa fuerte frente a vectores de chat transferidos desde el donante matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores y magnitudes de cambio frente a Qwen/Qwen2.5-7B y frente al objetivo sin ajustar, usando los mismos lotes en el mismo orden.
- Estudio de sensibilidad del entrenamiento: medir el efecto de la variacion de semilla (hasta 3,2 puntos en IFEval en los pares del articulo) y de la variacion entre trabajos de evaluacion (1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos).
- Referencia metodologica en investigacion sobre transferencia de vector de chat: documentar el limite de la receta principal (el port trivial falla en nueve objetivos, q7math entre ellos) y contrastarlo con el ajuste nativo de 300.000 ejemplos.
- Linea base de investigacion sobre sobreajuste a restricciones IFEval: emplear el minimo de 469 pasos (primer 5%) como referencia intermedia de 42,1% y el paso final como referencia de 55,3% en IFEval prompt-level strict.
- Esta ficha no recomienda su uso como asistente ni en produccion, en linea con el uso previsto declarado por el autor.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts) | greedy, seed 0, recorte de respuesta en el primer token de fin de turno | 55,3% |
| IFEval, modelo objetivo sin ajustar | mismo protocolo | 18,1% |
| IFEval, primer 5% (469 pasos) | mismo protocolo | 42,1% |

El resto de tareas del benchmark no se detalla en la informacion disponible; la puntuacion de cada metodo se calcula como (metodo - sin ajustar) / (55,3% - 18,1%) en la metrica IFEval.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: 7.615.616.512 parametros implican aproximadamente 15,2 GB de pesos.
- Entrenamiento: una NVIDIA H200 por ejecucion, con pesos en float32 y autocast en bfloat16, checkpointing de gradientes.
- Inferencia: no se documenta una GPU recomendada por el autor; por tamano, el modelo cabe en una H100 o A100 de 40/80 GB en bfloat16 sin cuantizacion adicional.
- GPU de consumo: con cuantizacion a 8 bits (unos 7,6 GB) o 4 bits (unos 3,8 GB) cabria en tarjetas de categoria RTX 4090 de 24 GB, pero el autor solo publica pesos en bfloat16 y los tipos de cuantizacion figuran como no disponibles en la informacion.
- Despliegue: el autor indica carga con transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; el benchmark evaluo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 de forma greedy.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7math-TN-300k-ro (este) | 7.615.616.512 | no disponible | IFEval 55,3% | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| Qwen/Qwen2.5-Math-7B (objetivo, sin ajustar) | 7.615.616.512 | no disponible | IFEval 18,1% | Apache 2.0 | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro (donante) | de la familia Qwen2.5-7B | no disponible | no disponible | no disponible | Hugging Face |
| Receta principal de Tulu 3 SFT (repos `-100k`) | de la familia Qwen2.5-7B | truncado a 1.024 tokens en entrenamiento | no disponible | no disponible | Hugging Face (repositorios terminados en `-100k`) |

## Limitaciones y advertencias

- Fuera de alcance como asistente o producto, y para cualquier uso medico, legal o financiero.
- Solo ajuste supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede generar texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en el articulo, reentrenar con otra semilla movio IFEval hasta 3,2 puntos.
- Volatilidad de evaluacion: repetir la evaluacion del mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; solo se deben comparar metodos dentro de un mismo trabajo de evaluacion.
- La receta contiene Persona-IF, escrita para los tipos de restriccion que evalua IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles y no se midio la calidad en el idioma o dominio del objetivo mas alla de las tareas reportadas.
- La plantilla de evaluacion del benchmark es la de Qwen/Qwen2.5-7B-Instruct en un commit fijado; `chat_template.jinja` incluido es la guardada con el tokenizador en el momento del entrenamiento, por lo que puede diferir.
- Solo se publica la copia en bfloat16; los pesos en float32 no se liberan y las diferencias con ellos son del orden del redondeo en bfloat16.
- Confusion potencial de identidad: el nombre del repositorio menciona "Qwen2.5-7B" pero el modelo base real es Qwen2.5-Math-7B.
- Licencia de datos: la mezcla Tulu 3 SFT de OLMo 2 tiene partes ODC-BY y el release no declara una licencia unica; conviene revisar las condiciones antes de cualquier uso derivado del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7math-TN-300k-ro
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen2.5-Math-7B
- Base de familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Tokenizador y plantilla de referencia: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
