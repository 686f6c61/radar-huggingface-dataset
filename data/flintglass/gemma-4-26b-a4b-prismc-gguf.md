# flintglass/Gemma-4-26B-A4B-PrismC-GGUF

## Resumen

Gemma-4-26B-A4B-PrismC-GGUF es la distribucion en formato GGUF del ajuste fino PrismC (Wave 57) sobre el modelo base google/gemma-4-26b-a4b-it, un transformer de tipo mezcla de expertos (MoE) con 25.233.142.046 parametros totales segun los metadatos del Hub. Lo publica el usuario flintglass y esta especializado en programacion de sistemas en ISO C17: cada solucion del corpus de entrenamiento se compila y ejecuta con GCC usando -std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined y pruebas unitarias visibles y ocultas.

El modelo resuelve el problema de generar codigo C17 que compile sin avisos y pase pruebas adversariales ocultas, un escenario donde el modelo base solo alcanza un 26,20 % de Pass@1 en All-C17. Tras el ajuste fino, la tasa sube a 37,70 % (+11,50 puntos) y la tasa de compilacion sin avisos pasa del 50,5 % al 77,0 %, con una reduccion del 28,0 % en tokens de salida medios (1523,9 a 1096,8).

La relevancia actual reside en que el ajuste se distribuye bajo licencia Apache-2.0 tanto en adaptador PEFT LoRA como en GGUF cuantizado Q4_K_M de 15,64 GB, ejecutable directamente con llama.cpp u Ollama. La model card no proporciona datos de arquitectura interna, ventana de contexto ni idiomas soportados, que se marcan como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-26b-a4b-it; la model card indica 26B-A4B MoE) |
| Parametros totales | 25.233.142.046 (metadatos del Hub); 26B-A4B segun la model card |
| Parametros activos | 4B (segun la nomenclatura A4B de la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 15,64 GB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card describe el modelo como un ajuste fino desde google/gemma-4-26b-a4b-it, denominado en el texto «26B-A4B MoE», con una arquitectura de mezcla de expertos de unos 25.233.142.046 parametros segun los metadatos del Hub. No se detalla el numero de capas, cabezas de atencion, dimensiones ocultas, longitud de contexto ni el tipo de atencion empleado. El ajuste se publica como adaptador PEFT LoRA en flintglass/Gemma-4-26B-A4B-PrismC y como cuantizacion GGUF Q4_K_M en este repositorio.

El entrenamiento utiliza exclusivamente el dataset sintetico flintglass/PrismC-Hard-Corpus, generado con el propio modelo base y verificado en vivo con GCC C17 con -Werror y UBSan. La model card indica que el dataset es 100 % Apache-2.0 y que la seleccion de checkpoint se hizo estrictamente sobre validacion (best_epoch=1). No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la estrategia de optimizacion (RLHF, DPO u otra) ni hiperparametros del LoRA. La evaluacion se apoya en la bandera -fsanitize=undefined con -fno-sanitize-recover=all y en pruebas unitarias visibles y ocultas adversariales, sobre una muestra de n=313 con base identica y modelo entrenado.

## Capacidades

- Generacion de codigo en C17 orientada a compilacion sin avisos bajo -Wall -Wextra -Werror -Wshadow y a pasar UBSan.
- Resolucion de problemas de programacion de sistemas con cabeceras de la biblioteca estandar de C17 y algoritmos autocontenidos, que es la distribucion evaluada en la model card.
- Verificacion de compilacion en vivo con GCC mediante el pipeline de evaluacion del autor, con pruebas visibles y pruebas ocultas adversariales.
- Salida mas concisa que el modelo base: 1096,8 tokens de media frente a 1523,9 (reduccion del 28,0 %).
- Capacidad conversacional segun los tags del Hub (etiqueta conversational), heredada del modelo base instruido.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni razonamiento multi-paso en agentes.
- Multilingue: no disponible.

## Casos de uso

- Generacion de bibliotecas C17 autocontenidas: util para producir implementaciones de estructuras de datos o algoritmos con cabeceras estandar donde la compilacion con -Werror es requisito de integracion; el modelo esta entrenado precisamente para ese regimen.
- Revision y correccion de codigo C con advertencias del compilador: dado su 77,0 % de tasa de compilacion sin avisos, sirve como primer filtro que propone parches hasta que GCC compila limpio con -Wall -Wextra -Wshadow.
- Generacion de tests unitarios en C: el entrenamiento con pruebas visibles y ocultas adversariales favorece crear casos de borde y verificaciones de comportamiento indefinido que UBSan debe detectar.
- Asistencia en entornos educativos de programacion de sistemas: el modelo produce respuestas mas cortas (1097 tokens de media) que la base, lo que reduce el coste de revision en ejercicios de C17.
- Autocompletado y generacion en IDE o pipelines de CI con llama.cpp u Ollama: la distribucion Q4_K_M de 15,64 GB permite desplegar un servidor local con llama-server y consultarlo via HTTP sin salida a terceros.
- Explotacion de modulo en herramientas de analisis estatico: combinado con un bucle de compilacion real, el modelo puede proponer correcciones iterativas hasta eliminar avisos y fallos de UBSan, aunque el bucle de verificacion debe aportarlo la aplicacion anfitriona.
- Base para nuevos ajustes en dominios C especificos: al publicarse el adaptador PEFT LoRA con licencia Apache-2.0, es punto de partida para afinar sobre corpus propios de sistemas embebidos o POSIX.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre hard_test (n=313, base identica frente a entrenado, compilacion GCC C17 con -Werror y UBSan):

| Modelo | All-C17 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 43,13 % | 78,0 % | 73,8 % | 43,1 % | 1310,6 |
| Gemma-4-26B-A4B-PrismC (26B-A4B MoE) | 37,70 % | 77,0 % | 69,0 % | 37,7 % | 1096,8 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 37,06 % | 73,2 % | 60,4 % | 37,1 % | 1117,7 |
| Gemma-4-26b-a4b-it (base identica) | 26,20 % | 50,5 % | 47,0 % | 26,2 % | 1523,9 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 24,28 % | 50,2 % | 43,5 % | 24,3 % | 1600,4 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 17,57 % | 26,2 % | 26,8 % | 17,6 % | 1952,5 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 14,06 % | 34,8 % | 26,5 % | 14,1 % | 1586,9 |

Evolucion del modelo frente a su base identica, segun la model card: All-C17 Pass@1 de 26,20 % a 37,70 % (+11,50 puntos), tasa de compilacion sin avisos de 50,5 % a 77,0 %, tasa de aprobados visibles de 47,0 % a 69,0 %, tasa de aprobados ocultos de 26,2 % a 37,7 % y tokens medios de salida de 1523,9 a 1096,8 (reduccion del 28,0 %). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Inferencia con el archivo Q4_K_M de 15,64 GB: se necesita al menos ~16 GB de memoria disponible entre VRAM y RAM libre para cargar los pesos; el overhead de contexto (KV cache y buffers) se suma aparte, pero no se publica su valor.
- GPU recomendadas: no disponible (la model card no indica GPUs objetivo ni rendimiento medido). Para cargar el cuantizado completo en VRAM hacen falta GPUs de 24 GB o mas (RTX 4090, RTX 3090, A10G, L40S) o soluciones multi-GPU; en GPUs de 16 GB habra que descargar capas a CPU.
- Compatibilidad con GPU de consumo: cabe en GPUs de consumo con 24 GB de VRAM en Q4_K_M; no se documenta si cabe en 16 GB o menos sin offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server con -hf flintglass/Gemma-4-26B-A4B-PrismC-GGUF:Q4_K_M --port 8080 -c 8192), Ollama (ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismC-GGUF:Q4_K_M) y cualquier runtime compatible con GGUF. La compatibilidad con vLLM o TGI no esta documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Ejemplo de contexto usado en el quickstart: -c 8192 (valor de lanzamiento del propio autor, no una especificacion de ventana maxima).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-C17 Pass@1 | Zero-Warn Compile | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismC-GGUF | 25,23 B totales, 4 B activos (MoE) | no disponible | 37,70 % | 77,0 % | Apache-2.0 | GGUF Q4_K_M + adaptador LoRA en Hugging Face |
| Gemma-4-31B-IT | no disponible | no disponible | 43,13 % | 78,0 % | no disponible | google/gemma-4-31b-it en Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 37,06 % | 73,2 % | no disponible | deepseek/deepseek-v3.2 en Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | 24,28 % | 50,2 % | no disponible | qwen/qwen3.5-27b en Hugging Face |
| GPT-OSS-120B | no disponible | no disponible | 17,57 % | 26,2 % | no disponible | openai/gpt-oss-120b en Hugging Face |
| Qwen3.6-35B-A3B | no disponible | no disponible | 14,06 % | 34,8 % | no disponible | qwen/qwen3.5-35b-a3b en Hugging Face |

