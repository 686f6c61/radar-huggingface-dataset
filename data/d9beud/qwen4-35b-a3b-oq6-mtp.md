# d9beuD/Qwen4-35B-A3B-oQ6-mtp

## Resumen

Qwen4-35B-A3B-oQ6-mtp es una cuantizacion en formato MLX del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5), que aplica cuantizacion de precision mixta capa a capa en lugar de una cuantizacion uniforme. El resultado es un checkpoint de aproximadamente 6,86 bits efectivos por peso que ocupa unos 49 GB, frente a los 56.823.261.843 parametros totales del modelo original en bfloat16.

El modelo resuelve el problema de ejecutar un MoE de gran tamano con capacidad de vision y prediccion multi-token en hardware Apple Silicon con memoria unificada limitada, manteniendo la cabecera MTP (multi-token prediction) para decodificacion especulativa y el codificador visual intactos. Es relevante porque conserva en el mismo paquete las tres piezas que suelen perderse en las cuantizaciones agresivas: el encoder de vision, la tabla de embeddings de n-gramas y la cabeza MTP de una capa.

La ficha se basa unicamente en la informacion publicada en Hugging Face y en la model card del autor; no se dispone de resultados de benchmarks ni de detalles del entrenamiento original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`), con vision encoder y cabeza MTP de 1 capa |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 6, precision mixta: 94,9% de parametros a 6 bits y 5,1% a 8 bits; ~6,86 bits efectivos por peso; group size 64 por defecto (algunos modulos a 32 o 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | MLX safetensors; pesos no cuantizados, escalas y sesgos en bfloat16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con codificador de vision integrado, disenado para tareas image-text-to-text, y con una cabeza de prediccion multi-token (MTP) de una capa (`mtp_num_hidden_layers: 1`) que permite decodificacion especulativa. La cuantizacion no altera la topologia: conserva el encoder visual, la tabla de embeddings de n-gramas y la cabeza MTP, y solo reduce la precision de los pesos lineales.

La cuantizacion se realizo con oQ (oMLX v0.8.5) aplicando un mapa de sensibilidad por capa. Ese mapa se midio sobre el checkpoint d9beuD/Qwen4-35B-A3B-oQ4e-mtp con 128 muestras de 256 tokens del conjunto de calibracion `code_multilingual`, porque el checkpoint completo en bfloat16 no cabe en la memoria unificada de un Mac de 128 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni las fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano.
- Entrada de imagen: el pipeline es image-text-to-text y el vision encoder esta incluido en la cuantizacion.
- Prediccion multi-token (MTP) para decodificacion especulativa, lo que acelera la generacion en oMLX.
- Embeddings de n-gramas incluidos, utiles para recuperacion y para ciertas tecnicas de decodificacion.
- Tokenizer oficial de Qwen4 con plantilla de chat Jinja y encoder rapido en `tokenizer-compat/`.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no confirmadas; el conjunto de calibracion se denomina `code_multilingual`, lo que sugiere cobertura de codigo en varios idiomas, pero no se detalla.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en equipos de 64 GB o mas y permite ejecutar un MoE de 56,8 mil millones de parametros sin GPU dedicada, usando oMLX v0.8.5 o superior.
- Asistentes multimodales en escritorio: al conservar el vision encoder, se puede usar para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en flujos locales.
- Generacion de codigo asistida: el conjunto de calibracion `code_multilingual` y el soporte de plantilla de chat permiten integrarlo en editores o CLIs que consuman un endpoint compatible con oMLX.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP reduce el coste por token en generaciones largas, adecuado para bucles de razonamiento multi-paso en local.
- Investigacion sobre cuantizacion de precision mixta: sirve como referencia para comparar oQ6 frente a oQ6h (version con rotacion de Hadamard) y frente al checkpoint oQ4e usado para calibrar sensibilidades.
- Evaluacion de calidad de cuantizacion en pipelines de vision-lenguaje: al mantener el encoder visual intacto, permite medir la degradacion atribuible solo a los pesos del decoder.
- Despliegue de un chatbot interno con contexto largo: no se dispone de la longitud de contexto, por lo que habria que verificarla antes de usarlo en conversaciones multi-turno extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso en disco y en memoria: aproximadamente 49 GB de pesos; se necesita un Mac con mas de 49 GB de memoria unificada, por ejemplo 64 GB.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon (series M). No se especifica el chip minimo.
- Cabe en GPU de consumo: no en el sentido habitual; el checkpoint es MLX y no se ha validado en CUDA. En un Mac de 64 GB de memoria unificada si cabe.
- Opciones de despliegue: oMLX v0.8.5 o superior, que sirve `qwen4_moe` mediante su motor Qwen4 (texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan aun esta arquitectura.
- Carga del tokenizer: requiere `trust_remote_code=True` por el encoder Python oficial de Qwen4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d9beuD/Qwen4-35B-A3B-oQ6-mtp | 56,8 B totales | no disponible | MLX safetensors, ~6,86 bits | Apache 2.0 | Version con MTP y vision; requiere oMLX |
| d9beuD/Qwen4-35B-A3B-oQ6h-mtp | 56,8 B totales (mismo tamano) | no disponible | MLX safetensors, ~6,86 bits | Apache 2.0 | Variante con rotacion de Hadamard, mismo tamano |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | MLX safetensors, 4 bits | Apache 2.0 | Usado como base para medir sensibilidades |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales | no disponible | bfloat16 | Apache 2.0 | Referencia sin cuantizar; no cabe en 128 GB de memoria unificada |

## Limitaciones y advertencias

- El mapa de sensibilidad de oQ se midio sobre un checkpoint cuantizado a 4 bits, no sobre el modelo completo en bfloat16, lo que puede introducir desviaciones en la asignacion de bits por capa.
- La cuantizacion a ~6,86 bits efectivos implica perdida de calidad frente al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Requiere oMLX v0.8.5 o superior; `mlx-lm` y `mlx-vlm` estandar no cargan esta arquitectura.
- El tokenizer necesita `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio.
- Solo se ha validado en Apple Silicon; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, por lo que no se puede evaluar su idoneidad en produccion sin pruebas propias.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar el LICENSE del repositorio original.
- El repositorio tiene 79 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con rotacion de Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6h-mtp
- Checkpoint usado para calibrar sensibilidades: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
