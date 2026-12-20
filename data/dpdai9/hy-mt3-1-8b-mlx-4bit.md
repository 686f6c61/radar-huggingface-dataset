# dpdai9/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo de traduccion tencent/Hy-MT3-1.8B, desarrollado por Tencent Hunyuan como tercera generacion de su familia de modelos de traduccion automatica. El autor de esta conversion (dpdai9) lo publica para ejecucion en local sobre Apple Silicon, sin modificaciones en los pesos ni en el tokenizer respecto al modelo oficial.

El modelo resuelve el problema de la traduccion automatica multilingue en entornos con recursos limitados: al estar cuantizado a 4 bits con grupos de 64 y cuantizacion afina, el repositorio ocupa aproximadamente 1,0 GB, lo que permite ejecutarlo en Macs con memoria unificada moderada. Soporta traduccion entre chino, ingles, japones, coreano, frances, aleman y espanol, entre otros idiomas.

Su relevancia actual radica en que ofrece una alternativa de traduccion on-device, sin dependencia de APIs externas, bajo licencia Apache 2.0, y compatible con el ecosistema mlx-lm (Python) y mlx-swift-lm (Swift). La arquitectura subyacente es hunyuan_v1_dense, un transformer denso de la familia Hunyuan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 1,8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64, cuantizacion afina (affine) |
| Idiomas soportados | multilingual, zh, en, ja, ko, fr, de, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), archivo model.safetensors de 1.007.776.125 bytes |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura hunyuan_v1_dense, un transformer denso de la familia Hunyuan de Tencent. Esta version concreta es una conversion directa de los pesos bf16 oficiales mediante `mlx-lm 0.32.2` con el comando `mlx_lm convert --hf-path tencent/Hy-MT3-1.8B -q --q-bits 4 --q-group-size 64`, aplicando cuantizacion afina. No se ha realizado ningun ajuste fino ni modificacion de pesos, y se conservan el tokenizer y la plantilla de chat oficiales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original. La model card de esta conversion tampoco detalla innovaciones tecnicas adicionales mas alla de la propia cuantizacion.

## Capacidades

- Traduccion automatica multilingue entre chino, ingles, japones, coreano, frances, aleman y espanol, con soporte adicional de otros idiomas etiquetados como multilingual.
- Generacion de texto orientada a tareas de traduccion mediante instrucciones en lenguaje natural (por ejemplo, traducir un segmento al chino sin explicaciones adicionales).
- Ejecucion local en Apple Silicon mediante MLX, sin necesidad de conexion a red.
- Compatibilidad con mlx-lm (Python, version 0.32 o superior) y mlx-swift-lm (Swift, version 3.32 o superior).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Traduccion on-device en aplicaciones de escritorio para macOS: el modelo puede integrarse en apps nativas mediante mlx-swift-lm para traducir texto entre los siete idiomas soportados sin enviar datos a servidores externos, lo que resulta adecuado para documentos confidenciales.
- Procesamiento por lotes de documentos multilingues en local: con un repositorio de 1,0 GB y cuantizacion de 4 bits, se puede ejecutar en un Mac con memoria unificada moderada para traducir ficheros de texto o subtitulos de forma repetida.
- Traduccion integrada en pipelines de datos: al ser un modelo de pipeline `translation` con licencia Apache 2.0, puede incorporarse en flujos de preparacion de datasets para normalizar contenido entre chino, ingles, japones, coreano, frances, aleman y espanol.
- Prototipado rapido de funcionalidades de traduccion: los desarrolladores pueden evaluar la calidad del modelo base Hy-MT3-1.8B en su propio hardware antes de decidir un despliegue en produccion con la version bf16 o en servidor.
- Traduccion de interfaces de usuario en tiempo de ejecucion: la cuantizacion a 4 bits reduce el coste de memoria, lo que permite cargar el modelo junto a otras tareas en una misma maquina Apple Silicon.
- Investigacion en traduccion automatica de bajo coste: el modelo sirve como punto de partida reproducible (con SHA256 publicada del archivo de pesos) para experimentos de evaluacion de calidad entre idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa aproximadamente 1,0 GB en disco; en memoria unificada de Apple Silicon se requiere espacio adicional para el runtime de MLX y el contexto, aunque no se proporcionan cifras exactas.
- GPU recomendadas: hardware Apple Silicon (Mac con chip M-series); no se documenta soporte para GPUs NVIDIA.
- Cabe en hardware consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no se especifica el minimo exacto.
- Opciones de despliegue: mlx-lm (Python, version 0.32 o superior) y mlx-swift-lm (Swift, version 3.32 o superior). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-MLX-4bit (este) | 1,8B (no verificado) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, ModelScope |
| tencent/Hy-MT3-1.8B (base) | 1,8B (no verificado) | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face, ModelScope |
| Otros modelos de traduccion de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al modelo base tencent/Hy-MT3-1.8B, del que esta version difiere unicamente en la cuantizacion a 4 bits para MLX.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede introducir perdida de calidad en la traduccion frente a los pesos bf16 originales; no se han publicado evaluaciones comparativas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento en dominios especializados.
- La longitud de contexto no esta documentada, lo que limita la planificacion de traducciones de documentos largos.
- El modelo esta orientado a traduccion; no se documentan capacidades de razonamiento general, codigo o agentes.
- El soporte de idiomas se limita a los etiquetados (zh, en, ja, ko, fr, de, es y multilingual); el rendimiento fuera de ese conjunto no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero los derechos de los pesos originales pertenecen a Tencent; el archivo LICENSE.txt se conserva sin cambios.
- Requiere versiones especificas del runtime (mlx-lm >= 0.32 o mlx-swift-lm >= 3.32) por la arquitectura hunyuan_v1_dense.
- El recuento de parametros de 1,8B proviene del nombre del modelo y no ha sido verificado.

## Enlaces

- Hugging Face: https://huggingface.co/dpdai9/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- ModelScope (conversion): https://modelscope.cn/models/dpdai8/Hy-MT3-1.8B-MLX-4bit
- ModelScope (modelo oficial): https://modelscope.cn/models/Tencent-Hunyuan/Hy-MT3-1.8B
