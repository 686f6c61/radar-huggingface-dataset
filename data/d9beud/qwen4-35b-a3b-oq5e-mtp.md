# d9beuD/Qwen4-35B-A3B-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-oQ5e-mtp es una cuantizacion MLX del modelo Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba. La cuantizacion la firma el usuario d9beuD mediante la herramienta oQe (oMLX v0.8.5), que aplica cuantizacion de precision mixta ponderada por matriz de importancia (imatrix). El resultado es un checkpoint de aproximadamente 5,89 bits efectivos por peso que ocupa unos 42 GB, frente a los 56.823 millones de parametros del modelo original en bfloat16.

El interes de esta ficha radica en que es una de las primeras cuantizaciones publicas de la arquitectura `qwen4_moe` para el ecosistema Apple Silicon, e incluye la cabeza de prediccion multi-token (MTP) y el codificador de vision, lo que permite decodificacion especulativa y entrada de imagenes en hardware de Apple. No obstante, requiere oMLX v0.8.5 o superior: ni `mlx-lm` ni `mlx-vlm` estandar soportan aun esta arquitectura.

Se trata de un modelo base cuantizado, no de un fine-tuning, por lo que hereda las capacidades y limitaciones del Qwen4-35B-A3B original. La licencia Apache 2.0 facilita su uso comercial, aunque la dependencia de un runtime especifico y de hardware con memoria unificada abundante limita su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tipo `qwen4_moe`), con cabeza MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 5-bit mixto (94,9% a 5 bits, 3,8% a 8 bits, 1,2% a 6 bits); ~5,89 bits efectivos; group size 64 por defecto (algunos modulos 32 o 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, segun el pipeline declarado `image-text-to-text`. Incluye un codificador de vision y una tabla de embeddings N-gram, ademas de una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificacion especulativa. El tokenizador es el oficial de Qwen4 (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.

La cuantizacion se realizo con oQe (oMLX v0.8.5) mediante precision mixta ponderada por matriz de importancia. El conjunto de calibracion fue `oqe_code_multilingual`, con 1.024 muestras de 512 tokens (ajuste adaptativo de 128 a 1.024 muestras en 8 rondas). La recoleccion se hizo capa a capa directamente desde el checkpoint bf16, sin modelo proxy, y se activaron 31.476 de los 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. El mapa de sensibilidad por capa se midio igualmente sobre el checkpoint bf16 original. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagenes: el codificador de vision esta incluido en la cuantizacion, por lo que admite entradas imagen-texto.
- Decodificacion especulativa mediante la cabeza MTP preservada, que acelera la generacion en oMLX.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de las capacidades del modelo base.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; el conjunto de calibracion es multilingue orientado a codigo, pero no se documentan los idiomas soportados.
- Tokenizador oficial Qwen4 con plantilla de chat Jinja y tokenizador fast en `tokenizer-compat/` para herramientas que no ejecutan el codificador Python.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en equipos con 64 GB o mas y permite ejecutar un MoE de ~57.000 millones de parametros con vision y decodificacion especulativa en Apple Silicon, algo inviable con el checkpoint bf16 completo.
- Asistencia de codificacion en local: el conjunto de calibracion `oqe_code_multilingual` preserva la precision en tareas de codigo, lo que lo hace adecuado para autocompletado y generacion de codigo en entornos de desarrollo sin conexion.
- Analisis de imagenes y documentos: al incluir el codificador de vision, puede describir capturas, diagramas o documentos escaneados junto a instrucciones de texto, util para prototipos de procesamiento documental.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de la precision mixta ponderada por imatrix en un MoE multimodal, comparandolo con las variantes oQ5 y oQ5h del mismo autor.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite medir ganancias de throughput en oMLX frente a la generacion autoregresiva estandar.
- Prototipado de asistentes multimodales en escritorio: integrable en aplicaciones macOS que usen oMLX como backend, con contexto de conversacion gestionado por el tokenizador oficial de Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta metricas de cuantizacion (proporcion de bits por parametro, cobertura de expertos en la calibracion) y no incluye evaluaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria estimada: unos 42 GB de pesos, por lo que se necesita un Mac con mas de 42 GB de memoria unificada; el autor recomienda 64 GB.
- GPU recomendadas: exclusivamente hardware Apple Silicon con memoria unificada (M-series); no se ha validado en GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no en el sentido habitual; requiere Mac con 64 GB o mas de memoria unificada. No cabe en GPUs de 24 GB ni 48 GB.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura.
- Latencia y throughput: no disponibles; no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d9beuD/Qwen4-35B-A3B-oQ5e-mtp | ~56,8 mil M | no disponible | MLX safetensors 5-bit mixto | Apache 2.0 | Cuantizacion imatrix oQe, con MTP y vision |
| d9beuD/Qwen4-35B-A3B-oQ5-mtp | ~56,8 mil M | no disponible | MLX safetensors 5-bit | Apache 2.0 | Variante oQ estandar, misma base |
| d9beuD/Qwen4-35B-A3B-oQ5h-mtp | ~56,8 mil M | no disponible | MLX safetensors 5-bit | Apache 2.0 | Variante con rotacion Hadamard, mismo tamano |
| Qwen/Qwen4-35B-A3B (bf16) | ~56,8 mil M | no disponible | safetensors bf16 | Apache 2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Dependencia estricta de oMLX v0.8.5 o superior; los runtimes MLX estandar no cargan la arquitectura `qwen4_moe`.
- Requiere `trust_remote_code=True` para el tokenizador oficial de Qwen4, lo que implica ejecutar codigo Python del repositorio.
- La cuantizacion a ~5,89 bits puede degradar la precision respecto al bf16 original, especialmente en tareas sensibles; no se aportan evaluaciones que cuantifiquen esa perdida.
- Doce expertos enrutados no recibieron tokens de calibracion y usan cuantizacion estandar, lo que puede introducir heterogeneidad en su comportamiento.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo base, hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado; es un riesgo inherente a los modelos generativos de este tamano.
- Idiomas soportados y longitud de contexto no documentados, lo que dificulta planificar su uso en produccion multilingue o con contextos largos.
- Uso comercial permitido por Apache 2.0, pero la viabilidad practica queda restringida a hardware Apple con memoria unificada abundante.
- Modelo con solo 102 descargas y 0 likes en el momento de la consulta: ecosistema pequeno y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ5: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp
- Variante oQ5h: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5h-mtp
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio del modelo)
- Documentacion del tokenizador: `README-tokenizer.md` (en el repositorio del modelo)
