# eddykang06/qwen3.5-9b-pear-libero-sft

## Resumen

Qwen3.5-9b-pear-libero-sft es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario eddykang06, orientado a robótica y, más concretamente, a la manipulación robótica en el benchmark LIBERO. El modelo parte del Qwen3.5-9B base y se entrena sobre episodios exitosos generados por un profesor de mayor tamaño, Qwen3.8-27B-PEAR-LIBERO_only, mediante destilación de trayectorias (rollouts) recogidas en el dataset eddykang06/qwen3.8-27b-pear-libero-rollouts. Su propósito es servir como punto de partida para destilación on-policy en el proyecto robot-distillation.

El modelo tiene 9.409.813.744 parámetros, se distribuye en safetensors con pesos en fp32 (37,6 GB) y una ventana de contexto no especificada en la información disponible. La relevancia actual reside en que traslada capacidades de razonamiento y planificación de acciones desde un profesor de 27B a un alumno de 9B en tareas de manipulación robótica, un patrón habitual para reducir coste de inferencia en entornos de control.

La evaluación se realiza con el protocolo LIBERO de PEAR sobre 400 episodios (cada quinto estado inicial de las 40 tareas), obteniendo un 53,5% de éxito global, con variación notable entre suites (72,0% en libero_spatial frente a 25,0% en libero_10). La licencia y los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluacion usa prompt de 4.096 tokens y respuesta de hasta 256k tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, fp32, 37,6 GB), mas config, tokenizer y chat template del profesor |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer Qwen3.5-9B, sin cambios arquitectónicos documentados por el autor. El entrenamiento consiste en SFT sobre 819 episodios exitosos del profesor Qwen3.8-27B-PEAR-LIBERO_only, con hasta 25 episodios por tarea (semilla 0) y cobertura de 37 de las 40 tareas de LIBERO. El profesor no logró éxito en 50 intentos en libero_goal 0, libero_10 3 y libero_10 9, y seis tareas cuentan con menos de 25 episodios. La pérdida se calcula sobre todos los tokens generados (razonamiento y acciones), en el mismo contexto multirronda que se emplea en inferencia.

El entrenamiento se ejecutó durante 3 épocas, con batch de 32, optimizador AdamW, learning rate 1e-5 y scheduler coseno con 5% de warmup. El modelo se presenta como el punto de partida de la destilación on-policy del repositorio robot-distillation, lo que sugiere que el flujo previsto combina esta fase SFT con una fase posterior de refinamiento sobre rollouts del propio alumno.

## Capacidades

- Generación de razonamiento y acciones para control robótico en tareas de manipulación del benchmark LIBERO.
- Producción de trayectorias de acciones en un contexto multirronda, con razonamiento intermedio antes de cada acción.
- Aprendizaje por imitación de un profesor de mayor tamaño (destilación de trayectorias exitosas).
- Cobertura de tareas de las suites libero_spatial, libero_object, libero_goal y libero_10.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multietapa: parcial, limitado al bucle de razonamiento-acción del entorno LIBERO.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; la información solo documenta el modo de esfuerzo xhigh del profesor.

## Casos de uso

- Punto de partida para destilación on-policy: el checkpoint se usa como alumno inicial en robot-distillation, generando rollouts propios que luego se filtran por éxito y se reutilizan para refinar el modelo.
- Manipulación robótica en simulación LIBERO: el modelo genera secuencias de acciones para tareas de las suites spatial, object, goal y 10, adecuado por su entrenamiento específico sobre 37 de las 40 tareas.
- Investigación en imitación de profesores grandes: permite estudiar cuánto del rendimiento de un profesor de 27B se transfiere a un alumno de 9B con 819 episodios, útil para analizar curvas de escalado en robótica.
- Evaluación comparativa de protocolos: sirve como referencia para medir el efecto de variantes de prompt, temperatura o presupuesto de tokens en el protocolo PEAR de LIBERO.
- Generación de datos sintéticos de razonamiento-acción: los rollouts del modelo pueden emplearse como datos adicionales para entrenar políticas más pequeñas o para análisis de errores por suite.
- Reproducción de experimentos de destilación: al publicarse pesos, tokenizer y plantilla de chat del profesor, facilita replicar el pipeline SFT y comparar con la fase on-policy.

