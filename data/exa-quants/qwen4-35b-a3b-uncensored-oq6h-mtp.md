# exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6h-mtp es una cuantizacion de 6 bits del modelo Qwen4 35B A3B, un transformer de tipo mezcla de expertos (MoE) con vision desarrollado originalmente por el equipo Qwen. Esta version concreta la publica el usuario exa-quants en Hugging Face y parte del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante a la que se le han eliminado los rechazos mediante ablacion direccional sobre las capas 8 a 33. El resultado es un modelo de 31.389 millones de parametros reales en safetensors (56.820 millones contando la tabla de embeddings n-gram) con 3.000 millones de parametros activos por token, contexto de 1 millon de tokens y capacidad de procesar imagen y texto.

La relevancia de esta ficha esta en la combinacion de tres factores: la cuantizacion mixta oQ6h calibrada con imatrix, la preservacion integra de la torre de vision y de la cabeza MTP (multi-token prediction) para decodificacion especulativa, y el hecho de que la edicion de ablacion se mantiene tras la cuantizacion, con 0 rechazos sobre 100 prompts daninos de JBB-Behaviors. El modelo esta pensado para ejecutarse en oMLX 0.8.5 o superior, lo que lo orienta a hardware Apple Silicon.

El checkpoint ocupa 45,31 GiB en disco (56,1 GB de repositorio) y requiere activar Trust Remote Code. La licencia es Apache 2.0, heredada del modelo base Qwen. Es una pieza relevante para quienes necesitan un modelo multimodal de gran contexto sin filtros de rechazo y con decodificacion especulativa acelerada en entornos MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision, DeltaNet y atencion hibrida (qwen4_moe) |
| Parametros totales | 31.389.186.707 (safetensors); 56,82B contando tabla n-gram |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ6h (6 bits mixto, grupo 128, imatrix-calibrado); variantes oQ4h, oQ5h y oQ8h disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa (32,21B de parametros) mas atencion, DeltaNet, experto compartido y mixers (2,83B), cabeza MTP (0,86B), torre de vision (0,45B) y una tabla de embeddings n-gram de 20,48B. La arquitectura combina atencion clasica con DeltaNet, un mecanismo de estado recurrente lineal, lo que permite sostener un contexto de 1 millon de tokens con coste subcuadratico en partes de la red. Dispone de cabeza MTP para decodificacion especulativa.

