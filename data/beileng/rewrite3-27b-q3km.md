# beileng/rewrite3-27b-q3km

## Resumen

rewrite3-27B es un modelo de lenguaje especializado en la reescritura de novelas web chinas, desarrollado por el usuario beileng (aikexue170) a partir de Qwen/Qwen3.8-27B. Su proposito es corregir textos degradados por generacion automatica (lo que el autor llama "AIGC劣化稿", borradores degradados por IA) y convertirlos en prosa fluida, con estilo de autor y sin copiar literalmente el original. El repositorio documentado aqui es la cuantizacion GGUF Q3_K_M, de 13,7 GB, pensada para tarjetas graficas de 16 GB de VRAM.

La innovacion central es un enfoque de "puntuacion JEV": un discriminador externo (jevnovel3 0.8B) asigna a cada frase una probabilidad de ser "mala" (estilo de plantilla IA), y esa senal se usa tanto para construir el dataset de entrenamiento como para evaluar la calidad de la reescritura. El modelo incorpora ademas cabezas MTP (multi-token prediction) para decodificacion especulativa, lo que reduce la latencia en inferencia local.

Con 27.320.697.856 parametros totales y licencia Apache 2.0, es un modelo de nicho: monolingue en chino, orientado a un unico dominio (ficcion web) y con una comunidad muy pequena (365 descargas, 0 likes en el momento de la consulta). No es un modelo de proposito general y su evaluacion publica se limita a las metricas internas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen/Qwen3.8-27B, con cabezas MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | Q3_K_M (este repo), IQ3_XS, Q4_K_M, IQ4_XS, Q8_0, FP8 W8A8, NVFP4 W4A4, BF16 |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (este repo); tambien BF16, FP8 y NVFP4 en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27,3 mil millones de parametros, y se afina para una tarea concreta de reescritura. La model card no detalla la composicion del dataset de preentrenamiento del modelo base ni el numero de tokens utilizados en el ajuste fino. La innovacion arquitectonica documentada es la incorporacion de cabezas MTP (los tensores `blk.32.nextn.*` del GGUF), que permiten decodificacion especulativa con llama.cpp mediante `--spec-type draft-mtp`.

El dataset de ajuste se construyo en varias fases segun el autor. Primero se tomo el dataset de la generacion anterior (rewrite2): 20.000 pares de entrada degradada por IA y salida humana original. Sobre esa base se identificaron tres problemas: tendencia a acortar el texto, falta de cadena de pensamiento que degradaba la generalizacion y una deteccion imprecisa de las "plantillas" de IA. La nueva version introduce jevnovel3 0.8B como clasificador de frases malas, una fase de expansion de detalles con Claude Opus 5.5, dos rondas de correccion dirigida con Spark X 2.6 y Kimi K3 (guiadas por las puntuaciones de jevnovel3) y, finalmente, la generacion de cadenas de pensamiento con Gemini 4 Argon a partir de un banco de plantillas de IA etiquetado por humanos. El resultado es un modelo entrenado para razonar explicitamente por que una frase suena a IA y como reescribirla.

## Capacidades

- Generacion y reescritura de texto en chino, con foco en prosa de ficcion y novelas web.
- Razonamiento con cadena de pensamiento orientado a la tarea de reescritura (etiquetas think), disenado para mejorar la generalizacion y reducir errores logicos.
- Deteccion implicita de "estilo IA" (frases de plantilla, relleno, muletillas) y su sustitucion por prosa mas natural.
- Control de similitud con el original: el modelo esta entrenado para no copiar fragmentos literales (restriccion de no superar 15 caracteres consecutivos copiados).
- Decodificacion especulativa mediante cabezas MTP integradas en el GGUF.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision, audio u otras modalidades: no disponibles.
- Multilingue: no; solo chino.

## Casos de uso

- Limpieza de manuscritos generados por IA: un editor recibe capitulos producidos por otro modelo y los pasa por rewrite3 para eliminar frases de plantilla y relleno, conservando la trama. La puntuacion JEV del autor sirve como metrica objetiva de mejora.
- Reescritura con estilo de autor: dado un texto base y ejemplos del autor objetivo, el modelo reescribe preservando voz y registro, util para editoriales que publican novela web serializada.
- Preprocesado de datasets de ficcion: las plataformas que entrenan modelos de escritura creativa pueden usar rewrite3 para "humanizar" corpus sinteticos antes de incorporarlos a sus pipelines.
- Control de calidad editorial automatizado: combinado con jevnovel3 0.8B como juez, permite construir un bucle de puntuacion-reescritura-repuntuacion que filtra capitulos por debajo de un umbral (por ejemplo, JEV < 0,10).
- Traduccion creativa asistida (chino a chino): normalizacion de registros y estilos entre distintas convenciones de novela web antes de su publicacion en otra plataforma.
- Despliegue local en estaciones de trabajo: con la cuantizacion Q3_K_M (13,7 GB) cabe en GPUs de 16 GB y permite a escritores individuales ejecutar el modelo sin conexion, con decodificacion especulativa MTP para reducir latencia.
- Generacion de variantes de un mismo pasaje: el modelo puede producir varias reescrituras del mismo fragmento con distinto grado de "desvio" respecto al original, utiles para pruebas A/B de estilo.

