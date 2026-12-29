# chuanzai/Hy-MT3-1.8B-4bit

## Resumen

Hy-MT3-1.8B-4bit es una conversion local en formato MLX del modelo de traduccion Tencent Hy-MT3-1.8B, cuantizada a 4 bits (affine, group size 64) mediante `mlx-lm` 0.32.2. La publica el usuario chuanzai en Hugging Face y esta pensada para ejecutar tareas de traduccion automatica y generacion de texto en hardware Apple Silicon, sin depender de infraestructura en la nube.

El modelo original es un transformer denso de 1.8B parametros especializado en traduccion multilingue, con cobertura de mas de 100 idiomas, incluido el castellano. Esta version 4-bit reduce el espacio en disco a aproximadamente 1,0 GB (tamano del repositorio), lo que permite cargarlo en portatiles y equipos de sobremesa con memoria unificada.

Su relevancia ahora radica en la combinacion de licencia Apache 2.0, amplia cobertura linguistica y un formato de pesos optimizado para el ecosistema MLX, que facilita prototipar pipelines de traduccion y generacion de texto localmente en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 1.8B (segun nombre del modelo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group size 64) |
| Idiomas soportados | Mas de 100 idiomas, entre ellos zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan, identificado en el repositorio como `hunyuan_v1_dense`, con 1.8B parametros. Esta orientado a traduccion automatica y generacion de texto, y acepta conversaciones multi-turno (`pipeline: text-generation`, `conversational`).

No se dispone de datos publicados en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion se realizo con `mlx_lm.convert` a 4 bits en modo affine con group size 64, un esquema habitual que reduce el peso de los parametros manteniendo una calidad cercana a la del modelo original en bf16.

## Capacidades

- Traduccion automatica multilingue en mas de 100 idiomas, incluido el castellano.
- Generacion de texto general y modo conversacional multi-turno.
- Especializacion en tareas de traduccion y transliteracion entre idiomas de cobertura amplia.
- Ecosistema MLX para ejecucion local en Apple Silicon.
- Capacidades de tool calling: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Traduccion local en macOS: desplegar un servidor MLX con `mlx_lm.server` y traducir documentos o mensajes sin enviar datos a servicios en la nube.
- Traduccion en portatiles Apple Silicon: al ocupar aproximadamente 1 GB en disco, puede cargarse en Macs con memoria unificada limitada.
- Traduccion multilingue de contenidos en produccion: cubrir mas de 100 idiomas con un unico modelo y licencia Apache 2.0, sin coste de licencia.
- Prototipado de pipelines de traduccion: integrar el modelo por API HTTP local en scripts de procesamiento de textos y evaluar calidad antes de escalar a un despliegue mayor.
- Traduccion de documentacion tecnica: usar el modelo en un flujo automatizado que traduzca READMEs, manuales y notas de version a varios idiomas.
- Asistencia a conversaciones multilingues: mantener dialogos multi-turno con usuarios que escriben en distintos idiomas, empleando el modo conversacional del modelo.
- Investigacion y evaluacion comparativa: reproducir experimentos de traduccion con un modelo abierto de 1.8B y comparar frente a otros sistemas en entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB en 4-bit segun el tamano del repositorio; el modelo en bf16 ocuparia mas, pero no se dispone de la cifra exacta.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4) por el formato MLX; GPU NVIDIA no son el objetivo principal de esta conversion.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada moderada; en GPUs NVIDIA el formato MLX no es directamente compatible.
- Opciones de despliegue: `mlx_lm.server` para servir el modelo por HTTP; el modelo original en bf16 puede ejecutarse con otros frameworks segun la documentacion de Tencent.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-4bit (este) | 1.8B (4-bit) | no disponible | MLX safetensors | Apache 2.0 | Conversion local para Apple Silicon |
| tencent/Hy-MT3-1.8B | 1.8B | no disponible | safetensors bf16 | Apache 2.0 | Modelo base oficial |
| Otros modelos de traduccion de ~1-2B | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion comparativa en la fuente |

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede producir perdida de calidad respecto al modelo original en bf16; no se han publicado evaluaciones de esa perdida.
- Riesgo de alucinacion y errores de traduccion, especialmente en idiomas de baja representacion dentro de los mas de 100 cubiertos.
- No se dispone de datos sobre sesgos ni sobre el rendimiento por idioma.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que conviene validar con textos largos.
- El formato MLX esta orientado a Apple Silicon; el despliegue en GPUs NVIDIA requiere el modelo base en otro formato.
- La licencia Apache 2.0 permite uso comercial, pero el modelo original y los pesos pertenecen a Tencent Hunyuan y conviene revisar los terminos del modelo base.
- El repositorio registra 0 descargas y 0 likes, y es una conversion de terceros; se recomienda verificar la integridad de los pesos mediante el SHA-256 publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chuanzai/Hy-MT3-1.8B-4bit
- Modelo base en Hugging Face: https://huggingface.co/tencent/Hy-MT3-1.8B
- Modelo base en ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy-MT3-1.8B
