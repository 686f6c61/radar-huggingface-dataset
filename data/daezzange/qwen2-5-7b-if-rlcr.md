# DaeZZangE/Qwen2.5-7B-IF-RLCR

## Resumen

Qwen2.5-7B-IF-RLCR es un checkpoint de investigacion con ajuste fino completo en BF16 sobre la revision base de Qwen2.5-7B, orientado especificamente al seguimiento estricto de instrucciones (instruction following). Lo publica el usuario DaeZZangE en Hugging Face y se corresponde con el paso de optimizador 300 de un entrenamiento con GRPO sobre el dataset nvidia/Nemotron-RL-instruction_following, usando el prompt TABC definido en el repositorio RLCR.

El modelo pide, para cada instruccion, una respuesta, un analisis posterior y una puntuacion de confianza entre 0 y 1. No se trata de un modelo conversacional generalista: es un checkpoint docente ("teacher") para investigacion sobre verificacion de instrucciones y recompensas de calibracion. Su relevancia ahora es acotada pero clara: ofrece una referencia reproducible de RL para instruction following con arquitectura Qwen2 de 7B parametros.

La arquitectura es la de Qwen2.5-7B (transformer decoder-only denso), con 7.615.616.512 parametros y pesos en cuatro shards safetensors. La longitud de contexto y los idiomas soportados no se detallan en la informacion disponible, aunque hereda la configuracion del Qwen2.5-7B base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo documenta pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, indice incluido) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B (revision d149729398750b98c0af14eb82c78cfe92750796) y se ajusta con parametros completos en BF16. El entrenamiento utiliza una adaptacion del trainer GRPO de referencia para verificacion de instrucciones, con 6.000 prompts distintos extraidos de un subconjunto piloto de 10.000 prompts con semilla, 32 rollouts por prompt y 20 prompts por paso. Hiperparametros: semilla 43, tasa de aprendizaje 1e-6 con 25 pasos de warmup, gradient checkpointing y un paso efectivo de promediado de gradientes. DeepSpeed con ZeRO-2 hasta el paso 100 y ZeRO-1 a partir de ahi.

La recompensa combina tres terminos de peso 0.5 cada uno: precision, formato y recompensa de Brier (calibracion de la confianza, sobre el mismo resultado binario). Los pesos auxiliares son 1e-6. El presupuesto de entrenamiento se selecciono a partir de la precision de validacion de Nemotron sobre el teacher RLVR en intervalos de 50 pasos hasta el 300, sin usar benchmarks externos para elegir checkpoint. El prompt empleado es el "TABC" de RLCR, que solicita respuesta seguida de analisis y confianza entre 0 y 1; este checkpoint concreto no es el RLVR teacher sino el "teacher de instruction following".

## Capacidades

- Generacion de texto en formato estructurado con etiquetas answer, analysis y puntuacion de confianza segun el prompt TABC.
- Seguimiento de instrucciones verificables (formato, restricciones lexicas, longitud, estructura).
- Razonamiento posterior a la respuesta (analisis) para exponer la justificacion.
- Otorga una confianza numerica entre 0 y 1 por respuesta, aunque el autor advierte que su calibracion puede ser pobre.
- Incluye input.json con mensajes de sistema, envoltorio de usuario, prefijo de generacion y plantilla de tokenizador para cargar con Transformers sin codigo remoto.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingue especifica.

## Casos de uso

- Evaluacion de instruction following en investigacion: usar el checkpoint como referencia para medir cuantos pasos de GRPO son necesarios para mejorar el cumplimiento estricto de restricciones, comparando con el base Qwen2.5-7B en cuantizacion y decodificacion identicas.
- Generacion de respuestas calibradas: en pipelines donde la longitud no es critica y se necesita una puntuacion de confianza explicita por respuesta, el modelo emite un valor 0-1 junto al analisis, util para priorizar revision humana.
- Creacion de datos de entrenamiento con anotacion de calidad: como teacher de instruction following que produce respuesta, analisis y confianza, se pueden filtrar respuestas con confianza alta para destilar a modelos mas pequenos.
- Verificacion de formato en entornos sinteticos: probar la robustez del modelo frente a restricciones como "responde en minusculas" o "una sola palabra" en estudios sobre reward hacking, ya que el autor reporta respuestas extremadamente cortas en IFEval.
- Investigacion sobre recompensas de calibracion: el termino de Brier con peso 0.5 permite estudiar su efecto sobre la confianza emitida frente a un baseline entrenado solo con accuracy y formato.
- Evaluacion offline de benchmarks de instrucciones: replicar IFEval y IFBench con decodificacion greedy a 2.048 tokens nuevos, aplicando el filtro estricto de extraccion de la etiqueta answer del propio autor.

