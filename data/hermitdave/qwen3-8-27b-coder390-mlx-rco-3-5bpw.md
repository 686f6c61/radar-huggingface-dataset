# hermitdave/Qwen3.8-27B-Coder390-MLX-RCO-3.5bpw

## Resumen

Qwen3.8-27B-Coder390-MLX-RCO-3.5bpw es una cuantizacion mixta de precision del modelo nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2, publicada por hermitdave para Apple Silicon mediante MLX. El modelo base es un transformer Qwen3.5 de 27.463.578.352 parametros (27,46 mil millones) orientado a tareas agenticas y de generacion de codigo, con torre de vision y cabeza MTP (multi-token prediction) integradas. Esta build comprime el tronco a 3,504 bits por peso efectivos mediante la tecnica RCO (rate-constrained optimization), reduciendo el artefacto a 13 GB en disco.

La relevancia de esta publicacion es doble. Por un lado, demuestra que es posible ejecutar un modelo de 27B con capacidades de vision y prediccion multi-token en un Mac con 16 GB de memoria unificada, a costa de una perdida medible de calidad. Por otro, el autor publica una evaluacion honesta del compromiso: frente a la build hermana de 4,5 bpw, esta version pierde 5,2 puntos de top-1 enmascarado en tareas agenticas y multiplica por 3,4 la KL enmascarada, a cambio de un 17% mas de velocidad de decodificacion y 3 GB menos de huella.

