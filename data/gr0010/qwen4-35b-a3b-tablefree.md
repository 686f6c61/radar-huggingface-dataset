# gr0010/Qwen4-35B-A3B-TableFree

## Resumen

Qwen4-35B-A3B-TableFree es un ajuste fino del modelo Qwen4-35B-A3B publicado por el usuario independiente gr0010. Se trata de una variante en la que se ha eliminado quirúrgicamente la tabla de búsqueda N-gram PLE de capa 2 (unos 20.500 millones de parametros, 41 GB en BF16) que el modelo base utiliza para recuperacion lexica. El objetivo es reducir drasticamente el peso en disco y el consumo de RAM de CPU sin sacrificar las capacidades de razonamiento, matematicas, codigo y vision del modelo original.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B (36.321.774.192 parametros totales segun los pesos en safetensors), los 333 tensores del codificador visual ViT y el modulo de decodificacion especulativa MTP de diciembre. La destilacion quirurgica en dos etapas permite absorber la informacion de la tabla en el backbone, manteniendo una perplejidad de 4,76 frente a los 4,6 del modelo original y evitando el colapso (PPL 30,8) que se produce al eliminar la tabla sin mas.

La relevancia actual del proyecto reside en su enfoque de eficiencia: reduce el checkpoint BF16 de 112,81 GB a 71,81 GB, baja el consumo de RAM de CPU de 39,1 GiB a 0,97 GiB y acelera la decodificacion MTP-2 un 47% en la misma GPU. Ademas, se distribuye una cuantizacion GGUF Q3_K_XL de 15,52 GB que cabe en GPUs de 16 GB y Macs de 24 GB o mas, con una recuperacion de calidad cercana al original en tareas de razonamiento y vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (ViT) y decodificacion especulativa MTP |
| Parametros totales | 36.321.774.192 |
| Parametros activos | no disponible (el nombre A3B sugiere 3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible (las evaluaciones usan ventanas de 32K y 64K) |
| Tipos de cuantizacion | BF16, GGUF Q3_K_XL, Q4_K_XL, Q8_K_XL, mmproj-BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incorpora un codificador visual ViT de 333 tensores y un modulo MTP (multi-token prediction) para decodificacion especulativa. La innovacion principal del modelo base es una tabla de busqueda N-gram PLE en la capa 2 que actua como memoria lexica externa de 20.500 millones de parametros, almacenada en CPU y consultada durante la inferencia.

El ajuste TableFree aplica una destilacion quirurgica en dos etapas para integrar la informacion de la tabla en el backbone sin alterar la vision ni el MTP. Segun el autor, la eliminacion directa de la tabla provoca un colapso de perplejidad de 4,6 a 30,8; tras la destilacion, el modelo alcanza una perplejidad de 4,76. La cuantizacion GGUF no es un PTQ estandar: Q4_K_XL y Q3_K_XL se generan mediante QAD progresivo con profesor intacto y optimizacion quirurgica de tensores, sin tensores de 2 bits, con perplejidades de 4,82 y 4,92 respectivamente. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (`--reasoning-effort high`).
- Razonamiento matematico de competicion (AIME 2025) y cientifico de nivel doctorado (GPQA-Diamond).
- Generacion de codigo, con soporte para flujos agénticos y tool grounding segun el autor.
- Vision multimodal: entrada image-text-to-text, con evaluacion especifica en ChartQA (comprension de graficos).
- Decodificacion especulativa MTP-2 para acelerar la generacion.
- Compatibilidad drop-in con vLLM, transformers y llama.cpp.
- Capacidades multilingues: no disponible en la informacion.
- Tool calling / function calling: no confirmado explicitamente en la informacion.

## Casos de uso

- Razonamiento matematico en produccion: el modelo mantiene un 90,0% en AIME 2025 con la cuantizacion Q3_K_XL, por lo que puede emplearse en tutores automaticos o verificadores de problemas que requieran cadenas de razonamiento largas con contexto de hasta 64K tokens.
- Analisis de graficos y documentos visuales: con un 93-94% en ChartQA, es adecuado para pipelines de extraccion de datos de informes financieros, dashboards o articulos cientificos con figuras.
- Asistencia cientifica y QA experto: el 86,4% en GPQA-Diamond en la version cuantizada permite usarlo como asistente de preguntas tecnicas de nivel avanzado en dominios como fisica, quimica o biologia.
- Despliegue en hardware de consumo: la version Q3_K_XL de 15,52 GB cabe en GPUs de 16 GB y Macs de 24 GB, lo que habilita asistentes locales de codigo y razonamiento sin depender de la nube.
- Fine-tuning y RL sobre una base limpia: el checkpoint BF16 TableFree, con 0,97 GiB de RAM de CPU, sirve como base de un solo GPU para entrenamiento posterior sin el coste de memoria de la tabla PLE.
- Inferencia de alto throughput en servidores: la aceleracion del 47% en MTP-2 (161,7 frente a 110,1 tok/s) y los 232-274 tok/s en una RTX 4090 con Q3_K_XL lo hacen viable para servicios de generacion con requisitos de latencia ajustados.
- Agentes con acceso a herramientas: el autor indica que las tareas agénticas con grounding en herramientas se mantienen casi sin perdida, lo que permite integrarlo en flujos de automatizacion que consultan APIs o bases de datos.

## Benchmarks y rendimiento

| Metrica | Stock Qwen4 BF16 | TableFree BF16 | TableFree Q3_K_XL |
|---|---:|---:|---:|
| Disco total | 112,81 GB | 71,81 GB | 15,52 GB |
| RAM de CPU para PLE | 39,1 GiB | 0,97 GiB | 0,40 GiB |
| Velocidad MTP-2 (misma GPU) | 110,1 tok/s | 161,7 tok/s | 201,1 tok/s |
| ChartQA Vision (100) | 93,0% | 93,0% | 94,0% |
| AIME 2025 (30, high, 64K) | 93,3% | no disponible (76,7% a 32K) | 90,0% |
| GPQA-Diamond | 86,9% (oficial) | no disponible (74,0% a 32K) | 86,4% |
| TriviaQA | 80,2% | 57,3% | no disponible |

Las evaluaciones comparativas se realizaron con llama.cpp (`9aeaa88`), `--reasoning-effort high`, limite de 65.536 tokens, semilla 101. En la evaluacion BF16 de 488 items a 32K con vLLM, TableFree retuvo un 81,8% frente al 86,8% del stock en 296 items no triviales, con un 4,9% menos de tokens generados.

## Requisitos de hardware

- VRAM estimada: 13,69 GiB para Q3_K_XL; el checkpoint BF16 completo ocupa 72,67 GB en disco.
- GPU recomendadas: RTX 4090 para Q3_K_XL (232 tok/s de mediana, 274 de pico); A100 o H100 para BF16 en produccion.
- Cabe en GPU de consumo: si, la version Q3_K_XL entra en GPUs de 16 GB y en Macs de 24 GB o mas.
- Opciones de despliegue: vLLM, transformers, llama.cpp, y presumiblemente Ollama a traves de GGUF (no confirmado explicitamente).
- Latencia y throughput: 161,7 tok/s en BF16 con MTP-2 y 201,1 tok/s con Q3_K_XL en la misma GPU de referencia; el autor reporta hasta 274 tok/s de pico en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 36,3B (+ tabla PLE de 20,5B) | no disponible | Apache 2.0 | Hugging Face | Referencia original; 112,81 GB BF16, 39,1 GiB de RAM de CPU |
| Qwen4-35B-A3B-TableFree | 36,3B | no disponible | Apache 2.0 | Hugging Face | 71,81 GB BF16; 0,97 GiB de RAM; +47% en MTP-2 |
| TableFree Q3_K_XL (GGUF) | 36,3B | no disponible | Apache 2.0 | Hugging Face | 15,52 GB; 2,0x menor que Unsloth UD-Q3_K_XL; 98,75% de recuperacion |
| Unsloth UD-Q3_K_XL (Qwen4) | no disponible | no disponible | Apache 2.0 | Hugging Face | Referencia de cuantizacion citada por el autor; el doble de tamano que la Q3_K_XL de TableFree |

## Limitaciones y advertencias

- La eliminacion de la tabla PLE degrada el conocimiento de trivia de nombres propios en modo closed-book: TriviaQA cae del 80,2% al 57,3%.
- En la evaluacion BF16 a 32K, el rendimiento cae respecto al stock (81,8% frente a 86,8% en items no triviales), por lo que el modelo no es totalmente equivalente en todas las tareas.
- El checkpoint es una version temprana ("early checkpoint") de un proyecto mayor (Wolle-One) y puede recibir cambios sustanciales.
- No se dispone de informacion sobre sesgos, composicion del dataset de destilacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte formal.
- Los idiomas soportados no estan documentados; la mayor parte de las evaluaciones publicadas son en ingles.
- El modo de razonamiento y el modulo MTP requieren configuracion especifica (`--reasoning-effort high`, limites de contexto) para reproducir los resultados reportados.
- El autor menciona que las capacidades agénticas con herramientas se mantienen, pero no se aportan benchmarks especificos de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree
- Cuantizaciones GGUF: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto Wolle: https://wolle.ai
- Perfil del autor: https://gr.bio
- Hilo de demos en X: https://x.com/grdotbio
- Apoyo al proyecto: https://ko-fi.com/grdotbio
