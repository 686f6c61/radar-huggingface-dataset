# flintglass/PrismShell-9B

## Resumen

PrismShell-9B es un adaptador LoRA (PEFT) para el modelo base Qwen/Qwen3.5-9B, publicado por el usuario flintglass (Wave 53) y orientado a la generacion de scripts de Bash para entornos Linux, SRE y DevOps. El adaptador se ha entrenado sobre el dataset sintetico flintglass/PrismShell-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado) y se distribuye bajo licencia Apache-2.0.

Su propuesta de valor es concreta: cada script generado durante la generacion del corpus se verifico con shellcheck v0.10.0 (-S warning -s bash), bash -n y ejecucion sandbox con bash -euo pipefail, incluyendo pruebas unitarias ocultas sobre espacios, comillas, globs, ficheros con guion inicial, ausencia de salto de linea final, codigos de salida y limpieza con trap. Segun la model card, el adaptador eleva la tasa de aprobacion Pass@1 en el conjunto hard_test (n=500) del 16,20% del base al 50,80%, y reduce la longitud media de salida de 1.255,0 a 675,4 tokens.

Es relevante ahora porque demuestra que un adaptador pequeno sobre un modelo de 9B puede superar en una tarea de nicho verificada a modelos mucho mayores (hasta 120B) cuando el entrenamiento se apoya en validacion tool-based estricta en lugar de solo datos sinteticos sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no debe inferirse) |
| Parametros activos | No aplica (no es MoE; el base es denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible para el adaptador; existe un GGUF Q4_K_M standalone de 5,29 GB en el repo flintglass/PrismShell-9B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT LoRA); GGUF Q4_K_M en el repo GGUF |

Tamano del repositorio: 18,2 GB. Descargas registradas: 74. Creado el 2026-12-14 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El modelo es un modulo de adaptacion LoRA que se acopla a Qwen/Qwen3.5-9B mediante la libreria PEFT. No se modifica la arquitectura base: se inyectan matrices de bajo rango en las capas del transformer y los pesos resultantes se guardan en adapter_model.safetensors. Para inferencia local standalone se ofrece una version fusionada y cuantizada a Q4_K_M (5,29 GB) pensada para llama.cpp y Ollama.

El entrenamiento se realizo sobre el corpus sintetico flintglass/PrismShell-Hard-Corpus, generado con profesores Apache-2.0 y verificado en vivo con shellcheck v0.10.0 + bash 5.x. La seleccion de checkpoint fue estricta sobre validacion (best_epoch=2). El diseno clave es la verificacion en bucle cerrado: solo se aceptan scripts que pasan analisis estatico (bash -n, shellcheck sin warnings), ejecucion sandbox y pruebas unitarias visibles y ocultas. No se declara uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de scripts de Bash para Linux orientados a tareas de SRE y DevOps.
- Cumplimiento estricto de shellcheck (-S warning -s bash) en el 84,4% de las salidas del conjunto hard_test.
- Manejo robusto de casos limite de shell: espacios, comillas, globs, ficheros que empiezan por guion, ausencia de salto de linea final, codigos de salida y limpieza con trap.
- Codigo conciso: 675,4 tokens medios frente a 1.255,0 del base, lo que reduce coste de inferencia y lectura.
- Capacidad general de generacion de texto heredada del modelo base Qwen/Qwen3.5-9B.
- Soporte multilingue limitado al ingles segun los metadatos (en).
- No se documenta soporte de tool calling, modo de razonamiento explicito ni vision en la informacion disponible.

## Casos de uso

- Automatizacion de tareas de administracion Linux en CI/CD: generar scripts de instalacion, limpieza o despliegue que pasen shellcheck antes de commitearse, gracias a la tasa del 84,4% de salida sin warnings.
- Generacion de scripts de backup y rotacion: el modelo maneja trap para cleanup y codigos de salida, adecuado para scripts que deben dejar el sistema consistente tras fallos.
- Migracion y refactorizacion shell en entornos legacy: reescribir one-liners fragiles por scripts robustos con comillas correctas y manejo de ficheros con nombres problematicos (espacios, guiones iniciales).
- Creacion de utilidades de monitorizacion y alerta en Bash: scripts de parseo de logs y metricas con coreutils, reduciendo el numero de iteraciones manuales por la brevedad de las salidas (675,4 tokens medios).
- Formacion y evaluacion de pipelines de codigo: usar el adaptador como generador candidato en un sistema de ensemble verificado con shellcheck y ejecucion en sandbox.
- Generacion asistida en editores y asistentes de terminal: integrar el adaptador para autocompletar scripts de shell en tareas de SRE, con la garantia de que las salidas suelen pasar validacion estatica.
- Auditoria de scripts existentes: pedir reescrituras que satisfagan shellcheck y comprobar la mejora frente al original.

