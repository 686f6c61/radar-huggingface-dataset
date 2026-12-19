# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v2

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-256GB-v2 es una cuantizacion comunitaria del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `botdevhq` y optimizada para ejecutarse en Apple Silicon de 256 GB de memoria unificada (concretamente en un Mac Studio con Apple M5 Ultra). El objetivo es hacer caber el modelo completo, incluidos los 384 expertos de todas las capas, en una maquina de 256 GB sin podar expertos, manteniendo la torre de vision, las cabezas especulativas nativas DSpark y la tabla `engram/` sin modificar.

La entrega se realiza en shards `safetensors` estandar de Hugging Face para la libreria `mlx`, con una disposicion hibrida: 212,83 GiB de pesos residentes en GPU/RAM y 189 GiB de la tabla `engram/` residiendo en SSD mediante enlace simbolico. El autor reporta 0/633 cambios de token confiables frente al original de 512 GB, contexto configurado de 256K y retrieval de aguja unica verificado hasta 237.177 tokens en una sola maquina.

Es relevante porque demuestra que un modelo de gran escala puede servirse en hardware de consumo profesional Apple con cuantizacion de 7 bits por bloque, manteniendo calidad casi identica al checkpoint original y con throughput utilizable (71-88 tok/s en modo individual, hasta 145,70 tok/s agregados con 8 streams segun el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DeepSeek V4.1 (familia `deepseek_v41`), con expertos MoE, torre de vision y cabezas especulativas DSpark; no se detalla la configuracion exacta de capas |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y el autor advierte de no inferirlo del tamano de pesos) |
| Parametros activos | no disponible (se mencionan 384 expertos por capa, sin cifra de parametros activos) |
| Longitud de contexto | 262.144 tokens configurados; retrieval de aguja unica verificado hasta 237.177 tokens |
| Tipos de cuantizacion | Cuantizacion propietaria del autor: 7 bits (128 estados), Block-LDLQ de una pasada con Hadamard solo en entrada, representacion `SWAR-Trellis128`; layout hibrido caliente/frio en `safetensors` |
| Idiomas soportados | no disponible como lista oficial; el autor reporta evaluacion en ingles, DE/FR/ES/IT y CJK (ZH/JA/KO) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (shards MLX); tabla `engram/` separada en SSD |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, de arquitectura DeepSeek V4.1 con mezcla de expertos (MoE), torre de vision y cabezas especulativas nativas DSpark para decodificacion especulativa. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion de esta publicacion es la cuantizacion: el autor aplica un cuantizador de 7 bits (128 estados) con Block-LDLQ de una pasada y transformada de Hadamard solo en la entrada, junto con una representacion de pesos `SWAR-Trellis128` que adapta unicamente el codebook entero Q3 SWAR del proyecto FITQ (Apache-2.0) para decodificacion en cuatro fases. El pipeline de calibracion, el codificador y el formato de fichero son propios del autor. El resultado son 212,83 GiB de pesos en GPU/RAM, con los 384 expertos de cada capa intactos, mas 189 GiB de la tabla `engram/` en SSD sin asignacion de memoria GPU. El autor compara su build con una referencia local FITQ 1.0 (`quality=max`, v1.0.2) y reporta distorsion KL aproximada de 0,0293 frente a 0,1022 de su version v1.

## Capacidades

- Generacion de texto conversacional y continuacion de secuencias en ingles, aleman, frances, espanol, italiano, chino, japones y coreano (segun evaluacion del autor, no lista oficial).
- Razonamiento y matematicas en el bucket EN & EU Chat/Math (95,80% de coincidencia Top-1 con el original en 119 posiciones).
- Generacion de codigo, uso de herramientas y extraccion estructurada (bucket Code & Tools, 91,16% de coincidencia Top-1 en 1.052 posiciones).
- Torre de vision conservada e intacta segun el autor.
- Cabezas especulativas DSpark nativas para decodificacion especulativa (flag `--dspark` en `mlx-serve`).
- Contexto largo de 262.144 tokens con retrieval de aguja unica verificado a 237K.
- Servicio concurrente: hasta 8 streams simultaneos en una sola maquina de 256 GB.
- No se detalla soporte explicito de tool calling o function calling en la informacion disponible; el bucket "Code & Tools" sugiere capacidad de uso de herramientas, pero no se documenta la interfaz.

## Casos de uso

- Asistente de codigo en local para desarrolladores en Mac Studio: con 262K de contexto y 91,16% de coincidencia Top-1 en tareas de codigo y herramientas, puede mantener repositorios completos en contexto y generar parches sin salir del equipo.
- Analisis de documentos extensos con retrieval: el retrieval de aguja unica verificado a 237.177 tokens permite consultar informes, contratos o bases de conocimiento de cientos de miles de tokens en una sola pasada.
- Atencion al cliente multilingue: el modelo cubre EN, DE, FR, ES, IT, ZH, JA y KO, lo que permite desplegar un unico endpoint para soporte en varios idiomas con contexto conversacional largo.
- Extraccion estructurada de datos: el bucket Code & Tools incluye extraccion; el modelo puede convertir texto no estructurado en JSON o registros tabulares dentro de pipelines de ingesta.
- Servicio concurrente para equipos pequenos: con 8 streams simultaneos a 145,70 tok/s agregados (cifra del autor en M5 Ultra de 80 nucleos), puede atender a un equipo de desarrollo o investigacion sin GPU dedicada.
- Evaluacion de investigacion en cuantizacion: al publicar el layout hibrido y los resultados frente al original de 512 GB, sirve como banco de pruebas reproducible para estudiar cuantizacion de 7 bits en modelos MoE grandes.
- Prototipado de agentes con decodificacion especulativa: las cabezas DSpark integradas permiten acelerar generacion autoregresiva en tareas multi-paso sin drafter externo (`--no-drafter`).

