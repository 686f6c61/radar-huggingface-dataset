# mlboydaisuke/Qwen3.5-4B-3D-Coder-MLX-w4h8

## Resumen

Qwen3.5-4B-3D-Coder-MLX-w4h8 es una version cuantizada para MLX del modelo ccore/Qwen3.5-4B-3D-Coder, publicada por el usuario mlboydaisuke. Se trata de un modelo de generacion de texto y codigo de la familia Qwen3.5, con aproximadamente 4.000 millones de parametros, orientado a tareas de programacion y conversacion. El modelo ha sido convertido al formato MLX para su ejecucion en Macs con Apple Silicon mediante la libreria mlx-lm.

Su relevancia radica en que forma parte del proyecto edge-llm-bench, un banco de pruebas que compara distintos runtimes de inferencia sobre el mismo modelo solo cuando cada runtime almacena cada grupo de pesos con el mismo numero de bits. Esta version concreta emplea una cuantizacion mixta w4h8 (4 bits en las capas lineales del cuerpo y 8 bits en el embedding de tokens) con group_size 32, lo que la hace directamente comparable con las versiones LiteRT-LM y GGUF del mismo modelo.

La ficha se centra en las caracteristicas verificables de esta version cuantizada; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (detalles internos no disponibles) |
| Parametros totales | ~4B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuerpo, group_size 32) y 8 bits (embedding de tokens, group_size 32); 177 tensores pequenos (normas) en float16; head atada al embedding |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 3.0 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base ccore/Qwen3.5-4B-3D-Coder, de la familia Qwen3.5, un transformer de aproximadamente 4.000 millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Tampoco se detallan innovaciones tecnicas especificas de atencion o decodificacion.

El proceso de cuantizacion si esta documentado: se realizo con mlx-lm 0.32.2 mediante cuantizacion afin, aplicando una regla que asigna 4 bits con group_size 32 a las capas lineales del cuerpo y 8 bits con group_size 32 al embedding de tokens (y al lm_head, que esta atado al embedding). Los 177 tensores pequenos, como las capas de normalizacion, se mantienen en float16. El modelo se convirtio a partir de la revision 4b9f05f3a0382725b679c5e32a338b88acaf0064 del modelo base. Esta configuracion de bits coincide con la de las versiones LiteRT-LM y GGUF del mismo modelo, lo que permite comparaciones justas entre runtimes. Cabe destacar que esta version MLX no incluye el codificador de vision del modelo original: es solo texto, porque mlx-lm 0.32.2 lo descarta al cargar el modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Generacion y asistencia en codigo, segun la denominacion "Coder" del modelo base.
- Razonamiento y matematicas: no disponible como capacidad verificada en esta version.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: la model card menciona la opcion de plantilla de chat con enable_thinking desactivado, lo que indica que el modelo base soporta etiquetas think, aunque esta version se prueba con thinking desactivado.
- Vision: no incluida en esta version (el codificador de vision del modelo original no esta en la carpeta).
- Audio: no disponible.

## Casos de uso

- Asistencia de codigo en local en Mac con Apple Silicon: el modelo puede ejecutarse con mlx-lm en un M4 Max para autocompletar, explicar o generar fragmentos de codigo sin depender de la nube, aprovechando su tamano de ~4B y la cuantizacion w4h8 para reducir el consumo de memoria.
- Evaluacion comparativa de runtimes: al compartir la misma configuracion de bits que las versiones LiteRT-LM y GGUF, este modelo sirve para medir latencia y throughput de mlx-lm frente a otros runtimes en edge-llm-bench.
- Chat conversacional de proposito general en escritorio: con la plantilla de chat y thinking desactivado, puede gestionar conversaciones de asistencia tecnica en local con baja huella de memoria.
- Prototipado rapido de aplicaciones de IA generativa en macOS: los desarrolladores pueden integrar el modelo via mlx-lm en scripts y herramientas internas sin infraestructura de servidor.
- Generacion de documentacion tecnica y comentarios de codigo: el modelo puede redactar explicaciones y anotaciones a partir de fragmentos de codigo en un flujo de trabajo local.
- Pruebas de regresion de calidad de cuantizacion: al ser una version cuantizada de un modelo base conocido, permite comparar la calidad de las salidas frente al modelo sin cuantizar y frente a otras cuantizaciones (GGUF, LiteRT-LM).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo fue probado con mlx-lm 0.32.2 en un Apple M4 Max, sin cifras de rendimiento.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio ocupa 3.0 GB, por lo que se necesita aproximadamente esa cantidad de memoria mas el overhead de ejecucion de mlx-lm (estimacion orientativa, no verificada).
- GPU recomendadas: Apple Silicon (probado en Apple M4 Max). No hay datos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon con memoria unificada suficiente (al menos ~4-6 GB disponibles de forma orientativa).
- Opciones de despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta version MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mlboydaisuke/Qwen3.5-4B-3D-Coder-MLX-w4h8 | ~4B | no disponible | MLX safetensors, w4h8 | Apache 2.0 | Solo texto; pensado para Apple Silicon y edge-llm-bench |
| litert-community/Qwen3.5-4B-3D-Coder (mixed_int4_ekv16384.litertlm) | ~4B | no disponible | LiteRT-LM, misma configuracion de bits (0.12% del cuerpo en float32) | no disponible | Mismo modelo base, runtime LiteRT-LM |
| mlboydaisuke/edge-llm-bench-files (Qwen3.5-4B-3D-Coder-Q4_0-head-emb-Q8_0.gguf) | ~4B | no disponible | GGUF, misma configuracion de bits | no disponible | Mismo modelo base, runtime GGUF |
| ccore/Qwen3.5-4B-3D-Coder | ~4B | no disponible | safetensors (modelo original) | no disponible | Incluye codificador de vision; referencia sin cuantizar |

## Limitaciones y advertencias

- Esta version no incluye el codificador de vision del modelo original: solo procesa texto.
- Los datos de contexto, idiomas y benchmarks no estan disponibles, lo que dificulta evaluar su idoneidad para produccion.
- Al ser una cuantizacion de 4 bits en el cuerpo, puede haber perdida de calidad frente al modelo sin cuantizar; no se han publicado mediciones al respecto.
- El recuento de parametros (~4B) procede del nombre del modelo y no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base ccore/Qwen3.5-4B-3D-Coder, cuya licencia no se detalla en la informacion disponible.
- Riesgo de alucinacion y sesgos: no hay informacion especifica para esta version; son riesgos generales de los modelos de lenguaje.
- Dependencia de mlx-lm 0.32.2 y de hardware Apple Silicon; no hay soporte documentado para otros runtimes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.5-4B-3D-Coder-MLX-w4h8
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Version LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-4B-3D-Coder
- Ficheros GGUF para edge-llm-bench: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Repositorio edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