## Benchmarks y rendimiento

Resultados de hard_test (n=500) publicados en la model card:

| Modelo | All-Shell Pass@1 | ShellCheck Zero-Warn | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismShell-9B (9B) | 50,80% | 84,4% | 62,4% | 50,8% | 675,4 |
| Qwen3.6-35B-A3B | 35,20% | 68,0% | 42,2% | 35,2% | 1.405,5 |
| Gemma-4-31B-IT | 34,40% | 84,2% | 42,4% | 34,4% | 945,6 |
| GPT-OSS-120B | 33,00% | 80,0% | 39,0% | 33,0% | 2.115,3 |
| Qwen3.8-27B | 29,60% | 65,4% | 34,6% | 29,6% | 1.404,5 |
| DeepSeek-V3.2 | 21,40% | 64,6% | 27,4% | 21,4% | 1.362,9 |
| Base identico (Qwen/Qwen3.5-9B) | 16,20% | 48,2% | 20,4% | 16,2% | 1.255,0 |

Delta frente al base: +34,60 puntos de Pass@1, +36,2 puntos de ShellCheck Zero-Warn y una reduccion del 46,2% en tokens de salida.

## Requisitos de hardware

- Adaptador LoRA: requiere cargar el base Qwen/Qwen3.5-9B completo en memoria. La VRAM depende del base y de la precision elegida; no se proporciona una cifra concreta en la informacion disponible y no debe inferirse del recuento de parametros.
- Alternativa standalone: GGUF Q4_K_M de 5,29 GB, ejecutable con llama.cpp u Ollama.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: el GGUF Q4_K_M (5,29 GB) cabe en tarjetas con 8 GB o mas de VRAM; la version en PEFT requiere la VRAM del base en la precision elegida.
- Opciones de despliegue: llama.cpp y Ollama con el repo flintglass/PrismShell-9B-GGUF; PEFT con transformers para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | All-Shell Pass@1 | ShellCheck Zero-Warn | Avg Tokens | Licencia |
|---|---|---:|---:|---:|---|
| PrismShell-9B | 9B (base) | 50,80% | 84,4% | 675,4 | Apache-2.0 |
| Qwen3.6-35B-A3B | 35B-A3B | 35,20% | 68,0% | 1.405,5 | no disponible en la informacion |
| Gemma-4-31B-IT | 31B | 34,40% | 84,2% | 945,6 | no disponible en la informacion |
| GPT-OSS-120B | 120B | 33,00% | 80,0% | 2.115,3 | no disponible en la informacion |
| Base Qwen/Qwen3.5-9B | 9B | 16,20% | 48,2% | 1.255,0 | no disponible en la informacion |

La comparativa se limita a los datos de la model card; no se dispone de cifras de contexto, cuantizacion ni licencia de los modelos competidores en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repo no esta verificado; no se debe usar para estimar tamano de pesos ni VRAM.
- Los benchmarks evaluan tareas de Bash puro y coreutils; la orquestacion multi-host por SSH y las herramientas interactivas de TTY quedan fuera de la distribucion evaluada.
- El corpus es sintetico; la cobertura puede sesgarse hacia los patrones representados en el dataset.
- Solo se declara soporte de ingles; el uso en prompts en otros idiomas no esta validado.
- La tasa de ShellCheck Zero-Warn es del 84,4%, no del 100%: en produccion sigue siendo necesario validar con shellcheck y ejecutar en sandbox antes de desplegar.
- Riesgo de alucinacion en herramientas, rutas o flags no presentes en el corpus; los scripts deben revisarse manualmente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen3.5-9B, cuya licencia no se especifica en la informacion disponible.
- No se documenta soporte de tool calling ni modo de razonamiento explicito; no asumir esas capacidades en pipelines que las requieran.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/flintglass/PrismShell-9B
- GGUF standalone Q4_K_M: https://huggingface.co/flintglass/PrismShell-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