## Benchmarks y rendimiento

Evaluación con el protocolo LIBERO de PEAR: un rollout por episodio, temperatura 1.0, top-p 0.95, esfuerzo xhigh, prompt de 4.096 tokens y presupuesto de respuesta de 256k tokens, sobre cada quinto estado inicial (ensayos 0, 5, ..., 45) de las 40 tareas, totalizando 400 episodios.

| Suite | Exitos | Tasa |
|---|---|---|
| libero_spatial | 72/100 | 72,0% |
| libero_object | 76/100 | 76,0% |
| libero_goal | 41/100 | 41,0% |
| libero_10 | 25/100 | 25,0% |
| Total | 214/400 | 53,5% (error estándar 2,5%) |

La media de las suites es también del 53,5%. No se han publicado resultados de benchmarks en la información disponible para comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 37,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 48-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para fp32. Una RTX 4090 (24 GB) no puede alojar los pesos en fp32 sin cuantización o descarga a CPU.
- Cabe en GPU de consumo solo si se cuantiza a 8 o 4 bits (no se publican versiones GGUF ni cuantizadas en la información disponible); en ese caso, 9,4B parámetros en 4 bits ocuparían del orden de 5-6 GB, más caché KV.
- Opciones de despliegue: no documentadas por el autor; al ser un transformer estándar en safetensors, es compatible con vLLM, TGI o llama.cpp previa conversión, aunque el bucle de control LIBERO requiere un entorno de simulación específico.
- Latencia y throughput estimados: no disponibles; la evaluación usa un presupuesto de respuesta de 256k tokens y esfuerzo xhigh, lo que implica generaciones largas y costosas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-pear-libero-sft | 9,41B | no disponible | 53,5% (400 episodios, protocolo PEAR) | no disponible | Hugging Face, safetensors fp32 |
| Qwen3.8-27B-PEAR-LIBERO_only (profesor) | 27B (aproximado por el nombre) | no disponible | no disponible en la información | no disponible | Hugging Face (mit-han-lab) |
| Qwen/Qwen3.5-9B (base) | 9,41B (según el checkpoint) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento del profesor ni del base en el mismo protocolo, por lo que la comparación cuantitativa no es posible con la información proporcionada.

## Limitaciones y advertencias

- El profesor falló en las 50 pruebas de libero_goal 0, libero_10 3 y libero_10 9; esas tareas no aportan datos de entrenamiento y el alumno probablemente rinda peor en ellas.
- Seis tareas tienen menos de 25 episodios, lo que puede provocar un ajuste desigual entre tareas.
- El rendimiento es marcadamente inferior en libero_10 (25,0%) y libero_goal (41,0%) frente a spatial (72,0%) y object (76,0%); no es adecuado como política general sin evaluación adicional.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-9B, puede heredar sesgos del modelo base y del corpus de entrenamiento del profesor.
- Riesgo de alucinación: no evaluado; en robótica se manifiesta como acciones plausibles pero incorrectas, y el protocolo solo mide éxito en simulador.
- Limitaciones de contexto e idioma: no disponibles; el prompt de evaluación es de 4.096 tokens y la respuesta puede extenderse hasta 256k tokens, con un coste computacional elevado.
- Restricciones de licencia para uso comercial: no disponibles; la licencia no figura en la información, por lo que debe verificarse antes de cualquier uso en producción.
- Pesos en fp32 de 37,6 GB: el despliegue en producción exige cuantización o hardware de gama alta, y no se publican versiones cuantizadas.
- El modelo está entrenado exclusivamente para el benchmark LIBERO; no debe asumirse transferencia directa a robots físicos ni a otras tareas de manipulación sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eddykang06/qwen3.5-9b-pear-libero-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Dataset de rollouts: https://huggingface.co/datasets/eddykang06/qwen3.8-27b-pear-libero-rollouts
- Repositorio robot-distillation: https://github.com/ericjkge/robot-distillation
