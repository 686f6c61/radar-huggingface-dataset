# flintglass/PrismMake-4B

## Resumen

PrismMake-4B es un adaptador LoRA (PEFT) desarrollado por flintglass y publicado bajo licencia Apache-2.0. Se trata de un especialista en sistemas de construccion basados en GNU Make 4.3, obtenido mediante fine-tuning de Qwen/Qwen3.5-4B sobre el corpus sintetico flintglass/PrismMake-Hard-Corpus. Su proposito es generar Makefiles correctos y verificables, no texto generico.

El modelo resuelve un problema muy concreto: la generacion automatica de Makefiles que funcionen en entornos reales, con reglas de patron, variables automaticas, prerrequisitos order-only, objetivos .PHONY, comprobaciones de reconstruccion incremental y compilaciones con VPATH. Cada Makefile generado durante el entrenamiento y la evaluacion se ejecuto en vivo con GNU Make 4.3 dentro de espacios de trabajo aislados, tanto visibles como ocultos y adversariales.

Es relevante ahora porque combina un tamano reducido (modelo base de 4B parametros) con un rendimiento en tareas de Make comparable al de modelos mucho mayores: un 80,00% de Pass@1 frente al 62,20% del base identico, un incremento de 17,80 puntos. El repositorio ocupa 0,2 GB, lo que corresponde al adaptador y no a los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (modelo base) mas adaptador LoRA; tamano exacto del adaptador no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repositorio flintglass/PrismMake-4B-GGUF (2,55 GB) |
| Idiomas soportados | no disponibles (el corpus de entrenamiento es de codigo y Makefile) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors mediante PEFT/LoRA; GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros, y sobre el se aplica un adaptador LoRA. No se especifica el rango ni el modulo objetivo del adaptador en la informacion disponible.

El entrenamiento se realizo exclusivamente sobre el dataset sintetico flintglass/PrismMake-Hard-Corpus, distribuido bajo Apache-2.0 y generado con profesores tambien Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). El detalle diferencial del proceso es la verificacion en vivo: cada Makefile se ejecuto con GNU Make 4.3 en espacios de trabajo aislados con simulaciones visibles y ocultas adversariales, cubriendo reglas de patron, variables automaticas ($@, $<, $^), prerrequisitos order-only (|), objetivos .PHONY, reconstruccion incremental, .ONESHELL, VPATH y ficheros stamp en varios directorios, sobrescritura de variables (?=), variables especificas de objetivo y limpieza con clean. La seleccion de checkpoint se hizo unicamente por validacion, con best_epoch=1. No consta el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de Makefiles validos para GNU Make 4.3, verificados frente a ejecucion real.
- Manejo de reglas de patron, variables automaticas ($@, $<, $^), prerrequisitos order-only (|), objetivos .PHONY y .ONESHELL.
- Comprobaciones de reconstruccion incremental y ficheros stamp.
- Compilaciones multi-directorio con VPATH.
- Sobrescritura de variables (?=) y variables especificas de objetivo.
- Generacion de objetivos clean con higiene de salida (tasa medida del 98,6%).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio es codigo y Makefile.
- Capacidades especiales: no disponibles (no hay vision ni audio).

## Casos de uso

- Generacion automatizada de Makefiles en un IDE o plugin: el modelo recibe una descripcion del proyecto y devuelve un Makefile ejecutable. Es adecuado porque el entrenamiento se valido ejecutando GNU Make 4.3 contra espacios de trabajo reales.
- Integracion en pipelines de CI/CD para generar o reparar reglas de construccion: el modelo puede emitir Makefiles con reglas incrementales y comprobaciones de .PHONY sin intervencion manual.
- Migracion de scripts ad-hoc a sistemas de construccion declarativos: acepta especificaciones con variables (?=), VPATH y reglas de patron, y devuelve struktur base de GNU Make.
- Automatizacion de entornos embebidos o Linux reducidos: al ser un modelo de 4B con cuantizacion Q4_K_M (2,55 GB), puede ejecutarse en GPU de consumo, lo que facilita deploys locales en estaciones de desarrollo y maquinas de laboratorio.
- Gestion de reconstruccion incremental en monorepos: el modelo conoce ficheros stamp y dependencias order-only, utiles para regenerar solo lo necesario.
- Higiene de construccion en revisiones de codigo: puede utilizarse como asistente que sugiere objetivos clean y elimina dependencias innecesarias, con una tasa de higiene medida del 98,6%.
- Refuerzo de la fiabilidad en generacion de Makefiles para entornos de contenedores: el despliegue en GGUF facilita su inclusion en imagenes sin dependencias de Python o CUDA pesadas.

