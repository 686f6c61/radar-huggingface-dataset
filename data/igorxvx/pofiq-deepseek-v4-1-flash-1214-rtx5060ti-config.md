# igorxvx/pofiq-DeepSeek-V4.1-Flash-1214-RTX5060Ti-Config

## Resumen

El repositorio `igorxvx/pofiq-DeepSeek-V4.1-Flash-1214-RTX5060Ti-Config` no contiene pesos de modelo, sino una configuracion experimental y un fichero de ranking de expertos (`plus.bin`) para ejecutar DeepSeek V4.1 Flash 1214 en inferencia local con un motor denominado Xolotl. Lo publica el usuario igorxvx bajo el paraguas del sitio pofiq.com, con etiquetas de `local-inference`, `gguf` y `experimental`, y con fecha de creacion en diciembre de 2026.

El objetivo declarado es levantar un modelo de la familia DeepSeek V4.1 Flash (variante 1214) en una unica GPU consumer de 16 GB, concretamente una RTX 5060 Ti, junto a un Ryzen 7 7700 y 64 GB de RAM, alcanzando hasta 9 tokens/s en generacion. El autor describe un bucle de programacion en el que DeepSeek actua como arquitecto y revisor, mientras un Qwen4-35B-A3B (cuantizacion UD-Q6_K_XL) implementa los cambios, orquestados secuencialmente mediante LangGraph.

La relevancia es acotada pero interesante para la comunidad de inferencia local: documenta una receta concreta de cuantizacion agresiva (UD-IQ2_XXS en seis shards), enrutado de expertos con sesgo y ranking, y gestion de VRAM en Windows para un modelo MoE de gran tamano en hardware de gama media. El repositorio ocupa 0,0 GB y no incluye motor, pesos ni datos privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor indica perfil Xolotl y enrutado de expertos, compatible con MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens configurados en el perfil experimental |
| Tipos de cuantizacion | UD-IQ2_XXS (GGUF, seis shards); KV cache en fp4 (`--kv-fp4`); `--o-fp8` |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (shards), mas fichero de ranking `plus.bin` y directorio `engram` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo DeepSeek V4.1 Flash 1214 ni sobre su proceso de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion. La model card del repositorio no describe el modelo base, sino unicamente la configuracion de inferencia local.

Lo que si se documenta es el mecanismo de ejecucion: el motor Xolotl carga seis shards GGUF en cuantizacion UD-IQ2_XXS, un directorio `engram` (memoria asociativa) y un fichero de ranking de expertos `plus.bin` con 15.360 pares capa/experto (dos enteros int32 little-endian por entrada, incluyendo la capa 39, experto 188 en la posicion 77). El ranking controla la prioridad de seleccion de expertos, no contiene pesos de mayor precision ni modifica la cuantizacion subyacente. Se emplean parametros de enrutado como `--route-bias 0.75`, `--route-bias-file 0.45` y `--route-bias-remote 0`, ademas de `--arena-adapt`, `--arena-gib 28`, `--prompt-batch 4096` y `--conversation-cache-mib 512`. El autor advierte que el sesgo de enrutado puede alterar la seleccion de expertos y que esta verificando la calidad del codigo generado junto a la velocidad.

## Capacidades

- Generacion de texto en ingles, segun el campo `language: en` de la model card.
- Razonamiento y revision de codigo: el autor lo usa como arquitecto y revisor en un bucle de programacion con LangGraph.
- Planificacion de tareas: lectura de contexto de proyecto, propuesta de diseno y criterios de aceptacion.
- Revision de diffs y evidencia de pruebas dentro del bucle de desarrollo.
- Inferencia local en una unica GPU de 16 GB con cuantizacion agresiva y offload de expertos.
- Ventana de contexto configurada de 524.288 tokens (estabilidad maxima no verificada end-to-end).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo en local: el autor lo integra en un bucle LangGraph donde DeepSeek lee la tarea y el contexto del proyecto, propone diseno y criterios de aceptacion, y revisa el diff tras ejecutar las pruebas. Encaja porque el modelo se usa como revisor de alto nivel mientras otro modelo mas rapido (Qwen4-35B-A3B a hasta 95 tok/s) implementa.
- Orquestacion de agentes multi-modelo: la configuracion demuestra un patron de coordinacion secuencial entre dos modelos en la misma maquina, con descarga del modelo previo antes de dimensionar el arena de VRAM. Util para pipelines que separan planificacion lenta y ejecucion rapida.
- Experimentacion con enrutado de expertos: el fichero `plus.bin` permite priorizar pares capa/experto concretos; sirve para investigar como el sesgo de enrutado afecta a la calidad del codigo y a la velocidad en un MoE cuantizado a IQ2_XXS.
- Inferencia local en hardware consumer: la receta esta pensada para una RTX 5060 Ti de 16 GB con 64 GB de RAM, lo que permite ejecutar un modelo de gran tamano sin GPU de datacenter, a costa de hasta 9 tok/s.
- Pruebas de ventanas de contexto largas: el perfil configura 524.288 tokens con KV cache en fp4; util para evaluar degradacion de calidad y consumo de VRAM en contextos extensos antes de fijar un limite estable.
- Reproduccion de entornos Windows: el script `start.ps1` dimensiona el arena una sola vez al arranque con margenes de 768 MiB iniciales y objetivo de 400 MiB tras el inicio, util como plantilla para gestionar VRAM en Windows con procesos competidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es de velocidad de generacion observada por el autor:

