# code-and-canvas/d1-2B-oQ8e-fp16

## Resumen

d1-2B-oQ8e-fp16 es una cuantizacion de 8 bits del modelo LiquidAI/d1-2B, desarrollada por el usuario code-and-canvas mediante la herramienta oMLX. d1-2B es un modelo de decision de Liquid AI construido sobre LFM3-VL-2B: no es un modelo conversacional al uso, sino un motor que recibe un estado (texto o imagen) junto con preguntas nombradas y devuelve respuestas calibradas en un unico forward pass, sin generar tokens. Esta cuantizacion reduce el peso de 3,8 GB (bf16) a 2,0 GB manteniendo, segun el autor, una deriva indistinguible del ruido de motor.

El modelo es relevante para quienes despliegan flujos de decision sobre Apple Silicon con MLX: permite clasificacion yes/no, eleccion multiple y puntuacion sobre texto e imagenes con latencia de un solo paso. La ficha tecnica del autor incluye un test de deriva de 1.900 items que compara esta cuantizacion con el original bf16 y con los GGUF oficiales de LiquidAI, lo que aporta datos concretos poco habituales en cuantizaciones comunitarias.

La licencia es LFM Open License v1.0 (lfm1.0), que impone restricciones de uso comercial y obliga a identificar el repositorio como derivado modificado. El modelo base tiene 1.918.181.888 parametros y ventana de contexto no disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (transformer multimodal texto-imagen); motor de decision system-one, no generativo |
| Parametros totales | 1.918.181.888 (1,92 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, affine, group size 64) en capas lineales del LM y del vision tower; bf16 en torre de vision, proyector, normas, convoluciones y patchifier; escalas en fp16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B se construye sobre LFM3-VL-2B, un transformer multimodal que procesa texto e imagenes. Su particularidad es que opera como modelo de decision: recibe un estado y un conjunto de preguntas nombradas y produce respuestas calibradas (probabilidades) en un unico forward pass, sin decodificacion autoregresiva ni muestreo. Soporta tipos de pregunta `noul` (si/no), `choice` (eleccion entre opciones) y `score` (puntuacion en niveles), ademas de extraccion de texto, numeros, fechas y cajas, aunque estas ultimas fallan en la version de oMLX probada.

Esta cuantizacion concreta aplica oQ nivel 8 con calibracion imatrix mejorada (1.024 muestras de 512 tokens) sobre el snapshot bf16 de LiquidAI/d1-2B. El autor cuantiza a 8 bits todas las capas lineales del modelo de lenguaje y el embedding, y en un paso separado cuantiza las capas lineales de la torre de vision y el proyector (que oQ deja en F32) a 8 bits, almacenandolos en bf16. Un detalle critico documentado por el autor: el archivo `calibration.json`, que contiene el escalado de temperatura y las tablas de probabilidad de d1, no lo copia oQ automaticamente; sin el, las probabilidades servidas quedan sin calibrar (el argmax no cambia). El repositorio lo incluye. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria yes/no sobre texto y sobre pares texto-imagen.
- Eleccion multiple entre un conjunto de opciones nombradas (por ejemplo, categorias de noticias o clases de imagen).
- Puntuacion ordinal en varios niveles (por ejemplo, sentimiento en 5 niveles).
- Procesamiento de imagenes mediante torre de vision cuantizada a 8 bits.
- Respuestas calibradas: el modelo devuelve un vector de probabilidades por respuesta, no texto generado.
- Sin parametros de muestreo: no hay temperatura, top-p ni generacion de tokens; la respuesta se lee de un unico forward pass.
- Extraccion de texto, numeros, fechas y cajas: teoricamente soportada por d1, pero no funcional en oMLX 0.8.6rc1 segun el autor.
- No es un modelo conversacional ni soporta tool calling, agentes o razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Clasificacion de noticias en produccion: con preguntas de tipo `choice` sobre categorias (AG News), el modelo asigna probabilidades calibradas por categoria en un solo paso, adecuado para enrutado de contenido con umbrales de confianza.
- Moderacion y filtrado binario: preguntas `noul` sobre si un texto cumple una politica permiten decidir con la probabilidad devuelta y fijar umbrales sin generacion de texto.
- Analisis de sentimiento granular: preguntas `score` de 5 niveles sobre resenas o tuits, utiles para paneles de opinion con scores ordinales calibrados.
- Verificacion de afirmaciones sobre pasajes: preguntas `noul` sobre si un pasaje respalda una afirmacion (estilo BoolQ), con la ventaja de que la version oQ8e iguala al bf16 original en contextos largos segun el test del autor.
- Clasificacion de imagenes: preguntas `choice` sobre imagenes de 224 px (CIFAR-10 en el test), util para triaje visual o etiquetado automatico en pipelines de datos.
- Despliegue local en Apple Silicon: al ocupar 2,0 GB en formato MLX, cabe en Macs con memoria unificada modesta y sirve decisiones de baja latencia mediante el endpoint `/v1/systemone` de oMLX, sin necesidad de GPU dedicada.
- Evaluacion de cuantizaciones: el repositorio incluye el test de deriva y los datos comparativos, util como referencia para quien calibre sus propias conversiones oQ u GGUF.

## Benchmarks y rendimiento

