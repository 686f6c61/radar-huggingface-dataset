# Jundot/ERNIE-5.5-Flash-Preview-oQ2h-mtp

## Resumen

ERNIE-5.5-Flash-Preview-oQ2h-mtp es una cuantizacion de precision mixta del modelo Baidu ERNIE-5.5-Flash-Preview, un transformer de mezcla de expertos (MoE) con 280.000 millones de parametros totales y 14.000 millones activos, y una ventana de contexto de hasta 1 millon de tokens. La cuantizacion la publica el usuario Jundot mediante su herramienta oQ (oMLX), y esta pensada para ejecucion en hardware Apple Silicon a traves de la libreria MLX.

La ficha corresponde a un checkpoint en formato oQh (oQh v1, marcado como legacy), una variante de baja precision que aplica una transformacion de Hadamard a los pesos de los expertos enrutados antes de cuantizarlos. El resultado es una media efectiva de 2,746 bits por peso en el modelo de lenguaje (2,858 bits incluyendo el cabezal DSpark), con un tamano de repositorio de 107 GB.

Su relevancia actual reside en que permite desplegar un modelo MoE de escala frontier con contexto de 1M tokens en un formato que cabe en equipos con memoria unificada de gama alta, incorporando ademas un cabezal de decodificacion especulativa (DSpark, MTP) que acelera la generacion. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con cabezal MTP/DSpark para decodificacion especulativa |
| Parametros totales | 279.592B en el modelo de lenguaje; 299.559B incluyendo el cabezal DSpark |
| Parametros activos | 14B |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | oQh 2-bit (escala por fila), oQh 3-bit (escala por fila), MXFP4 grupo 32, MXFP8 grupo 32, BF16, FP32; media efectiva de 2,858 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con codigo Python de chat incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 280.000 millones de parametros totales y 14.000 millones activos por token, disenado por Baidu. La cuantizacion oQ2h parte del presupuesto oQ2, que asigna codigos afines de 2 bits a todos los expertos enrutados, y redistribuye el espacio: las 42 proyecciones down de los expertos enrutados usan codigos oQh de 3 bits, mientras que las proyecciones gate y up usan 3 bits en 10 capas y 2 bits en las otras 32. El resto de pesos conserva su formato original: atencion, experto compartido y proyecciones latentes en MXFP8; expertos del borrador DSpark en MXFP4; embeddings, cabezal de vocabulario, normas, routers y mapeos de hiperconexion en BF16 o FP32.

La innovacion tecnica principal es la rotacion de Hadamard aplicada a los pesos de los expertos enrutados antes de cuantizar. Al rotar los pesos, cada fila necesita una sola escala en lugar de una escala y un offset por cada 64 pesos, lo que libera espacio que se reinvierte en codigos de 3 bits para 62 de los 126 tensores de expertos enrutados. Los expertos enrutados ocupan 78,75 GiB, el mismo espacio que los expertos afines de 2 bits del plan oQ2e del que parte. El checkpoint incluye el cabezal DSpark, que oMLX Lightning MTP emplea para decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base ERNIE-5.5-Flash-Preview.
- Procesamiento de contexto largo de hasta 1.000.000 de tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante el cabezal DSpark (MTP), que acelera la generacion en oMLX Lightning MTP.
- Capacidades de codigo: la evaluacion de calidad incluye un conjunto de codigo Python con un 93,2% de acuerdo top-1 con la version FP4.
- Capacidades multilingues parciales: la evaluacion de calidad cubre 7 idiomas mediante los conjuntos FLORES+ y Aya.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 1M tokens de contexto, lo que permite cargar libros tecnicos, expedientes completos o bases de codigo enteras en una sola pasada sin fragmentacion.
- Generacion de codigo en local sobre Apple Silicon: con un 93,2% de acuerdo top-1 con la version FP4 en codigo Python, es viable para autocompletado y generacion de funciones en entornos de desarrollo con hardware Apple de gama alta.
- Traduccion y procesamiento multilingue: los conjuntos de evaluacion FLORES+ y Aya en 7 idiomas indican uso realista en tareas de traduccion y resumen multilingue, con la salvedad de la perdida de calidad frente a cuantizaciones mayores.
- Asistentes conversacionales de contexto largo: la ventana de 1M tokens permite mantener historiales de conversacion muy extensos sin truncar, util en atencion al cliente especializada o soporte tecnico.
- Prototipado e investigacion en Mac: al ejecutarse con MLX y oMLX, sirve para experimentar con un MoE de 280B en estaciones de trabajo Apple sin depender de GPUs NVIDIA.
- Evaluacion de tecnicas de cuantizacion: el checkpoint es un caso de estudio de cuantizacion de precision mixta con rotacion de Hadamard, util para investigadores que comparan perdida de calidad frente a tamano.
- Generacion aumentada por recuperacion (RAG) sobre corpus grandes: el contexto de 1M tokens reduce la necesidad de recuperacion fina en corpus de tamano medio.

