# flintglass/Gemma-4-E4B-PrismGo-GGUF

## Resumen

Gemma-4-E4B-PrismGo-GGUF es una compilación cuantizada en formato GGUF (Q4_K_M) del ajuste fino PrismGo sobre el modelo base google/gemma-4-e4b-it. Lo publica el usuario flintglass y está especializado en generación de código Go 1.23 para tareas de sistemas y concurrencia, con verificación de ejecución mediante `go vet` y `go test -race` (ThreadSanitizer). El modelo tiene 7.463.013.674 parámetros en sus pesos y la model card lo describe como un "E4B (4.5B effective)", una arquitectura de parámetros efectivos de la familia Gemma 4.

El problema que aborda es la generación de código Go correcto en condiciones de concurrencia: el ajuste fino se entrenó sobre un corpus sintético (flintglass/PrismGo-Hard-Corpus) de tareas de un solo fichero `package solution` con la biblioteca estándar de Go 1.23, verificadas con el detector de carreras. Según la model card, el ajuste eleva el Pass@1 en el benchmark oficial de 31,60 % (base sin ajuste) a 80,80 %, con una reducción del 54,7 % en tokens generados.

Es relevante porque demuestra que un ajuste fino pequeño y verificado por ejecución sobre un modelo de ~4,5B efectivos puede igualar o superar en una tarea muy concreta a modelos frontera mucho mayores (GPT-OSS-120B, Gemma-4-31B-IT, DeepSeek-V3.2) en el benchmark propio del autor, y además se distribuye en GGUF listo para llama.cpp y Ollama bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B con ~4,5B de parámetros efectivos según la model card); detalles internos no disponibles |
| Parámetros totales | 7.463.013.674 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); no se listan otras variantes en la información disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base google/gemma-4-e4b-it, que la model card identifica como "E4B (4.5B effective)". No se proporcionan detalles sobre la arquitectura interna (número de capas, atención, tipo de normalización) ni sobre el proceso de ajuste (método, hiperparámetros, número de épocas más allá de que el mejor checkpoint se seleccionó en validación con n=300, época 2).

El entrenamiento se realizó sobre el dataset flintglass/PrismGo-Hard-Corpus, descrito como 100 % Apache-2.0 y compuesto por tareas sintéticas de un solo fichero `package solution` con la biblioteca estándar de Go 1.23, orientadas a concurrencia, genéricos y handlers HTTP. La verificación de las soluciones se hizo con `go vet` y `go test -race` (ThreadSanitizer) sobre `go1.23.4 linux/amd64`. La model card incluye una divulgación explícita de que el entrenamiento y la evaluación son sintéticos y que el rendimiento refleja síntesis de paquetes únicos, sin garantizar ganancias equivalentes en microservicios Go multi-repositorio.

## Capacidades

- Generación de código Go 1.23 para tareas de sistemas: concurrencia, genéricos, handlers HTTP y uso de la biblioteca estándar.
- Verificación de ejecución: el ajuste está orientado a producir código que pase `go vet` y `go test -race` (libre de carreras de datos).
- Razonamiento de código en un solo fichero `package solution` con pruebas visibles y ocultas.
- Conversación (tag `conversational` en los metadatos del Hub) y compatibilidad con endpoints.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`); no se declara soporte de otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Generación de código Go concurrente en pipelines de revisión: el modelo puede proponer implementaciones de goroutines, canales y sincronización que pasan `go vet` y `go test -race`, integrándose en un paso de CI que ejecute esas comprobaciones antes de aceptar el parche.
- Síntesis de handlers HTTP en la biblioteca estándar: útil para prototipar endpoints `net/http` con concurrencia segura sin dependencias externas, dado que el entrenamiento se centró en tareas de paquete único con stdlib.
- Autocompletado y asistencia en editores para código Go de sistemas: el modelo puede servir como backend local en llama.cpp u Ollama para sugerencias de genéricos y patrones de concurrencia, con la ventaja de que el ajuste reduce el número de tokens generados (812,1 de media frente a 1794,1 del base).
- Generación de pruebas unitarias y de estrés: el modelo puede escribir tests que ejerciten condiciones de carrera y validar el código con `go test -race`, aprovechando su entrenamiento en tareas verificadas por ejecución.
- Evaluación comparativa de modelos de código: el benchmark incluido (n=500, `go vet` + `go test -race`) permite usar este modelo como referencia reproducible para medir modelos de código en tareas de concurrencia Go.
- Despliegue local en estaciones de desarrollo: al distribuirse en GGUF Q4_K_M (repo de 5,3 GB), puede ejecutarse con Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismGo-GGUF:Q4_K_M`) en máquinas con GPU de consumo para asistencia offline de código Go.
- Refactorización de código Go hacia patrones seguros de concurrencia: el modelo puede reescribir secciones con acceso compartido a memoria en versiones sincronizadas, con la verificación de carrera como criterio de aceptación.

