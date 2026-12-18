# Joakimpalm-Zen/Qwen4-35B-A3B-IQ3-640K-recovered-GGUF

## Resumen

Qwen4-35B-A3B-IQ3-640K-recovered-GGUF es una cuantizacion GGUF experimental del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Joakimpalm-Zen dentro de su linea de investigacion "Xyntetik" sobre cirugia de modelos y recuperacion de escala. Se trata de un artefacto de investigacion disenado para ejecutarse con el runtime propio del autor (Xyntetik Runner) y no con los runners GGUF convencionales. El modelo conserva la arquitectura MoE del original (35B parametros totales con 3B activos por token, segun la nomenclatura A3B) y anade una tabla de embeddings en Q8_0 separada en un segundo fichero.

La particularidad tecnica es que todos los tensores de expertos enrutados (120 en total) han sido cuantizados a IQ3 (combinacion de IQ3_XXS e IQ3_S), mientras que el resto de componentes usa formatos mixtos. El autor reporta que el modelo completo (40 capas) cabe en una GPU de 16 GB con cache KV en FP4 y una ventana configurada de 640.000 posiciones, dejando 73,58 MiB de margen en el presupuesto de memoria. Los pesos completos del modelo base suman 55.518.065.792 parametros y el repositorio ocupa 37,1 GB en disco.

