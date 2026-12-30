# dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ8e-ngram-mtp

## Resumen
Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ8e-ngram-mtp es una cuantizacion en 8 bits del modelo inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, publicada por el usuario dicksondickson. El modelo base pertenece a la familia Qwen4 con arquitectura MoE (Mixture of Experts), con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura del identificador. Esta version ha sido cuantizada con oMLX 0.8.9 aplicando imatrix y dejando los tensores importantes en bf16 para su uso en chips Apple M3 y posteriores.

La relevancia de esta ficha radica en que ofrece una via de ejecucion local en hardware Apple (formato MLX) de un modelo MoE de gran tamano pero bajo coste de inferencia por token, con licencia MIT. El repositorio ocupa 80,0 GB, lo que refleja el peso combinado de los pesos cuantizados y los tensores bf16 conservados. No se dispone de informacion publicada sobre el pipeline, los idiomas soportados ni el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe, segun tags del repositorio) |
| Parametros totales | 35B (segun nomenclatura del ID; no verificado en la ficha) |
| Parametros activos | 3B (segun nomenclatura A3B del ID; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8e) con imatrix; tensores importantes en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repositorio | 80,0 GB |
| Modelo base | inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 |
| Herramienta de cuantizacion | oMLX 0.8.9 con imatrix habilitado |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de tipo Mixture of Experts (MoE), segun la etiqueta `qwen4_moe` del repositorio. La nomenclatura del identificador indica 35.000 millones de parametros totales con 3.000 millones activos por token, lo que permite un coste computacional de inferencia mucho menor que un modelo denso de 35B. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica destacable de este checkpoint concreto es su proceso de cuantizacion: se ha utilizado oMLX 0.8.9 con imatrix (importance matrix) para reducir el impacto de la cuantizacion en los tensores mas sensibles, y se han mantenido determinados tensores en bf16 para aprovechar las unidades de calculo en punto flotante bf16 de los chips Apple M3 y posteriores. El sufijo `ngram-mtp` del identificador sugiere la inclusion de mecanismos de n-gram y multi-token prediction, aunque no se detalla su implementacion en la model card.

## Capacidades
- Generacion de texto en formato MLX para ejecucion local en Apple Silicon.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, aunque no se detallan en la ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidad especial de n-gram y multi-token prediction (mtp) segun el identificador del modelo.
- Ejecucion optimizada para chips Apple M3 y posteriores gracias a los tensores bf16 conservados.

## Casos de uso
- Ejecucion local en Mac con Apple Silicon: el modelo puede desplegarse en equipos con chip M3 o superior mediante oMLX, aprovechando la cuantizacion 8 bits y los tensores bf16 para obtener inferencia de un MoE de 35B con 3B activos en hardware de consumo.
- Prototipado de aplicaciones de IA en entorno Apple: desarrolladores que necesiten probar un modelo de gran tamano sin depender de GPUs NVIDIA pueden usar este checkpoint en flujos de trabajo MLX.
- Generacion de codigo asistida en local: el modelo base Qwen4 tiene capacidades de codigo; esta version permite ejecutarlas en portatiles y equipos de escritorio Apple sin conexion a la nube, aunque no se han publicado benchmarks que lo confirmen.
- Razonamiento y tareas generales de texto: el sufijo "General-10in1" del modelo base sugiere un merge orientado a tareas generales, adecuado para asistentes de escritura, resumen y respuesta a preguntas en local.
- Investigacion sobre cuantizacion con imatrix: este checkpoint sirve como referencia para estudiar el efecto de la cuantizacion 8 bits con imatrix y la preservacion de tensores bf16 en modelos MoE.
- Evaluacion de mecanismos n-gram y multi-token prediction: el sufijo ngram-mtp permite experimentar con tecnicas de prediccion multi-token en inferencia local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con licencia MIT, es apto para aplicaciones donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/ memoria unificada estimada: el repositorio ocupa 80,0 GB, por lo que se requiere al menos esa cantidad de memoria unificada para cargar los pesos completos; con cuantizacion 8 bits y tensores bf16 el consumo real puede variar, pero no se dispone de cifras verificadas.
- GPU recomendadas: chips Apple M3 o posteriores (requisito explicito de la model card para los tensores bf16); no se indica compatibilidad con GPUs NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; esta disenado para Apple Silicon con memoria unificada, no para GPUs de consumo NVIDIA.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx), libreria MLX de Apple.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ8e-ngram-mtp | 35B totales / 3B activos (segun ID) | no disponible | MIT | MLX safetensors 8 bits | Hugging Face |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (modelo base) | 35B totales / 3B activos (segun ID) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otros modelos Qwen4 MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria; los datos del modelo base y de otros modelos Qwen4 no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de lenguaje generativo, existe riesgo inherente de alucinacion, pero no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide evaluar su idoneidad para tareas multilingues o de contexto largo.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero se recomienda verificar la licencia del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, que no se detalla en esta ficha.
- Requisito de hardware especifico: los tensores bf16 estan pensados para Apple M3 y posteriores; en chips anteriores el rendimiento o la compatibilidad pueden verse afectados.
- Cuantizacion 8 bits: puede introducir degradacion en la calidad respecto al modelo base en bf16; no se han publicado evaluaciones comparativas.
- Repositorio con 0 descargas y 0 likes: no existe validacion comunitaria ni evidencia de uso en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ8e-ngram-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Repositorio oMLX: https://github.com/jundot/omlx
