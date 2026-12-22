# flintglass/PrismGo-4B

## Resumen
PrismGo-4B es un adaptador PEFT LoRA de tipo denso (4B parámetros) desarrollado por flintglass, ajustado sobre el modelo base Qwen/Qwen3.5-4B para especializarse en Go 1.23, con énfasis en concurrencia, detección de condiciones de carrera (race detector), genéricos y programación de sistemas. Su propuesta diferencial es que las respuestas se validan de forma ejecutable mediante `go vet` y `go test -race`, lo que permite medir la corrección real del código generado y no solo su plausibilidad sintáctica.

El adaptador está publicado bajo licencia Apache-2.0, en inglés, y se distribuye como pesos safetensors de LoRA (repo de 0,2 GB). Resuelve un problema concreto: los modelos generalistas de 4B rinden mal en tareas de concurrencia Go (15,8% de aprobado en la suite oficial del autor), mientras que este ajuste eleva esa cifra al 61,0% con menos tokens por respuesta.

Es relevante ahora porque demuestra que un ajuste LoRA de bajo coste sobre un modelo pequeño puede acercarse en una tarea vertical (código Go concurrente verificado por herramientas) a modelos frontera de decenas o cientos de miles de millones de parámetros, a una fracción del coste de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (adaptador PEFT LoRA sobre Qwen/Qwen3.5-4B) |
| Parámetros totales | 4B (modelo base); tamaño del adaptador LoRA no disponible |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la ficha; existe variante GGUF publicada en flintglass/PrismGo-4B-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); GGUF en el repo hermano |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA PEFT sobre el transformer denso Qwen/Qwen3.5-4B, por lo que hereda la arquitectura, la ventana de contexto y las capacidades del modelo base. No se especifica en la información disponible el rango del LoRA, los módulos objetivo ni hiperparámetros de entrenamiento.

El ajuste se realizó sobre el dataset flintglass/PrismGo-Hard-Corpus (100% Apache-2.0), compuesto por tareas sintéticas de un solo fichero `package solution` en Go 1.23 con biblioteca estándar, verificadas mediante `go vet` y `go test -race`. El checkpoint final se seleccionó exclusivamente sobre el conjunto de validación (n=300, época 2). No se indica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el bucle de verificación ejecutable: la calidad se mide con el compilador y el ThreadSanitizer reales, no con métricas de similitud textual.

## Capacidades
- Generación de código Go 1.23 de un solo paquete (`package solution`) con biblioteca estándar.
- Concurrencia: goroutines, canales, sincronización con mutex y patrones libres de condiciones de carrera.
- Uso correcto de genéricos en Go.
- Síntesis de handlers HTTP y lógica de sistemas.
- Razonamiento orientado a corregir errores detectados por `go vet` y `go test -race`.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-4B (no detalladas en la información disponible).
- Soporte de tool calling, agentes o modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.

## Casos de uso
- Revisión de código concurrente en CI: integrar el modelo como paso previo a `go test -race` para proponer correcciones de condiciones de carrera antes de ejecutar la suite completa, aprovechando que ha sido entrenado con la señal de error real del race detector.
- Generación de tests de estrés con alta concurrencia: el modelo puede redactar pruebas unitarias y de estrés para paquetes Go existentes, reduciendo el trabajo manual de cobertura en rutas concurrentes.
- Autocompletado especializado en IDE: desplegado en local con la variante GGUF, ofrece sugerencias de código Go idiomático con genéricos y sincronización correcta sin salir de la máquina del desarrollador.
- Migración de código heredado a genéricos: el modelo puede reescribir funciones con `interface{}` a versiones genéricas de Go 1.23 manteniendo la semántica.
- Formación y evaluación de desarrolladores: como generador de ejercicios de concurrencia verificables automáticamente con `go vet` y `go test -race`, útil en plataformas de práctica.
- Prototipado de handlers HTTP: generación rápida de servidores HTTP de un solo paquete para validar ideas antes de llevarlas a un repositorio mayor.
- Asistente de refactorización en microservicios pequeños: para paquetes aislados de menos de unos pocos ficheros, donde el alcance del entrenamiento sintético sí se corresponde con el caso real.

