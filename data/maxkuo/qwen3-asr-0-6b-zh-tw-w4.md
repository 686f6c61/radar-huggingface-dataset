# Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4

## Resumen

Qwen3-ASR-0.6B-zh-TW-W4 es una version cuantizada a 4 bits del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un ajuste fino de Qwen3-ASR-0.6B orientado a mandarin de Taiwan y a la alternancia de codigo mandarin-ingles (code-switching). Lo desarrolla el usuario de Hugging Face Maxkuo y esta pensado especificamente para su despliegue en vLLM, que detecta la cuantizacion directamente desde el `config.json` sin necesidad de flags adicionales.

La relevancia de esta version es practica: reduce el peso de los ficheros de 1,9 GB a 1,2 GB y ofrece una latencia aproximadamente un 10% inferior, a cambio de una degradacion muy contenida en las metricas de error. El modelo base ya es pequeno (938 millones de parametros reales en safetensors), por lo que el ahorro de memoria es modesto; el autor lo recomienda cuando la VRAM de la GPU es escasa.

Tecnicamente se trata de un modelo de arquitectura ASR basada en encoder de audio y decoder de texto (heredero de la familia Qwen3-ASR), con 28 capas en el decoder de texto cuyas proyecciones lineales se han cuantizado mediante GPTQ en precision mixta: la mayoria a 4 bits y el 10% de grupos de capas mas sensibles a 8 bits. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + decoder de texto transformer (Qwen3-ASR), 28 capas en el decoder de texto |
| Parametros totales | 938.008.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ simetrico, precision mixta: 4 bits mayoritario y 8 bits en 12 grupos de capas; formato compressed-tensors `pack-quantized` |
| Idiomas soportados | Chino (mandarin de Taiwan, mandarin continental) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.243.915.840 bytes); decoder lineal empaquetado como enteros de 4/8 bits con escalas BF16, resto en BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del ajuste fino Maxkuo/Qwen3-ASR-0.6B-zh-TW, que a su vez parte de Qwen3-ASR-0.6B. La arquitectura combina un encoder de audio con un decoder de texto de 28 capas. La cuantizacion afecta exclusivamente a las proyecciones q/k/v/o y gate/up/down de las 28 capas del decoder de texto (112 grupos de capas: q/k/v juntas, gate/up juntas, o y down por separado); el encoder de audio, los embeddings y el `lm_head` permanecen en BF16.

El proceso de cuantizacion empleo GPTQ simetrico con una escala por cada 128 canales de entrada, damping de 0.01 y sin reordenacion de activaciones. El conjunto de calibracion consta de 512 clips: 256 de mandarin de Taiwan procedentes de corpus de uso comercial, 128 de mandarin continental y 128 de ingles (Common Voice English, con hablantes excluidos del conjunto de test en ingles). Para la precision mixta se realizo una pasada GPTQ completamente a 4 bits sobre el mismo conjunto de calibracion, se ordenaron los grupos de capas por error de cuantizacion y se mantuvieron a 8 bits el 10% mas sensible (12 grupos): `down_proj` de las capas 2, 16-20 y 26, gate/up de la capa 27, q/k/v de las capas 20, 24 y 25, y `o_proj` de la capa 11. El empaquetado se realizo con compressed-tensors `pack-quantized` (llm-compressor 0.10.0.5, compressed-tensors 0.14.0.1).

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en mandarin de Taiwan y en mandarin continental.
- Manejo de alternancia de codigo mandarin-ingles (code-switching) dentro de una misma locucion.
- Transcripcion de ingles.
- Salida en chino tradicional.
- Procesamiento de audio de distinta duracion; las pruebas de velocidad se hicieron con locuciones de 3 a 10 segundos.
- Despliegue directo en vLLM con deteccion automatica de la cuantizacion.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones en entornos taiwaneses: el modelo mantiene un CER medio de 24,52% en cuatro sesiones de reunion, el mejor resultado de la comparativa junto al ajuste fino sin cuantizar, lo que lo hace adecuado para actas automaticas en mandarin de Taiwan.
- Subtitulado de contenido audiovisual con code-switching: en el conjunto ASCEND obtiene un 9,29% de error, ligeramente mejor que el ajuste fino en fp8, por lo que sirve para programas donde se mezcla mandarin e ingles.
- Transcripcion de clases y ponencias: en el corpus NTUML2021 de clases universitarias logra un 6,04% de error, util para generar apuntes o subtitulos de material docente.
- Archivado de sesiones parlamentarias: en el conjunto Legislative Yuan IVOD (con sustituciones y eliminaciones) alcanza un 6,95% de error, apropiado para digitalizar y buscar actas legislativas.
- Despliegue en hardware con VRAM limitada: al ocupar 1,2 GB de pesos, cabe en GPUs de consumo como la RTX 3060 Ti, lo que permite transcripcion local en estaciones de trabajo modestas.
- Procesamiento por lotes de audio en ingles: con un 17,79% de error medio en tres conjuntos de ingles, es viable para transcripcion de audio en ingles cuando no se requiere maxima precision.
- Servicio de transcripcion de bajo coste en vLLM: la latencia medida de 0,077 s por locucion (en una compilacion de estructura equivalente) permite atender peticiones individuales con respuesta casi inmediata.