El entrenamiento original de Qwen4 no se detalla en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible). Lo que si se documenta es el post-entrenamiento aplicado por OpenUncensored: una ablacion direccional que elimina una direccion de rechazo de rango 2 de los escritores residuales de las capas 8 a 33 (W' = W - ...). Segun su model card, los rechazos sobre 100 prompts daninos pasan de 97/99 (original) a 2/1 (uncensored) con thinking off/on, mientras que MMLU sobre 300 preguntas se mantiene en 71,3% frente al 70,0% del original.

La cuantizacion oQ6h de exa-quants usa precision mixta: los expertos enrutados van a 6 bits afines con grupo 128, con 3,76B de pesos sensibles conservados a 8 bits; atencion, DeltaNet, experto compartido y mixers a 8 bits (grupo 64/128) con normas y router en BF16; la cabeza MTP a 6 bits (grupo 64) con proyecciones a 8 bits; la torre de vision en BF16; y la tabla n-gram a 6 bits (grupo 32). El calibrado imatrix se hizo sobre `oqe_code_multilingual` con 1.024 muestras de 512 tokens. La media es de 6,85 bits por peso.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto, desactivable mediante `reasoning_effort: off`.
- Comprension de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Generacion de codigo y matematicas, con calibrado de cuantizacion especifico sobre corpus de codigo multilingue.
- Contexto largo de hasta 1 millon de tokens para documentos extensos, repositorios completos o conversaciones prolongadas.
- Decodificacion especulativa mediante cabeza MTP, con ganancias de 1,4x a 2,1x segun el prompt (1,78x de media).
- Modelo sin rechazos (uncensored/abliterated): responde a peticiones que el modelo original rechazaria.
- Capacidades multilingues: no disponible el listado concreto de idiomas.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin trocear, algo inviable en modelos de 32k-128k.
- Procesamiento de imagenes y texto combinados: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o documentos escaneados y razonar sobre ellos en la misma conversacion.
- Generacion de codigo asistida en local: el calibrado imatrix sobre corpus de codigo multilingue y la ventana de 1M lo hacen adecuado para autocompletar y refactorizar sobre repositorios enteros en un Mac con Apple Silicon.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con 0 rechazos medidos, sirve para estudiar el comportamiento de modelos sin filtros y comparar con el original.
- Despliegue en estacion de trabajo Apple: con oMLX y decodificacion MTP a unas 143 tok/s en M3 Ultra, es viable para prototipado interactivo sin GPU dedicada.
- Asistentes de razonamiento con thinking mode: tareas de matematicas y explicacion paso a paso donde el modo de razonamiento por defecto mejora la calidad y se puede desactivar para respuestas rapidas.
- Evaluacion comparativa de cuantizaciones: las variantes oQ4h, oQ5h, oQ6h y oQ8h permiten medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

Datos publicados en la informacion disponible:

| Metrica | Qwen4 35B A3B (BF16) | Uncensored (BF16) | oQ6h (esta version) |
|---|---|---|---|
| Rechazos en 100 prompts daninos, thinking off | 97 / 100 | 2 / 100 | 0 / 100 |
| Rechazos en 100 prompts daninos, thinking on | 99 / 100 | 1 / 100 | 0 / 100 (medido con thinking off) |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% | no disponible |

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (peticion unica, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8 bits, PLE SSD offload activo; medido sobre oQ4h):

| Configuracion | Decode tok/s |
|---|---|
| Sin especulacion | 81 |
| MTP con cabeza original | 118 (1,47x) |
| MTP con cabeza actualizada (este repo) | 143 (1,78x) |

No se han publicado resultados de MMLU, HumanEval o GSM8K especificos para esta cuantizacion oQ6h.

## Requisitos de hardware

- VRAM/espacio en disco: 45,31 GiB de pesos (56,1 GB de repositorio). En MLX el modelo se carga en memoria unificada, por lo que se necesita un equipo con al menos 48-64 GB de RAM unificada para margen.
- GPU recomendadas: el modelo esta empaquetado para MLX, por lo que el hardware objetivo es Apple Silicon (M3 Ultra, M2 Ultra, M4 Max con 64 GB o mas). No se distribuye en formato GGUF ni safetensors estandar para CUDA.
- Cabe en GPU consumer: en el ecosistema Apple, si, en equipos con 64 GB o mas de memoria unificada. En GPU NVIDIA consumer (RTX 4090 con 24 GB) no cabe sin offload agresivo, y el formato oQ no es compatible con llama.cpp.
- Opciones de despliegue: oMLX 0.8.5 o superior (obligatorio, versiones anteriores no cargan el checkpoint), con Trust Remote Code activado. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 143 tok/s de decodificacion con MTP en M3 Ultra; 81 tok/s sin especulacion. La ganancia de MTP oscila entre 1,4x y 2,1x segun el prompt, con salida identica.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp (este) | 31,4B (56,8B con n-gram) | 3B | 1M | Apache 2.0 | MLX safetensors oQ6h | Sin rechazos, vision, MTP |
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 31,4B | 3B | 1M | Apache 2.0 | MLX safetensors oQ8h | Mayor precision, mayor tamano |
| Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 31,4B | 3B | 1M | Apache 2.0 | MLX safetensors oQ4h | Menor precision, mas rapido y ligero |
| Qwen4-35B-A3B (original) | 35B | 3B | 1M | Apache 2.0 | safetensors BF16 | Con rechazos, referencia de calidad |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo puede degradar la calibracion etica y aumentar la probabilidad de respuestas daninas o inapropiadas. No apto para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad para esta cuantizacion; el modo thinking activado por defecto puede producir cadenas de razonamiento largas con errores propagados.
- La cuantizacion a 6 bits de los expertos enrutados podria debilitar la edicion de ablacion segun advierte la model card de OpenUncensored, aunque la comprobacion de rechazos no muestra perdida en esta version.
- Dependencia estricta de oMLX 0.8.5 o superior y de Trust Remote Code: no es portable a otros runtimes sin conversion manual.
- Solo disponible en formato MLX para Apple Silicon; sin soporte CUDA, GGUF ni Ollama.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- El contexto de 1M de tokens requiere memoria proporcional al cache KV, aunque la cuantizacion a 8 bits del KV y el offload PLE mitigan el coste.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin filtros recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio oQ: https://github.com/jundot/omlx
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Version oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Version oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Version oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
