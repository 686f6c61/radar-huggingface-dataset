# fuchang33/qwen4-reasoning-lab-grpo-lora-r16

## Resumen

`qwen4-reasoning-lab-grpo-lora-r16` es un adaptador LoRA de rango 16 entrenado sobre el modelo base `Qwen/Qwen4-35B-A3B` mediante GRPO asíncrono con recompensas verificables. Lo publica el usuario de Hugging Face `fuchang33` como parte del proyecto `qwen4-reasoning-lab`, y su objetivo es trasladar la capacidad de razonamiento del modo "thinking" del modelo base a las respuestas directas, sin que el usuario tenga que activar el modo de razonamiento.

El modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones activos (segun la nomenclatura A3B del identificador), y el adaptador modifica unicamente las proyecciones de atencion, atencion lineal y el experto compartido, dejando congelados los 256 expertos enrutados. El entrenamiento reportado consta de 280 actualizaciones con 8 rollouts por problema, recompensa 1,0 por respuesta correcta mas 0,1 por formato, y un presupuesto de hasta 4.096 tokens por respuesta.

La relevancia practica del adaptador es que cierra aproximadamente el 54 % de la brecha de precision entre responder directamente y razonar antes de responder (+3,3 puntos sobre 3.642 problemas, IC 95 % de +1,9 a +4,6, McNemar exacto p < 0,001), con respuestas un 37 % mas cortas (de 427 a 268 tokens de media). El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre un transformer MoE con atencion lineal; adaptador de `Qwen/Qwen4-35B-A3B` |
| Parametros totales | No disponible para el adaptador; el modelo base es de 35B segun la nomenclatura A3B |
| Parametros activos | No disponible para el adaptador; el modelo base indica 3B activos segun la nomenclatura A3B |
| Longitud de contexto | No disponible (el entrenamiento uso respuestas de hasta 4.096 tokens) |
| Tipos de cuantizacion | No disponible para el adaptador; el ejemplo de uso emplea `bfloat16` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B`, un modelo MoE con atencion y atencion lineal. Las capas adaptadas son las proyecciones de atencion y de atencion lineal, ademas del experto compartido; los 256 expertos enrutados permanecen congelados. La configuracion LoRA es rango 16, alpha 32 y sin dropout.

El entrenamiento emplea GRPO asincrono con recompensas verificables: un programa comprueba cada respuesta y otorga 1,0 por acierto (0 por fallo) mas 0,1 por formato. Se ejecutaron 280 actualizaciones en una unica NVIDIA H200, con 8 respuestas por problema, descartando los problemas en los que las 8 respuestas coinciden, tasa de aprendizaje de 1e-5 y hasta 4.096 tokens por respuesta. No se reporta numero de tokens de entrenamiento ni composicion del dataset, ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en modo de respuesta directa, optimizada para no emitir razonamiento intermedio.
- Razonamiento matematico y aritmetico verificable, evaluado en GSM8K, MATH-500, SVAMP, MAWPS, MetaMathQA, AQuA-RAT y MATH.
- Razonamiento logico y de sentido comun, evaluado en ARC-Challenge y LogiQA.
- Reduccion de longitud de respuesta: 268 tokens de media frente a 427 del modelo base en modo directo.
- El modelo base soporta modo de razonamiento ("thinking") y modo directo; el adaptador se orienta a este ultimo y recomienda servir con el esfuerzo de razonamiento desactivado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de modelos de razonamiento en entornos academicos: el adaptador permite comparar respuestas directas con y sin ajuste GRPO sobre los mismos problemas, con todas las respuestas puntuadas publicadas en el dataset `qwen4-reasoning-lab-evals` para auditar los resultados.
- Servicio de matematicas escolares en produccion: con precision del 92,4 % en GSM8K y 93,0 % en SVAMP, y una media de 150-175 tokens por respuesta, el adaptador es adecuado para tutoria automatizada con latencia y coste moderados al desactivar el modo de razonamiento.
- Razonamiento logico en cuestionarios: el 95,8 % en ARC-Challenge y el 87,1 % en LogiQA con 111 y 640 tokens de media respectivamente lo hacen util para generacion de respuestas cerradas en plataformas de evaluacion.
- Despliegue con vLLM en modo LoRA: el servidor puede cargar el adaptador junto al modelo base mediante `--enable-lora --lora-adapters` y `--reasoning-parser qwen4`, facilitando servir multiples adaptadores sobre la misma instancia base.
- Investigacion sobre optimizacion del trade-off precision-longitud: el proyecto documenta scripts de verificacion (`scripts/verify_run.py`) y el dataset completo de evaluaciones, util para reproducir experimentos de GRPO con recompensas verificables.
- Integracion en pipelines de generacion de texto con presupuesto de tokens limitado: la reduccion del 37 % en la longitud media de las respuestas respecto al modelo base en modo directo reduce el coste de inferencia en tareas donde antes obligaba a activar razonamiento.
- Fine-tuning de referencia para LoRA en arquitecturas MoE: la configuracion (rango 16, alpha 32, solo atencion, atencion lineal y experto compartido) sirve como receta base para adaptadores sobre modelos MoE de gran tamano.

## Benchmarks y rendimiento

Resultados publicados por el autor en modo directo, sobre 100.000 problemas, con una NVIDIA H200 (fecha indicada 2026-12-27):

| Conjunto | Problemas | Precision | Tokens medios |
|---|---:|---:|---:|
| GSM8K | 1.319 | 92,4 % | 175 |
| MATH-500 | 500 | 87,6 % | 400 |
| ARC-Challenge | 1.170 | 95,8 % | 111 |
| LogiQA | 650 | 87,1 % | 640 |
| MATH-rest | 500 | 86,0 % | 436 |
| SVAMP | 1.000 | 93,0 % | 150 |
| MAWPS | 2.647 | 91,5 % | 190 |
| AQuA-RAT | 508 | 83,1 % | 131 |
| MetaMathQA | 76.921 | 91,0 % | 220 |
| GSM8K train | 7.469 | 92,0 % | 171 |
| MATH train | 7.316 | 85,5 % | 421 |

Comparacion emparejada frente a las respuestas directas del modelo base sobre los mismos problemas: +3,3 puntos (IC 95 % de +1,9 a +4,6; McNemar exacto p < 0,001), respuestas un 37 % mas cortas y cierre del 54 % de la brecha entre modo directo y modo con razonamiento (el razonamiento en el modelo base aportaba +6,0 puntos sobre los 3.642 problemas de los cuatro conjuntos de test oficiales, con 556 tokens frente a 427).

## Requisitos de hardware

- Entrenamiento documentado: una NVIDIA H200 durante 280 actualizaciones de GRPO asincrono con 8 rollouts por problema.
- Inferencia: depende del modelo base `Qwen/Qwen4-35B-A3B`; el adaptador no reporta requisitos propios. El ejemplo de uso emplea `bfloat16`.
- No se indican modelos de GPU recomendados ni si el modelo cabe en GPU consumer.
- Opciones de despliegue documentadas: PEFT + transformers (`PeftModel.from_pretrained`) y vLLM (`vllm serve` con `--enable-lora` y `--reasoning-parser qwen4`).
- Latencia y throughput: no disponibles; el autor senala que las respuestas un 37 % mas cortas implican respuestas aproximadamente un 37 % mas rapidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fuchang33/qwen4-reasoning-lab-grpo-lora-r16 | LoRA r16 sobre 35B-A3B | No disponible | +3,3 pts sobre el modelo base en modo directo; 92,4 % GSM8K | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos (nomenclatura) | No disponible | Base sin adaptador; modo razonamiento +6,0 pts frente a directo en los 3.642 problemas de test | No disponible en la información proporcionada | Hugging Face |
| Otros adaptadores GRPO de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de otros modelos de la misma categoria para una comparativa mas amplia.

## Limitaciones y advertencias

- El adaptador esta disenado para respuestas directas; el autor recomienda desactivar el razonamiento al servirlo. Su uso con razonamiento activado no esta documentado.
- No se reporta ningun dato sobre sesgos ni sobre el procedimiento de alineacion del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el adaptador no anade verificacion en inferencia, solo fue entrenado con recompensas verificables.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- La longitud de contexto del modelo base y del adaptador no esta indicada; el entrenamiento limito las respuestas a 4.096 tokens.
- Licencia Apache-2.0 para el adaptador, pero no se indica la licencia del modelo base; conviene verificar las condiciones del modelo base antes de uso comercial.
- Los resultados provienen de un unico entrenamiento de 280 actualizaciones con una sola GPU y los benchmarks se miden sobre resultados publicados por el autor; el repositorio del proyecto incluye un script de verificacion para recalcular las cifras.
- El repositorio no tiene descargas ni likes y el tamano reportado es 0,0 GB, lo que sugiere un artefacto muy reciente; no hay evidencia externa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fuchang33/qwen4-reasoning-lab-grpo-lora-r16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluaciones: https://huggingface.co/datasets/fuchang33/qwen4-reasoning-lab-evals
- Pagina del proyecto en Hugging Face: https://huggingface.co/fuchang33/qwen4-reasoning-lab
- Repositorio de codigo y auditorias: https://github.com/Risingrode/qwen4-reasoning-lab
- README en chino simplificado: https://github.com/Risingrode/qwen4-reasoning-lab/blob/master/README.zh-CN.md
- Script de verificacion: https://github.com/Risingrode/qwen4-reasoning-lab (ruta `scripts/verify_run.py`)
