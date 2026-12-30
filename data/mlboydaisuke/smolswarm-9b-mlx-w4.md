# mlboydaisuke/SmolSwarm-9B-MLX-w4

## Resumen

SmolSwarm-9B-MLX-w4 es una conversion cuantizada a 4 bits en formato MLX del modelo HuggingFaceSwarms/SmolSwarm-9B, publicada por el usuario mlboydaisuke. El problema que resuelve es de evaluacion comparativa de runtimes: permite medir el rendimiento de diferentes motores de inferencia sobre exactamente los mismos pesos y con los mismos anchos de cuantizacion, en concreto para el proyecto edge-llm-bench.

La relevancia del modelo es acotada y muy especifica: no aporta una arquitectura nueva, sino un artefacto reproducible con cuantizacion afín (4 bits, grupo de 32) aplicada de forma uniforme al cuerpo, al embedding de tokens y a la cabeza de salida. Esto lo hace comparable con el fichero SmolSwarm-9B_int4_gpu_32k.litertlm de litert-community/SmolSwarm-9B.

La model card indica que el modelo es solo de texto: el codificador de vision del modelo original no se incluye en esta carpeta porque mlx-lm 0.32.2 lo descarta al cargar. La cuantizacion se realizo con mlx-lm 0.32.2 mediante cuantizacion afin (q_bits=4, q_group_size=32) y un predicado que aplica la conversion a toda capa con metodo to_quantized.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5, segun los tags del repositorio); no se detallan mas especificaciones en la model card |
| Parametros totales | 9B segun el nombre del modelo y el modelo base; el recuento de parametros del repositorio no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con grupo de 32 (cuantizacion afin) en todas las capas lineales, en el embedding de tokens y en la cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo original SmolSwarm-9B ni describe en detalle su arquitectura interna. Los tags del repositorio apuntan a qwen3_5 como familia de arquitectura y a un pipeline de text-generation con etiquetas benchmark, text-generation y conversational. El paquete se presenta como base_model relation: quantized respecto a HuggingFaceSwarms/SmolSwarm-9B, lo que confirma que no hubo reentrenamiento ni ajuste fino: es una cuantizacion post-entrenamiento.

La unica innovacion tecnica documentada es el propio proceso de cuantizacion: se descargo la revision 55ca9d12254c77e106da4db89efb69212258b451 del modelo base y se convirtio con mlx_lm.convert usando q_bits=4, q_group_size=32 y un predicado (quant_predicate) que aplica la cuantizacion a cualquier modulo que expire con to_quantized. El objetivo declarado es igualar los anchos de cuantizacion de SmolSwarm-9B_int4_gpu_32k.litertlm para habilitar comparaciones de runtime validas en edge-llm-bench. Ademas, se elimino el codificador de vision porque mlx-lm 0.32.2 no lo carga.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Ejecucion en Apple silicon mediante mlx-lm (version 0.32.2 documentada).
- Funcionalidad verificada de forma basica: segun la model card, con mlx-lm 0.32.2 sobre CPU Linux x86_64 respondio correctamente a cuatro preguntas cortas.
- Solo texto: no soporta vision, pese a que el modelo base dispone de codificador de vision.
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.
- Idiomas soportados: no disponible.
- Capacidades multimodales o de audio: no disponibles.

## Casos de uso