## Benchmarks y rendimiento
Evaluación oficial del autor con `go1.23.4 linux/amd64`, suite `hard_test` (n=500), combinando `go vet ./...` y `go test -race -v ./...` sobre tests visibles y tests de estrés ocultos de alta concurrencia:

| Modelo | All-Race Pass@1 | `go vet` limpio | Visible Pass | Hidden Pass | Race-Free | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| PrismGo-4B (entrenado, época 2) | 61,00% | 75,2% | 63,6% | 63,4% | 70,4% | 699,1 |
| Qwen/Qwen3.5-4B (base, zero-shot) | 15,80% | 28,4% | 19,2% | 17,8% | 41,2% | 932,8 |
| GPT-OSS-120B (frontera, zero-shot) | 80,40% | 90,0% | 84,4% | 81,6% | 87,8% | 1834,8 |
| Gemma-4-31B-IT (frontera, zero-shot) | 75,00% | 83,8% | 77,8% | 76,2% | 80,2% | 969,1 |
| DeepSeek-V3.2 (frontera, zero-shot) | 67,00% | 82,8% | 73,2% | 69,4% | 79,0% | 801,3 |
| Qwen3.8-27B (frontera, zero-shot) | 57,00% | 68,8% | 60,8% | 58,6% | 70,8% | 1179,5 |
| Qwen3.6-35B-A3B (frontera, zero-shot) | 52,40% | 67,4% | 56,2% | 55,8% | 64,2% | 1111,0 |

- Ganancia neta frente al modelo base idéntico: de 15,80% a 61,00% (+45,20 puntos).
- Eficiencia de tokens frente al base: de 932,8 a 699,1 (-25,1%).
- Supera en All-Race Pass@1 a Qwen3.8-27B (57,00%) y Qwen3.6-35B-A3B (52,40%) con 4B parámetros.

## Requisitos de hardware
- VRAM estimada para inferencia del modelo base 4B: aproximadamente 8-9 GB en FP16/BF16; en torno a 4-5 GB con cuantización de 8 bits y 2,5-3 GB con cuantización de 4 bits (estimaciones estándar para un denso de 4B, no publicadas por el autor).
- GPU recomendadas para FP16: NVIDIA A100, H100, L40S o RTX 4090 (24 GB) con holgura para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en cuantización de 4-8 bits; en tarjetas de 8 GB solo con cuantización de 4 bits y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante la variante GGUF (flintglass/PrismGo-4B-GGUF); vLLM y TGI cargando el modelo base Qwen/Qwen3.5-4B y aplicando el adaptador LoRA PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Race Pass@1 (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGo-4B | 4B denso (LoRA) | No disponible | 61,00% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B denso | No disponible | 15,80% | Apache-2.0 (según base) | Hugging Face |
| Qwen3.6-35B-A3B | 35B MoE (A3B) | No disponible | 52,40% | No disponible | No disponible |
| Qwen3.8-27B | 27B denso | No disponible | 57,00% | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 67,00% | No disponible | No disponible |
| Gemma-4-31B-IT | 31B | No disponible | 75,00% | No disponible | No disponible |

La comparativa se limita a la suite de benchmarks publicada por el autor; no hay datos de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Limitaciones y advertencias
- Entrenamiento y evaluación sobre datos sintéticos de un solo fichero `package solution`: el autor advierte explícitamente que el rendimiento no garantiza ganancias equivalentes en microservicios Go multi-repositorio.
- El modelo es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3.5-4B para su uso, salvo que se utilice la variante GGUF.
- Idioma limitado al inglés; el código Go generado usará identificadores y comentarios en inglés.
- Riesgo de alucinación en APIs de la biblioteca estándar fuera del subconjunto cubierto por el corpus, y en dependencias de terceros no presentes en el entrenamiento.
- Sesgos: no se documentan sesgos específicos, pero al ser un ajuste estrecho sobre un dominio técnico, el modelo puede degradar su comportamiento general respecto al base en tareas ajenas a Go.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B antes de desplegar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados.
- No se especifica la longitud de contexto efectiva del adaptador ni si el ajuste LoRA altera la ventana del base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGo-4B
- Variante GGUF: https://huggingface.co/flintglass/PrismGo-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
