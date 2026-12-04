# d9beuD/Qwen4-35B-A3B-oQ2.7h-mtp

## Resumen

Qwen4-35B-A3B-oQ2.7h-mtp es una cuantizacion MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario d9beuD. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, disenado para tareas de texto e imagen (pipeline image-text-to-text). Esta version reduce el peso a unos 28 GB mediante cuantizacion mixta de 2,7 bits con rotacion de Hadamard e imatrix calibrada.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware Apple Silicon con memoria unificada, algo imposible con los pesos en bfloat16 (que rondarian los 70 GB). La cuantizacion conserva la cabeza de prediccion multi-token (MTP), lo que habilita decodificacion especulativa, y mantiene el codificador de vision y la tabla de embeddings N-gram.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, y requiere el runtime oMLX v0.8.5 o superior, ya que ni mlx-lm ni mlx-vlm estandar soportan todavia la arquitectura qwen4_moe ni los tensores rotados con Hadamard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal con codificador de vision y cabeza MTP |
| Parametros totales | 27.444.443.795 (segun safetensors); modelo base nominal 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 2/3/4/8 bits, nivel oQ 2.7, grupo 64 (algunos modulos 32 o 128), ~4,01 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento disperso: de los 35.000 millones de parametros nominales solo se activan unos 3.000 millones por token, lo que reduce el coste computacional en inferencia. Incorpora un codificador de vision para entrada de imagen, una cabeza de prediccion multi-token (MTP) con una capa oculta que permite decodificacion especulativa, y una tabla de embeddings N-gram. La tokenizacion emplea el encoder oficial Qwen4 (tokenization_qwen4.py, encoding_qwen4.py y tiktoken.model), que requiere trust_remote_code=True.

Esta version cuantizada no reentrena el modelo: aplica una cuantizacion post-entrenamiento con oQh (oMLX v0.8.5). La calibracion usa el conjunto oqe_code_multilingual (1.024 muestras de 512 tokens, adaptativo entre 128 y 1.024 muestras en 8 rondas), transmitido capa a capa desde el checkpoint bf16 sin modelo proxy. Se activaron 31.476 de los 31.488 expertos enrutados (99,96%), quedando 12 expertos sin tokens de calibracion. La rotacion de Hadamard se aplica a 120 proyecciones de expertos enrutados (switch_mlp gate/up/down de cada capa) mediante transformada de Walsh-Hadamard con signos aleatorios fijos sobre bloques de 256 canales de entrada; las activaciones se rotan al vuelo en los kernels de oMLX, de modo que el modelo computa la misma funcion. El error ponderado por Hessiano es un 24,9% inferior al redondeo simple en los tensores rotados. La distribucion de parametros cuantizados es: 5,1% a 8 bits, 37,8% a 4 bits, 44,8% a 3 bits y 12,4% a 2 bits.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre la arquitectura MoE del modelo base.
- Entrada de imagen (pipeline image-text-to-text) mediante el codificador de vision incluido.
- Decodificacion especulativa gracias a la cabeza MTP preservada (mtp_num_hidden_layers: 1).
- Procesamiento de codigo y matematicas, segun las capacidades declaradas del modelo base.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Etiquetas think (modo de razonamiento): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo ocupa unos 28 GB, por lo que puede ejecutarse en equipos con 48 GB o mas, permitiendo disponer de un MoE multimodal de gran tamano sin GPU dedicada.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en local.
- Generacion de codigo asistida en el escritorio: el conjunto de calibracion orientado a codigo multilingue sugiere un uso previsto en tareas de programacion, aprovechando la ventana de contexto del modelo base.
- Prototipado de agentes multimodales: la cabeza MTP permite decodificacion especulativa, util para reducir latencia en bucles de agente con muchas llamadas cortas.
- Experimentacion con cuantizacion: sirve como referencia para comparar la variante oQh (con rotacion) frente a las variantes oQe y oQ del mismo nivel, evaluando el impacto de la rotacion de Hadamard en calidad y velocidad.
- Investigacion en eficiencia de MoE: permite estudiar el comportamiento de un MoE de 35B-A3B con cuantizacion mixta de 2,7 bits en hardware de consumo, midiendo perplejidad y calidad frente al checkpoint bf16.
- Despliegue de chat multimodal offline: para entornos sin conexion donde la privacidad impide enviar imagenes o texto a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de cuantizacion: error ponderado por Hessiano un 24,9% inferior al redondeo simple en los tensores rotados, y cobertura del 99,96% de los expertos enrutados durante la calibracion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 28 GB solo para pesos; se recomienda un Mac con mas de 28 GB de memoria unificada (por ejemplo, 48 GB).
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon (serie M). No se especifican modelos concretos de chip en la informacion disponible.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con memoria unificada suficiente (48 GB o mas).
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior, que sirve qwen4_moe mediante su motor Qwen4 (texto, imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan esta arquitectura. Los tensores oQh (.oqh_scales, .oqh_signs) requieren los kernels oQh de oMLX y otros cargadores los rechazan por diseno.
- Latencia y throughput: no disponibles. La model card advierte que en oMLX v0.8.5 los tensores oQh aun no usan los kernels de decodificacion MoE fusionados, por lo que la decodificacion puede ser algo mas lenta que la variante oQe del mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.7h-mtp (este) | 27,4B reales (35B-A3B nominal) | no disponible | 2,7 bits oQh con Hadamard, ~4,01 bits efectivos | Apache 2.0 | oMLX v0.8.5+ |
| Qwen4-35B-A3B-oQ2.7e-mtp | mismo tamano | no disponible | 2,7 bits oQe sin rotacion | Apache 2.0 | oMLX v0.8.5+ |
| Qwen4-35B-A3B-oQ2.7-mtp | mismo tamano | no disponible | 2,7 bits oQ estandar | Apache 2.0 | oMLX v0.8.5+ |
| Qwen4-35B-A3B (bf16) | 35B-A3B | no disponible | bfloat16 | Apache 2.0 | ecosistema Qwen estandar |

Las tres variantes cuantizadas comparten tamano (~28 GB) y licencia; la diferencia es el esquema de cuantizacion. La version oQh anade rotacion de Hadamard para reducir el error en las proyecciones de expertos, a costa de depender de kernels especificos y de una decodificacion potencialmente mas lenta que oQe en oMLX v0.8.5.

## Limitaciones y advertencias

- Requiere oMLX v0.8.5 o superior; no funciona con mlx-lm ni mlx-vlm estandar, lo que limita la portabilidad.
- Los tensores oQh solo los carga oMLX; otros runtimes los rechazan por diseno.
- La decodificacion puede ser mas lenta que la variante oQe del mismo nivel porque los kernels MoE fusionados aun no estan disponibles para oQh en oMLX v0.8.5.
- La cuantizacion agresiva (2,7 bits, ~4,01 bits efectivos) puede degradar la calidad frente al checkpoint bf16; no se publican benchmarks que cuantifiquen esa perdida.
- 12 expertos enrutados no recibieron tokens de calibracion, lo que puede afectar su precision.
- El tokenizer requiere trust_remote_code=True, con el riesgo de seguridad que implica ejecutar codigo remoto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo comun en modelos generativos.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQe (sin rotacion): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7e-mtp
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Informe de imatrix: oq_imatrix_report.json (en el repositorio del modelo)
- Documentacion del tokenizer: README-tokenizer.md (en el repositorio del modelo)
- Plantilla y tokenizer de compatibilidad: tokenizer-compat/ (en el repositorio del modelo)
