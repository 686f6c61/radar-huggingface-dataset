# flintglass/Gemma-4-26B-A4B-PrismMake-GGUF

## Resumen

Gemma-4-26B-A4B-PrismMake-GGUF es la distribucion en formato GGUF (cuantizacion Q4_K_M, 15,64 GB) de un ajuste fino LoRA sobre el modelo multimodal de Google `google/gemma-4-26b-a4b-it`, publicado por el usuario flintglass dentro de su iniciativa denominada Wave 66. El ajuste esta especializado en un dominio muy concreto: la generacion y reparacion de ficheros GNU Make 4.3 para proyectos Linux, con enfasis en reglas de patron, variables automaticas, prerrequisitos order-only, objetivos `.PHONY`, construccion incremental y VPATH.

La relevancia practica reside en que el modelo resultante no se evalua solo con metricas textuales, sino ejecutando cada Makefile generado en un espacio de trabajo aislado con GNU Make 4.3 contra fixtures visibles y adversarios ocultos. Segun la model card, la variante ajustada alcanza un 87,00 % de Pass@1 en el conjunto `hard_test` (n=500), frente al 79,00 % del modelo base identico, y reduce la longitud media de salida de 983,1 a 330,0 tokens.

El formato GGUF permite desplegar el modelo en llama.cpp y Ollama sin GPU de gran capacidad, con una ventana de contexto declarada de 8.192 tokens en el ejemplo de arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura 26B-A4B del modelo base; detalles arquitectonicos no disponibles |
| Parametros totales | 26B (segun la denominacion del modelo base) |
| Parametros activos | 4B (segun la nomenclatura A4B del modelo base) |
| Longitud de contexto | 8192 tokens en el ejemplo de arranque de la model card; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26b-a4b-it`, una arquitectura Mixture-of-Experts de 26.000 millones de parametros totales y 4.000 millones activos. Sobre esa base se aplica un adaptador PEFT LoRA entrenado exclusivamente con el corpus sintetico `flintglass/PrismMake-Hard-Corpus`, generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). La model card no detalla hiperparametros del LoRA, numero de tokens de entrenamiento, composicion exacta del dataset ni si se empleo DPO o RLHF; esos datos figuran como no disponibles.

Lo diferencial del proceso es la verificacion en ejecucion: cada Makefile producido se ejecuta con GNU Make 4.3 en espacios de trabajo aislados frente a fixtures visibles y a fixtures adversarios ocultos. Los casos cubren reglas de patron, variables automaticas (`$@`, `$<`, `$^`), prerrequisitos order-only (`|`), objetivos `.PHONY`, comprobaciones de reconstruccion incremental y up-to-date, `.ONESHELL`, construcciones multi-directorio con VPATH y ficheros stamp, overrides con `?=`, variables especificas de objetivo y limpieza con `clean`. La seleccion de checkpoint se realizo unicamente sobre el conjunto de validacion (`best_epoch=2`), sin acceso al conjunto de test.

## Capacidades

- Generacion de ficheros Makefile completos y funcionales para proyectos Linux, orientados a GNU Make 4.3.
- Razonamiento sobre reglas de patron, variables automaticas, prerrequisitos order-only y cadenas de dependencias.
- Diseno de construccion incremental con ficheros stamp, VPATH y objetivos `.PHONY` correctamente declarados.
- Uso de `.ONESHELL`, variables especificas de objetivo y overrides condicionales (`?=`).
- Capacidad de evaluacion ejecucion-verificada: el modelo esta alineado para producir Makefiles que compilan y se ejecutan sin errores en espacios de trabajo locales.
- Soporte de tool calling y function calling: no disponible (no declarado en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponibles (no declaradas).
- Capacidades multilingues: no disponibles; el corpus de ajuste es tecnicamente anglofono y centrado en GNU Make.

## Casos de uso

- Generacion de Makefiles para brecha de compilacion en CI/CD: introducir el arbol de directorios y las reglas deseadas y obtener un Makefile ejecutable con reglas de patron y variables automaticas, verificado en local antes de subirlo al pipeline.
- Reparacion de Makefiles rotos en repositorios heredados: el modelo es adecuado por su entrenamiento con `.ONESHELL`, VPATH y reglas de reconstruccion incremental, que son justamente los puntos donde mas fallos aparecen en proyectos antiguos.
- Migracion de scripts de shell a Makefile: dado un conjunto de comandos de compilacion y empaquetado, el modelo produce un Makefile con objetivos `.PHONY`, dependencias declaradas y `clean` higienico.
- Agente de mantenimiento en un flujo de CI: integrar el modelo como generador de parches sobre el fichero Makefile cuando falla una tarea del pipeline; su formato GGUF permite servirlo en un contenedor con llama.cpp u Ollama.
- Automatizacion de builds reproducibles en entornos de investigacion: el modelo reduce la longitud de salida a unos 330 tokens de media, lo que abarata el coste de contexto en un bucle de generacion-reparacion.
- Soporte interno a desarrolladores: asistente en el editor que explica y corrige reglas Make ante errores de dependencias o de variables automaticas.
- Generacion de plantillas Makefile para nuevos proyectos: los objetivos y reglas son verificables en ejecucion, lo que reduce el ciclo de iteracion manual en el arranque de un repositorio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto `hard_test` (n=500, mismo protocolo para todos los modelos; espacios de trabajo locales de GNU Make sin descargas de red):

| Modelo | All-Make Pass@1 | Hygiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismMake (26B-A4B MoE) | 87,00 % | 99,4 % | 89,0 % | 87,0 % | 330,0 |
| DeepSeek-V3.2 | 86,00 % | 99,2 % | 90,0 % | 86,0 % | 397,0 |
| Qwen3.8-27B | 81,40 % | 98,8 % | 84,6 % | 81,4 % | 367,6 |
| Gemma-4-31B-IT | 81,00 % | 100,0 % | 84,4 % | 81,0 % | 386,1 |
| GPT-OSS-120B | 81,00 % | 99,2 % | 84,8 % | 81,0 % | 673,0 |
| Qwen3.6-35B-A3B | 79,40 % | 98,8 % | 83,2 % | 79,4 % | 485,1 |
| Gemma-4-26B-A4B-IT (base identica) | 79,00 % | 99,8 % | 82,8 % | 79,0 % | 983,1 |

Delta frente al base identico: +8,00 puntos de Pass@1 y una reduccion del 66,4 % en tokens medios de salida. No se han publicado en la informacion disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- El fichero publicado pesa 15,64 GB en Q4_K_M. Como referencia, la inferencia requiere aproximadamente esa cifra en VRAM mas la reserva para la cache KV de 8.192 tokens; el valor exacto de la cache KV no esta disponible.
- GPU recomendadas: H100 (80 GB) y A100 (40 o 80 GB) para vLLM u otros servidores de alto rendimiento; A10G, L40S o L4 para despliegues de produccion moderados.
- En GPUs consumer cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) con Q4_K_M y la cache KV completa en 8.192 tokens. En tarjetas de 16 GB (RTX 4080, RX 7900 XT) requeriria cuantizaciones mas agresivas no publicadas. En tarjetas de 12 GB solo cabe con offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/Gemma-4-26B-A4B-PrismMake-GGUF:Q4_K_M --port 8080 -c 8192`), Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismMake-GGUF:Q4_K_M`) y, mediante conversion a otro formato, vLLM o TGI (no documentado en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Make Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/Gemma-4-26B-A4B-PrismMake-GGUF | 26B totales / 4B activos | 8192 en el ejemplo de arranque | 87,00 % | Apache-2.0 | GGUF en Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 86,00 % | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 81,40 % | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 81,00 % | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 79,40 % | no disponible | no disponible |
| Gemma-4-26B-A4B-IT (base) | 26B totales / 4B activos | no disponible | 79,00 % | no disponible | no disponible |

Los modelos comparados se evaluan con el mismo protocolo `hard_test` de la model card del autor; sus datos de licencia, contexto y disponibilidad no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el ajuste esta orientado a GNU Make 4.3 en Linux. El rendimiento fuera de ese dominio (otras herramientas de build, otros sistemas operativos, tareas de proposito general) no esta documentado y no debe asumirse.
- Evaluacion sobre corpus sintetico: la model card declara explicitamente que los benchmarks usan espacios de trabajo locales de GNU Make sin descargas de red ni registros remotos. Los resultados no garantizan comportamiento equivalente en builds que dependan de servicios externos.
- Riesgo de alucinacion: no se han publicado pruebas de robustez frente a reglas de Make conceptualmente plausibles pero erroneas en contextos ajenos al corpus. Aunque la metrica de ejecucion ayuda, el Pass@1 es del 87 % en el conjunto de test, por lo que el 13 % restante sigue siendo fallo.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: el ejemplo de arranque fija 8.192 tokens; en proyectos con Makefiles muy largos o arboles de dependencias extensos el modelo puede truncar contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, redistribucion y modificacion con atribucion y aviso de cambios. Sin embargo, el modelo base es de Google y la cadena de licencias efectiva depende de los terminos del base (`google/gemma-4-26b-a4b-it`), no disponibles en la informacion proporcionada; conviene verificar el cumplimiento antes de usarlo en produccion.
- Advertencia de despliegue: Q4_K_M reduce la precision de los pesos. No se ha publicado una comparacion de calidad frente a cuantizaciones mayores, de modo que el impacto en el Pass@1 a 87,00 % del adaptador original PEFT no esta cuantificado.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta; no existe comunidad ni soporte documentado para esta publicacion concreta.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismMake-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismMake
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
