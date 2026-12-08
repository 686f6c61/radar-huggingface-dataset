# GrillingWithJorge/Qwen4-35B-A3B-oQ3.5e-fp16

## Resumen

Qwen4-35B-A3B-oQ3.5e-fp16 es una cuantizacion de 3,5 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario GrillingWithJorge. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales de entrada imagen-texto. Esta version cuantizada esta pensada especificamente para Apple Silicon, en particular para chips M1 y M2, que carecen de soporte nativo de bfloat16.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo Mac mediante la libreria MLX de Apple. El proceso de cuantizacion se realizo con la herramienta oMLX 0.8.5, aplicando el nivel oQ 3.5 en modo enhanced, con pesos en float16 y eliminacion de las capas de prediccion multi-token (MTP). Se conserva la entrada de vision.

El repositorio ocupa 32,2 GB y declara 55.964.637.075 parametros en los tensores safetensors, un dato que no coincide con la denominacion "35B-A3B" del modelo base; se desconoce la causa de esta discrepancia y se trata como dato no verificado. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (entrada imagen-texto) |
| Parametros totales | 55.964.637.075 (segun safetensors del repo); el nombre del base indica 35B, discrepancia no aclarada |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3,5 bits (oQ3.5e, enhanced) con pesos float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con capacidad de procesar entradas de imagen y texto, segun el pipeline declarado image-text-to-text. Esta version cuantizada conserva la rama de vision ("Image (vision) input: included") pero elimina las capas de prediccion multi-token (MTP), lo que reduce el tamano y simplifica la inferencia a costa de posibles ganancias de velocidad asociadas a MTP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; estos datos no figuran en la model card proporcionada. La cuantizacion se realizo con oMLX 0.8.5 mediante la funcion quantize_oq_streaming con oq_level=3.5, enhanced=True, dtype float16 e imatrix_reuse_cache=True. La eleccion de float16 responde a que los chips M1 y M2 no soportan bfloat16 de forma nativa; en M3 o posteriores se recomienda una build en bfloat16.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque no se detallan en la model card.
- Entrada multimodal imagen-texto: la rama de vision se conserva en esta build.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Ejecucion en Apple Silicon mediante MLX.
- Requiere ejecucion de codigo remoto (trust_remote_code=True).

## Casos de uso

- Inferencia local en Macs M1 y M2: el modelo esta optimizado en float16 para estos chips, lo que permite ejecutar un MoE multimodal sin GPU dedicada, aprovechando la memoria unificada de Apple Silicon.
- Prototipado de aplicaciones multimodales en local: al conservar la entrada de imagen, sirve para experimentar con tareas de descripcion de imagenes o respuesta a preguntas visuales en un portatil Mac.
- Desarrollo y pruebas sin conexion: la cuantizacion de 3,5 bits reduce el peso a 32,2 GB, lo que facilita su uso en entornos sin acceso a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la perdida de calidad de oQ3.5e frente al modelo base en tareas de texto y vision.
- Integracion en pipelines MLX: al usar la libreria MLX, encaja en flujos de trabajo de Apple para experimentacion con modelos cuantizados.
- Educacion y demostraciones: permite mostrar el funcionamiento de un MoE multimodal en hardware de consumo, aunque con las limitaciones de calidad propias de una cuantizacion agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 32,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible; en la practica, se recomienda un Mac con 48 GB o mas para dejar margen al contexto y a la rama de vision.
- GPU recomendadas: Apple Silicon M1 y M2 (objetivo declarado de la build); en M3 o posteriores se sugiere una build en bfloat16.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente; no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: libreria MLX; requiere trust_remote_code=True.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5e-fp16 | 55,96B (safetensors) | no disponible | 3,5 bits, fp16 | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B (base) | ~35B (segun nombre) | no disponible | sin cuantizar | Apache 2.0 | Multiples |
| Otras cuantizaciones del base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de informacion suficiente para comparar con alternativas de otros autores en terminos de rendimiento.

## Limitaciones y advertencias

- La cuantizacion a 3,5 bits puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- La eliminacion de las capas MTP puede afectar al rendimiento en generacion respecto al base.
- Existe una discrepancia entre el nombre del modelo (35B) y los parametros declarados en safetensors (55,96B); conviene verificar antes de usarlo en produccion.
- Requiere ejecucion de codigo remoto (trust_remote_code=True), lo que implica riesgos de seguridad si no se confia en el origen del codigo.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma.
- Optimizado para M1 y M2; en M3 o posteriores puede ser mas lento que una build en bfloat16.
- El repositorio no registra descargas ni likes, por lo que su validacion por la comunidad es inexistente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ3.5e-fp16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