## Benchmarks y rendimiento

El autor publica resultados de calidad frente al checkpoint original de 512 GB en 1.470 posiciones validas comunes (1.052 Code & Tools EN, 285 EN & EU, 133 CJK) y 16 rollouts codiciosos de 96 tokens:

| Modelo (vs Original 512 GB) | KL_LB aprox. | Top-1 | Top-5 | Cambios confiables (p>=0,90, n=633) | Code & Tools (n=1.052) | EN & EU (n=285) | CJK (n=133) | Rollouts codiciosos |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Bot.dev 256 GB (v2) | 0,0293 | 92,11% | 99,32% | 0/633 (0,00%) | 91,16% | 93,68% | 96,24% | mediana 33,5 ch (3/16 exactos) |
| FITQ 1.0 (referencia local) | 0,0268 | 92,72% | 99,59% | 0/633 (0,00%) | 92,11% | 93,68% | 95,49% | mediana 25,0 ch (4/16 exactos) |
| Bot.dev 256 GB (v1) | 0,1022 | 86,26% | 98,30% | 4/633 (0,63%) | 84,89% | 89,12% | 90,98% | mediana 17,5 ch (1/16 exactos) |

Rendimiento en Apple M5 Ultra (80 nucleos GPU) con `mlx-serve`:

| Escenario | Decode | Prefill | Notas |
|---|---:|---:|---|
| Individual (v2, `botdev.2`) | 71-88 tok/s | 1.147 tok/s | Retrieval 237.177 tokens, 0 pageouts adicionales |
| c=4 | 102,9 tok/s | no disponible | Agregado |
| c=8 | 116,3 tok/s | no disponible | Agregado |
| `mlx-serve v26.12.4-botdev.3` individual | mediana 85,72 tok/s | 3.500 tok/s a 9,5K | +19,3% vs 71,85 tok/s |
| `mlx-serve v26.12.4-botdev.3` c=4 | 117,63 tok/s agregado | no disponible | +71,6% |
| `mlx-serve v26.12.4-botdev.3` c=8 | 145,70 tok/s agregado | 4.959 tok/s a 38K | +30,9% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todas las cifras anteriores son comparativas frente al checkpoint original y mediciones de throughput del autor.

## Requisitos de hardware

- VRAM/memoria unificada: 212,83 GiB de pesos residentes en GPU y 216,85 GiB wired, mas 189 GiB de tabla `engram/` en SSD. Requiere una maquina con al menos 256 GB de memoria unificada.
- GPU recomendada: Apple M5 Ultra de 80 nucleos (Mac Studio de 256 GB) es el objetivo declarado y el unico hardware con mediciones publicadas.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) ni en A100/H100 de 80 GB sin una cuantizacion mucho mas agresiva no publicada en esta ficha.
- Opciones de despliegue: `botdevhq/mlx-serve` (repositorio del autor, con flags `--ctx-size 262144 --max-concurrent 8 --dspark --no-drafter --warmup-full`); libreria `mlx`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 71-88 tok/s en modo individual y hasta 145,70 tok/s agregados con 8 streams en M5 Ultra de 80 nucleos; prefill de 3.500 a 4.959 tok/s segun longitud de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bot.dev DeepSeek-V4.1-Flash-1214 256 GB v2 | no disponible | 262.144 | KL_LB 0,0293; Top-1 92,11% | no disponible | Hugging Face, MLX, 256 GB Apple Silicon |
| FITQ 1.0 (referencia local del autor) | no disponible | no disponible | KL_LB 0,0268; Top-1 92,72% | Apache-2.0 (proyecto FITQ) | No publicada como checkpoint en esta informacion |
| Bot.dev v1 (version anterior) | no disponible | no disponible | KL_LB 0,1022; Top-1 86,26% | no disponible | Reemplazada por v2 |
| DeepSeek-V4.1-Flash-1214 original (512 GB) | no disponible | no disponible | Referencia | no disponible | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |

No se dispone de datos para comparar con otros modelos de la misma categoria fuera de la familia DeepSeek V4.1.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de desplegar en produccion.
- Dependencia de hardware muy especifica: las mediciones y el layout estan pensados para Apple Silicon con 256 GB; no hay evidencia de funcionamiento en otras plataformas.
- Requiere `botdevhq/mlx-serve` para el layout hibrido y la tabla `engram/` en SSD; otros runtimes MLX estandar pueden no interpretar correctamente la representacion `SWAR-Trellis128`.
- La metrica KL_LB es una cota inferior aproximada basada en top-20 logprobs de la API, no una KL completa sobre el vocabulario; el propio autor lo advierte.
- Los tamanos de muestra de evaluacion son pequenos (1.470 posiciones, 16 rollouts), por lo que las diferencias frente a FITQ 1.0 estan dentro del ruido segun el autor.
- El recuento de parametros no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en esta ficha sobre evaluaciones de sesgo o tasas de alucinacion.
- La tabla `engram/` de 189 GiB debe residir en SSD; un almacenamiento lento degradara el rendimiento y puede provocar pageouts.
- El modelo conserva la torre de vision, pero no se documentan casos de uso multimodales ni pruebas de calidad visual.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de serving del autor: https://github.com/botdevhq/mlx-serve
- Proyecto FITQ (codebook Q3 SWAR adaptado): https://github.com/Morrowmake/fitq
- Imagen de resumen de benchmarks: ./launch_card_256g_v2.png (relativa al repositorio de Hugging Face)