El autor publica un test de deriva de 1.900 items fijos (seed 0) sobre cinco tareas: AG News (choice, 400), CIFAR-10 (choice con imagen, 300), SST-2 (yes/no, 400), BoolQ (yes/no sobre pasaje, 400) y SST-5 (score, 400). Compara esta cuantizacion con el bf16 original en el mismo motor y con los GGUF oficiales en llama.cpp.

| Arm | Macro acc % | Pooled acc % | Log-loss | Top-1 agree vs base % | JS vs base (bits) | Mean abs prob shift |
|---|---:|---:|---:|---:|---:|---:|
| base bf16 (MLX) | 85,00 | 84,42 | 0,4091 | n/a | n/a | n/a |
| oQ8e-fp16 (este repo) | 85,05 | 84,47 | 0,4092 | 99,6 | <0,0001 | 0,0031 |
| oQ4e-fp16 | 84,77 | 84,16 | 0,4143 | 98,4 | 0,0012 | 0,0181 |
| GGUF BF16 | 85,05 | 84,47 | 0,4088 | 99,5 | <0,0001 | 0,0024 |
| GGUF Q8_0 | 85,12 | 84,53 | 0,4087 | 99,6 | <0,0001 | 0,0027 |
| GGUF Q4_K_M | 85,48 | 84,89 | 0,4086 | 98,3 | 0,0010 | 0,0173 |
| oQ8e sin calibration.json | 85,05 | 84,47 | 0,4067 | 99,6 | 0,0060 | 0,0440 |
| oQ4e sin calibration.json | 84,63 | 84,05 | 0,4082 | 98,5 | 0,0057 | 0,0416 |

Precision por tarea (%):

| Arm | agnews | cifar10 | sst2 | boolq | sst5 |
|---|---:|---:|---:|---:|---:|
| base | 89,8 | 96,0 | 93,2 | 88,8 | 57,2 |
| oQ8e | 90,0 | 96,0 | 93,2 | 88,5 | 57,5 |
| oQ4e | 90,0 | 96,3 | 93,0 | 87,0 | 57,5 |
| GGUF Q4_K_M | 89,8 | 96,7 | 93,5 | 88,2 | 59,2 |

Hallazgos del autor: con `calibration.json`, oQ8e es indistinguible del bf16 base (deriva igual al ruido de motor; difiere en 5 de 1.900 items). La ganancia de oQ8e sobre oQ4e se concentra en BoolQ (+1,50 pp, p = 0,031 sin correccion) y en log-loss (0,0053 nats mejor), a cambio de 0,8 GB mas. oQ4e queda ligeramente por debajo de GGUF Q4_K_M en pooled (+0,84 pp para Q4_K_M, p = 0,017). No se publican resultados de MMLU, HumanEval ni GSM8K porque el modelo no es generativo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 2,0 GB de pesos en oQ8e-fp16; sumar overhead del runtime MLX y del procesador de vision. En la practica, unos 3-4 GB de memoria libre son suficientes.
- GPU recomendadas: Apple Silicon con MLX (M1 o superior). No se ha validado en CUDA segun la informacion disponible.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o mas; tambien en GPUs de consumo con MLX no aplica, y no hay datos de despliegue CUDA para esta cuantizacion.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior con el motor d1 (mlx-vlm 0.8.1, MLX 0.32.5 probados), sirviendo en `/v1/systemone`. Para el modelo base sin cuantizar existen GGUF oficiales para llama.cpp (b12977 en el test).
- Latencia y throughput: no disponibles de forma numerica; al ser un unico forward pass sin generacion, la latencia por decision es baja, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d1-2B-oQ8e-fp16 (este repo) | 1,92 B | no disponible | safetensors MLX | lfm1.0 | 2,0 GB; deriva indistinguible del bf16 base |
| LiquidAI/d1-2B (bf16) | 1,92 B | no disponible | safetensors | lfm1.0 | 3,8 GB; referencia del test de deriva |
| GGUF Q8_0 oficial | 1,92 B | no disponible | GGUF | lfm1.0 | Para llama.cpp; pooled 84,53 % en el test |
| GGUF Q4_K_M oficial | 1,92 B | no disponible | GGUF | lfm1.0 | Para llama.cpp; pooled 84,89 % en el test |

No se dispone de informacion sobre otros modelos de decision comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto libre ni mantiene dialogos multi-turno; solo responde preguntas estructuradas en un forward pass.
- En oMLX 0.8.6rc1 fallan las preguntas de extraccion de texto, numeros, fechas y cajas, incluso sobre el bf16 original; el autor no las probo.
- Sin `calibration.json` las probabilidades quedan sin calibrar (deriva de 0,004-0,006 bits); es imprescindible conservar ese archivo al reconstruir.
- La licencia LFM Open License v1.0 impone restricciones de uso comercial; revisar el texto antes de desplegar en produccion.
- El repositorio es un derivado modificado segun la seccion 4b de la licencia y no esta afiliado ni respaldado por Liquid AI.
- Riesgo de alucinacion en las probabilidades: aunque el modelo devuelve confianza calibrada, esta puede degradarse fuera de la distribucion de las tareas de calibracion.
- Idiomas soportados no documentados; el test de deriva solo cubre tareas en ingles.
- La cuantizacion a 8 bits de la torre de vision es un paso adicional del autor no cubierto por oQ estandar; su comportamiento en imagenes fuera de CIFAR-10 no esta validado.
- Solo validado en Apple Silicon con MLX; sin soporte documentado para CUDA, vLLM ni TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ8e-fp16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Herramienta oMLX: https://github.com/jundot/omlx