La comparativa se limita a los datos aportados por la model card: no se dispone de parametros, contexto ni licencias de los modelos de referencia mas alla de sus identificadores. Gemma-4-31B-IT supera en Pass@1 a PrismC (+5,43 puntos) y en compilacion sin avisos (+1,0 punto), mientras que PrismC emite menos tokens medios (1096,8 frente a 1310,6). Frente a DeepSeek-V3.2, PrismC gana por 0,64 puntos en Pass@1 y 3,8 puntos en compilacion sin avisos.

## Limitaciones y advertencias

- Distribucion sintetica y estrecha: la model card advierte explicitamente de que los benchmarks cubren cabeceras puras de C17 y algoritmos autocontenidos; los sistemas de compilacion multifichero, los sockets POSIX y las bibliotecas C de terceros quedan fuera de la distribucion evaluada, por lo que el rendimiento en esos dominios no esta medido.
- Sesgo de dominio: el ajuste fino sobre un corpus sintetico generado por el propio modelo base puede reducir la diversidad de estilo y de soluciones frente a codigo escrito por humanos.
- Sobreajuste al evaluador: la seleccion de checkpoint se hizo con validacion estricta a best_epoch=1; el modelo esta alineado con el formato de pruebas y compilacion GCC del autor, y puede degradarse con otros compiladores (Clang, MSVC) o banderas distintas.
- Riesgo de alucinacion: al ser un modelo de codigo entrenado con compilacion verificada, puede producir APIs inexistentes o supuestos no validados fuera del regimen de -Werror y UBSan; toda salida debe compilarse y probarse antes de integrarse.
- Idiomas: no disponibles en la informacion del Hub; no se garantiza calidad fuera del ingles tecnico de codigo.
- Contexto: no disponible; el quickstart usa 8192 tokens, pero no se confirma el maximo soportado.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, la model card no detalla obligaciones adicionales derivadas del modelo base google/gemma-4-26b-a4b-it.
- Metadatos incompletos: descargas 0, likes 0 y pipeline no disponible; el repositorio se creo el 2026-12-30 y no hay evidencia publica de validacion independiente.
- Ambiguedad en parametros activos: la cifra de 4 B activos proviene solo de la nomenclatura A4B de la model card y no de una especificacion formal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismC-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismC
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
- Modelo de referencia Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31b-it
- Modelo de referencia DeepSeek-V3.2: https://huggingface.co/deepseek/deepseek-v3.2
- Modelo de referencia Qwen3.8-27B: https://huggingface.co/qwen/qwen3.5-27b
- Modelo de referencia GPT-OSS-120B: https://huggingface.co/openai/gpt-oss-120b
- Modelo de referencia Qwen3.6-35B-A3B: https://huggingface.co/qwen/qwen3.5-35b-a3b
