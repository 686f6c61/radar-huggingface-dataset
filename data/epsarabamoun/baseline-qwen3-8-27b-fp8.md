# epsarabamoun/baseline-Qwen3.8-27B-FP8

## Resumen

baseline-Qwen3.8-27B-FP8 es un repositorio espejo publicado por el usuario epsarabamoun que replica exactamente el checkpoint Qwen/Qwen3.8-27B-FP8 en su revision c3a462cc3d38cf351f3b26cbd763469eeb74ef81. No se trata de un modelo entrenado por el autor del repositorio, sino de una copia congelada de los pesos, la configuracion y el tokenizer del modelo original, distribuida con el objetivo declarado de servir como brazo de referencia (baseline) en evaluaciones reproducibles ejecutadas sobre un stack de servicio en FP8.

El modelo subyacente pertenece a la familia Qwen3.8 y cuenta con 27.781.427.952 parametros totales almacenados en safetensors, con un repositorio de 30,9 GB, lo que es coherente con pesos cuantizados a FP8. La etiqueta de arquitectura qwen3_5 y el pipeline image-text-to-text indican un transformer multimodal con capacidad de procesar imagen y texto, orientado a generacion de texto conversacional.

Su relevancia es metodologica: al fijar la revision exacta del checkpoint y la cuantizacion FP8, permite comparar de forma controlada resultados de evaluacion frente a otras variantes sin que las diferencias de versionado o de precision numerica contaminen las mediciones. La licencia es Apache 2.0, heredada del publicador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag qwen3_5), image-text-to-text |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint publicado en FP8); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio: se identifica como qwen3_5, un transformer con soporte de entrada imagen-texto y salida de texto. El dato de parametros totales (27,78 mil millones) procede de los metadatos reales de safetensors. No se especifica si emplea mezcla de expertos, atencion lineal u otras variantes, ni se documenta el numero de parametros activos.

Tampoco se publican en la informacion proporcionada datos sobre el corpus de entrenamiento, el volumen de tokens, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras). El autor del repositorio no ha entrenado el modelo: se limita a preservar los pesos, la configuracion y el tokenizer del checkpoint original Qwen/Qwen3.8-27B-FP8 en una revision fija, de modo que la unica innovacion atribuible a este repositorio es la reproducibilidad del artefacto, no cambios arquitectonicos.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun el pipeline text-generation y la etiqueta conversational.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que habilita tareas de comprension de imagenes combinadas con instrucciones textuales.
- Inferencia en precision FP8, pensada para entornos de servicio que ya operan con esta cuantizacion.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para despliegue como servicio.
- Uso como brazo de referencia en evaluaciones comparativas reproducibles.
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion reproducible de modelos: el repositorio fija la revision c3a462cc3d38cf351f3b26cbd763469eeb74ef81 y la cuantizacion FP8, de modo que dos ejecuciones comparadas pueden mantener constante el stack de servicio y atribuir las diferencias de resultado al otro brazo del experimento.
- Benchmarking de stacks de inferencia: al ser un checkpoint FP8 estable, sirve para medir throughput y latencia de motores de servicio compatibles con este layout sin variaciones por actualizaciones del modelo.
- Pruebas de regresion en pipelines de evaluacion: integrar el checkpoint como caso base permite detectar desviaciones introducidas por cambios en el runtime o en la configuracion de cuantizacion.
- Prototipado de asistentes conversacionales multimodales: con 27,78 mil millones de parametros y entrada imagen-texto, permite construir demostraciones de dialogo que incorporen imagenes antes de comprometerse con un modelo mayor.
- Validacion de despliegues FP8 en infraestructura propia: util para comprobar que el hardware y el software de servicio soportan correctamente pesos en FP8 antes de pasar a produccion.
- Investigacion sobre cuantizacion: comparar las salidas de este checkpoint FP8 con las de una version de mayor precision del mismo modelo permite cuantificar la perdida de calidad introducida por la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman aproximadamente 27,78 mil millones de parametros en FP8, lo que supone del orden de 28 GB solo para pesos; el repo ocupa 30,9 GB. A ello hay que sumar cache KV y overhead del runtime, por lo que se recomienda al menos 40 GB de VRAM para servicio comodo.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 48 GB o mas para margen de contexto y concurrencia.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) en FP8 sin tecnicas adicionales de offloading o cuantizacion mas agresiva; en esas tarjetas seria necesario recurrir a formatos de menor precision no incluidos en este repositorio.
- Opciones de despliegue: transformers como libreria de referencia; la etiqueta endpoints_compatible sugiere servicio mediante endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| baseline-Qwen3.8-27B-FP8 | 27,78 B | no disponible | FP8 | Apache 2.0 | Espejo del checkpoint Qwen original para evaluacion |
| Qwen/Qwen3.8-27B-FP8 | 27,78 B | no disponible | FP8 | Apache 2.0 | Publicador original; identico en pesos y configuracion |
| Otras variantes de Qwen3.8 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa se limita al par original/espejo, ya que no se han proporcionado datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El repositorio no aporta model card propia mas alla de la nota de baseline; las capacidades, sesgos y limitaciones reales dependen del modelo Qwen3.8-27B-FP8 original, cuya documentacion no se incluye en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos de esta familia.
- Idiomas soportados: no disponibles, por lo que no puede garantizarse cobertura multilingue.
- La cuantizacion FP8 puede introducir degradacion numerica frente a los pesos en mayor precision; el autor no publica mediciones de esa perdida.
- Longitud de contexto no documentada: planificar el despliegue sin asumir una ventana concreta.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del repositorio original y las obligaciones de atribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Al ser un espejo, no recibira necesariamente actualizaciones del publicador original; la revision queda congelada por diseno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/epsarabamoun/baseline-Qwen3.8-27B-FP8
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B-FP8/tree/c3a462cc3d38cf351f3b26cbd763469eeb74ef81
- Model card original referenciada: UPSTREAM_README.md (dentro del repositorio)
- Licencia: LICENSE (Apache 2.0, dentro del repositorio)