## Benchmarks y rendimiento

Tasas de error en porcentaje; la precision de ejecucion de cada modelo figura en la cabecera de columna.

| Conjunto de test | Locuciones | TEA-ASR-1.1-mini (fp8) | Qwen3-ASR-0.6B (fp8) | Qwen3-ASR-0.6B-zh-TW (fp8) | Este modelo (4 bits) |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 5,51 | 5,78 | 4,55 | 4,76 |
| NTUML2021 lectures | 2.000 | 8,72 | 9,66 | 5,79 | 6,04 |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 947 | 8,97 | 7,01 | 6,77 | 6,95 |
| ASCEND test (code-switching) | 439 | 11,38 | 11,79 | 9,34 | 9,29 |
| GigaSpeechBench Mandarin, 12 dominios | 5.222 | 6,09 | 4,89 | 4,90 | 5,20 |
| Reuniones, 4 sesiones, CER medio | — | 31,46 | 24,68 | 24,37 | 24,52 |
| Frases en ingles, media de 3 conjuntos | 2.513 | 22,06 | 18,48 | 17,48 | 17,79 |

Frente al Qwen3-ASR-0.6B base, la media en mandarin de Taiwan, code-switching y reuniones es 1,77 puntos inferior (IC 95%: 1,54 a 2,01; el ajuste fino sin cuantizar es 1,94 inferior) y en ingles 0,69 puntos inferior (el ajuste fino sin cuantizar: 1,00). Comparado locucion a locucion con el ajuste fino sin cuantizar, el ingles empeora 0,31 puntos (IC 95%: −0,03 a +0,61). No se observaron bucles de repeticion en ningun conjunto. En GigaSpeechBench (mandarin continental) es 0,31 puntos peor que el modelo base.

Velocidad: una compilacion de 0,6B en precision mixta con la misma estructura midio una mediana de 0,077 s por locucion en una RTX 3060 Ti a traves de vLLM (100 locuciones ASCEND de 3 a 10 s, una peticion a la vez), frente a 0,083-0,085 s en fp8; esta compilacion concreta no se volvio a cronometrar.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,2 GB; con overhead de runtime de vLLM, el consumo total es de unos pocos GB, inferior al del modelo sin cuantizar (1,9 GB de pesos).
- GPU recomendadas: el autor solo ha probado en una GPU Ampere (RTX 3060 Ti). Por tamano, cabe con holgura en RTX 3060 Ti, RTX 4060 Ti, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, incluida la RTX 3060 Ti segun las pruebas del autor.
- Opciones de despliegue: vLLM (unica opcion documentada y probada; requiere una compilacion de vLLM con soporte para Qwen3-ASR). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,077 s por locucion en RTX 3060 Ti con una peticion a la vez; el throughput con muchas peticiones concurrentes no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Idiomas | Error medio en mandarin de Taiwan / code-switching / reuniones | Licencia |
|---|---|---|---|---|---|
| Este modelo (4 bits) | 938 M | GPTQ mixto 4/8 bits | zh, en | 1,77 puntos peor que Qwen3-ASR-0.6B base | Apache 2.0 |
| Qwen3-ASR-0.6B-zh-TW (fp8) | 938 M | fp8 | zh, en | 1,94 puntos mejor que Qwen3-ASR-0.6B base | Apache 2.0 |
| Qwen3-ASR-0.6B (fp8) | 0,6 B (nominal) | fp8 | zh, en | Referencia (0) | Apache 2.0 |
| TEA-ASR-1.1-mini (fp8) | No disponible | fp8 | zh, en | Peor en la mayoria de conjuntos de Taiwan | No disponible |

El modelo cuantizado queda a 0,17 puntos del ajuste fino sin cuantizar en la media de mandarin de Taiwan, code-switching y reuniones, y a 0,31 puntos en ingles, con la ventaja de ocupar 0,6 GB menos de pesos y una latencia ligeramente inferior.

## Limitaciones y advertencias

- La cuantizacion a 4 bits conserva solo parte de la mejora del ajuste fino en ingles y cuesta 0,3 puntos en mandarin continental (GigaSpeechBench).
- No se ha medido el throughput con muchas peticiones concurrentes; el rendimiento bajo carga alta es desconocido.
- Solo se ha probado en una GPU Ampere (RTX 3060 Ti); el comportamiento en otras arquitecturas de GPU no esta verificado.
- Requiere una compilacion de vLLM con soporte para Qwen3-ASR; no se documenta compatibilidad con otros runtimes.
- El modelo base esta especializado en mandarin de Taiwan y code-switching mandarin-ingles; su cobertura de otros idiomas no esta documentada.
- Los datos de entrenamiento del modelo base incluyen corpus con licencia CC BY-SA 4.0, lo que puede condicionar ciertos usos derivados; consultar la model card del modelo base.
- No se documentan sesgos especificos, pero al ser un ajuste fino sobre datos de Taiwan y mandarin continental puede presentar diferencias de rendimiento entre variedades dialectales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el autor senala la ausencia de bucles de repeticion en los conjuntos de prueba, pero no descarta errores en audio fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4
- Modelo base (ajuste fino sin cuantizar): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