## Benchmarks y rendimiento

Resultados publicados por el autor en hard_test (n=500, comparacion base identico frente a entrenado):

| Modelo | All-Make Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V3.2 | 86,00% | 99,2% | 90,0% | 86,0% | 397,0 |
| Qwen3.8-27B | 81,40% | 98,8% | 84,6% | 81,4% | 367,6 |
| Gemma-4-31B-IT | 81,00% | 100,0% | 84,4% | 81,0% | 386,1 |
| GPT-OSS-120B | 81,00% | 99,2% | 84,8% | 81,0% | 673,0 |
| PrismMake-4B | 80,00% | 98,6% | 82,8% | 80,0% | 344,4 |
| Qwen3.6-35B-A3B | 79,40% | 98,8% | 83,2% | 79,4% | 485,1 |
| Base identico (Qwen/Qwen3.5-4B) | 62,20% | 99,2% | 65,0% | 62,2% | 418,0 |

El salto frente al base identico es de +17,80 puntos en Pass@1. La longitud media de salida baja de 418,0 a 344,4 tokens, un 17,6% menos.

## Requisitos de hardware

- El adaptador PEFT (0,2 GB) requiere cargar el modelo base Qwen/Qwen3.5-4B, que en FP16 ocupa aproximadamente 8 GB de VRAM; con cuantizacion de 8 bits ronda los 4 GB y con 4 bits, 2-3 GB.
- Para el GGUF Q4_K_M (2,55 GB) basta con aproximadamente 3-4 GB de VRAM o RAM si se usa inferencia en CPU.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para el modelo base sin cuantizar; cualquier GPU con 6-8 GB (RTX 3060, RTX 4060, 4070) es suficiente con cuantizacion Q4_K_M.
- Alternativa en CPU: funciona con llama.cpp/Ollama, aunque con latencia mayor; no se publican valores concretos de latencia.
- Despliegue: llama.cpp, Ollama y vLLM (este ultimo requiere cargar el adaptador LoRA sobre el modelo base). TGI no consta como soportado de forma explicita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 (All-Make) | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismMake-4B | 4B (LoRA) | 80,00% | Apache-2.0 | Hugging Face (PEFT + GGUF) |
| Qwen3.8-27B | 27B | 81,40% | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | 79,40% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | 81,00% | no disponible | no disponible |
| GPT-OSS-120B | 120B | 81,00% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | 86,00% | no disponible | no disponible |

PrismMake-4B consigue resultados cercanos a modelos de 27-35B en esta tarea concreta, con menor longitud media de salida, a cambio de estar especializado casi exclusivamente en Makefiles. No se dispone de datos de contexto ni de licencias de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: no es un modelo autonomo, requiere cargar Qwen/Qwen3.5-4B y la libreria PEFT.
- La especializacion en Makefiles implica que el modelo no es fiable fuera de ese dominio; no hay datos de calidad en otros lenguajes o tareas.
- Los benchmarks se autocontienen en espacios de trabajo locales de GNU Make sin acceso a red ni registros remotos de artefactos; no miden Makefiles que dependan de descargas externas.
- El corpus es sintetico y generado por profesores (gemma-4-26b-a4b-it, gpt-oss-120b), lo que puede heredar sesgos o estilos de esos modelos.
- Riesgo de alucinacion en objetivos, variables o rutas inexistentes; conviene validar siempre el Makefile generado con make -n o en un entorno aislado.
- No se han publicado datos sobre contexto maximo, idiomas soportados ni comportamiento bilingue.
- La licencia Apache-2.0 del adaptador cubre el propio adaptador; hay que verificar tambien la licencia del modelo base Qwen/Qwen3.5-4B antes de uso comercial en produccion.
- El modelo declara 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/flintglass/PrismMake-4B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismMake-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
