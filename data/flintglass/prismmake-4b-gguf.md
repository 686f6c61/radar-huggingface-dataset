# flintglass/PrismMake-4B-GGUF

## Resumen

PrismMake-4B es un ajuste fino especializado en GNU Make 4.3 desarrollado por flintglass a partir del modelo base Qwen/Qwen3.5-4B. Su objetivo es generar ficheros Makefile correctos y ejecutables, cubriendo construcciones avanzadas como reglas de patron, variables automaticas, prerrequisitos de solo orden, objetivos `.PHONY`, recompilaciones incrementales y construcciones multidirectorio con VPATH. El modelo se entrenó con el corpus sintetico flintglass/PrismMake-Hard-Corpus, donde cada Makefile generado se validó ejecutandolo realmente con GNU Make 4.3 en espacios de trabajo aislados, tanto visibles como ocultos y adversariales.

La relevancia del modelo reside en su especializacion: con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), alcanza un 80,00% de Pass@1 en la tarea de generacion de Makefiles, frente al 62,20% del modelo base sin ajustar, y se sitúa al nivel de modelos mucho mayores como DeepSeek-V3.2 (86,00%), Qwen3.8-27B (81,40%) o GPT-OSS-120B (81,00%). Ademas, reduce el numero medio de tokens de salida un 17,6%, lo que abarata y acelera la inferencia.

Se distribuye en formato GGUF cuantizado Q4_K_M (2,55 GB) bajo licencia Apache-2.0, lo que facilita su despliegue en hardware modesto mediante llama.cpp u Ollama. El ajuste se publica como adaptador PEFT LoRA en flintglass/PrismMake-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); no se detalla en la informacion disponible |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `PrismMake-4B-Q4_K_M.gguf`, 2,55 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante PEFT LoRA sobre el corpus sintetico flintglass/PrismMake-Hard-Corpus. El corpus se genero con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y cada Makefile candidato se verificó ejecutandolo en vivo con GNU Make 4.3 sobre dos conjuntos de espacios de trabajo: uno visible y otro oculto y adversarial. Las pruebas cubren reglas de patron, variables automaticas (`$@`, `$<`, `$^`), prerrequisitos de solo orden (`|`), objetivos `.PHONY`, comprobaciones de reconstruccion incremental y actualizacion, `.ONESHELL`, construcciones multidirectorio con VPATH y ficheros stamp, sobrescritura de variables (`?=`, variables especificas de objetivo) y limpieza con `clean`.

La seleccion del checkpoint se hizo exclusivamente sobre el conjunto de validacion, con `best_epoch=1`, lo que indica un ajuste corto y controlado para evitar sobreajuste. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; el ajuste es de tipo instruccional supervisado sobre datos sinteticos verificados por ejecucion.

## Capacidades

- Generacion de ficheros Makefile completos y ejecutables para GNU Make 4.3.
- Manejo de construcciones avanzadas: reglas de patron, variables automaticas, prerrequisitos de solo orden, objetivos `.PHONY`, `.ONESHELL`, variables especificas de objetivo y VPATH.
- Verificacion implicita de reconstruccion incremental y ficheros stamp.
- Aplicacion de higiene de `clean` y buenas practicas de construccion (98,6% en la metrica de higiene del autor).
- Uso conversacional, segun las etiquetas del repositorio.
- Compatibilidad con llama.cpp y Ollama como formatos de ejecucion.
- Capacidades de razonamiento, codigo general, matematicas o tool calling: no disponibles o no documentadas en la informacion proporcionada.

## Casos de uso

- Generacion de Makefiles en pipelines de CI/CD: integrar el modelo via llama.cpp u Ollama para producir Makefiles a partir de una descripcion del proyecto, con la ventaja de que las salidas se han validado ejecutandolas con GNU Make 4.3, reduciendo el riesgo de errores sintacticos o de dependencias.
- Migracion de scripts de construccion: convertir descripciones de compilacion existentes (scripts de shell, CMake parcial) a Makefiles idiomáticos con reglas de patron y variables automaticas, aprovechando que el modelo domina construcciones como `$@`, `$<` y `$^`.
- Mantenimiento de proyectos C/C++ en Linux: generar objetivos `.PHONY`, reglas de limpieza y comprobaciones incrementales para proyectos medianos de forma asistida en el editor o como preprocesador de propuestas.
- Construcciones multidirectorio con VPATH y ficheros stamp: el modelo ha sido entrenado especificamente con espacios de trabajo que incluyen VPATH y ficheros stamp, por lo que es adecuado para esqueletos de construccion jerarquicos en repositorios con multiples modulos.
- Asistencia a desarrolladores en entornos con recursos limitados: con Q4_K_M de 2,55 GB cabe en GPUs de consumo, permitiendo autocompletado o generacion local de Makefiles sin enviar codigo a servicios externos.
- Generacion de pruebas y fixtures de construccion: usar el modelo para producir Makefiles de ejemplo y casos adversariales para validar herramientas de CI o linters de construccion.
- Educacion y formacion en sistemas de construccion: generar ejemplos didacticos de reglas de patron, variables automaticas y dependencias de solo orden con explicaciones paso a paso.

