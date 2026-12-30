# flintglass/Gemma-4-E4B-PrismC

## Resumen

Gemma-4-E4B-PrismC es un adaptador LoRA de tipo PEFT desarrollado por flintglass sobre el modelo base google/gemma-4-e4b-it. Su objetivo es especializar un modelo de 4B de parametros en programacion de sistemas en C estandar ISO C17, con verificacion de compilacion real mediante GCC y desinfeccion de comportamiento indefinido (UBSan). La relevancia radica en que eleva la tasa de compilacion sin avisos del 22,0% al 68,0% y el Pass@1 en pruebas C17 estrictas del 8,95% al 24,60% sobre el modelo base identico, manteniendo la licencia Apache-2.0.

El adaptador se entrenó sobre el corpus sintetico flintglass/PrismC-Hard-Corpus (generado con google/gemma-4-26b-a4b-it y verificado en vivo con GCC C17) y ocupa 0,3 GB en el repositorio. Se distribuye como adaptador LoRA (adapter_model.safetensors) para cargar con PEFT sobre el base, y existe una version GGUF independiente cuantizada Q4_K_M de 4,94 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA PEFT sobre google/gemma-4-e4b-it |
| Parametros totales | No disponible (modelo base E4B de la familia Gemma 4; el adaptador ocupa 0,3 GB) |
| Parametros activos | No disponible (no se especifica que la variante E4B sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LoRA en safetensors (sin cuantizar); version GGUF Q4_K_M disponible en repositorio aparte |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF Q4_K_M en el repositorio Gemma-4-E4B-PrismC-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con la libreria PEFT sobre google/gemma-4-e4b-it. No se reentrena la arquitectura base: se inyectan matrices de bajo rango para adaptar los pesos del modelo Gemma-4-E4B a una tarea concreta de generacion de codigo en C17. La seleccion de checkpoint se realizo estrictamente sobre el conjunto de validacion, con best_epoch=2.

El entrenamiento se hizo exclusivamente con el corpus sintetico flintglass/PrismC-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado mediante compilacion real con GCC bajo los flags -std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm, tanto en tests visibles como en tests ocultos adversarios. No se reporta el numero de tokens de entrenamiento ni el uso de RLHF o DPO. La innovacion principal es el ciclo de verificacion por compilador: cada solucion candidata se compila y ejecuta en vivo, lo que garantiza que el corpus contiene codigo C17 que pasa los flags estrictos sin avisos ni comportamiento indefinido.

## Capacidades

- Generacion de codigo C estandar ISO C17 con compilacion limpia bajo -Werror y UBSan.
- Reduccion de avisos del compilador: tasa de compilacion sin avisos del 68,0% frente al 22,0% del base.
- Generacion de soluciones mas concisas: 1092,3 tokens de salida de media frente a 1726,1 del base (reduccion del 36,7%).
- Razonamiento sobre algoritmos y cabeceras de la biblioteca estandar de C (soluciones autocontenidas).
- Capacidad general de generacion de texto y conversacion heredada del modelo base Gemma-4-E4B-IT.
- Soporte de tool calling y modo agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la especializacion es de codigo C17.
- Capacidades de vision, audio o modo pensamiento: no disponibles.

## Casos de uso

- Generacion de funciones C17 en pipelines de CI: el adaptador se puede integrar en un flujo que compile cada salida con GCC -std=c17 -Werror -fsanitize=undefined y descarte las respuestas que no compilen; la tasa de compilacion sin avisos del 68% reduce las iteraciones de correccion.
- Asistencia a desarrolladores de sistemas embebidos: el modelo produce codigo C17 autocontenido con cabeceras estandar, adecuado para modulos de bajo nivel sin dependencias externas.
- Generacion de ejercicios y soluciones de algoritmo en C para formacion: el adaptador escribe soluciones mas cortas (1092 tokens de media) y con mayor probabilidad de pasar pruebas de compilacion estricta.
- Migracion de codigo C antiguo a C17 estricto: como el entrenamiento exige compilacion sin avisos y UBSan, el modelo tiende a emitir codigo conforme a los estandares de tipos y a evitar comportamiento indefinido.
- Evaluacion comparativa de modelos en tareas de codigo C: el modelo sirve como referencia de un modelo de 4B especializado, con el conjunto de datos de benchmark documentado (n=313, tests visibles y ocultos).
- Prototipado rapido en entornos locales de bajos recursos: el adaptador GGUF Q4_K_M de 4,94 GB permite ejecutar el modelo especializado en llama.cpp u Ollama sin GPU dedicada.

## Benchmarks y rendimiento

Resultados sobre hard_test (n=313, mismo conjunto para base y ajustado):

| Modelo | All-C17 Pass@1 | Compilacion sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 43,13% | 78,0% | 73,8% | 43,1% | 1310,6 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 37,06% | 73,2% | 60,4% | 37,1% | 1117,7 |
| Gemma-4-E4B-PrismC (adaptador sobre E4B) | 24,60% | 68,0% | 46,3% | 24,6% | 1092,3 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 24,28% | 50,2% | 43,5% | 24,3% | 1600,4 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 17,57% | 26,2% | 26,8% | 17,6% | 1952,5 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 14,06% | 34,8% | 26,5% | 14,1% | 1586,9 |
| Gemma-4-E4B-IT base (google/gemma-4-e4b-it) | 8,95% | 22,0% | 16,3% | 8,9% | 1726,1 |

Mejora del adaptador frente al base: +15,65 puntos en All-C17 Pass@1, +46,0 puntos en compilacion sin avisos y -36,7% en tokens medios. No se publican resultados en benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el modelo completo requiere ademas los pesos del base google/gemma-4-e4b-it.
- Version GGUF Q4_K_M: 4,94 GB; ejecutable en CPU y en GPU de consumo con 6-8 GB de VRAM.
- GPU recomendadas para el base en precision completa: no disponibles; por tamano E4B cabe en RTX 4090, RTX 4080 y similares con cuantizacion.
- CPU: la version GGUF permite inferencia en CPU con llama.cpp, aunque la latencia no esta documentada.
- Opciones de despliegue: PEFT + Transformers para el adaptador, llama.cpp y Ollama para la version GGUF Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Pass@1 C17 | Compilacion sin avisos | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-E4B-PrismC | E4B + LoRA | 24,60% | 68,0% | Apache-2.0 | HF (adaptador y GGUF) |
| Gemma-4-E4B-IT base | E4B | 8,95% | 22,0% | Apache-2.0 | HF |
| Qwen3.8-27B | 27B | 24,28% | 50,2% | No disponible | HF |
| DeepSeek-V3.2 | no disponible | 37,06% | 73,2% | No disponible | HF |
| Gemma-4-31B-IT | 31B | 43,13% | 78,0% | Apache-2.0 | HF |

El adaptador iguala o supera en Pass@1 a modelos mucho mayores como Qwen3.8-27B (24,28%) y a Qwen3.6-35B-A3B (14,06%), con una huella de 0,3 GB sobre un base E4B.

## Limitaciones y advertencias

- Entrenamiento 100% sintetico: el corpus se genero con otro modelo y se verifico con GCC; puede no cubrir patrones de codigo real de produccion.
- Dominio acotado: las soluciones evaluadas son C17 autocontenido con cabeceras estandar; los sistemas de compilacion multifichero, sockets POSIX y bibliotecas de terceros quedan fuera de la distribucion evaluada.
- Riesgo de alucinacion de APIs o de funciones que no compilen: aunque la tasa de compilacion sin avisos sea del 68%, un 32% de las salidas no compila limpio.
- No hay datos de sesgos, idiomas soportados ni longitud de contexto en la informacion proporcionada.
- El adaptador requiere cargar el modelo base google/gemma-4-e4b-it, con su propia licencia y terminos asociados.
- El repositorio no registra descargas ni likes; no hay evidencia de uso en produccion fuera de los benchmarks del autor.
- No se especifica el numero de tokens de entrenamiento ni el procedimiento de seleccion de datos mas alla del corpus citado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismC
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismC-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
- Modelo generador del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it
