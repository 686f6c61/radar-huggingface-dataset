# LGTEAMai/Nano-1.4-Fast-NNFY

## Resumen
Nano-1.4-Fast-NNFY es la distribucion en pesos nativos del formato `.nnfy v1` del modelo Nano-1.4-Fast-1229 de LGTEAMai, un modelo de chat bilingue (ingles y ruso) de 594,3 millones de parametros con 8.192 tokens de contexto y razonamiento adaptativo mediante etiquetas think. El modelo resuelve el despliegue de un LLM conversacional en dispositivos con recursos limitados, incluidos moviles Android, mediante un runtime propio (Nanonify) y cinco variantes de cuantizacion que van desde BF16 (1.139,9 MiB) hasta Q4_K_M (443,1 MiB).

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una conversion a un formato propietario pensado para inferencia en el borde. Frente a las distribuciones en Safetensors y GGUF del mismo modelo base, la version NNFY incorpora preempaquetado SIMD de cuatro filas (PACK4) en las variantes F16 y cuantizadas, verificacion de integridad CRC32 y una integracion directa en la aplicacion NanoChat 2.6.0+ para Android. La licencia es Apache 2.0, lo que permite uso comercial, aunque el autor aclara que se trata de pesos abiertos y no de codigo completamente abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje tipo transformer, segun la nomenclatura del autor; no se detalla en la informacion proporcionada) |
| Parametros totales | 594,3 millones |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q5_K_M y Q4_K_M |
| Idiomas soportados | Ingles y ruso (bilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | NNFY v1 (nativo de Nanonify); tambien disponible en Safetensors y GGUF en repositorios separados |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base Nano-1.4-Fast-1229 mas alla de su condicion de modelo de generacion de texto de 594,3 millones de parametros con ventana de 8.192 tokens. La model card describe un modo de razonamiento adaptativo que activa etiquetas think de forma opcional, lo que sugiere un entrenamiento orientado a seguir instrucciones y a razonar en cadena cuando el prompt lo requiere. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de esta distribucion concreta es el formato `.nnfy v1`, disenado por LGTEAMai para su runtime Nanonify. Las variantes F16, Q8_0, Q5_K_M y Q4_K_M aplican un preempaquetado SIMD de cuatro filas (PACK4) que acelera las operaciones de matriz en ARM64 y x86-64. Los ficheros incluyen verificacion CRC32 y comprobacion de cabecera mediante el comando `nanonify verify`. La cuantizacion Q8_0 se presenta como la opcion recomendada por defecto en NanoChat por su cercania a la perdida nula y su velocidad de ejecucion.

## Capacidades
- Generacion de texto conversacional en ingles y ruso con ventana de 8.192 tokens.
- Razonamiento adaptativo mediante etiquetas think, activable o desactivable segun la tarea.
- Modo chat interactivo y modo de prompt unico (one-shot) en la CLI de Nanonify.
- Ajuste de parametros de muestreo: temperatura, top-p y penalizacion por repeticion.
- Ejecucion en dispositivo (on-device) sobre ARM64 y x86-64, incluida integracion nativa en Android a traves de NanoChat 2.6.0+.
- Verificacion de integridad de los ficheros de pesos (CRC32 y cabecera) antes de la carga.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni generacion de codigo especializada.

## Casos de uso
- Asistente conversacional en movil Android: la variante Q8_0 (608,6 MiB) se descarga con un toque desde NanoChat 2.6.0+ y permite conversaciones multi-turno de hasta 8.192 tokens sin conexion a la red.
- Chat de soporte bilingue ingles-ruso en entornos sin conectividad: el modelo cubre ambos idiomas de forma nativa, lo que lo hace adecuado para aplicaciones de atencion al usuario en dispositivos aislados o con conectividad intermitente.
- Razonamiento ligero en el borde: las etiquetas think permiten activar cadenas de razonamiento para preguntas de matematicas sencillas, como el ejemplo de la model card (`129 + 54`), reduciendo la necesidad de un modelo mayor en tareas acotadas.
- Prototipado rapido de aplicaciones de chat: la CLI de Nanonify admite modo interactivo y modo prompt unico con parametros de muestreo configurables, util para validar prompts y temperaturas antes de integrar el modelo en produccion.
- Despliegue en dispositivos con menos de 1 GiB de memoria libre: la variante Q4_K_M (443,1 MiB) es la de menor huella y esta pensada expresamente para moviles y dispositivos con recursos limitados.
- Evaluacion comparativa de cuantizaciones: disponer de cinco variantes del mismo modelo en un unico formato permite medir el compromiso entre tamano, velocidad y calidad en ARM64 o x86-64 con el mismo runtime.
- Integracion en aplicaciones de escritorio x86-64: las variantes con PACK4 aprovechan el preempaquetado SIMD en procesadores x86-64, lo que facilita asistentes locales en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo, no verificados de forma independiente:

| Benchmark | Nano 1.4-Fast | Nano 1.4-Fast 1229 | Delta |
|---|---:|---:|---:|
| ARC-Easy | 50,6 % | 53,2 % | +2,6 % |
| ARC-Challenge | 29,7 % | 31,2 % | +1,5 % |
| HellaSwag | 32,7 % | 37,6 % | +4,9 % |
| PIQA | 61,3 % | 66,2 % | +4,9 % |
| SciQ | 86,6 % | 88,3 % | +1,7 % |
| Winogrande | 52,6 % | 53,4 % | +0,8 % |
| NMAC v1.0 | 22,9 % | 60,0 % | +37,1 % |

Los valores de ARC-Easy (53,2), ARC-Challenge (31,2), HellaSwag (37,6), PIQA (66,2), SciQ (88,3) y Winogrande (53,4) coinciden con el model-index declarado en la model card, donde la metrica es accuracy y el campo `verified` figura como `false`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de evaluacion especifica de la variante cuantizada frente a BF16.

## Requisitos de hardware
- VRAM o memoria RAM estimada segun la variante: BF16 y F16, 1.139,9 MiB; Q8_0, 608,6 MiB; Q5_K_M, 470,7 MiB; Q4_K_M, 443,1 MiB. A estas cifras hay que sumar la memoria del runtime para la cache KV de hasta 8.192 tokens.
- GPU recomendadas: no se especifican en la informacion disponible. El formato esta optimizado para ejecucion en CPU ARM64 y x86-64 mediante SIMD PACK4, no para aceleracion en GPU.
- Cabe en GPU de consumo: no disponible. El diseno apunta a ejecucion en CPU de moviles y equipos de escritorio; no se documenta soporte de CUDA, ROCm ni Metal.
- Opciones de despliegue: Nanonify (CLI y runtime nativo, obligatorio para `.nnfy`) y NanoChat 2.6.0+ en Android. Para vLLM, llama.cpp, Ollama o TGI habria que usar las distribuciones alternativas del mismo modelo en Safetensors o GGUF, no la version NNFY.
- Latencia y throughput: no disponibles. La model card solo indica que Q8_0 es "rapida en ARM64 / x86-64" sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Rendimiento |
|---|---:|---:|---|---|---|
| Nano-1.4-Fast-NNFY (esta ficha) | 594,3 M | 8.192 | Apache 2.0 | NNFY v1 | ARC-Easy 53,2; HellaSwag 37,6; SciQ 88,3 |
| Nano-1.4-Fast-1229 | 594,3 M | 8.192 | Apache 2.0 | Safetensors | Mismos resultados que la version NNFY |
| Nano-1.4-Fast-1229-GGUF | 594,3 M | 8.192 | Apache 2.0 | GGUF | No disponible |
| Nano 1.4-Fast (version anterior) | no disponible | no disponible | no disponible | no disponible | ARC-Easy 50,6; HellaSwag 32,7; SciQ 86,6 |

No se dispone de datos de modelos de terceros de tamano comparable en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo publicadas por LGTEAMai. La diferencia sustantiva entre ellas no es de calidad, sino de formato y runtime: NNFY exige Nanonify, mientras que Safetensors y GGUF abren la puerta a ecosistemas de inferencia mas extendidos.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles. No se documenta ninguna evaluacion de sesgo ni de toxicidad.
- Riesgo de alucinacion: con 594,3 millones de parametros y resultados de 31,2 % en ARC-Challenge y 37,6 % en HellaSwag, la fiabilidad en tareas de conocimiento factual y sentido comun es baja; conviene limitar su uso a tareas acotadas y con verificacion posterior.
- Limitaciones de idioma: solo se declaran ingles y ruso. No hay soporte documentado de castellano ni de otros idiomas, pese a que el campo `language` de los metadatos aparezca vacio en la ficha de Hugging Face.
- Formato propietario: los pesos `.nnfy v1` solo se cargan con Nanonify o NanoChat. No son compatibles con vLLM, llama.cpp, Ollama, TGI ni Transformers, lo que limita la portabilidad y aumenta la dependencia de un runtime mantenido por un unico autor.
- Licencia: Apache 2.0 permite uso comercial, pero el autor advierte explicitamente de que se trata de pesos abiertos y no de un proyecto completamente abierto; el codigo del runtime Nanonify tiene su propia licencia, que debe revisarse antes de integrarlo en produccion.
- Integridad y verificacion de los benchmarks: los resultados del model-index figuran con `verified: false`, por lo que no han sido reproducidos de forma independiente.
- Adopcion: el repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una base de usuarios muy reducida y un soporte comunitario limitado.
- Razonamiento adaptativo: el uso de etiquetas think puede incrementar el consumo de tokens y la latencia; conviene desactivarlo en tareas que no requieran cadena de razonamiento.

## Enlaces
- Hugging Face (esta ficha): https://huggingface.co/LGTEAMai/Nano-1.4-Fast-NNFY
- Modelo base en Safetensors: https://huggingface.co/LGTEAMai/Nano-1.4-Fast-1229
- Variante GGUF: https://huggingface.co/LGTEAMai/Nano-1.4-Fast-1229-GGUF
- Repositorio de Nanonify: https://github.com/lgteamai/nanonify
- Aplicacion NanoChat: https://nanochat.lgteamai.xyz
- Sitio del autor: https://lgteamai.xyz
