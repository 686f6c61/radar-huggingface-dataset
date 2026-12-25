# flintglass/Gemma-4-E4B-PrismShell

## Resumen

Gemma-4-E4B-PrismShell es un adaptador LoRA (PEFT) publicado por flintglass sobre el modelo base google/gemma-4-e4b-it, especializado en la generacion de scripts de Bash para entornos Linux, operaciones (DevOps) y fiabilidad de sitio (SRE). El adaptador se ha entrenado sobre el corpus sintetico flintglass/PrismShell-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido) y todo el material se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que demuestra que un ajuste LoRA acotado puede superar en tareas de shell a modelos mucho mas grandes: en el conjunto hard_test de 500 tareas, el adaptador eleva el Pass@1 de 11,60 % (modelo base) a 44,40 %, mejora la tasa de cero avisos de ShellCheck del 35,8 % al 84,0 % y reduce la longitud media de salida de 1.415,1 a 656,6 tokens. El modelo base es Gemma-4-E4B, un modelo de la familia Gemma 4 de Google con unos 4.500 millones de parametros efectivos segun la propia model card.

El repositorio contiene unicamente los pesos del adaptador (adapter_model.safetensors); para inferencia local autonomo con llama.cpp u Ollama existe una version GGUF Q4_K_M de 4,94 GB publicada aparte. El adaptador se carga con PEFT sobre el modelo base y esta dirigido a pipelines que necesitan scripts Bash correctos y limpios, no a conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma-4-E4B; arquitectura interna del base no disponible |
| Parametros totales | No disponible (la model card cita "4.5B effective" para el modelo fine-tuneado) |
| Parametros activos | No aplica: no se declara arquitectura MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; se referencia GGUF Q4_K_M (4,94 GB) en el repositorio GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA adapter: adapter_model.safetensors); GGUF Q4_K_M en repositorio separado |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado sobre google/gemma-4-e4b-it, un modelo de la familia Gemma 4 con aproximadamente 4.500 millones de parametros efectivos. La model card no detalla la arquitectura interna del base (atencion, capas, cabezas ni mecanismos de atencion), por lo que esos datos no estan disponibles. El adaptador se carga con peft.PeftModel sobre el base en transformers, y para despliegue autonomo se ofrece una version fusionada en GGUF.

El entrenamiento utilizo exclusivamente flintglass/PrismShell-Hard-Corpus, compuesto por 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido hard_test. Los datos son sinteticos, generados con profesores Apache-2.0, y cada script se verifico en vivo con shellcheck v0.10.0 (-S warning -s bash), bash -n y ejecucion aislada con bash -euo pipefail, incluyendo pruebas unitarias ocultas adversariales sobre espacios, comillas, globs, ficheros con guion inicial, ausencia de salto de linea final, codigos de salida y limpieza con trap. La seleccion del checkpoint se hizo estrictamente sobre validacion (best_epoch=2). No se indica si hubo RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generacion de scripts Bash y comandos de shell para Linux, con enfasis en correccion sintactica y buenas practicas.
- Cumplimiento de reglas de shellcheck v0.10.0 en modo warning (84,0 % de cero avisos en hard_test).
- Manejo robusto de casos adversariales: espacios, comillas, globs, nombres con guion inicial, ausencia de salto de linea final, codigos de salida y limpieza con trap.
- Tareas de automatizacion DevOps y SRE de un solo host con Bash y coreutils.
- Salidas mas concisas que el base: 656,6 tokens medios frente a 1.415,1.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponibles en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de scripts de aprovisionamiento de servidores: el modelo produce scripts Bash validados por shellcheck para instalar paquetes, configurar servicios y crear usuarios, reduciendo la tasa de errores sintacticos frente al base.
- Revision y correccion de scripts existentes: dado un script con avisos de shellcheck, el adaptador puede reescribirlo para eliminar avisos y manejar correctamente comillas y codigos de salida.
- Pipelines de CI/CD: generacion automatica de pasos de shell en workflows que deben ejecutarse con bash -euo pipefail, con el modelo como generador de fragmentos verificables antes de su merge.
- Automatizacion de tareas de mantenimiento en cron: scripts de rotacion de logs, copias de seguridad o limpieza de temporales que manejen nombres con espacios o guiones iniciales y limpien con trap.
- Herramientas de diagnostico para SRE: generacion de comandos de inspeccion de disco, procesos, red y servicios que devuelvan codigos de salida coherentes en pipelines.
- Asistentes internos de documentacion operativa: conversion de descripciones en lenguaje natural a scripts cortos y auditables, aprovechando la reduccion de longitud media de salida.
- Entornos de formacion: evaluacion comparativa de generacion de shell con un modelo pequeno (4,5B) que supera a modelos de 27B-120B en este benchmark concreto.

