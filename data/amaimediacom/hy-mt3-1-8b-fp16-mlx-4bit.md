# AMAImediacom/Hy-MT3-1.8B-FP16-MLX-4bit

## Resumen

Hy-MT3-1.8B-FP16-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Tencent Hy-MT3-1.8B, un modelo de traduccion automatica neuronal de 1.8 mil millones de parametros desarrollado por Tencent y redistribuido por AMAImediacom como parte de su plataforma NOESIS de doblaje multilingue automatizado. El modelo original emplea la arquitectura HunYuanDenseV1ForCausalLM, un transformer denso orientado a tareas de traduccion, y esta version concreta ha sido empaquetada para inferencia local en Apple Silicon (M1 y posteriores) mediante MLX y Metal.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traduccion de 1.8B en hardware de consumo de Apple con un peso en disco de aproximadamente 917 MB, lo que lo hace viable para pipelines de doblaje y localizacion en local sin depender de servicios en la nube. La cuantizacion utiliza almacenamiento afin de grupo de 4 bits con group_size=128 y dequantizacion en tiempo de ejecucion en MLX, manteniendo los tensores no cuantizados en su precision original (BF16 en su mayoria, segun las cabeceras de safetensors).

Es importante senalar que se trata de un repositorio de terceros con cero descargas y cero likes en el momento de la consulta, y que la informacion disponible sobre el modelo original es limitada: no se publican datos de benchmarks, composicion del dataset de entrenamiento ni detalles de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1ForCausalLM (transformer denso) |
| Parametros totales | 1.8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group_size=128, almacenamiento afin de grupo con dequantizacion en tiempo de ejecucion); tensores no cuantizados en BF16 |
| Idiomas soportados | no disponible (el empaquetado se describe como multilingue para doblaje) |
| Licencia | Apache 2.0 (heredada del repositorio original tencent/Hy-MT3-1.8B) |
| Formato de pesos | safetensors (1 shard: model.safetensors), empaquetado MLX |
| Tamano del repositorio | 917 MB (carpeta local) / 1.0 GB (repo en HF) |
| Libreria / runtime | mlx (mlx_lm para modelos causales/traduccion) |
| Precision de tensores | BF16=579, U32=225 (cabeceras de safetensors); config.json declara bfloat16 |
| Fecha de creacion del repo | 2026-12-22 |
| Fecha de release del modelo original | 2026-11-17 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia HunYuan (clase `HunYuanDenseV1ForCausalLM`), orientado a traduccion automatica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion proporcionada.

La contribucion tecnica de esta version concreta es el proceso de cuantizacion: se trata de una conversion MLX a 4 bits con group_size=128, donde los pesos cuantizados usan almacenamiento afin de grupo con dequantizacion en tiempo de ejecucion, mientras que los tensores no cuantizados, las escalas y los sesgos conservan la precision FP16/BF16 del upstream. El autor advierte explicitamente que los tensores no son exclusivamente FP16 (hay 579 tensores BF16 y 225 tensores U32 en las cabeceras), por lo que la etiqueta "FP16" del nombre debe interpretarse como parte de la serie de releases y no como una descripcion literal de todos los tensores.

## Capacidades

- Traduccion automatica neuronal (tarea principal del modelo base Hy-MT3-1.8B).
- Generacion de texto causal en el runtime `mlx_lm` (`mlx_lm.load` / `generate`).
- Empaquetado con `chat_template.jinja`, lo que indica soporte de plantilla de chat para conversacion multi-turno.
- Integracion en pipelines de doblaje multilingue automatizado (contexto declarado de la plataforma NOESIS).
- Inferencia local en Apple Silicon (M1 y posteriores) mediante MLX y Metal.
- Soporte de cuantizacion 4-bit con dequantizacion en tiempo de ejecucion para reducir huella de memoria.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Traduccion de subtitulos y guiones para doblaje: el modelo base esta orientado a traduccion y se distribuye como parte de una plataforma de doblaje automatizado, por lo que puede integrarse en pipelines que traducen texto de guion antes de la sintesis de voz.
- Localizacion de contenido en equipos de desarrollo con Mac: al ejecutarse en MLX sobre Apple Silicon con un peso de ~917 MB, permite traducir documentacion, cadenas de interfaz o articulos sin enviar datos a la nube.
- Prototipado de pipelines de traduccion en local: util para investigadores que quieren evaluar un modelo de traduccion de 1.8B en un portatil Mac antes de escalar a infraestructura mayor.
- Procesamiento por lotes de textos multilingues en estaciones de trabajo Apple: la cuantizacion 4-bit reduce el consumo de memoria, lo que facilita ejecutar traducciones en paralelo en equipos con memoria unificada limitada.
- Integracion en herramientas de edicion de video o audio en macOS: el formato MLX permite cargar el modelo directamente desde `mlx_lm` sin convertir a GGUF, simplificando el empaquetado en aplicaciones nativas.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de la cuantizacion 4-bit MLX frente al modelo original en tareas de traduccion, aunque no se publican metricas al respecto.
- Generacion de texto causal general: al ser un modelo causal con plantilla de chat, puede usarse para tareas de generacion de texto adicionales, si bien su entrenamiento especifico es de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de BLEU, COMET, MMLU ni de ninguna otra evaluacion, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0.9-1.0 GB de peso en disco para la cuantizacion 4-bit; el consumo en memoria unificada de Apple Silicon sera del orden de 1-2 GB incluyendo overhead del runtime MLX (estimacion, no confirmada por el autor).
- GPU recomendadas: Apple Silicon M1 o posteriores (M1 Max mencionado explicitamente por el autor); no se documenta soporte en GPU NVIDIA o AMD para este empaquetado concreto.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 8 GB o superior; no esta pensado para GPU NVIDIA de consumo en este formato.
- Opciones de despliegue: `mlx_lm` (carga directa con `mlx_lm.load` / `generate`); `mlx_audio` para arquitecturas de voz/TTS si aplica; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-FP16-MLX-4bit (este) | 1.8B (no verificado) | no disponible | Apache 2.0 | safetensors MLX 4-bit | HF (0 descargas) |
| tencent/Hy-MT3-1.8B (original) | 1.8B | no disponible | Apache 2.0 | safetensors (BF16/FP16) | HF (repositorio oficial) |
| Otros modelos de traduccion de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Repositorio de terceros con cero descargas y cero likes: no hay evidencia de uso ni validacion comunitaria de esta cuantizacion concreta.
- La etiqueta "FP16" del nombre no refleja la precision real de todos los tensores: las cabeceras muestran 579 tensores BF16 y 225 U32, y el propio autor lo advierte.
- No se publican benchmarks: se desconoce la perdida de calidad introducida por la cuantizacion 4-bit frente al modelo original.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para pares de idiomas concretos o textos largos.
- Riesgo de alucinacion en traduccion: no hay datos sobre fidelidad, manejo de nombres propios, terminologia tecnica ni comportamiento en dominios especializados.
- Restriccion de plataforma: el empaquetado MLX solo es ejecutable en Apple Silicon; no es portable a GPU NVIDIA/AMD sin reconversion.
- Licencia Apache 2.0 heredada del upstream: permite uso comercial, pero se recomienda verificar el archivo LICENSE incluido y los terminos del repositorio original.
- El modelo esta vinculado a una plataforma comercial (NOESIS) y la model card incluye llamadas a donaciones; no afecta a la licencia pero conviene tenerlo en cuenta al evaluar el proyecto.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluaciones de sesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/Hy-MT3-1.8B-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/tencent/Hy-MT3-1.8B
- Organizacion AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
