# JJchih/Qwen4-35B-A3B-Uncensored-zhTW-oQ6e

## Resumen

Qwen4-35B-A3B-Uncensored-zhTW-oQ6e es una cuantizacion en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario JJchih. Se trata de una variante "abliterated" (con los mecanismos de rechazo atenuados mediante ablation direccional) del modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. Esta version concreta anade una capa de control de idioma que fuerza respuestas en chino tradicional de Taiwan mediante plantilla de chat y lista de supresion de tokens.

El modelo se distribuye como cuantizacion oQ6e (MLX affine de precision mixta, nivel 6 con refinamiento "enhanced"), generada con oMLX 0.8.5. El repositorio ocupa 48,7 GB en 10 shards de safetensors, con pesos almacenados en BF16 y 3.260 tensores indexados (76 de ellos correspondientes a MTP, multi-token prediction). Esta pensado para ejecucion en Apple Silicon mediante la libreria MLX y el runtime oMLX.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantizacion de un MoE de gran tamano para hardware de consumo Apple; por otro, ilustra las tecnicas de "abliteration" y de control de idioma en tiempo de inferencia. Cabe senalar que el autor declara explicitamente que esta variante oQ6e no ha sido probada de forma independiente en inferencia, por lo que las garantias de comportamiento son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con pesos MTP |
| Parametros totales | 56.823.261.843 (segun safetensors del repo); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible (la model card menciona "millon de tokens" solo como prueba no realizada) |
| Tipos de cuantizacion | oQ6e (MLX affine de precision mixta, oq_level=6, enhanced=true); pesos almacenados en BF16 |
| Idiomas soportados | Chino tradicional de Taiwan forzado por plantilla; capacidades multilingues heredadas del base (no detalladas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (10 shards, 48.717.122.661 bytes), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con mezcla de expertos. Segun la model card, la variante Uncensored aplica "directional ablation" sobre 78 tensores residual writer de las capas 8 a 33 para eliminar el comportamiento de rechazo. Esta es una afirmacion del autor upstream, no verificada de forma independiente en este repositorio.

Sobre esa base, JJchih aplica una cuantizacion oQ6e mediante la herramienta `quantize_oq_streaming` de oMLX 0.8.5. El proceso uso el dataset de calibracion `oqe_code_multilingual` con 1.024 muestras, generando 785 elementos de calibracion. De los 31.488 expertos, 12 no fueron activados por las muestras (el informe marca `coverage_sufficient=false`). Se refinaron 722 tensores y el cuantizador reporto una reduccion del error Hessiano del 10,07% (metrica interna del cuantizador, no del rendimiento del modelo). Ademas, se integro un `chat_template.jinja` que inyecta instrucciones de estilo taiwanes y un `generation_config.json` con 27.618 tokens suprimidos (SHA-256 `6777665e...`). No se realizo ningun fine-tuning sobre los pesos: el control de idioma es puramente de inferencia.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen4.
- Capacidad multimodal image-text-to-text (segun pipeline_tag del repositorio).
- Razonamiento y generacion de codigo (el dataset de calibracion es de codigo multilingue, lo que sugiere soporte para lenguajes de programacion).
- Salida forzada en chino tradicional de Taiwan con vocabulario local, independientemente del idioma o variante de entrada.
- Comportamiento "uncensored": el autor upstream declara la eliminacion de rechazos mediante ablation, aunque no hay verificacion independiente en esta version.
- Soporte de pesos MTP (multi-token prediction) conservados en la cuantizacion, lo que podria habilitar decodificacion especulativa en runtimes compatibles.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional en chino tradicional de Taiwan: el modelo aplica automaticamente estilo y lexico taiwanes mediante la plantilla de chat, util para productos dirigidos a ese mercado sin necesidad de prompts de sistema adicionales.
- Prototipado local en Apple Silicon: al estar en formato MLX y pesar 48,7 GB, puede ejecutarse en equipos con memoria unificada suficiente (Mac Studio, MacBook Pro de gama alta) sin GPU dedicada.
- Investigacion sobre abliteration: sirve como caso de estudio para analizar como la ablation direccional y la cuantizacion interactuan en modelos MoE.
- Generacion de codigo en entornos locales: el dataset de calibracion orientado a codigo multilingue sugiere buen comportamiento en tareas de programacion, aunque no hay benchmarks que lo confirmen.
- Procesamiento de imagenes y texto combinados: el pipeline image-text-to-text permite tareas de descripcion o extraccion de informacion de imagenes, sujeto a validacion.
- Evaluacion de tecnicas de control de idioma en inferencia: el uso de plantilla de chat mas lista de supresion de tokens es un patron reutilizable para forzar variantes linguisticas sin reentrenar.
- Experimentacion con cuantizacion de precision mixta: el informe `oq_imatrix_report.json` documenta el proceso y puede servir de referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el autor solo verifico de forma independiente las variantes oQ4e (original y Uncensored), y que esta version oQ6e no ha sido cargada ni probada en inferencia. Tampoco se han reproducido los tests de rechazo del modelo BF16 upstream.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 48,7 GB en disco; en MLX los pesos se cargan en memoria unificada, por lo que se recomienda al menos 64 GB de RAM unificada para dejar margen al contexto y a la cache KV.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). No esta pensado para GPUs NVIDIA/AMD.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no en GPUs de consumo con VRAM dedicada de 24 GB o menos.
- Opciones de despliegue: oMLX 0.8.5 o superior (runtime previsto por el autor), libreria MLX. Otros motores (llama.cpp, vLLM, TGI, Ollama) no estan verificados y probablemente no lean la configuracion de idioma integrada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-zhTW-oQ6e | 56,8B totales (3B activos) | no disponible | Apache-2.0 | MLX safetensors | Cuantizado oQ6e, control zh-TW, sin pruebas independientes |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B (3B activos) | no disponible | Apache-2.0 | safetensors BF16 | Base directa, sin cuantizar, sin control de idioma |
| Qwen/Qwen4-35B-A3B | ~35B (3B activos) | no disponible | Apache-2.0 | safetensors | Modelo original con rechazos intactos |

## Limitaciones y advertencias

- La variante oQ6e no ha sido probada en inferencia por el autor; solo se confirma que el artefacto de cuantizacion se genero correctamente.
- No se ha verificado el comportamiento de rechazo tras la cuantizacion; el propio autor advierte que la cuantizacion puede debilitar el efecto de la ablation.
- El control de idioma se basa en plantilla de chat y supresion de 27.618 tokens; la mascara actua a nivel de token individual y no garantiza bloquear todas las combinaciones entre tokens.
- El proceso de calibracion no cubrio 12 de los 31.488 expertos (`coverage_sufficient=false`), lo que puede introducir degradacion localizada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; el modelo base Qwen4 puede presentar sesgos propios no evaluados aqui.
- El modelo esta disenado para evadir rechazos, lo que implica un riesgo elevado de generar contenido inapropiado o danino; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a la licencia original de Qwen; conviene revisar los terminos del modelo base.
- Compatibilidad limitada: la integracion de idioma solo esta prevista para oMLX; otros runtimes pueden ignorar la configuracion.
- No hay datos sobre rendimiento en contextos largos ni estabilidad en ejecuciones prolongadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JJchih/Qwen4-35B-A3B-Uncensored-zhTW-oQ6e
- Modelo base directo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio splash (mencionado en la model card): https://github.com/incoai/splash
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