| Modelo | Rol | Ventana configurada | Generacion observada |
|---|---|---:|---:|
| DeepSeek 1214 · Xolotl | Arquitectura y revision | 524.288 | hasta 9 tok/s |
| Qwen4-35B-A3B UD-Q6_K_XL · Basalt, BF16-compatible | Implementacion | 1.048.576 | hasta 95 tok/s |

El autor indica que estas cifras son observaciones personales en el mismo PC, no verificadas a contexto completo, y que el procesamiento de prompt y el cambio de modelo anaden tiempo adicional.

## Requisitos de hardware

- VRAM: GPU de 16 GB (RTX 5060 Ti) como minimo documentado; el preset de arena arranca en 28 GiB y el lanzador calcula el tamano disponible restando 3.000 MiB para Windows y 13.824 MiB para otras asignaciones, redondeando a la baja a 256 MiB. Con al menos 36 GiB disponibles se aplica esa formula.
- RAM del sistema: 64 GB (Ryzen 7 7700) en la configuracion del autor, con almacenamiento SSD para los shards GGUF.
- GPU recomendadas: RTX 5060 Ti de 16 GB (unica verificada por el autor); no hay datos para A100, H100 u otras.
- Cabe en GPU consumer: si, en una RTX 5060 Ti de 16 GB, con cuantizacion UD-IQ2_XXS, offload de expertos (`--experts gpu`) y KV cache fp4.
- Opciones de despliegue: motor Xolotl (`ds41_generate.exe --serve --backend cuda`) con el script `start.ps1`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: hasta 9 tok/s en generacion para DeepSeek 1214; el modelo auxiliar Qwen4-35B-A3B alcanza hasta 95 tok/s en el mismo equipo. El cambio de modelo y el procesamiento de prompt anaden latencia.
- Advertencia del autor: el proceso en ejecucion puede superar el presupuesto de memoria objetivo aunque el arena se dimensione una sola vez al arranque.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria, y el repositorio no aporta especificaciones del modelo base DeepSeek V4.1 Flash 1214 (parametros, licencia o benchmarks) que permitan una comparacion rigurosa. El unico contraste documentado es interno: DeepSeek 1214 como arquitecto/revisor a hasta 9 tok/s frente a Qwen4-35B-A3B como implementador a hasta 95 tok/s, ambos en el mismo equipo.

## Limitaciones y advertencias

- El repositorio no contiene pesos, motor ni datos del proyecto: solo configuracion y el ranking `plus.bin`. Sin los seis shards GGUF, el directorio `engram` y un build compatible de Xolotl, la configuracion no es ejecutable.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Modelo marcado como experimental y con pruebas en curso; el autor no ha verificado la ventana maxima estable de contexto end-to-end.
- Idioma limitado a ingles segun la model card.
- Cuantizacion UD-IQ2_XXS muy agresiva: previsible perdida de calidad frente a precisiones mayores; el autor comprueba la calidad del codigo junto a la velocidad.
- El sesgo de enrutado (`--route-bias`, `--route-bias-file`) puede cambiar la seleccion de expertos y afectar a la calidad; el ranking `plus.bin` no anade precision, solo prioridad.
- Las cifras de velocidad son observaciones personales en un PC concreto, no verificadas a contexto completo.
- El proceso puede exceder el presupuesto de memoria objetivo pese al dimensionado inicial del arena.
- La configuracion depende de Windows y de un motor (Xolotl) cuyo enlace apunta a un repositorio de terceros.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/igorxvx/pofiq-DeepSeek-V4.1-Flash-1214-RTX5060Ti-Config
- Sitio del autor: https://pofiq.com
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
