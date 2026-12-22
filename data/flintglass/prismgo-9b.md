# flintglass/PrismGo-9B

## Resumen

PrismGo-9B es un adaptador PEFT LoRA de tipo denso de 9B parámetros desarrollado por flintglass, ajustado sobre el modelo base Qwen/Qwen3.5-9B. Su propósito es especializar al modelo base en la generación de código Go 1.23 para tareas de sistemas y concurrencia, con un enfoque poco habitual: la validación del ajuste se ha realizado ejecutando las soluciones generadas con las herramientas oficiales `go vet` y `go test -race` (ThreadSanitizer), de modo que el modelo aprende a producir código que compila, pasa el análisis estático y no presenta condiciones de carrera.

El adaptador se distribuye como pesos LoRA en formato safetensors (repo de 0,2 GB) bajo licencia Apache-2.0, y el autor publica además una versión GGUF empaquetada para Ollama, llama.cpp y LM Studio. La relevancia actual del modelo radica en que demuestra una mejora sustancial frente al modelo base en un dominio concreto: según la propia evaluación del autor, el pass@1 en pruebas de carrera pasa del 24,00 % del base en zero-shot al 69,00 % tras el ajuste, con una reducción del 30,7 % en tokens generados. Es un modelo de nicho, orientado a desarrolladores y equipos que necesitan asistencia de código Go verificable en pipelines automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen/Qwen3.5-9B) con adaptador PEFT LoRA |
| Parametros totales | 9B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el autor publica una versión GGUF en flintglass/PrismGo-9B-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA (PEFT) sobre el transformer denso Qwen/Qwen3.5-9B. No se introduce una arquitectura nueva: el adaptador modifica los pesos del modelo base para especializarlo en la generación de paquetes Go 1.23 de archivo único (`package solution`) que emplean concurrencia, genéricos y handlers HTTP de la biblioteca estándar.

El entrenamiento se realizó con el corpus flintglass/PrismGo-Hard-Corpus, un conjunto 100 % Apache-2.0 de tareas sintéticas verificadas mediante `go vet` y `go test -race`. El checkpoint final se seleccionó estrictamente por rendimiento en validación (n=300, época 2). No se especifica el número total de tokens de entrenamiento ni si se aplicaron RLHF o DPO. La innovación técnica destacable es la verificación por ejecución (execution-verified) durante el ajuste: las soluciones se comprueban con el compilador y el detector de carreras reales de Go, lo que alinea el entrenamiento con el criterio de aceptación que se usa en producción.

## Capacidades

- Generación de código Go 1.23: paquetes de archivo único con la biblioteca estándar.
- Programación concurrente: goroutines, canales y sincronización orientados a pasar `go test -race` (ThreadSanitizer).
- Uso de genéricos de Go y abstracciones de sistemas.
- Síntesis de handlers HTTP de la biblioteca estándar.
- Verificación estática: el código generado tiende a pasar `go vet` (80,8 % de limpieza en la evaluación del autor).
- Reducción de tokens generados frente al base (684,3 frente a 987,9 de media), lo que beneficia a la latencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Revisión automatizada de código Go en CI/CD: el modelo puede generar y comprobar soluciones que pasan `go vet` y `go test -race`, integrándose como paso de pre-commit o de pipeline para detectar patrones de concurrencia peligrosos antes de fusionar.
- Generación de tests de estrés concurrentes: útil para escribir pruebas con `-race` sobre funciones que usan goroutines y canales, un escenario donde el modelo ha sido entrenado y validado.
- Asistente de migración a genéricos: el modelo puede reescribir código Go previo a 1.18 usando interfaces vacías hacia implementaciones con parámetros de tipo, manteniendo la compatibilidad con la biblioteca estándar.
- Prototipado de servidores HTTP ligeros: síntesis de handlers y middleware con `net/http` sin dependencias externas, adecuado para servicios internos o utilidades de línea de comandos.
- Educación y formación en concurrencia: el modelo puede explicar y corregir condiciones de carrera en fragmentos de Go, dado que su entrenamiento se verificó con ThreadSanitizer.
- Despliegue local en estaciones de trabajo: gracias a la versión GGUF y a los 9B parámetros, puede ejecutarse en GPU de consumo para asistencia de código sin enviar código propietario a la nube.
- Evaluación de pipelines de agentes de código: como especialista de dominio, sirve para medir cómo de bien un agente generalista se beneficia de un modelo ajustado en verificación por ejecución.