## Benchmarks y rendimiento

Resultados publicados por el autor tras la exportacion, decodificacion greedy con hasta 2.048 tokens nuevos, verificando solo las restricciones dentro de la respuesta extraida y contando fallos de formato o extraccion como incorrectos:

| Dataset | Prompts | Precision estricta |
|---|---:|---:|
| IFEval | 541 | 73,75 % |
| IFBench | 300 | 41,00 % |
| Validacion hold-out de Nemotron | 1.000 | 61,30 % |

No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16: los pesos completos ocupan aproximadamente 15,2 GB (4 shards safetensors), por lo que se recomienda un minimo de 16 GB de VRAM solo para pesos, y del orden de 18-24 GB contando cache KV y overhead para generativas con hasta 2.048 tokens nuevos.
- GPU recomendadas: A100 40/80 GB, H100, H200 o L40S para servidor; en consumer, RTX 4090 24 GB, RTX 3090 24 GB o RTX A6000 48 GB.
- Cuantizacion: la model card no publica versiones GGUF ni AWQ, pero al derivar de Qwen2.5-7B la cuantizacion a 8 bits o 4 bits (por ejemplo, con llama.cpp o vLLM) permitiria desplegarlo en GPUs consumer de 8-16 GB, aunque no hay cifras verificadas disponibles.
- Despliegue: Transformers con dtype bfloat16 y device_map="auto" como recomienda el autor; tambien es compatible con text-generation-inference y endpoints del Hub segun las etiquetas del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DaeZZangE/Qwen2.5-7B-IF-RLCR | 7,6 B | no disponible | Apache-2.0 | Ajuste RL para instruction following con calibracion (GRPO, 300 pasos) |
| Qwen/Qwen2.5-7B (base) | 7,6 B | hasta 131.072 tokens segun la ficha publica del base (no confirmado en esta informacion) | Apache-2.0 | Modelo base sin ajuste RL; punto de partida del anterior |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | no confirmada en esta informacion | Apache-2.0 | Variante instructiva de uso general |
| Meta Llama 3.1 8B Instruct | 8 B | no confirmado en esta informacion | Licencia comunitaria de Llama | Alternativa de uso general con licencia restringida |

Los datos de los modelos comparativos no se han extraido de la informacion proporcionada y deben verificarse en sus fichas oficiales. No hay datos de benchmarks cruzados publicados para este checkpoint.

## Limitaciones y advertencias

- El verificador mide restricciones explicitas y puede premiar respuestas incompletas o irrelevantes: 118 de las 399 respuestas que pasaron IFEval tenian cinco tokens o menos.
- La confianza emitida puede estar mal calibrada; el autor advierte que una confianza ausente o invalida no es una probabilidad y no debe imputarse como 0 o 1.
- El modelo no ha sido evaluado para despliegue generalista; es un checkpoint de investigacion en BF16.
- Solo se ha entrenado con 6.000 prompts del subconjunto Nemotron, lo que introduce sesgo hacia ese dominio de instrucciones.
- Riesgo de alucinacion no medido; no se publican evaluaciones de fidelidad factual ni de seguridad.
- Licencia Apache-2.0 para los pesos derivados de Qwen, pero el texto del prompt proviene del repositorio RLCR con licencia MIT; si se usa el prompt TABC hay que cumplir ambas. No se documentan restricciones adicionales para uso comercial, pero la aplicacion prevista es investigacion.
- No se publican datos de contexto maximo real, idiomas cubiertos ni comportamiento en tool calling; asumir cifras generales de Qwen2.5-7B sin verificar puede llevar a errores de produccion.
- El uso como teacher para destilar a modelos mas pequenos requiere inspeccionar la calidad de las respuestas, no solo la precision estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DaeZZangE/Qwen2.5-7B-IF-RLCR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B/tree/d149729398750b98c0af14eb82c78cfe92750796
- Repositorio RLCR (commit empleado en el prompt): https://github.com/damanimehul/RLCR/tree/be2624b1753d738b9552df4dd6d50ac33b3668ee
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following
- IFEval: https://huggingface.co/datasets/google/IFEval
- IFBench: https://huggingface.co/datasets/allenai/IFBench_test
- Archivo input.json con la especificacion de prompt: https://huggingface.co/DaeZZangE/Qwen2.5-7B-IF-RLCR/blob/main/input.json
- Licencia: https://huggingface.co/DaeZZangE/Qwen2.5-7B-IF-RLCR/blob/main/LICENSE
- Licencia RLCR: https://huggingface.co/DaeZZangE/Qwen2.5-7B-IF-RLCR/blob/main/LICENSE-RLCR
