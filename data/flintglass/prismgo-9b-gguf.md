# flintglass/PrismGo-9B-GGUF

## Resumen

PrismGo-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismGo-9B, un modelo denso de 9B parametros especializado en programacion en Go 1.23, con enfasis en concurrencia, genericos, deteccion de carreras de datos y codigo de sistemas. Lo desarrolla el usuario de Hugging Face flintglass y se construye como un ajuste fino (fine-tuning) sobre el modelo base Qwen/Qwen3.5-9B, con licencia Apache 2.0.

El modelo resuelve un problema concreto: la generacion de codigo Go que no solo compila, sino que pasa verificacion estatica (`go vet`) y pruebas de concurrencia con el detector de carreras (`go test -race`). Segun la model card, el ajuste eleva la tasa de exito en un benchmark propio de 24,00% (base sin ajustar) a 69,00%, una mejora de +45 puntos, reduciendo ademas el consumo medio de tokens en un 30,7%.

Su relevancia actual radica en que demuestra un enfoque de "ejecucion verificada" (execution-verified): el entrenamiento y la evaluacion se apoyan en herramientas reales de compilacion y test, no solo en coincidencia textual. La distribucion GGUF permite ejecutarlo en llama.cpp y Ollama en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino denso de 9B parametros sobre Qwen/Qwen3.5-9B, empaquetado como GGUF Q4_K_M. No se dispone de detalles sobre la arquitectura interna del modelo base (numero de capas, atencion, ventana de contexto) en la informacion proporcionada; solo se indica que es un modelo denso.

El entrenamiento se realizo sobre el dataset sintetico flintglass/PrismGo-Hard-Corpus (100% Apache 2.0), compuesto por tareas de un solo archivo `package solution` de Go 1.23 con biblioteca estandar, verificadas mediante `go vet` y `go test -race`. La model card indica que el mejor checkpoint se selecciono estrictamente sobre validacion (n=300, epoca 2). No se mencionan datos de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion destacable es el uso de verificacion por ejecucion real (compilador, linter y ThreadSanitizer) tanto en entrenamiento como en evaluacion.

## Capacidades

- Generacion de codigo Go 1.23 con enfasis en concurrencia (goroutines, canales, sincronizacion).
- Sintesis de codigo que pasa `go vet` y `go test -race` en tareas de un solo paquete.
- Uso de genericos (generics) y codigo de sistemas con biblioteca estandar.
- Sintesis de handlers HTTP.
- Razonamiento orientado a correccion de carreras de datos (race-free).
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de codigo concurrente en Go para servicios backend: el modelo esta ajustado para producir paquetes Go 1.23 que pasan `go vet` y `go test -race`, lo que lo hace adecuado para scaffolding de goroutines, canales y sincronizacion en microservicios.
- Revision y correccion de carreras de datos: puede usarse como asistente para reescribir fragmentos de codigo Go que fallan bajo ThreadSanitizer, dado su entrenamiento especifico en tareas race-free.
- Sintesis de handlers HTTP en biblioteca estandar: util para generar endpoints y middleware sin dependencias externas, un caso cubierto explicitamente por el entrenamiento.
- Generacion de codigo con genericos: apropiado para escribir utilidades y contenedores genericos en Go 1.23.
- Pipelines de CI/CD con verificacion automatica: al integrarse en llama.cpp u Ollama, puede generar codigo candidato que luego se valida con `go vet` y `go test -race` antes de aceptarse, cerrando el bucle de verificacion por ejecucion.
- Prototipado rapido de paquetes Go de un solo archivo: el modelo esta entrenado en el formato `package solution`, por lo que encaja en tareas de generacion de un archivo autocontenido.
- Despliegue local en estaciones de desarrollo: gracias al GGUF Q4_K_M (repo de 5,7 GB), puede ejecutarse con Ollama en equipos con GPU de consumo para asistencia de codigo Go sin conexion.

## Benchmarks y rendimiento

La model card publica resultados de un benchmark propio de Go 1.23 (`go vet` + `go test -race`, `hard_test`, n=500) evaluado con go1.23.4 linux/amd64:

| Modelo | All-Race Pass@1 | `go vet` limpio | Visible Pass | Hidden Pass | Race-Free | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| PrismGo-9B (Trained, Ep 2) | 69,00% | 80,8% | 72,8% | 71,4% | 78,4% | 684,3 |
| Qwen/Qwen3.5-9B (Zero-Shot Base) | 24,00% | 36,2% | 27,0% | 26,6% | 48,8% | 987,9 |
| GPT-OSS-120B (Zero-Shot) | 80,40% | 90,0% | 84,4% | 81,6% | 87,8% | 1834,8 |
| Gemma-4-31B-IT (Zero-Shot) | 75,00% | 83,8% | 77,8% | 76,2% | 80,2% | 969,1 |
| DeepSeek-V3.2 (Zero-Shot) | 67,00% | 82,8% | 73,2% | 69,4% | 79,0% | 801,3 |
| Qwen3.8-27B (Zero-Shot) | 57,00% | 68,8% | 60,8% | 58,6% | 70,8% | 1179,5 |
| Qwen3.6-35B-A3B (Zero-Shot) | 52,40% | 67,4% | 56,2% | 55,8% | 64,2% | 1111,0 |

Mejora neta frente al base identico: 24,00% -> 69,00% (+45,00 puntos). Eficiencia de tokens frente al base: 987,9 -> 684,3 (-30,7%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_K_M ocupa 5,7 GB, por lo que se estima un uso de VRAM de aproximadamente 6-7 GB incluyendo overhead de contexto; no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPU de consumo con 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores), aunque no se confirma oficialmente.
- Opciones de despliegue: llama.cpp y Ollama (etiquetas del Hub); el comando indicado es `ollama run hf.co/flintglass/PrismGo-9B-GGUF:Q4_K_M`. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Race Pass@1 (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGo-9B-GGUF | 9B denso | no disponible | 69,00% | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B denso | no disponible | 24,00% | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 57,00% | no disponible en la informacion | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 67,00% | no disponible en la informacion | no disponible |

La comparativa se limita al benchmark propio del autor; no hay datos de contexto ni de benchmarks estandar para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de codigo, puede generar APIs o firmas de biblioteca inexistentes.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base Qwen/Qwen3.5-9B en la informacion proporcionada, lo que conviene verificar antes de produccion.
- Alcance del entrenamiento: la model card advierte explicitamente de que el rendimiento refleja tareas sinteticas de un solo paquete (concurrencia, genericos, handlers HTTP) y no garantiza mejoras equivalentes en microservicios Go multi-repositorio.
- Datos sinteticos: el entrenamiento y la evaluacion usan un corpus sintetico, por lo que la generalizacion a codigo real de produccion no esta demostrada.
- Cuantizacion: solo se ofrece Q4_K_M; puede haber perdida de precision frente al modelo original flintglass/PrismGo-9B sin cuantizar.
- Reputacion del modelo: 166 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismGo-9B-GGUF
- Modelo original sin cuantizar: https://huggingface.co/flintglass/PrismGo-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