Es relevante ahora porque demuestra una via poco explorada para servir modelos MoE de gran tamano en hardware de consumo: cuantizacion selectiva por tipo de tensor, recuperacion de escala mediante destilacion con las predicciones del profesor original y un runtime que pagina la cache KV en FP4. No obstante, el propio autor advierte de que la destilacion cambio el modelo y que solo cumplio los umbrales de fidelidad en una de las seis comparaciones realizadas contra el padre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B); backbone de texto sin vision ni MTP |
| Parametros totales | 55.518.065.792 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura del modelo indica A3B, aproximadamente 3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | 640.000 posiciones configuradas y medidas con cache FP4; el GGUF conserva el contexto de entrenamiento original |
| Tipos de cuantizacion | IQ3_XXS e IQ3_S en los 120 tensores de expertos enrutados; Q8_0 en la tabla de embeddings (Engram); formatos mixtos en el resto; cache KV en FP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos partes (00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo parte del Qwen/Qwen4-35B-A3B en su revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d` y utiliza unicamente el backbone de texto: la vision y el modulo MTP del padre estan ausentes. La cuantizacion se realizo con un enfoque de precision selectiva: los 120 tensores de expertos enrutados se llevaron a IQ3 (IQ3_XXS e IQ3_S), mientras que los demas componentes mantienen una mezcla de formatos. La tabla de embeddings por capa (Engram) se almacena en Q8_0 en un segundo fichero GGUF que el runtime lee desde memoria host.

El proceso de recuperacion ("scale recovery") se apoyo en predicciones y estados ocultos del profesor original en BF16, seguido de una pasada de entrenamiento de escalas que simulo el redondeo de la cache FP4. El autor indica explicitamente que la destilacion cambio el modelo: frente al padre, la variante v9A cumplio los dos objetivos de fidelidad en codigo de 32K con KV en F16 (KL media de 0,04844 y 97,46% de acuerdo top-1 con margen cualificado), pero no alcanzo uno o ambos objetivos en las otras cinco comparaciones. Respecto a la variante v7U del mismo autor, esta v9A gasta 480 MiB adicionales de GPU para subir 30 tensores IQ2_S a IQ3_XXS y reduce la ventana FP4 configurada de 1.048.576 a 640.000 posiciones, liberando 510 MiB en el mismo plan de colocacion.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno (el tag `conversational` aparece en los metadatos).
- Razonamiento y generacion de codigo, con evaluacion reportada sobre entradas de codigo de 32K tokens.
- Capacidad multilingue: no disponible (no se documentan idiomas soportados).
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision: no incluida (el autor indica que la vision del padre esta ausente).
- Modo thinking: no disponible.
- Ejecucion con contexto muy largo (hasta 640.000 posiciones en el plan medido) mediante cache KV paginada en FP4 y tabla de embeddings en memoria host.

## Casos de uso

- Investigacion en cuantizacion de modelos MoE: el repositorio incluye `RECOVERY.json`, `plan.json`, `positions.csv.gz` y `SHA256SUMS`, lo que permite reproducir las mediciones de fidelidad frente al padre y estudiar el efecto de la precision selectiva por tensor.
- Servicio de modelos de 55B en GPU de consumo: con una RTX 5060 Ti de 16 GB y el runtime Xyntetik Runner, las 40 capas se colocan en GPU y la tabla de embeddings queda en RAM host, habilitando inferencia local de un MoE grande en un equipo de escritorio.
- Analisis de codigo con ventanas largas: la configuracion de 640.000 posiciones permite procesar repositorios o ficheros extensos en una sola pasada, aunque la evaluacion de fidelidad solo se midio hasta 32K.
- Comparacion de variantes de cuantizacion: junto con la variante v7U (1.048.576 posiciones, expertos IQ2_S/IQ3), permite medir el compromiso entre precision de expertos y longitud de contexto en el mismo plan de memoria.
- Desarrollo de runtimes alternativos: los ficheros de plan y checksums sirven como referencia para validar implementaciones de carga de GGUF en dos partes con tabla de embeddings separada.
- Experimentos de destilacion con profesor BF16: el metodo descrito (recuperacion de escala con predicciones y estados ocultos del profesor) es replicable en otros modelos MoE segun la documentacion del runner.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas reportadas son de fidelidad frente al modelo padre:

| Metrica | Valor | Condiciones |
|---|---|---|
| KL media frente al padre | 0,04844 | Codigo de 32K, KV en F16 |
| Acuerdo top-1 con margen cualificado | 97,46% | Codigo de 32K, KV en F16 |
| Comparaciones que cumplen ambos objetivos | 1 de 6 | El resto no alcanza uno o ambos objetivos |
| Memoria GPU restante | 73,58 MiB | RTX 5060 Ti 16 GB, 40/40 capas, 640.000 posiciones, cache FP4 |

## Requisitos de hardware

- VRAM estimada: el autor reporta que las 40 capas caben en 16 GB con cache KV FP4 a 640.000 posiciones, con 73,58 MiB de margen en el presupuesto del runner. La tabla de embeddings Q8_0 se lee desde memoria host, por lo que se necesita RAM suficiente para la tabla, la cache paginada y los buffers del runtime.
- GPU probada: GeForce RTX 5060 Ti 16 GB con driver 595.112.07 en Linux x86-64.
- Otras GPU: el autor indica que otros usuarios de GPU pueden cambiar la colocacion y reducir el contexto si las 40 capas dejan de caber; no se publican mediciones en A100, H100 ni otras tarjetas.
- Despliegue: exclusivamente con Xyntetik Runner (probado con 1.25.0 para capacidad y fidelidad, y 1.25.1 para las comprobaciones de chat en CPU y CUDA). No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI. Metal no ha sido probado en esta build.
- Comando de referencia: `./runner -m "$MODEL" --gpu auto -b 64 -t 16 -c 640000 --kv fp4 --serve`, con `RUNNER_QWEN4_CTX_CAP=1048576` y `RUNNER_GPU_FALLBACK=fail`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (v9A) | 55,5B totales (MoE) | 640.000 (FP4, medido) | GGUF en 2 partes, 37,08 GB | Apache 2.0 | Expertos enrutados en IQ3; requiere Xyntetik Runner |
| Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered (v7U) | 55,5B totales (MoE) | 1.048.576 (FP4, medido) | GGUF en 2 partes, 36,58 GB | Apache 2.0 | Mismo autor; expertos en IQ2_S/IQ3; 480 MiB menos de GPU |
| Qwen/Qwen4-35B-A3B (padre) | 55,5B totales (MoE) | Contexto de entrenamiento original | Pesos originales (BF16) | Apache 2.0 | Incluye vision y MTP; sin cuantizar |

No se dispone de datos de rendimiento de benchmarks para establecer comparaciones de calidad con modelos de otras familias.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo etiqueta como tal y esta ligado a un runtime concreto (Xyntetik Runner); no se garantiza su funcionamiento en otros motores GGUF.
- Fidelidad parcial: solo 1 de las 6 comparaciones frente al padre cumplio ambos objetivos; la destilacion cambio el modelo y las diferencias pueden ser apreciables en tareas distintas del codigo de 32K.
- Capacidades ausentes: sin vision y sin MTP; no se documentan tool calling, agentes ni modo thinking.
- Idioma: no se especifican idiomas soportados, por lo que el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una cuantizacion agresiva con destilacion, el riesgo puede ser mayor que en el padre BF16.
- Requisitos de memoria: aunque la GPU sea de 16 GB, hace falta RAM host para la tabla de embeddings, la cache paginada y los buffers; un host con poca RAM puede impedir la ejecucion.
- Contexto: las 640.000 posiciones se midieron en una configuracion concreta; con otros usuarios de GPU o menos memoria puede ser necesario reducir el contexto.
- Compatibilidad: Metal sin probar; validacion de chat realizada con 512 posiciones, muy por debajo de la ventana maxima.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el runtime deben verificarse por separado antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ3-640K-recovered-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Variante v7U: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF
- Coleccion del experimento: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-model-surgery-and-scale-recovery-6aa98bab0ecb9723f310c770
- Runtime Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Release 1.25.0: https://github.com/Joakimpalm-Zen/xyntetik-runner/releases/tag/v1.25.0
- Documentacion de soporte de modelos: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md#qwen4-35b-a3b-iq3-640k-recovered
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Evidencia del repositorio: `./RECOVERY.json`, `./plan.json`, `./positions.csv.gz`, `./SHA256SUMS`