## Benchmarks y rendimiento

La model card publica un benchmark propio sobre `hard_test` (n=500) evaluado con `go1.23.4 linux/amd64` (`go vet ./...` y `go test -race -v ./...`), con checkpoint seleccionado en validación (n=300, época 2):

| Modelo | All-Race Pass@1 | `go vet` Clean | Visible Pass | Hidden Pass | Race-Free | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismGo (Trained, Ep 2) | 80,80 % | 90,6 % | 84,2 % | 82,8 % | 89,8 % | 812,1 |
| google/gemma-4-e4b-it (Zero-Shot Base) | 31,60 % | 44,4 % | 35,6 % | 33,0 % | 48,4 % | 1794,1 |
| GPT-OSS-120B (Frontier Zero-Shot) | 80,40 % | 90,0 % | 84,4 % | 81,6 % | 87,8 % | 1834,8 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 75,00 % | 83,8 % | 77,8 % | 76,2 % | 80,2 % | 969,1 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 67,00 % | 82,8 % | 73,2 % | 69,4 % | 79,0 % | 801,3 |
| Qwen3.8-27B (Frontier Zero-Shot) | 57,00 % | 68,8 % | 60,8 % | 58,6 % | 70,8 % | 1179,5 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 52,40 % | 67,4 % | 56,2 % | 55,8 % | 64,2 % | 1111,0 |

Ganancia neta frente al base idéntico: 31,60 % → 80,80 % (+49,20 puntos). Eficiencia de tokens frente al base: 1794,1 → 812,1 (-54,7 %).

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_K_M ocupa 5,3 GB, por lo que la inferencia requiere aproximadamente 6-8 GB de VRAM o memoria unificada, según el contexto configurado y el overhead de llama.cpp/Ollama.
- GPU recomendadas: no se especifican en la información disponible; por tamaño de pesos, una RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores pueden alojar el modelo en Q4_K_M. GPUs de datacenter (A100, H100) son compatibles pero sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM en cuantización Q4_K_M (estimación basada en el tamaño del repo, no confirmada por el autor).
- Opciones de despliegue: GGUF compatible con llama.cpp y Ollama; la model card incluye el comando `ollama run hf.co/flintglass/Gemma-4-E4B-PrismGo-GGUF:Q4_K_M`. Los metadatos indican `endpoints_compatible`. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Race Pass@1 (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismGo (este modelo) | 7.463.013.674 totales (~4,5B efectivos) | no disponible | 80,80 % | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | ~4,5B efectivos | no disponible | 31,60 % | no disponible en la información | Hugging Face |
| GPT-OSS-120B | no disponible | no disponible | 80,40 % | no disponible en la información | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | 75,00 % | no disponible en la información | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 67,00 % | no disponible en la información | no disponible |

La comparativa se limita al benchmark de concurrencia Go publicado por el autor; no hay datos de MMLU, HumanEval ni otros benchmarks generales para comparar de forma más amplia. Las alternativas de la misma categoría (modelos pequeños ajustados para código Go) no están identificadas en la información disponible.

## Limitaciones y advertencias

- Entrenamiento y evaluación sintéticos: la model card advierte que el rendimiento refleja tareas de un solo fichero `package solution` con la stdlib de Go 1.23 y no garantiza ganancias equivalentes en microservicios Go multi-repositorio.
- Sesgo de dominio: el ajuste está muy especializado en Go 1.23 y concurrencia; fuera de ese dominio el modelo puede degradarse respecto al base.
- Idioma: solo se declara inglés; el código Go es neutro, pero las explicaciones y comentarios pueden no estar en castellano.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación ni de robustez fuera del benchmark de concurrencia; el modelo puede generar APIs inexistentes de la stdlib o soluciones que compilan pero no cumplen la especificación.
- Contexto: no se ha publicado la longitud de contexto; no se puede asumir ventanas largas para repositorios grandes.
- Licencia: Apache-2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base google/gemma-4-e4b-it, que no se detalla en la información proporcionada.
- Popularidad y madurez: el repositorio tiene 8 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- Sin datos de cuantizaciones alternativas (Q5, Q8, etc.) ni de evaluación en hardware concreto.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGo-GGUF
- Modelo original ajustado: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Modelo base: google/gemma-4-e4b-it (referenciado en la model card; no se proporciona URL directa en la información disponible)
