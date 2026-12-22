# flintglass/PrismGo-4B-GGUF

## Resumen

PrismGo-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo PrismGo-4B, un ajuste fino denso de 4.205.751.296 parametros derivado de Qwen/Qwen3.5-4B, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Su especialidad es la generacion de codigo Go 1.23 orientado a sistemas y concurrencia, con enfasis en la correccion verificada frente al race detector de Go y en el uso de genericos.

El modelo resuelve un problema muy concreto: los modelos generalistas de 4B apenas producen codigo Go concurrente que pase `go vet` y `go test -race` de forma fiable. Segun los datos del autor, el ajuste eleva la tasa de aprobacion Race Pass@1 del 15,80% del modelo base al 61,00% sobre un corpus sintetico de 500 tareas, con una reduccion del 25,1% en tokens generados (932,8 a 699,1 de media). Es relevante porque demuestra que un modelo pequeno y desplegable en hardware de consumo puede especializarse de forma verificable en un dominio de sistemas exigente.

El repo ocupa 2,7 GB e incluye los pesos GGUF listos para llama.cpp y Ollama. La model card advierte explicitamente de que el entrenamiento y la evaluacion se hicieron sobre tareas sinteticas de un solo fichero (`package solution`), por lo que no garantiza mejoras equivalentes en microservicios Go multi-repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor publica la variante Q4_K_M como build principal |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

Arquitectura transformer densa heredada de Qwen/Qwen3.5-4B, con 4.205.751.296 parametros y sin componentes de mezcla de expertos. El autor no detalla en la informacion disponible la configuracion interna (numero de capas, dimensiones, atencion) ni la longitud de contexto nativa.

El ajuste se realizo sobre el dataset sintetico `flintglass/PrismGo-Hard-Corpus` (100% Apache-2.0), compuesto por tareas Go 1.23 de un solo fichero (`package solution`) centradas en concurrencia, genericos y handlers HTTP, verificadas mediante `go vet` y `go test -race` con ThreadSanitizer. El checkpoint seleccionado es la Epoca 2, elegida estrictamente sobre validacion (n=300). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal es el bucle de verificacion ejecutable: el modelo se optimiza contra pruebas reales de compilacion y race detection, no solo contra coincidencia textual.

## Capacidades

- Generacion de codigo Go 1.23 para tareas de sistemas y concurrencia (goroutines, canales, sincronizacion).
- Sintesis de codigo con genericos de Go.
- Generacion de handlers HTTP en Go.
- Produccion de codigo que pasa `go vet` y `go test -race` con verificacion ejecutable (segun la evaluacion del autor).
- Razonamiento sobre problemas de concurrencia y condiciones de carrera.
- Conversacion en ingles (tag `conversational`).
- Compatible con endpoints y despliegue via llama.cpp y Ollama.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de codigo Go concurrente en produccion: el modelo puede sintetizar funciones con goroutines y canales que pasan `go vet` y `go test -race`, reduciendo el tiempo de revision manual en pipelines de CI/CD que ejecutan esas comprobaciones automaticamente.
- Revision y correccion de race conditions: dada una funcion Go con acceso concurrente a memoria compartida, el modelo puede reescribirla para eliminar carreras detectadas por ThreadSanitizer, aprovechando su entrenamiento contra el race detector.
- Sintesis de handlers HTTP en Go: util para generar endpoints `net/http` con manejo de concurrencia correcto en servicios ligeros.
- Codigo con genericos de Go: el modelo puede producir funciones y tipos genericos para utilidades de colecciones o cache, un area donde los modelos base de 4B cometen errores de tipado.
- Asistente de desarrollo integrado en IDE o CLI: al ser un GGUF Q4_K_M de ~2,7 GB, puede ejecutarse localmente en estaciones de trabajo para autocompletar o generar funciones Go sin enviar codigo a la nube.
- Generacion de pruebas unitarias y de estres concurrentes: el modelo puede proponer tests que ejerciten concurrencia, alineados con el formato del corpus de entrenamiento.
- Prototipado rapido de utilidades de sistemas en Go: paquetes pequenos de un solo fichero para scripts de infraestructura, procesamiento de lineas o workers concurrentes.