## Benchmarks y rendimiento

El autor publica una evaluacion interna sobre seis prompts con KV cache en bf16, comparando tres formatos. Las metricas son: JEV medio (menor es mejor), grado de desvio respecto al original (mayor es mejor), longitud maxima de copia literal en caracteres y tiempo medio por muestra.

| Formato | JEV medio | Desvio | Copia max. (caracteres) | Copia total | Longitud media | Tiempo medio |
|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 43 s |

El propio repositorio Q3_K_M no aparece en esta tabla: el autor indica que las cuantizaciones de 3 y 4 bits (Q3_K_M, Q4_K_M, IQ3_XS) aun no se han evaluado con este conjunto. Tampoco hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para este repositorio (Q3_K_M): 13,7 GB de pesos; con contexto de 16k y KV cache en bf16, el autor lo situa como opcion para tarjetas de 16 GB con margen.
- Alternativas de menor huella: IQ3_XS (12,2 GB) para VRAM muy limitada; IQ4_XS (14,4 GB) como opcion "local primero" con mejor calidad y velocidad casi el doble que FP8 segun el autor.
- Alternativas de mayor calidad: FP8 W8A8 (35,9 GB, requiere ~48 GB), BF16 (54,7 GB), Q8_0 (29,0 GB), NVFP4 (19,7 GB, exclusivo de GPU Blackwell).
- GPU recomendadas: para Q3_K_M, RTX 4080/4090 de 16 GB o superiores; para FP8, A100 80 GB, H100 o dos GPU de 24 GB; para NVFP4, tarjetas Blackwell (B200, RTX 50xx).
- Despliegue: llama.cpp nightly b12374 o superior con `llama-server -m rewrite3-27b-Q3_K_M.gguf -c 16384 --n-gpu-layers 99 --spec-type draft-mtp --spec-draft-n-max 3`. Para FP8, BF16 y NVFP4, vLLM con los repositorios correspondientes. Ollama y TGI no estan documentados para este modelo.
- Latencia: el autor reporta 71 s de media para FP8 y 41 s para IQ4_XS en su hardware de prueba, incluyendo el razonamiento y el texto generado en la misma medicion. No hay datos de throughput (tokens/s) desglosados.

## Comparativa con modelos similares

No hay modelos publicos directamente comparables en la informacion disponible: rewrite3-27B es un ajuste de nicho sobre Qwen3.8-27B, sin benchmarks estandar publicados y con evaluacion limitada a metricas internas del autor. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| rewrite3-27B (este) | 27,3 B | no disponible | Apache 2.0 | Reescritura de novela web en chino |
| Qwen3.8-27B (base) | 27,3 B | no disponible | Apache 2.0 | Proposito general, multilingue |
| rewrite2 (generacion anterior) | no disponible | no disponible | no disponible | Reescritura, sin cadena de pensamiento |

No se dispone de datos de rendimiento de rewrite2 ni del modelo base en la tarea especifica para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Monolingue: solo chino (zh); no esta entrenado para castellano ni otros idiomas.
- Dominio estrecho: optimizado para ficcion web china; su comportamiento en texto tecnico, legal o conversacional no esta evaluado.
- Sin benchmarks estandar: no hay resultados de MMLU, HumanEval ni similares; la unica evidencia de calidad son las metricas internas del autor sobre seis prompts.
- Riesgo de alucinacion en detalles: el proceso de entrenamiento incluye "expansion de detalles" con modelos externos, lo que puede introducir informacion no presente en el original. El autor advierte que el modelo a veces "alarga" el texto; recomienda fijar la longitud en el prompt.
- Copia literal: aunque la restriccion interna prohibe copiar mas de 15 caracteres consecutivos, la evaluacion muestra copias maximas de 25-31 caracteres en los formatos medidos, por lo que la garantia no es absoluta.
- Comunidad y mantenimiento: 365 descargas y 0 likes; el autor es un particular y no hay garantia de soporte a largo plazo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado (la model card declara Apache 2.0 para el conjunto).
- Dependencia de versiones concretas: el MTP requiere llama.cpp nightly b12374 o superior; NVFP4 requiere GPU Blackwell.
- El contenido de la model card incluye HTML embebido y emojis; no se ha verificado la integridad del README mas alla del texto extraido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite3-27b-q3km
- Repositorios hermanos del autor: https://huggingface.co/aikexue170/rewrite3-27b-bf16, /rewrite3-27b-q8_0, /rewrite3-27b-fp8, /rewrite3-27b-nvfp4, /rewrite3-27b-iq4xs, /rewrite3-27b-q4km, /rewrite3-27b-iq3xs
- Espejo en ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