## Benchmarks y rendimiento

Resultados publicados por el autor en `hard_test` (n=500, mismos espacios de trabajo para el modelo base y el ajustado):

| Modelo | All-Make Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 86,00% | 99,2% | 90,0% | 86,0% | 397,0 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 81,40% | 98,8% | 84,6% | 81,4% | 367,6 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 81,00% | 100,0% | 84,4% | 81,0% | 386,1 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 81,00% | 99,2% | 84,8% | 81,0% | 673,0 |
| flintglass/PrismMake-4B (4B Edge) | 80,00% | 98,6% | 82,8% | 80,0% | 344,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 79,40% | 98,8% | 83,2% | 79,4% | 485,1 |
| Identical Base (Qwen/Qwen3.5-4B) | 62,20% | 99,2% | 65,0% | 62,2% | 418,0 |

Mejora del ajuste respecto al modelo base: +17,80 puntos en Pass@1, y una reduccion del 17,6% en el numero medio de tokens de salida (418,0 a 344,4). No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 2,55 GB para los pesos Q4_K_M; con la cache KV y el contexto de 8192 tokens, entre 4 y 5 GB en total es una estimacion razonable, aunque el autor no publica la cifra exacta.
- GPU recomendadas: GPU de consumo con 6-8 GB o superior (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) para una ejecucion comoda con contexto moderado; GPU de centro de datos (A100, H100) si se necesita servir a varios usuarios.
- Cabe en GPU de consumo: si, dado a su tamano de 2,55 GB.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/PrismMake-4B-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/PrismMake-4B-GGUF:Q4_K_M`).
- Latencia y throughput: no disponibles; el modelo tiene un tamano reducido de 4B, por lo que la inferencia local es viable, pero no se documentan metricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Make Pass@1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| flintglass/PrismMake-4B-GGUF | 4,2B | No disponible | 80,00% | Apache-2.0 | GGUF (llama.cpp, Ollama) |
| Qwen/Qwen3.5-4B (base) | 4,2B (aproximado) | No disponible | 62,20% | Apache-2.0 (segun el autor) | HF (base del ajuste) |
| Gemma-4-31B-IT | 31B | No disponible | 81,00% | No disponible | No disponible en la informacion |
| Qwen3.8-27B | 27B | No disponible | 81,40% | No disponible | No disponible en la informacion |
| GPT-OSS-120B | 120B | No disponible | 81,00% | No disponible | No disponible en la informacion |

Nota: los datos de contexto y licencia de los modelos de comparacion no figuren en la informacion proporcionada, por lo que se marcan como no disponibles.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo se ha entrenado exclusivamente en generacion de Makefiles para GNU Make 4.3; su rendimiento general en otras tareas no ha sido evaluado y puede degradarse respecto al modelo base.
- Evaluacion sintetica y auto-publicada: los benchmarks proceden de espacios de trabajo sinteticos del propio autor, no de repositorios reales de gran tamano ni de una evaluacion independiente.
- Riesgo de alucinacion en instrucciones de construccion: aunque se ha entrenado con verificacion de ejecucion, el modelo puede generar reglas correctas solo en apariencia o con dependencias implicitamente asumidas; se recomienda ejecutar y validar cualquier Makefile en un entorno aislado antes de usarlo en produccion.
- Sesgo hacia GNU Make 4.3: las construcciones especificas de otras implementaciones (BSD make, nmake, Makefiles de sistemas no Linux) no estan cubiertas.
- Idiomas no especificados: el modelo no documenta que idiomas soporta, por lo que el uso en castellano u otros idiomas mas alla del entorno de instrucciones tecnicas no esta garantizado.
- Licencia: Apache-2.0 permite uso comercial sin restricciones significativas, siempre respetando los terminos del modelo base y del corpus de entrenamiento; no se documentan clausulas adicionales.
- Contexto no documentado: la longitud de contexto no aparece en la model card; el uso de un contexto de 8192 tokens en las instrucciones de despliegue no debe tomarse como limite maximo garantizado.
- Repositorio muy nuevo (creado y actualizado en la misma fecha) y sin descargas ni likes: no hay evidencia comunitaria de uso ni de informes independientes sobre su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismMake-4B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismMake-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
