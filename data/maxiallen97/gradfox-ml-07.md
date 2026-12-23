# MaxiAllen97/GradFox-ML-07

## Resumen

GradFox ML-07 es un adaptador LoRA experimental sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por MaxiAllen97 y publicado bajo licencia Apache 2.0. Su objetivo es especializar al modelo base en tareas de depuracion y planificacion de entrenamientos de machine learning: codigo de entrenamiento con errores, ejecuciones fallidas, lectura de logs, aritmetica de entrenamiento y planificacion de recursos de ejecucion.

El adaptador se entrena con 485 ejemplos (315 trazas de razonamiento verificadas por programa de Qwen4 y 170 casos paso a paso generados por programa) usando LoRA de rango 16 sobre el fichero cuantizado UD-Q4_K_XL del modelo base, con Unsloth en dos GPU T4 de Kaggle. El modelo responde en ingles y espanol y emplea etiquetas think para razonar antes de contestar.

Su relevancia radica en la mejora medida en su propio benchmark de 426 preguntas nuevas: 86,9% frente al 70,7% de Qwen4 respondiendo directamente sin razonamiento (+16,2 puntos). Es un adaptador pequeno (repo de 0,1 GB) que se puede aplicar sobre el modelo base sin reentrenar nada, pero con caveats importantes: la evaluacion no es independiente y el conocimiento general cae respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (base Qwen/Qwen4-35B-A3B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no declara totales en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (secuencias de entrenamiento de hasta 2.048 tokens; respuestas de razonamiento limitadas a 16.384 tokens en evaluacion) |
| Tipos de cuantizacion | Adaptador GGUF en f16; base evaluada en UD-Q4_K_XL (4 bits) |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 sobre el modelo base Qwen/Qwen4-35B-A3B, que segun la nomenclatura del base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. El adaptador se entrena sobre la variante cuantizada `unsloth/Qwen4-35B-A3B-GGUF` en formato `UD-Q4_K_XL` con Unsloth, usando dos GPU T4 gratuitas de Kaggle. Hiperparametros: learning rate 1e-4, 2 epocas, 244 pasos, secuencias de hasta 2.048 tokens; el checkpoint publicado es el paso 244, seleccionado por la perdida sobre trazas de validacion antes de mirar el benchmark.

El dataset de entrenamiento consta de 485 ejemplos: 315 trazas de razonamiento propias de Qwen4 cuyas respuestas fueron verificadas por programa, y 170 casos paso a paso escritos por programa. No se menciona RLHF ni DPO. La innovacion principal es el uso de etiquetas think para razonar antes de responder, lo que incrementa la longitud de respuesta (1.462 tokens de media frente a 466 del base sin razonamiento). El adaptador se distribuye en dos formatos equivalentes: safetensors (PEFT) y GGUF f16 para llama.cpp.

## Capacidades

- Razonamiento previo a la respuesta mediante etiquetas think.
- Depuracion de codigo de entrenamiento con errores (casos de un error y de dos errores).
- Rescate de ejecuciones de entrenamiento fallidas.
- Lectura e interpretacion de logs de entrenamiento.
- Aritmetica de entrenamiento (calculos de pasos, epocas, tamanos de lote, etc.).
- Planificacion de ejecuciones: tiempo, coste y disco.
- Generacion y correccion de scripts de entrenamiento.
- Soporte multilingue limitado a ingles y espanol.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Revision automatica de scripts de entrenamiento: el adaptador detecta errores en codigo de entrenamiento de ML (donde obtuvo 92,5% en casos de un error y 80,8% en casos de dos errores) y propone correcciones, adecuado para integrarse en pipelines de CI que validen codigo de training antes de lanzar ejecuciones costosas.
- Diagnostico de ejecuciones fallidas: dado un log de entrenamiento y el error observado, el modelo propone hipotesis de causa raiz y pasos de rescate (88,9% en la categoria de failed runs to rescue), util para reducir el tiempo de depuracion manual de jobs fallidos.
- Planificacion de recursos de entrenamiento: estimacion de tiempo, coste y espacio en disco para una ejecucion concreta (97,6% en la categoria de run planning), util para presupuestar experimentos antes de reservar GPU.
- Asistencia en aritmetica de entrenamiento: calculo de tamanos de lote, pasos por epoca, tokens totales o memoria estimada en conversaciones tecnicas, aunque en esta categoria el adaptador rinde por debajo del base (90,9% frente a 96,6%), por lo que conviene verificar los numeros.
- Tutor o copiloto de depuracion en entornos de investigacion: el modelo razona antes de responder en ingles o espanol, lo que facilita explicar por que un script falla a desarrolladores junior o investigadores que estan aprendiendo a entrenar modelos.
- Analisis de logs de entrenamiento en herramientas internas: lectura de logs para resumir anomalias (67,5% en esta categoria, la mas debil), adecuado como primera pasada antes de una revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor en su propio benchmark de 426 preguntas nuevas (no independiente), con respuestas evaluadas por programa y comparadas contra Qwen4 respondiendo directamente sin razonamiento:

| Categoria | GradFox ML-07 | Qwen4 directo | Diferencia |
|---|---|---|---|
| Todas las preguntas (426) | 86,9% | 70,7% | +16,2 |
| Aritmetica de entrenamiento (88) | 90,9% | 96,6% | -5,7 |
| Codigo con un error (80) | 92,5% | 75,0% | +17,5 |
| Scripts con dos errores (104) | 80,8% | 31,7% | +49,0 |
| Ejecuciones fallidas a rescatar (72) | 88,9% | 88,9% | +0,0 |
| Planificacion de ejecucion (42) | 97,6% | 88,1% | +9,5 |
| Lectura de logs (40) | 67,5% | 55,0% | +12,5 |

Datos adicionales del autor: con el razonamiento propio de Qwen4 activado, el modelo base alcanza 91,1% en el mismo benchmark, por encima de GradFox ML-07. En 570 preguntas MMLU sin razonamiento, GradFox ML-07 obtiene 75,3% frente a 83,9% de Qwen4, una caida de conocimiento general de entre 4,9 y 12,3 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador en si ocupa muy poco (repo de 0,1 GB), pero requiere cargar el modelo base Qwen4-35B-A3B, cuya huella depende de la cuantizacion (la evaluacion se hizo con el fichero UD-Q4_K_XL de 4 bits).
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en dos GPU T4 de Kaggle, lo que sugiere que el adaptador se puede entrenar en hardware modesto con el base cuantizado.
- Cabe en consumer GPU: no disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: llama.cpp mediante `llama-server` con el adaptador GGUF y el flag `--lora` (comando documentado por el autor). No se han probado otras cuantizaciones ni la carga de los ficheros PEFT con transformers.
- Latencia y throughput estimados: no disponibles. Se conoce el consumo de tokens: 1.462 tokens por respuesta de media en GradFox ML-07 frente a 466 en Qwen4 sin razonamiento.
- Muestreo usado en evaluacion: temperatura 1.0, top_p 0.95, top_k 20, razonamiento activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GradFox ML-07 | Adaptador LoRA sobre Qwen4-35B-A3B (35B totales, 3B activos segun nomenclatura) | No disponible | 86,9% (426 preguntas) | Apache 2.0 | Hugging Face (MaxiAllen97/GradFox-ML-07) |
| Qwen4-35B-A3B (directo, sin razonamiento) | 35B totales, 3B activos | No disponible | 70,7% | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B (con razonamiento) | 35B totales, 3B activos | No disponible | 91,1% | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |

No se dispone de comparaciones con otros adaptadores especializados en depuracion de entrenamiento de ML en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de conocimiento general: 75,3% frente a 83,9% de Qwen4 en 570 preguntas MMLU sin razonamiento.
- Rendimiento inferior al base en aritmetica de entrenamiento (90,9% frente a 96,6%).
- A veces genera un razonamiento muy corto que no examina el codigo y responde de forma incorrecta.
- El benchmark es propio del autor, generado por programas, no independiente ni publico; cada modelo respondio cada pregunta una sola vez.
- El evaluador se corrigio una vez tras los primeros resultados (antes: 82,6% y 69,0%); la misma version corregida se aplico a todos los modelos.
- Todas las mediciones se hicieron en llama.cpp con el adaptador GGUF sobre el fichero UD-Q4_K_XL; no se probaron otras cuantizaciones ni la carga PEFT con transformers.
- Las tareas evaluadas son cortas y autocontenidas; no se ha probado la ejecucion completa de un entrenamiento grande de principio a fin.
- El autor recomienda verificar las propuestas antes de gastar dinero en una ejecucion.
- Licencia Apache 2.0, igual que el modelo base; no se indican restricciones adicionales para uso comercial.
- El modelo es experimental y no tiene descargas ni likes al momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/MaxiAllen97/GradFox-ML-07
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante cuantizada del base usada en entrenamiento: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
