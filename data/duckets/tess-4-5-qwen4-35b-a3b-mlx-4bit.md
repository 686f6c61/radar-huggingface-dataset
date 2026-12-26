# Duckets/Tess-4.5-Qwen4-35B-A3B-MLX-4bit

## Resumen

Tess-4.5-Qwen4-35B-A3B-MLX-4bit es una conversion a formato MLX en cuantizacion MXFP4 de 4 bits del modelo Tess-4.5-Qwen4-35B-A3B, un fine-tune orientado a programacion agentica creado por Migel Tissera (Continuity Research) sobre la base Qwen4-35B-A3B de Qwen. La conversion la firma Duckets y se publica con licencia Apache-2.0.

El modelo conserva la arquitectura Qwen4 MoE (`qwen4_moe`) y anade capacidades de vision, por lo que su pipeline declarado es image-text-to-text. Su interes practico para desarrolladores que trabajan en Apple Silicon reside en que permite ejecutar un modelo de 35B de parametros totales con cuantizacion de 4 bits (4,346 bits por peso de media) en un unico equipo, sin depender de CUDA, gracias a la libreria mlx y a mlx-vlm 0.8.6.

La relevancia del modelo esta en el ajuste fino: segun la model card del autor del fine-tune, Tess-4.5 obtiene 128/150 Pass@1 en BenchLocal, 3,3 puntos por encima del modelo base, generando aproximadamente un 30 % menos de tokens. Solo se entrenaron las proyecciones lineales y la capa lm_head; la tabla PLE de n-gramas, la torre de vision, la capa MTP, las configuraciones y el tokenizador son identicos bit a bit a los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`model_type: qwen4_moe`), con torre de vision y tabla PLE de n-gramas |
| Parametros totales | 35B en el backbone mas 20,5B en la tabla PLE (segun la model card de la conversion) |
| Parametros activos | A3B (aproximadamente 3B activos, segun la nomenclatura del modelo base; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 de 4 bits con group size 32; 4,346 bits por peso de media; router MoE y gates de expertos compartidos mantenidos en affine 8-bit; torre de vision en BF16 |
| Idiomas soportados | Ingles (etiqueta `en` en la model card; lista completa de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en 6 shards (30,4 GB, 2.449 claves: 2.116 de `language_model.`, 333 de la torre de vision, 0 de `mtp`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Qwen4 MoE con mezcla de expertos, complementada con una torre de vision para entrada de imagen y una tabla PLE (probablemente embeddings de n-gramas, segun la nomenclatura de la model card) de 20,5B de parametros. El proceso de cuantizacion convierte el modelo de lenguaje, incluida la tabla PLE, a MXFP4 de 4 bits con group size 32 mediante mlx-vlm 0.8.6, que soporta `qwen4_moe` de forma nativa sin necesidad de parches de arquitectura. La torre de vision se mantiene en BF16.

El fine-tune de Tess-4.5 se realizo sobre la version completa en BF16 del modelo base, en la revision `7c17f404f91ee214f9e7a123b559789876b99333`. Segun la model card, solo se entrenaron las proyecciones lineales y lm_head; el resto de componentes (tabla PLE, torre de vision, capa MTP y tokenizador) no se modificaron. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La conversion elimina por diseno los tensores `mtp.*` del modelo principal, por lo que no se incluye un drafter MTP independiente. La configuracion de muestreo coincide con el `generation_config.json` del modelo fuente: temperatura 1.0, top_p 0.95 y top_k 20. El esfuerzo de razonamiento se controla desde la plantilla del modelo con los niveles low, high, xhigh y off; la model card del fine-tune recomienda `high` por defecto y `xhigh` para tareas dificiles.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y aritmetico: verificado con "17 x 23" (respuesta 391) y raiz cuadrada de 169 (respuesta 13), con bloque think limpio y terminacion normal.
- Razonamiento con esfuerzo configurable mediante etiquetas think y niveles low, high, xhigh y off en la plantilla del prompt.
- Vision: procesa imagenes y texto (pipeline image-text-to-text); verificado con una imagen de prueba de color rojo solido, respondiendo "red".
- Tool calling / function calling en formato estandar de Qwen: verificado con una herramienta `Bash` declarada, emitiendo la llamada `<tool_call><function=Bash><parameter=command>ls -la</parameter></function></tool_call>`.
- Generacion de codigo: respuestas de codigo de aproximadamente 900 tokens a temperatura 0, coherentes y sin bucles de repeticion observados.
- Razonamiento agentico multi-paso: el modelo esta ajustado para tareas de programacion agentica, aunque la model card advierte de un modo de fallo conocido de la familia Qwen4 consistente en bucles en sesiones agenticas largas que reinyectan razonamiento previo en el historial.
- Capacidad multilingue limitada, con etiqueta `en` como unico idioma declarado.

## Casos de uso

- Asistente de programacion en local para desarrolladores en Apple Silicon: el modelo puede ejecutarse en un Mac con chip de la serie M mediante mlx-vlm y responder consultas de codigo con respuestas de aproximadamente 900 tokens coherentes, lo que permite integrarlo en flujos de trabajo de edicion de codigo sin enviar datos a la nube.
- Agentes de terminal con tool calling: al emitir llamadas en formato Qwen para herramientas declaradas como Bash, puede usarse en pipelines de automatizacion local para ejecutar comandos, listar directorios y encadenar acciones sobre el sistema de archivos.
- Analisis de capturas y diagramas: gracias a la torre de vision y al pipeline image-text-to-text, puede describir o interpretar imagenes sencillas, util para extraer informacion de capturas de pantalla o diagramas tecnicos.
- Razonamiento matematico asistido: con el nivel de esfuerzo de razonamiento configurable (`high` o `xhigh`), puede resolver operaciones y problemas aritmeticos en aplicaciones educativas o de calculo rapido dentro de asistentes conversacionales.
- Prototipado de aplicaciones de IA generativa: la licencia Apache-2.0 y la disponibilidad de pesos cuantizados en MLX permiten integrar el modelo en prototipos de aplicaciones de escritorio macOS sin restricciones de licencia comercial.
- Experimentacion en investigacion con modelos MoE cuantizados: el modelo sirve como referencia reproducible para evaluar cuantizacion MXFP4 de un MoE de 35B con tabla PLE y torre de vision, comparando comportamiento frente al release BF16.
- Despliegue conversacional en LM Studio o herramientas compatibles con MLX: aunque no se ejecuto una prueba especifica de carga en LM Studio para esta build, la model card documenta que la familia se sirve en LM Studio a traves del paquete Splash.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la del modelo fuente (Tess-4.5 fine-tune) en BenchLocal: 128/150 Pass@1, 3,3 puntos por encima del modelo base, con aproximadamente un 30 % menos de tokens generados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y no hay mediciones especificas de rendimiento de esta conversion MLX 4-bit mas alla de las verificaciones funcionales descritas en la model card.

## Requisitos de hardware

- VRAM/tamano en disco: el repositorio ocupa 30,4 GB en 6 shards safetensors, por lo que se requiere al menos ese espacio de almacenamiento y una cantidad similar de memoria unificada para cargar todos los pesos.
- GPU recomendadas: la conversion esta verificada en un Apple M5 Max con mlx-vlm 0.8.6. No aplica a GPUs NVIDIA dado que el formato es MLX (safetensors cuantizados para Apple Silicon); no se dispone de datos para A100, H100 o RTX 4090.
- Compatibilidad con hardware de consumo: si cabe en equipos Apple Silicon con memoria unificada suficiente (al menos los 30,4 GB de pesos mas margen de trabajo); no se ha medido la memoria exacta en ejecucion.
- Opciones de despliegue: mlx-vlm 0.8.3 o superior (verificado con 0.8.6), Unsloth Studio y la via del paquete Splash para LM Studio. Los archivos `.py` del repositorio fuente no son necesarios y no se requiere `trust_remote_code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-Qwen4-35B-A3B-MLX-4bit (este) | 35B totales + 20,5B PLE, A3B activos | no disponible | 128/150 Pass@1 en BenchLocal (segun la model card del fine-tune fuente) | Apache-2.0 | Hugging Face, mlx-vlm, Unsloth Studio, via Splash para LM Studio |
| migtissera/Tess-4.5-Qwen4-35B-A3B (fuente BF16) | 35B + 20,5B PLE | no disponible | 128/150 Pass@1 en BenchLocal | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B A3B | no disponible | Referencia de BenchLocal (3,3 pts por debajo de Tess-4.5) | Apache-2.0 (segun la model card de la conversion) | Hugging Face |
| Duckets/Qwen4-35B-A3B-MLX-mxfp4 | 35B A3B (misma arquitectura) | no disponible | no disponible | Apache-2.0 (no confirmado en la informacion disponible) | Hugging Face |

No se dispone de datos sobre el contexto de ninguno de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de bucles de repeticion en sesiones agenticas largas: la model card advierte de un modo de fallo conocido de la familia Qwen4 cuando se reinyecta razonamiento previo en el historial de la conversacion; la model card remite al README del paquete Splash para las mitigaciones.
- Sesgos conocidos: no se describen sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se aportan evaluaciones de tasa de alucinacion; el modelo es un fine-tune de razonamiento/codigo y debe tratarse con cautela en produccion sin validacion adicional.
- Idiomas: la model card solo declara ingles (`en`); el rendimiento en castellano u otros idiomas no esta evaluado.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Restriccion de licencia: Apache-2.0 permite uso comercial con atribucion; el credito corresponde a Migel Tissera (fine-tune), Qwen (modelo base) y mlx-vlm (herramientas de conversion).
- El modelo no incluye drafter MTP independiente; la capa MTP se elimino en la conversion.
- La carga en LM Studio no se verifico para esta build concreta en el momento de la publicacion; la familia se sirve en LM Studio a traves del paquete Splash.
- Es un formato exclusivo para MLX: no puede usarse directamente con stacks de inferencia CUDA como vLLM o llama.cpp en su estado actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/Tess-4.5-Qwen4-35B-A3B-MLX-4bit
- Modelo base (fine-tune BF16): https://huggingface.co/migtissera/Tess-4.5-Qwen4-35B-A3B
- Modelo fuente de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete Splash (drafter DFlash2 y soporte LM Studio): https://huggingface.co/Duckets/Tess-4.5-Qwen4-35B-A3B-Splash
- Conversion de la base a MLX mxfp4: https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4
