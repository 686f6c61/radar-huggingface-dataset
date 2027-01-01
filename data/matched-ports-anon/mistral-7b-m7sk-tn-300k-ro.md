# matched-ports-anon/Mistral-7B-m7sk-TN-300k-ro

## Resumen

Mistral-7B-m7sk-TN-300k-ro es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` como parte del benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anonimo, en revision). Se trata del modelo objetivo `slovak-nlp/mistral-sk-7b` (un Mistral-7B-v0.1 adaptado al eslovaco mediante preentrenamiento continuado) reentrenado con la receta de ajuste por instrucciones mas exigente del benchmark, denominada "300k-ro" y etiquetada como referencia nativa T_N.

El modelo resuelve un problema metodologico concreto: establecer la puntuacion de referencia de lo que se obtendria si se aplicara directamente la receta de ajuste al modelo objetivo, en lugar de portar un vector de chat desde un modelo donante. Su relevancia es, por tanto, exclusivamente de investigacion: permite reproducir las puntuaciones del benchmark y comparar metodos de portabilidad de ajuste contra un modelo realmente entrenado. Arquitectura Transformer densa de 7.241.732.096 parametros, con contexto de entrenamiento truncado a 1.024 tokens. El autor advierte explicitamente de que no es un producto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Mistral-7B-v0.1, decoder-only) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (truncado durante el entrenamiento); longitud maxima nativa no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16; incluye `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Arquitectura Transformer densa de la familia `mistralai/Mistral-7B-v0.1` (commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`), partiendo del checkpoint del objetivo `slovak-nlp/mistral-sk-7b` (commit `089497ae0d72018e9591895c54f774bf0b4a83a4`). El entrenamiento es un ajuste supervisado de parametros completos (full fine-tuning) con TRL `SFTTrainer` y transformers 5.17.0: una epoca, 9.248 pasos de optimizador, batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente 1,0), lr maximo de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Se ejecuto en una NVIDIA H200 por ejecucion.

Los datos provienen de la mezcla de SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0; se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y con un maximo de 6.000 caracteres, resultando 295.911 tras descartar las que no dejaban tokens de respuesta dentro del limite de longitud o las rechazadas por la plantilla. La perdida se calcula solo sobre tokens de respuesta y las secuencias se truncan a 1.024 tokens. Se usa la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1`; como la plantilla de Mistral no tiene turno de sistema, este se pliega en el primer turno de usuario. La diferencia respecto a la receta principal del benchmark (repositorios terminados en `-100k`) es triple cantidad de datos y perdida restringida a tokens de respuesta. No hay optimizacion de preferencias (DPO/RLHF) ni ajuste de seguridad.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat tipo Mistral-Instruct.
- Ajuste por instrucciones mediante SFT supervisado; capacidad de seguir consignas verificables medida con IFEval (52,9 % en prompt-level strict).
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base Mistral-7B-v0.1, sin evaluacion especifica en la informacion disponible.
- Tool calling / function calling: no disponible (no evaluado ni documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no evaluado ni documentado).
- Capacidades multilingues: no disponibles; el objetivo fue preentrenado de forma continuada en eslovaco, pero los datos de SFT son mayoritariamente en ingles y la calidad fuera de las tareas reportadas no se ha medido.
- Capacidades especiales: no dispone de modo de razonamiento, vision ni audio en la informacion disponible.

## Casos de uso

- Reproduccion de puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y puntuarlo de forma greedy en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 para obtener la referencia nativa T_N frente a la que se mide cualquier metodo de portabilidad de vectores de chat.
- Evaluacion de metodos de portabilidad de ajuste: usar la puntuacion de este checkpoint como denominador de la metrica del benchmark, (metodo - sin ajustar) / (este modelo - sin ajustar), para normalizar resultados de tecnicas de transferencia entre modelos relacionados.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar los pesos de este modelo objetivo con los del donante `matched-ports-anon/Mistral-7B-donor-B-300k-ro`, entrenado con la misma receta, mismas semillas y mismo orden de batches sobre la base de la familia, para aislar el efecto de la adaptacion linguistica al eslovaco.
- Estudio de la sensibilidad al regimen de entrenamiento: contrastar este checkpoint (300.000 ejemplos, perdida solo en respuesta) con la primera ventana del entrenamiento (primer 5 %, 469 pasos, 36,0 % en IFEval) para analizar la curva de aprendizaje de la receta en modelos con preentrenamiento continuado.
- Validacion de protocolos de evaluacion: replicar el protocolo del benchmark (greedy, bfloat16, corte en el primer token de fin de turno, 541 prompts de IFEval, semilla 0) y medir la variabilidad intra-dispositivo (1,7-2,2 puntos) y entre dispositivos (hasta 3,0 puntos) reportada por el autor.
- Auditoria de integridad de checkpoints: verificar la coherencia de los archivos publicados mediante el listado `SHA256SUMS` incluido en el repositorio, util en pipelines de validacion de artefactos de investigacion.

## Benchmarks y rendimiento

Unica metrica reportada en la informacion disponible: instruction-following medido con IFEval, prompt-level strict, 541 prompts, decodificacion greedy, respuestas cortadas en el primer token de fin de turno, semilla 0.

| Modelo | IFEval (prompt-level strict) | Notas |
|---|---|---|
| Objetivo sin ajustar (`slovak-nlp/mistral-sk-7b`) | 3,3 % | Referencia base |
| Objetivo con el primer 5 % de la receta (469 pasos) | 36,0 % | Receta principal, menos pasos |
| Mistral-7B-m7sk-TN-300k-ro (T_N) | 52,9 % | Receta "300k-ro", 9.248 pasos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los pesos de 7.241.732.096 parametros ocupan aproximadamente 14,5 GB, por lo que se requiere una GPU con 16 GB o mas para peso y activaciones minimas; con cuantizacion de 8 bits (no publicada, conversion propia) serian unos 7-8 GB y en 4 bits unos 4-5 GB.
- GPU recomendadas: el autor ejecuto entrenamiento en NVIDIA H200; para inferencia de referencia el benchmark uso vLLM en bfloat16 sin especificar GPU. Una A100 (40/80 GB) o H100 (80 GB) ofrecen margen amplio; una RTX 4090 (24 GB) es suficiente para bfloat16 o fp16 sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090/Ada Lovelace con 24 GB en bfloat16, o en tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`), vLLM 0.31.0 (protocolo del benchmark), y despliegue compatible con text-generation-inference y endpoints segun las etiquetas del repositorio. No se documenta conversión a GGUF en la informacion disponible.
- Latencia y throughput: no disponibles. El autor advierte de que la repeticion de la evaluacion del mismo modelo en otro job movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos, por lo que las comparativas deben hacerse dentro de un mismo job de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7sk-TN-300k-ro | 7.241.732.096 | 1.024 (entrenamiento) | 52,9 % (prompt-level strict) | Apache 2.0 | Hugging Face (autor anonimo, 0 descargas) |
| `slovak-nlp/mistral-sk-7b` (objetivo sin ajustar) | 7.241.732.096 | no disponible | 3,3 % | Apache 2.0 (heredada de Mistral-7B-v0.1) | Hugging Face |
| `matched-ports-anon/Mistral-7B-donor-B-300k-ro` (donante) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Hugging Face |
| `mistralai/Mistral-7B-v0.1` (base de la familia) | 7.241.732.096 | no disponible | no disponible | Apache 2.0 | Hugging Face |

No hay datos de benchmarks de los modelos comparables en la informacion disponible, mas alla del 3,3 % del objetivo sin ajustar en IFEval.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark: el autor declara fuera de alcance su uso como asistente o en cualquier producto, asi como cualquier uso medico, legal o financiero.
- Entrenamiento solo con SFT: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede generar texto falso, danino u ofensivo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los datos de entrenamiento son mayoritariamente en ingles, lo que puede introducir sesgos linguisticos y de dominio.
- Riesgo de alucinacion: no cuantificado; el modelo recibe una epoca de SFT sobre datos conversacionales y el autor no reporta evaluaciones de factualidad.
- Limitaciones de contexto e idioma: las secuencias se truncan a 1.024 tokens durante el entrenamiento, lo que limita el rendimiento en contextos largos. Aunque el objetivo fue preentrenado de forma continuada en eslovaco, la calidad en esa lengua o dominio fuera de las tareas reportadas no se ha medido.
- Variabilidad experimental: una sola receta y una sola semilla de entrenamiento; en los pares de semillas del articulo, reentrenar movio IFEval hasta 3,2 puntos. La re-evaluacion en otro job movio IFEval de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos, por lo que la comparativa debe hacerse dentro de un mismo job.
- Solapamiento con IFEval: la receta incluye Persona-IF, escrita para los tipos de restriccion que evalua IFEval, por lo que se espera una ganancia en esa metrica; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Diferencia de plantilla: el benchmark puntuo cada familia con la plantilla de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado (`chat_template_commit` en `targets.json`), mientras que `chat_template.jinja` del repositorio es el guardado con el tokenizer en el momento del entrenamiento.
- Precision: es una copia en bfloat16 de los pesos entrenados en float32; los pesos float32 no se publican y las diferencias estan en el redondeo a bfloat16.
- Licencia: Apache 2.0, compatible con uso comercial segun la licencia, pero el autor restringe explicitamente el uso en producto; los datos de entrenamiento (Tulu 3 SFT mixture) quedan sujetos a sus propias condiciones.
- Repositorio recien creado (31 de diciembre de 2026), con 0 descargas y 0 likes: no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7sk-TN-300k-ro
- Modelo base (objetivo): https://huggingface.co/slovak-nlp/mistral-sk-7b
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Plantilla de chat de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Paper del benchmark ("Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models"): no disponible (anonimo, en revision)
- Repositorio de codigo del benchmark: no disponible en la informacion proporcionada