## Benchmarks y rendimiento

La model card proporciona divergencia KL frente a la version FP4 del modelo base (menor es mejor), junto con el acuerdo top-1. Los tamanos excluyen el borrador DSpark.

| Build | Tamano | KL FLORES+ | KL Aya | KL codigo | Top-1 FLORES+ | Top-1 Aya | Top-1 codigo |
|---|---|---|---|---|---|---|---|
| oQ3e | 120,9 GiB | 0,076 | 0,18 | 0,022 | 88,7% | 88,0% | 95,7% |
| oQ2h | 89,4 GiB | 0,20 | 0,47 | 0,065 | 82,2% | 80,7% | 93,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 107 GB; el modelo de lenguaje cuantizado ocupa 89,37 GiB y el borrador DSpark 10,29 GiB.
- Requiere memoria unificada suficiente para cargar el checkpoint completo: en la practica, equipos Apple Silicon con 128 GB o mas de memoria unificada.
- Requiere oMLX 0.8.5.dev1 o posterior; versiones anteriores no pueden cargar el formato oQh.
- Es necesario activar Trust Remote Code en la configuracion del modelo en oMLX, ya que el chat se renderiza con codigo Python incluido en el repositorio.
- No esta pensado para GPUs NVIDIA ni para vLLM, llama.cpp, Ollama o TGI: la libreria es MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamano del checkpoint y por estar orientado a MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-oQ2h-mtp | 280B totales / 14B activos | 1M tokens | oQh 2/3-bit mixta (2,858 bits/peso) | Apache 2.0 | Hugging Face, MLX |
| ERNIE-5.5-Flash-Preview (base) | 280B totales / 14B activos | 1M tokens | FP4 (referencia) | Apache 2.0 | Hugging Face |
| oQ3e (misma familia) | 280B totales / 14B activos | 1M tokens | oQh 3-bit (120,9 GiB) | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion oQ2h presenta una divergencia KL de 2,6 a 3,0 veces mayor que oQ3e en FLORES+, Aya y codigo, con un acuerdo top-1 de solo 82,2% en FLORES+ y 80,7% en Aya; la perdida de calidad es significativa frente a la version FP4.
- Es un checkpoint marcado como legacy (oQh v1); el autor anuncia una actualizacion al formato oQh trellis (oQh v2).
- Requiere oMLX 0.8.5.dev1 o superior y Trust Remote Code activado, lo que implica ejecutar codigo Python del repositorio.
- Solo es compatible con MLX; no se puede desplegar en ecosistemas CUDA, vLLM, llama.cpp, Ollama o TGI.
- Los idiomas soportados no estan documentados de forma explicita; la evaluacion cubre 7 idiomas pero no se especifica la cobertura completa.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni comportamiento en produccion del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar el LICENSE del repositorio.
- El modelo base no documenta en esta ficha el dataset de entrenamiento ni el proceso de alineacion, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jundot/ERNIE-5.5-Flash-Preview-oQ2h-mtp
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