## Benchmarks y rendimiento

Evaluacion oficial del autor con `go1.23.4 linux/amd64` (`go vet ./...` + `go test -race -v ./...`) sobre `hard_test` (n=500), checkpoint Epoca 2 seleccionado sobre validacion (n=300):

| Modelo | All-Race Pass@1 | `go vet` Clean | Visible Pass | Hidden Pass | Race-Free | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| PrismGo-4B (Trained, Ep 2) | 61,00% | 75,2% | 63,6% | 63,4% | 70,4% | 699,1 |
| Qwen/Qwen3.5-4B (Zero-Shot Base) | 15,80% | 28,4% | 19,2% | 17,8% | 41,2% | 932,8 |
| GPT-OSS-120B (Frontier Zero-Shot) | 80,40% | 90,0% | 84,4% | 81,6% | 87,8% | 1834,8 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 75,00% | 83,8% | 77,8% | 76,2% | 80,2% | 969,1 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 67,00% | 82,8% | 73,2% | 69,4% | 79,0% | 801,3 |
| Qwen3.8-27B (Frontier Zero-Shot) | 57,00% | 68,8% | 60,8% | 58,6% | 70,8% | 1179,5 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 52,40% | 67,4% | 56,2% | 55,8% | 64,2% | 1111,0 |

Ganancia neta frente al modelo base identico: de 15,80% a 61,00% (+45,20 puntos). Eficiencia de tokens frente al base: de 932,8 a 699,1 (-25,1%). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_K_M ocupa aproximadamente 2,7 GB en disco; la VRAM necesaria es del orden de 3 a 4 GB incluyendo overhead de contexto y KV cache (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM puede ejecutarlo holgadamente; en el rango profesional, A100, H100 o L40S lo ejecutan con amplio margen.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070, RTX 4090 y similares; tambien en GPUs de 6-8 GB con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismGo-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Race Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGo-4B-GGUF | ~4B denso | No disponible | 61,00% | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | ~4B denso | No disponible | 15,80% | No disponible en esta ficha | HF |
| DeepSeek-V3.2 | No disponible | No disponible | 67,00% | No disponible en esta ficha | Zero-shot evaluado |
| Qwen3.8-27B | ~27B | No disponible | 57,00% | No disponible en esta ficha | Zero-shot evaluado |

Frente a su modelo base, PrismGo-4B multiplica por casi cuatro la tasa de aprobacion Race Pass@1 con un 25,1% menos de tokens. Frente a modelos frontier de 27B o 120B, un 4B especializado se acerca al rango de DeepSeek-V3.2 y supera a Qwen3.8-27B en esta tarea concreta, aunque con menor margen frente a GPT-OSS-120B y Gemma-4-31B-IT. La comparativa solo es valida para tareas Go de un fichero del corpus evaluado; no hay datos para tareas generales.

## Limitaciones y advertencias

- Entrenamiento y evaluacion 100% sinteticos sobre tareas Go de un solo fichero (`package solution`): los resultados no garantizan mejoras equivalentes en microservicios Go multi-repo, proyectos con dependencias externas o codigo de mas de un fichero.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en APIs de Go o librerias no cubiertas por el corpus; conviene validar siempre con `go vet` y `go test -race` en produccion.
- La longitud de contexto no esta documentada; tareas que requieran ventanas largas deben verificarse empiricamente.
- El modelo esta especializado en Go: su rendimiento en otras tareas (lenguajes distintos, razonamiento general, matematicas) no esta evaluado y probablemente sea inferior al de su base.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el corpus sintetico ni sobre la idoneidad para produccion.
- El checkpoint seleccionado (Epoca 2) se eligio sobre validacion interna; no hay evaluacion independiente de terceros.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGo-4B-GGUF
- Modelo base no cuantizado: https://huggingface.co/flintglass/PrismGo-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