- Evaluacion comparativa de runtimes: el proposito declarado es alimentar edge-llm-bench, que compara motores solo cuando cada runtime almacena cuerpo, embedding y cabeza al mismo ancho de bits. Este artefacto cumple esa condicion frente al fichero litertlm equivalente.
- Validacion de cuantizacion post-entrenamiento: permite comprobar empiricamente el impacto de aplicar 4 bits de forma uniforme a embedding y cabeza, frente a cuantizar solo el cuerpo.
- Benchmark de inferencia en Apple silicon: sirve para medir latencia y throughput de mlx-lm en Macs con memoria unificada usando un modelo de 9B en 4 bits.
- Pruebas de integracion de pipelines MLX: util para verificar la compatibilidad de una version concreta de mlx-lm (0.32.2) con modelos cuantizados y predicados de cuantizacion personalizados.
- Despliegue local de chat de texto en equipos con memoria limitada: un modelo de 9B a 4 bits con grupo 32 reduce el peso del repositorio a 5,6 GB totales, adecuado para ejecucion en un solo dispositivo.
- Reproducibilidad de experimentos: la recipe de conversion es completa y reproducible (snapshot, revision concreta, parametros de cuantizacion), lo que permite regenerar el artefacto y auditar diferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El tag benchmark del repositorio hace referencia al uso del modelo dentro de edge-llm-bench, no a resultados numericos propios. La unica evaluacion mencionada es cualitativa: cuatro preguntas cortas respondidas correctamente en una comprobacion funcional basica con mlx-lm 0.32.2 sobre CPU Linux x86_64.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 5,6 GB en disco con pesos a 4 bits; la memoria de inferencia es del orden de ese tamano mas la cache de contexto y las activaciones. No se publican cifras medidas.
- GPU recomendadas: Apple silicon con memoria unificada es el destino principal, dado que el formato es MLX. En la model card se documenta funcionamiento en CPU Linux x86_64 con mlx-lm 0.32.2.
- GPU consumer: no hay datos especificos de ejecucion en GPU NVIDIA o AMD; el formato MLX no es el habitual para CUDA.
- Opciones de despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate); alternativas como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este artefacto concreto.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| mlboydaisuke/SmolSwarm-9B-MLX-w4 | 9B (segun nombre; sin verificar) | no disponible | 4 bits, grupo 32 (cuerpo, embedding, cabeza) | Apache 2.0 | safetensors MLX |
| HuggingFaceSwarms/SmolSwarm-9B | 9B (segun nombre; sin verificar) | no disponible | pesos originales sin cuantizar (no documentado) | Apache 2.0 segun README; sin fichero LICENSE en el repositorio fuente | no disponible |
| litert-community/SmolSwarm-9B (SmolSwarm-9B_int4_gpu_32k.litertlm) | 9B (segun nombre; sin verificar) | 32k segun el nombre del fichero | 4 bits, grupo 32 | no disponible | litertlm |

La diferencia clave frente al modelo base es la cuantizacion a 4 bits, que reduce el peso a 5,6 GB y hace posible la ejecucion en memoria unificada de Apple silicon. Frente al fichero litertlm, la diferencia es el runtime objetivo (MLX frente a LiteRT) y la ausencia del codificador de vision en este paquete.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgo.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones cualitativas mas alla de cuatro preguntas cortas.
- Limitacion importante: el modelo es solo texto. El codificador de vision del modelo base no esta incluido, de modo que cualquier caso de uso multimodal fallara.
- La cuantizacion a 4 bits en embedding y cabeza, ademas del cuerpo, puede degradar la calidad respecto al modelo en precision original; no se aportan mediciones de esa perdida.
- Licencia: la model card advierte de que el repositorio fuente no tiene fichero LICENSE y que la atribucion Apache 2.0 proviene del texto de su README en la revision 55ca9d12254c77e106da4db89efb69212258b451. Este paquete incluye el texto estandar de Apache 2.0, pero la trazabilidad de la licencia del modelo original es debil y conviene verificarla antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia, por lo que no existe evidencia de uso en produccion.
- El recuento de parametros no esta verificado; el tamano de 9B procede del nombre del modelo y no debe usarse para calcular requisitos de VRAM sin comprobacion.
- Longitud de contexto no disponible: limita el diseno de aplicaciones que dependan de ventanas largas, salvo que se valide directamente en el modelo base.
- Dependencia de version: la recipe fija mlx-lm 0.32.2; otras versiones pueden no cargar el modelo o comportarse de forma distinta.

## Enlaces

- Repositorio del modelo: https://huggingface.co/mlboydaisuke/SmolSwarm-9B-MLX-w4
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Version LiteRT comparable: https://huggingface.co/litert-community/SmolSwarm-9B
- Proyecto de benchmark: https://github.com/john-rocky/edge-llm-bench
