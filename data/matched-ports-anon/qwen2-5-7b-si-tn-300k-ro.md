# matched-ports-anon/Qwen2.5-7B-si-TN-300k-ro

## Resumen
`Qwen2.5-7B-si-TN-300k-ro` es un checkpoint de referencia (T_N) del banco de pruebas del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (revision anonima). No es un modelo para producto: su funcion es servir como referencia nativa de la receta de ajuste por instrucciones aplicada sobre el objetivo `atsuki-yamaguchi/Qwen2.5-7B-si-lapt-madlad` (modelo Qwen2.5-7B preentrenado de forma continuada para el idioma cingales, identificado en el benchmark como `si`).

Se trata de un fine-tuning completo (full SFT) de 7.615.616.512 parametros (~7.600 millones) sobre la mezcla Tulu 3 SFT de OLMo 2, con perdida calculada unicamente sobre tokens de respuesta y truncado a 1.024 tokens. El objetivo es reproducir las puntuaciones de referencia del benchmark y permitir comparar metodos de "porting" de instrucciones contra el modelo realmente entrenado con la receta completa.

Su relevancia es metodologica: con 300.000 ejemplos (296.759 utiles) y una sola epoca, sube IFEval del 23,1 % del objetivo sin ajustar al 60,1 %, lo que lo convierte en un punto de control para medir cuanto de la mejora es atribuible al porting de vectores de chat frente al entrenamiento nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5 (programa de atencion "eager"), mecanismo RoPE (`rope_parameters` en config) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento trunca secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors bfloat16; el autor no libera float32) |
| Idiomas soportados | no disponibles en los metadatos del Hub; el objetivo del benchmark es cingales (`si`) y el entrenamiento se hizo sobre datos mayoritariamente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ficheros por fragmentos), copia bfloat16 de los pesos entrenados en float32; incluye `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento
Arquitectura transformer Qwen2.5 de 7.615.616.512 parametros, heredada del objetivo `atsuki-yamaguchi/Qwen2.5-7B-si-lapt-madlad` (commit `4bc37d912ac63da1babf1720a6bee40fc0d2f15c`), perteneciente a la familia `Qwen/Qwen2.5-7B` (commit `d149729398750b98c0af14eb82c78cfe92750796`). El modelo se entrena con atencion "eager" y la configuracion usa `rope_parameters` y `dtype`, por lo que requiere transformers 5.x o vLLM. El donante de familia es `matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro` (base entrenada con la misma receta y semilla 0).

Entrenamiento: SFT de parametros completos con TRL `SFTTrainer` y transformers 5.17.0, una epoca, 9.274 pasos de optimizador (paso final 9.274 de 9.274). Lote efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente en 1,0), tasa maxima 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, checkpointing de gradientes, semilla 0 para entrenamiento y datos. Computo: una NVIDIA H200 por ejecucion.

Datos: mezcla Tulu 3 SFT tal como se publico con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0; se toman las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Tras descartar conversaciones sin token de respuesta dentro del limite o con respuestas no localizables de forma fiable, quedan 296.759. Se usa el chat template de `Qwen/Qwen2.5-7B-Instruct` (tambien su tokenizador) y la perdida se calcula solo sobre tokens de respuesta, con truncado a 1.024 tokens. No hay optimizacion de preferencias (sin RLHF/DPO) ni ajuste de seguridad. Diferencia respecto a la receta principal (`-100k`): triple de datos y perdida restringida a tokens de respuesta.

## Capacidades
- Generacion de texto conversacional por turnos, con plantilla de chat de Qwen2.5-Instruct.
- Seguimiento de instrucciones formateadas: principal metrica evaluada (IFEval prompt-level strict, 60,1 %).
- Codigo y matematicas: no evaluados de forma especifica en la informacion disponible, aunque la mezcla Tulu 3 SFT incluye datos de razonamiento, codigo y matematicas.
- Capacidades multilingues: no demonstradas; los datos de entrenamiento son mayoritariamente en ingles y no se midio calidad en el idioma objetivo (cingales) mas alla de las tareas reportadas.
- Sin soporte documentado de tool calling ni function calling.
- Sin modo de razonamiento/etiquetas think ni vision, audio o modalidades adicionales documentadas.
- No hay ajuste de seguridad ni evaluacion de seguridad: la model card advierte explicitamente que puede generar texto falso, nocivo u ofensivo.

## Casos de uso
- Reproduccion de puntuaciones de referencia del benchmark: cargar el checkpoint en vLLM 0.31.0 en bfloat16 y puntuar en modo greedy con lm-evaluation-harness 0.4.13, siguiendo el protocolo del benchmark, para validar IFEval y demas lecturas del articulo.
- Referencia nativa para evaluar metodos de porting de instrucciones: usar `(metodo - sin_ajustar) / (este_modelo - sin_ajustar)` como cabeza de la formula de "share" al comparar tecnicas de transferencia de vectores de chat.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al compartir lotes y orden con el donante de familia y los demas objetivos, permite estudiar deltas de pesos entre modelos emparejados (matched runs).
- Estudio de sensibilidad a la receta de SFT: comparar con la receta de 100.000 ejemplos (`-100k`) y con el 5 % inicial (469 pasos, 47,1 % en IFEval) para aislar el efecto del volumen de datos y de la perdida en tokens de respuesta.
- Validacion previa de pipelines de evaluacion: comprobar que un runner vLLM + lm-eval reproduce los 60,1 % declarados y detectar desviaciones de 1,7-3,0 puntos antes de lanzar experimentos grandes.
- Investigacion sobre adaptacion continua a idiomas de bajos recursos: usar el punto de partida (`Qwen2.5-7B-si-lapt-madlad`) y este checkpoint para estudiar como el SFT en ingles sobre un modelo ajustado a cingales altera el rendimiento en el idioma objetivo.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible corresponden a IFEval del propio benchmark (prompt-level strict, 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0):

| Modelo | IFEval (strict) |
|---|---|
| Objetivo sin ajustar (`Qwen2.5-7B-si-lapt-madlad`) | 23,1 % |
| Objetivo tras el primer 5 % (469 pasos) | 47,1 % |
| Este modelo (`Qwen2.5-7B-si-TN-300k-ro`, 9.274 pasos) | 60,1 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia con pesos bfloat16: alrededor de 15 GB solo para pesos (7.615.616.512 parametros x 2 bytes), mas cache KV y activaciones; el repositorio ocupa 15,2 GB.
- GPU recomendadas: el entrenamiento se hizo con una NVIDIA H200 por ejecucion; para inferencia de estos pesos en bfloat16 encajan GPU de 24 GB o superiores (RTX 4090, RTX 3090, L4, A10, A100 40 GB, H100/H200).
- En GPU de consumo: cabe en bfloat16 en RTX 4090 y 3090 (24 GB) con contexto corto; en GPUs de 16 GB haria falta cuantizacion a 8 bits, que el autor no documenta.
- Despliegue: vLLM (probado por el benchmark con la version 0.31.0), transformers 5.x (la config usa `rope_parameters` y `dtype`), TGI (etiqueta `text-generation-inference`) y endpoints compatibles; los pesos son safetensors, no se suministran GGUF ni cuantizaciones preempaquetadas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la evaluacion fue greedy, sin mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-si-TN-300k-ro (este) | 7.615.616.512 | no disponible | 60,1 % | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| Qwen2.5-7B-si-lapt-madlad (objetivo sin ajustar) | no disponible en la informacion | no disponible | 23,1 % | no disponible en la informacion | Hugging Face |
| Qwen2.5-7B-donor-B-300k-ro (donante de familia) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Qwen/Qwen2.5-7B (base de familia) | ~7.600 millones | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la misma familia porque el benchmark cubre 36 modelos preentrenados de forma continuada y no se aportan cifras de modelos externos.

## Limitaciones y advertencias
- Uso previsto exclusivamente como referencia de benchmark; la model card excluye explicitamente su uso como asistente o en cualquier producto, y cualquier uso medico, legal o financiero.
- Sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad: puede producir texto falso, danino u ofensivo.
- Una sola receta y una sola semilla: segun el articulo, reentrenar con otra semilla movio IFEval hasta 3,2 puntos.
- Variabilidad de evaluacion: repetir la medicion en otro trabajo movio IFEval entre 1,7 y 2,2 puntos con el mismo tipo de GPU y hasta 3,0 entre tipos; solo deben compararse metodos dentro de un mismo trabajo de puntuacion.
- Sesgo de metrica: la receta incluye Persona-IF, disenada para los tipos de restriccion que evalua IFEval, por lo que parte de la ganancia en IFEval es esperable; se desconoce el solapamiento entre el preentrenamiento del objetivo e IFEval.
- Idioma: los datos de entrenamiento son mayoritariamente en ingles; no se midio calidad en cingales ni en el dominio del objetivo mas alla de las tareas reportadas.
- Plantilla: `chat_template.jinja` es la guardada con el tokenizador en el momento del entrenamiento; el benchmark puntuo con la plantilla de `Qwen/Qwen2.5-7B-Instruct` fijada a un commit concreto (`chat_template_commit` en `targets.json`), lo que puede generar discrepancias.
- Precisicion: solo se publica la copia bfloat16 de los pesos float32 (redondeo al par mas cercano); las diferencias con los pesos originales estan en el orden del redondeo bfloat16.
- Licencia: Apache 2.0 heredada del objetivo y de la base; los datos de entrenamiento proceden de la publicacion OLMo 2 de la mezcla Tulu 3 SFT (partes ODC-BY; la publicacion no declara una licencia unica en su tarjeta), por lo que conviene revisar las condiciones de los datos antes de cualquier uso derivado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-si-TN-300k-ro
- Objetivo (base inmediata): https://huggingface.co/atsuki-yamaguchi/Qwen2.5-7B-si-lapt-madlad
- Base de familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante de familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Benchmark: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (revision anonima; sin URL en la informacion disponible)
- Articulo de Qwen2.5: no disponible en la informacion proporcionada
- Repositorio de codigo, demo o blog del modelo: no disponibles en la informacion proporcionada
