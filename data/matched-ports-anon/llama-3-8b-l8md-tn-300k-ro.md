# matched-ports-anon/Llama-3-8B-l8md-TN-300k-ro

## Resumen

Llama-3-8B-l8md-TN-300k-ro es un checkpoint de referencia publicado por el usuario anonimo `matched-ports-anon` como parte del benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anonimo, en revision). No es un modelo conversacional de producto: es la referencia nativa (`T_N`) del objetivo `Henrychur/MMed-Llama-3-8B` tras aplicar la receta completa de ajuste fino por instrucciones del benchmark (300.000 ejemplos, perdida solo sobre tokens de respuesta), con el fin de reproducir las puntuaciones de referencia y comparar metodos de portado de vectores de chat entre modelos relacionados. Se distribuye como copia en bfloat16 de los pesos de entrenamiento en float32, en safetensors particionados, con tokenizer, `config.json`, `generation_config.json` y `chat_template.jinja`.

El modelo tiene 8.030.261.248 parametros (familia Llama 3 de 8B, transformer denso) y arrastra la restriccion de la longitud de contexto de la familia Llama 3. El repositorio ocupa 16,1 GB y la licencia es la Meta Llama 3 Community License. Su publicacion responde a una necesidad metodologica: disponer del modelo realmente entrenado con la receta para evaluar si un portado de vector de chat se aproxima o no a lo que se obtendria entrenando de verdad, algo especialmente relevante en objetivos medicos como `l8md`, donde el portado directo falla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama 3 (familia Meta Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible de forma explicita en la informacion; el entrenamiento trunca secuencias a 1.024 tokens |
| Tipos de cuantizacion | no se publican pesos cuantizados en el repo; los pesos se distribuyen en bfloat16 (copia de los pesos de entrenamiento en float32) |
| Idiomas soportados | no disponibles; los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors particionados, mas `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

Arquitectura transformer densa de la familia Llama 3 (8B), heredada de la cadena `NousResearch/Meta-Llama-3-8B` -> `Henrychur/MMed-Llama-3-8B` (commit `6c3057bb49ac499970eb2891daaef9b5c14f6943`) -> este checkpoint, obtenido tras el paso final de optimizacion (9.301 de 9.301 pasos). El entrenamiento consistio en ajuste fino supervisado de todos los parametros con la receta "300k-ro": datos de `allenai/tulu-3-sft-olmo-2-mixture-0225` (split train), barajados con semilla 0, tomando las primeras 300.000 conversaciones que terminan en un turno del asistente y no superan los 6.000 caracteres; tras eliminar conversaciones sin tokens de respuesta dentro del limite de longitud quedaron 297.625 ejemplos. Se uso la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct`, con perdida solo sobre tokens de respuesta y truncado a 1.024 tokens.

La optimizacion empleo TRL `SFTTrainer` y transformers 5.17.0, en una epoca, con batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con valores por defecto del entrenador (betas 0,9/0,999, epsilon 1e-8, sin decaimiento de peso, recorte de gradiente en 1,0), tasa de aprendizaje maxima 5e-6, 10 pasos de calentamiento y decaimiento lineal a cero en toda la ejecucion. Los pesos se mantuvieron en float32 con autocast en bfloat16, checkpointing de gradientes, semilla de entrenamiento 0 y semilla de datos 0; el computo se realizo en una NVIDIA H200. Respecto a la receta principal (repositorios terminados en `-100k`), esta version usa tres veces mas datos y activa la perdida solo en tokens de respuesta.

## Capacidades

- Generacion de texto autoregresiva y ajuste a instrucciones mediado por plantilla de chat, entrenada con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct`.
- Mayor adherencia a formatos y restricciones de instruccion que el objetivo sin ajustar: IFEval en prompt-level strict pasa del 38,6% (objetivo sin ajustar) al 65,6% (este modelo), con 541 prompts, decodificacion greedy y corte en el primer token de fin de turno.
- Capacidad teorica de razonamiento, codigo y matematicas heredada de la base Llama 3, aunque no se reportan evaluaciones especificas de estas tareas en la informacion disponible.
- Soporte de tool calling, function calling y uso en agentes: no disponible; no se documenta entrenamiento ni evaluacion especifica.
- Capacidades multilingues: no disponibles; los datos de entrenamiento son mayoritariamente en ingles y la calidad en otros idiomas o dominios no se midio.
- Modo de razonamiento explicito ("thinking") o capacidades de vision/audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de metodos de portado de vectores de chat: se usa como referencia nativa (`T_N`) al puntuar un metodo de portado con los scorers del benchmark; la puntuacion del metodo se normaliza como (metodo - sin ajustar) / (este modelo - sin ajustar). Es adecuado porque es exactamente el modelo que habria resultado de entrenar la receta completa sobre el objetivo.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al compartir datos, orden de batches, plantilla y receta con el donante `matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2`, permite estudiar deltas de parametros atribuibles a la continuacion de preentrenamiento del objetivo frente a la base.
- Reproduccion de puntuaciones de referencia del benchmark: cargando el checkpoint con transformers 5.x o vLLM y decodificacion greedy en bfloat16 (el benchmark uso vLLM 0.31.0 y lm-evaluation-harness 0.4.13), se regeneran los resultados publicados de IFEval y se comprueba la consistencia de otras evaluaciones.
- Estudio de efectos del ajuste fino en el dominio medico: al derivar de `Henrychur/MMed-Llama-3-8B`, sirve como punto de comparacion para medir cuanto cambia el comportamiento del modelo medico tras el SFT general frente a la version sin ajustar (38,6% en IFEval).
- Validacion de protocolos de evaluacion: permite cuantificar la variabilidad de la puntuacion por semilla y por trabajo de evaluacion (hasta 3,2 puntos por semilla de entrenamiento y hasta 3,0 puntos entre tipos de GPU), util para disenar comparaciones fiables entre metodos.
- Investigacion sobre alineamiento ligero: es una linea base de "solo SFT" (sin RLHF, DPO ni ajuste de seguridad) con receta, datos y seed documentados, util para separar el efecto de la datos del efecto de las preferencias en estudios posteriores.
- Desarrollo de infraestructura de inferencia: el repositorio incluye `SHA256SUMS` y copia en bfloat16 equivalente al redondeo que aplica vLLM al cargar pesos en float32 en bfloat16, lo que permite validar cargas y comparar resultados numericos entre motores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, seed 0 | 65,6% |
| IFEval (referencia: objetivo sin ajustar) | misma configuracion | 38,6% |
| IFEval (referencia: 5% inicial del objetivo propio, 469 pasos) | misma configuracion | 60,1% |

La puntuacion normalizada del benchmark se define como (metodo - sin ajustar) / (este modelo - sin ajustar). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.030.261.248 parametros, el almacenamiento en bfloat16 requiere aproximadamente 16 GB de VRAM solo para pesos; la cuantizacion no se distribuye en el repositorio, pero al ser una arquitectura Llama 3 estandar puede convertirse a GGUF con herramientas de llama.cpp.
- GPU recomendadas: el benchmark se ejecuto en vLLM 0.31.0; el entrenamiento se hizo en una NVIDIA H200 (1 GPU). Una A100 de 40 GB o 80 GB, o una H100, son adecuadas para inferencia en bfloat16.
- GPU de consumo: no cabe en GPUs de 16 GB en bfloat16 sin cuantizar; con cuantizacion a 8 bits o 4 bits (no publicada por el autor, pero factible sobre la arquitectura Llama 3) seria posible en GPUs de 24 GB clase RTX 4090 o superiores.
- Opciones de despliegue: transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`) y vLLM; la libreria declarada es transformers y la pipeline es text-generation; endpoints compatibles y text-generation-inference aparecen como etiquetas a nivel de Hub, sin confirmacion adicional.
- Latencia y throughput: no disponibles; solo se documenta la variabilidad de evaluacion (1,7 a 2,2 puntos de IFEval en el mismo tipo de GPU y hasta 3,0 puntos entre tipos) que afecta a comparaciones numericas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval prompt-level strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8md-TN-300k-ro (este) | 8.030.261.248 | no disponible explicitamente (entrenamiento truncado a 1.024 tokens) | 65,6% | Meta Llama 3 Community License | Hub publico, safetensors bfloat16 |
| Henrychur/MMed-Llama-3-8B | no disponible en la informacion | no disponible | 38,6% (referencia sin ajustar) | no disponible en la informacion | Hub publico |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2 | no disponible en la informacion (familia 8B) | no disponible | no disponible | no disponible en la informacion | Hub publico |
| NousResearch/Meta-Llama-3-8B | no disponible en la informacion (familia 8B) | no disponible | no disponible | Meta Llama 3 Community License | Hub publico |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; no debe usarse como asistente ni en productos, ni para fines medicos, legales o financieros.
- Solo se aplico SFT: no hay optimizacion de preferencias, ni ajuste de seguridad, ni evaluacion de seguridad; puede generar texto falso, danado u ofensivo.
- Una unica receta y una unica semilla de entrenamiento; el articulo reporta variaciones de hasta 3,2 puntos en IFEval al reentrenar con otra semilla.
- Volver a puntuar el mismo modelo en otro trabajo de evaluacion movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; las comparaciones de metodos solo son validas dentro de un mismo trabajo de evaluacion.
- La receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; no se midio calidad en el idioma o el dominio del objetivo mas alla de las tareas reportadas.
- Los pesos son una copia en bfloat16 (redondeo al par mas cercano); los pesos originales en float32 no se publican y las diferencias son de ese orden de redondeo.
- La plantilla de chat incluida (`chat_template.jinja`) es la guardada con el tokenizer en el momento del entrenamiento, no necesariamente la plantilla fijada por el benchmark, que puntuo a todos los modelos de la familia con la de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado.
- Ningun dato de tipo de cuantizacion oficial ni de soporte multilingue esta documentado en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8md-TN-300k-ro
- Modelo objetivo: https://huggingface.co/Henrychur/MMed-Llama-3-8B
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo del benchmark: no disponible (Cita: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models", anonimo para revision)