## Benchmarks y rendimiento

Evaluación oficial del autor con `go1.23.4 linux/amd64` (`go vet ./...` + `go test -race -v ./...`) sobre `hard_test`, n=500, checkpoint de la época 2:

| Modelo | All-Race Pass@1 | `go vet` limpio | Visible Pass | Hidden Pass | Race-Free | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| PrismGo-9B (entrenado, Ep 2) | 69,00 % | 80,8 % | 72,8 % | 71,4 % | 78,4 % | 684,3 |
| Qwen/Qwen3.5-9B (base zero-shot) | 24,00 % | 36,2 % | 27,0 % | 26,6 % | 48,8 % | 987,9 |
| GPT-OSS-120B (frontier zero-shot) | 80,40 % | 90,0 % | 84,4 % | 81,6 % | 87,8 % | 1834,8 |
| Gemma-4-31B-IT (frontier zero-shot) | 75,00 % | 83,8 % | 77,8 % | 76,2 % | 80,2 % | 969,1 |
| DeepSeek-V3.2 (frontier zero-shot) | 67,00 % | 82,8 % | 73,2 % | 69,4 % | 79,0 % | 801,3 |
| Qwen3.8-27B (frontier zero-shot) | 57,00 % | 68,8 % | 60,8 % | 58,6 % | 70,8 % | 1179,5 |
| Qwen3.6-35B-A3B (frontier zero-shot) | 52,40 % | 67,4 % | 56,2 % | 55,8 % | 64,2 % | 1111,0 |

Ganancia neta frente al modelo base idéntico: de 24,00 % a 69,00 % (+45,00 puntos). Eficiencia de tokens frente al base: de 987,9 a 684,3 (−30,7 %). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de 9B en FP16 se suele requerir del orden de 18-20 GB, y en cuantizaciones de 4 bits del orden de 6-8 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo base de 9B es ejecutable en GPU de consumo de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 16 GB o más en cuantización de 4 bits; el autor publica una versión GGUF para Ollama, llama.cpp y LM Studio, lo que facilita el despliegue local.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante el repo GGUF; para el adaptador LoRA en safetensors se requiere cargar el modelo base Qwen/Qwen3.5-9B y fusionar el adaptador, con soporte de vLLM o TGI no confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor reporta una reducción del 30,7 % en tokens generados frente al base, lo que implica una mejora proporcional en latencia para la misma tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGo-9B | 9B (base) | No disponible | 69,00 % | Apache-2.0 | Hugging Face (LoRA safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 24,00 % | Apache-2.0 (según la model card) | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 67,00 % | No disponible en la información | No disponible |
| Gemma-4-31B-IT | 31B | No disponible | 75,00 % | No disponible en la información | No disponible |
| GPT-OSS-120B | 120B | No disponible | 80,40 % | No disponible en la información | No disponible |

La comparativa relevante es frente al modelo base: PrismGo-9B supera al Qwen/Qwen3.5-9B en 45 puntos porcentuales en la tarea específica, con menos tokens generados. Frente a modelos frontier de mayor tamaño, PrismGo-9B queda por debajo de GPT-OSS-120B y Gemma-4-31B-IT pero por encima de DeepSeek-V3.2, Qwen3.8-27B y Qwen3.6-35B-A3B en el mismo benchmark, si bien todos estos datos provienen del propio autor y no de una evaluación independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado de forma general; el modelo está ajustado para tareas verificables por ejecución, pero no se reportan métricas de alucinación fuera de ese dominio.
- Limitación de dominio: el entrenamiento y la evaluación se basan en tareas sintéticas de un solo archivo (`package solution`) con la biblioteca estándar de Go 1.23. El propio autor advierte de que el rendimiento no garantiza ganancias equivalentes en microservicios Go multi-repositorio.
- Limitación de idioma: solo inglés según la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-9B antes de producción.
- Caveat de producción: los benchmarks son autoinformados por el autor y no se han publicado resultados independientes; el adaptador debe fusionarse con el modelo base antes de servir en producción, y el repo de 0,2 GB solo contiene los pesos LoRA.
- Fecha de creación: la ficha indica 2026-12-22, lo que puede indicar un artefacto reciente o metadatos inconsistentes; conviene verificar la versión del modelo base antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGo-9B
- Versión GGUF: https://huggingface.co/flintglass/PrismGo-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