El modelo conserva en BF16 la torre de vision (0,459 mil millones de parametros) y la cabeza MTP (0,425 mil millones), que representan aproximadamente el 14% del artefacto, porque el adaptador qwen3_5 de mlx-lm no tiene equivalente para esas componentes y se injertan verbatim desde el modelo fuente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atencion hibrida, torre de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | 27.463.578.352 (27,46 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | RCO mixed-precision: 3-bit (386 tensores), 4-bit (105 tensores), 2-bit (6 tensores); grupo 64, escalas y sesgos en bfloat16; 3,504 bpw efectivos (3,004 empaquetados + 0,500 de escalas/sesgos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo base es un transformer Qwen3.5 con atencion hibrida (hybrid attention) y una cabeza MTP que permite prediccion multi-token, lo que acelera la decodificacion especulativa. Incluye ademas una torre de vision, lo que lo habilita para tareas image-text-to-text. El pipeline de cuantizacion RCO combina RTN/imatrix con una base de datos de errores por tensor y una programacion dinamica exacta del presupuesto de bits, calibrada sobre 44 trazas de sesiones agenticas reales (31 sesiones de Hermes, 28.687 posiciones escritas por el modelo) y una imatrix agentica correspondiente. Cada tensor cuantizado pasa por una busqueda afin ponderada por imatrix y un reajuste por minimos cuadrados.

El modelo fuente fue entrenado con un pipeline SFT + RLOO (RL con multiples muestras) segun indica su nombre, aunque no se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento. La cuantizacion preserva en BF16 la torre de vision (333 tensores, 0,459 mil millones de parametros) y la cabeza MTP (15 tensores, 0,425 mil millones), que se injertan desde el modelo original porque mlx-lm no soporta esas componentes en el adaptador qwen3_5. Las matrices de calibracion se publican como dataset independiente.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), segun el linaje EfficientThink del modelo base.
- Generacion de codigo y tareas de programacion (Coder390 en el nombre del modelo base).
- Vision: pipeline image-text-to-text con torre visual preservada en BF16.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso de agentes, calibrado especificamente sobre trazas de sesiones de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: un Mac con 16 GB de memoria unificada puede ejecutar el modelo a 28,4 tokens/s de decodificacion, suficiente para autocompletado interactivo y refactorizacion en el editor sin enviar codigo a la nube.
- Agentes de terminal y automatizacion de shell: el modelo esta calibrado sobre trazas reales de sesiones Hermes con tool calling, por lo que mantiene estabilidad en puntos de decision (top-1 enmascarado de 0,8857) para tareas de ejecucion de comandos y edicion de ficheros.
- Procesamiento de capturas y diagramas: la torre de vision en BF16 permite extraer texto de imagenes, interpretar diagramas de arquitectura o revisar interfaces en flujos de documentacion tecnica.
- Prototipado de pipelines RAG con contexto largo: aunque la longitud de contexto no se especifica, el modelo base Qwen3.5 admite ventanas amplias; conviene validar el limite real antes de desplegar.
- Desarrollo asistido en entornos sin GPU dedicada: al caber en 13 GB en disco y 12,3 GB de RSS pico, es viable en portatiles Mac de gama alta sin conexion a internet.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica scripts de reproduccion (rco_pipeline.py, build_agent_traces.py, capture_imatrix_streaming.py) que permiten replicar el pipeline sobre otros modelos.

## Benchmarks y rendimiento

Evaluacion del autor frente al profesor BF16 (55,6 GB) sobre tokens escritos por el modelo en sesiones reales de tool-use (44 filas x 2.048 tokens, 28.687 posiciones):

| Build | bpw real | KL enmascarada | Top-1 enmascarado | PPL enmascarada | PPL todas posiciones |
|---|---|---|---|---|---|
| Profesor BF16 | — | — | — | 3,066 | — |
| RCO 3.5 (esta) | 3,504 | 0,08132 | 0,8857 | 3,258 | 5,298 |
| RCO 4.5 | 4,501 | 0,02374 | 0,9377 | 3,129 | 4,586 |
| oQ4e | ~4,5 | 0,01822 | 0,9467 | 3,110 | 4,239 |

WikiText-2 (8 filas x 512, todas las posiciones):

| Build | KL | Top-1 | PPL |
|---|---|---|---|
| Profesor BF16 | — | — | 15,483 |
| RCO 3.5 (esta) | 0,25440 | 0,7588 | 16,412 |
| RCO 4.5 | 0,07832 | 0,8620 | 16,109 |
| oQ4e | 0,06483 | 0,8838 | 15,883 |

Rendimiento (prompt de ~105 tokens, 128 tokens de decodificacion, 3 ejecuciones, MLX):

| Build | En disco | Prefill tok/s | Decode tok/s | RSS pico |
|---|---|---|---|---|
| RCO 3.5 (esta) | 13 GB | 166,7 | 28,4 | 12,3 GB |
| RCO 4.5 | 16,9 GB | 162,6 | 23,6 | 15,6 GB |
| oQ4e | 15,0 GB | 161,4 | 22,3 | 16,5 GB |

Media zero-shot: 0,5930 para esta build frente a 0,6080 para RCO 4.5. El autor advierte que no hay ancla BF16 para zero-shot: el profesor de 55,6 GB no se puede cargar en la maquina de 69 GB usada para la evaluacion (mlx-lm rechaza la carga residente, lazy=True falla por timeout de Metal y el motor de streaming tarda mas de 13 minutos por lote de 256 filas).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,3 GB de RSS pico en inferencia; 13 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 16 GB. El autor lo ejecuta en una maquina de 69 GB, pero el pico de 12,3 GB sugiere que 16 GB es suficiente.
- Cabe en GPU consumer: si, en Mac con chip M-series de 16 GB o mas. No esta pensado para GPU NVIDIA (formato MLX affine).
- Opciones de despliegue: mlx-lm y oMLX. No compatible directamente con vLLM, llama.cpp, Ollama ni TGI por el formato MLX y el adaptador qwen3_5.
- Latencia y throughput medidos: prefill 166,7 tok/s, decode 28,4 tok/s, con 3 ejecuciones y desviacion practicamente nula.

## Comparativa con modelos similares

| Modelo | Parametros | bpw / precision | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RCO 3.5 (esta build) | 27,46 B | 3,504 | no disponible | Apache 2.0 | Hugging Face, MLX |
| RCO 4.5 (hermano) | 27,46 B | 4,501 | no disponible | Apache 2.0 | Hugging Face, MLX |
| oQ4e | 27,46 B | ~4,5 | no disponible | Apache 2.0 | Hugging Face, MLX |
| Profesor BF16 | 27,46 B | 16 | no disponible | Apache 2.0 | Hugging Face, safetensors |

Las tres builds cuantizadas proceden del mismo modelo base. RCO 4.5 y oQ4e ofrecen mejor fidelidad al profesor (KL enmascarada de 0,02374 y 0,01822 frente a 0,08132) a cambio de 3-4 GB mas de disco y menor velocidad de decodificacion (23,6 y 22,3 tok/s frente a 28,4). No se dispone de comparacion con modelos de otros linajes en la informacion proporcionada.

## Limitaciones y advertencias

- La puerta agentica usa sesiones reales de Hermes servidas por el modelo configurado en cada momento, no por el profesor; mide estabilidad en puntos de decision, no replica el protocolo NariQ.
- Solo 44 filas y 28.687 posiciones: la KL media oculta fallos individuales; un error catastrofico temprano es invisible en el promedio.
- No se han ejecutado DeepSWE ni Terminal-Bench; la afirmacion principal de NariQ no esta verificada de forma independiente.
- La imatrix agentica se construye con unos 90.000 tokens, muy por debajo de las matrices de importancia de dominio general publicadas.
- Sin ancla BF16 para zero-shot: el profesor no se puede evaluar en la maquina de referencia, por lo que la media zero-shot de 0,5930 no tiene referencia directa.
- A 3,5 bpw el modelo no es equivalente a BF16 en trabajo agentico: el top-1 enmascarado cae 5,2 puntos y la KL sube 3,4 veces respecto a 4,5 bpw.
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion disponible; aplican los del modelo base.
- Idiomas soportados no especificados; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Dependencia de mlx-lm y del adaptador qwen3_5: la torre de vision y la cabeza MTP requieren injerto manual, lo que complica el despliegue fuera del pipeline del autor.
- Aunque la licencia es Apache 2.0, el modelo base arrastra las condiciones de su propio linaje; conviene revisar la licencia del modelo fuente antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Qwen3.8-27B-Coder390-MLX-RCO-3.5bpw
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Build hermana RCO 4.5: https://huggingface.co/hermitdave/Qwen3.8-27B-Coder390-MLX-RCO-4.5bpw
- Dataset de calibracion: https://huggingface.co/datasets/hermitdave/Qwen3.8-27B-Coder390-agentic-imatrix
- Repositorio del pipeline: https://github.com/hermitdave/rco-mlx
- Paper de referencia: arxiv:2611.26157