## Benchmarks y rendimiento

Resultados declarados en hard_test (n=500), identicos para base y modelo entrenado:

| Modelo | All-Shell Pass@1 | ShellCheck cero avisos | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismShell (4.5B effective) | 44,40 % | 84,0 % | 54,4 % | 44,4 % | 656,6 |
| Qwen3.6-35B-A3B | 35,20 % | 68,0 % | 42,2 % | 35,2 % | 1.405,5 |
| Gemma-4-31B-IT | 34,40 % | 84,2 % | 42,4 % | 34,4 % | 945,6 |
| GPT-OSS-120B | 33,00 % | 80,0 % | 39,0 % | 33,0 % | 2.115,3 |
| Qwen3.8-27B | 29,60 % | 65,4 % | 34,6 % | 29,6 % | 1.404,5 |
| DeepSeek-V3.2 | 21,40 % | 64,6 % | 27,4 % | 21,4 % | 1.362,9 |
| Gemma-4-E4B-IT (base identico) | 11,60 % | 35,8 % | 15,2 % | 11,6 % | 1.415,1 |

Mejoras frente al base: +32,80 puntos de Pass@1, +48,2 puntos en ShellCheck cero avisos y reduccion del 53,6 % en tokens medios de salida.

## Requisitos de hardware

- VRAM del adaptador: minima (adapter_model.safetensors, PEFT); el cuello de botella es el modelo base google/gemma-4-e4b-it de ~4,5B parametros efectivos.
- VRAM estimada del base en bf16: en torno a 9-10 GB (calculado a partir de 4,5B parametros; no verificado en la informacion).
- Version GGUF Q4_K_M: 4,94 GB de fichero; cabe en GPU consumer de 8 GB en inferencia con llama.cpp y en CPU.
- GPU recomendadas: no disponibles en la informacion; por tamano, el base en bf16 requiere GPU de 16 GB o superior (RTX 4080/4090, A10, L4) y la version cuantizada puede ejecutarse en RTX 3060/4060 de 8 GB.
- Despliegue: transformers + peft para el adaptador, y llama.cpp u Ollama con el GGUF Q4_K_M del repositorio flintglass/Gemma-4-E4B-PrismShell-GGUF. Soporte en vLLM o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 hard_test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismShell | 4,5B efectivos | No disponible | 44,40 % | Apache-2.0 | Adaptador PEFT + GGUF Q4_K_M |
| Gemma-4-E4B-IT (base) | 4,5B efectivos | No disponible | 11,60 % | Apache-2.0 | Repositorio google/gemma-4-e4b-it |
| Qwen3.6-35B-A3B | No disponible | No disponible | 35,20 % | No disponible | No disponible en la informacion |
| Gemma-4-31B-IT | No disponible | No disponible | 34,40 % | Apache-2.0 | Repositorio google/gemma-4-31b-it |
| GPT-OSS-120B | No disponible | No disponible | 33,00 % | No disponible | Repositorio openai/gpt-oss-120b |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse en corpus sintetico de Bash, el modelo no incorpora conocimiento general fuera de ese dominio.
- Riesgo de alucinacion: persiste en un 55,6 % de fallos de Pass@1 en hard_test; los scripts generados deben validarse con shellcheck y ejecutarse en aislado antes de produccion.
- Distribucion evaluada: tareas Bash y coreutils de un solo host. La orquestacion SSH multi-host y las herramientas interactivas de TTY quedan fuera de la distribucion evaluada, segun el propio autor.
- Idioma: solo ingles declarado; mensajes, comentarios o documentacion en castellano no estan cubiertos.
- Contexto: la longitud de contexto no se declara en el repositorio, por lo que no puede asumirse una ventana concreta.
- Licencia: Apache-2.0 permite uso comercial; debe verificarse que el modelo base google/gemma-4-e4b-it mantiene compatibilidad de licencia para el uso previsto.
- Repositorio PEFT: no son pesos autocontenidos; requiere descargar el modelo base (~4,5B) ademas del adaptador.
- Metricas del autor: los benchmarks son autoinformados por flintglass; el recuento de parametros del repo no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismShell
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismShell-GGUF
- Dataset: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
