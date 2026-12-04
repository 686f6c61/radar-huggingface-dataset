# JingwuLuo/neowise_pi0.5

## Resumen

neowise_pi0.5 es una exportación en formato GGUF del checkpoint multi-tarea `LGG100/g1-8tasks-pi`, un modelo de política robótica basado en pi0.5 (arquitectura PaliGemma con experto de acción Gemma) entrenado para el robot humanoide Unitree G1 con pinzas Dex1. Lo publica el usuario JingwuLuo como parte del ecosistema pi0.5-ggml, un runtime en C/CUDA derivado de ggml que permite ejecutar la política de control directamente sobre el hardware del robot, en concreto una Jetson Orin NX de 16 GB.

El modelo no es un LLM de propósito general: es un modelo visión-lenguaje-acción (VLA) que recibe tres imágenes (cabeza, muñeca izquierda, muñeca derecha) y un prompt de tarea en lenguaje natural, y produce una secuencia de 32 acciones en el espacio de efector final de 16 dimensiones (posición y cuaternión de ambas manos más apertura de pinzas). Cubre ocho tareas de manipulación entrenadas, desde apilar bloques hasta abrir cajones.

Su relevancia práctica es que demuestra el despliegue de un VLA pi0.5 cuantizado a 8 bits sobre cómputo embebido, con métricas de latencia, consumo energético y error de seguimiento medidas en el propio robot. El autor ofrece tres configuraciones (fp16, Q8_0 y una variante Q8 con kernels CUDA optimizados llamada NEOWISE) y documenta los commits exactos del runtime necesarios para reproducirlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5: PaliGemma (Gemma 2B con LoRA) como backbone visión-lenguaje + experto de acción Gemma 300M; flow matching con 10 pasos de integración |
| Parametros totales | no disponible (composición: Gemma 2B + experto de acción 300M, más vision encoder PaliGemma) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo consume un prompt de tarea y tres imágenes; no se especifica ventana de tokens) |
| Tipos de cuantizacion | fp16, Q8_0 (LLM, visión y experto de acción), NEOWISE q8 (mismo GGUF que Q8_0, distinto kernel CUDA) |
| Idiomas soportados | no disponible (los prompts de tarea documentados están en inglés) |
| Licencia | other (derivada de pi0.5 / openpi, con términos de PaliGemma / Gemma aplicables) |
| Formato de pesos | GGUF (`pi05.gguf`), más `norm_stats.json` y `tokenizer.model` (SentencePiece de PaliGemma); el checkpoint origen es safetensors bf16 |

## Arquitectura y entrenamiento

El modelo sigue la receta pi0.5 de openpi: un backbone PaliGemma (Gemma 2B adaptado con LoRA) que procesa las imágenes y el prompt textual, acoplado a un experto de acción Gemma de 300M que genera las acciones mediante flow matching con 10 pasos. La conversión desde el checkpoint JAX/orbax original pliega la LoRA en los pesos base (escalado alpha/rank = 1) y mapea las claves con las funciones de openpi (`slice_paligemma_state_dict`, `slice_gemma_state_dict`), produciendo safetensors en bf16 que después se exportan a GGUF.

La configuración de entrenamiento es `pi05_g1_eef` con horizonte de acción 32 y `discrete_state_input=False`, es decir, el estado del robot no se introduce como entrada al modelo: la política es puramente reactiva a las imágenes y al prompt. El checkpoint se entrenó sobre ocho tareas de manipulación del Unitree G1 con pinzas Dex1. Los GGUFs publicados usan QKV sin fusionar y corresponden a los commits `c253a1f` (exportación) y `4eb88c5` (inferencia) del repositorio pi0.5-ggml. La variante NEOWISE no cambia los pesos: solo sustituye el kernel de matmul Q8 por el de `amirtaherin/neowise-q8`.

## Capacidades

- Control robótico multi-tarea: ejecuta ocho tareas de manipulación con un único checkpoint, seleccionadas mediante el prompt de lenguaje natural.
- Entrada multimodal: tres cámaras (cabeza, muñeca izquierda, muñeca derecha) procesadas por el vision encoder de PaliGemma.
- Salida de acciones absolutas en espacio de efector final de 16 dimensiones (xyz + cuaternión por mano, más apertura de pinza), horizonte de 32 pasos.
- Comprensión de instrucciones en lenguaje natural para seleccionar y parametrizar la tarea.
- Ejecución sobre cómputo embebido: el runtime pi0.5-ggml permite inferencia en Jetson Orin NX con CUDA.
- Cuantización a 8 bits con pérdida de precisión mínima medida en el benchmark offline del autor.
- No soporta tool calling, function calling, razonamiento multi-paso genérico ni generación de texto libre: es un modelo de política, no un asistente conversacional.
- Capacidades multilingües: no documentadas; los prompts de entrenamiento están en inglés.

## Casos de uso

- Manipulación multi-tarea en humanoides Unitree G1: desplegar un único checkpoint que cubre apilado de bloques, colgado de objetos en ganchos, inserción de herramientas en cajas, clasificación por colores, colocación de tazas en posavasos, enceste de pelotas, recogida de cubos y apertura/cierre de cajones, seleccionando la tarea por prompt.
- Inferencia a bordo en robótica móvil: ejecutar la política en la Jetson Orin NX del propio robot (16 GB, sm_87) sin depender de conectividad ni de servidores externos, gracias al runtime ggml y a los kernels CUDA optimizados.
- Investigación en cuantización de VLA: comparar fp16, Q8_0 y NEOWISE q8 sobre el mismo checkpoint para estudiar el compromiso entre latencia, consumo energético y error de seguimiento (7,1 mm frente a 7,2 mm de error de posición en el benchmark del autor).
- Prototipado de políticas reactivas sin estado: al no alimentarse el estado del robot, el modelo es adecuado para pipelines donde el estado se reconstruye desde visión, simplificando la integración con el stack de control.
- Evaluación comparativa de runtimes: los tres directorios permiten medir el impacto de kernels de matmul alternativos (ggml estándar frente a NEOWISE) sobre el mismo grafo y los mismos pesos.
- Reproducción de experimentos: los commits y comandos de compilación documentados permiten reconstruir el entorno exacto (JetPack 6, CUDA 12.6) para validar resultados en hardware equivalente.
- Benchmarking de latencia en embebido: usar las métricas P50 publicadas (1553 ms fp16, 1454 ms Q8_0, 1254 ms NEOWISE) como línea base para optimizaciones posteriores del runtime.

## Benchmarks y rendimiento

Benchmark offline del autor en Jetson Orin NX 16 GB (L4T R36.4.3, CUDA 12.6): 48 inferencias tras 20 de calentamiento, entrada de imagen JPEG, 10 pasos de flow, horizonte 32; error en lazo abierto sobre 24 fotogramas de datos de entrenamiento de la tarea 6; valores P50.

| Configuracion | Cliente (ms) | Modelo (ms) | Energia por inferencia, VDD_IN (J) | Error de posicion EEF (mm) |
|---|---:|---:|---:|---:|
| fp16 | 1553 | 1510 | 25,9 | 7,1 |
| q8_0 | 1454 | 1408 | 23,7 | 7,1 |
| neowise_q8 | 1254 | 1225 | 21,7 | 7,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con otras políticas sobre las mismas tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo se ejecuta en una Jetson Orin NX de 16 GB de memoria unificada con las tres configuraciones.
- GPU de referencia del autor: Jetson Orin NX 16 GB, arquitectura `sm_87`, compilación Release con `GGML_CUDA=ON` y `CMAKE_CUDA_ARCHITECTURES=87`.
- GPU de escritorio: no se documentan pruebas en A100, H100 ni RTX 4090; el runtime admite CUDA genérico, pero no hay cifras publicadas.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (backbone 2B + experto 300M en Q8), pero no hay medición publicada que lo confirme.
- Opciones de despliegue: exclusivamente el runtime pi0.5-ggml (rama `amir_neowise_q8`, commit `4eb88c5`), con soporte de ggml/GGUF; no se mencionan vLLM, llama.cpp estándar, Ollama ni TGI, y probablemente no sean aplicables por tratarse de un VLA con experto de acción.
- Latencia: 1225-1510 ms por inferencia de modelo según configuración; throughput aproximado de 0,66-0,82 inferencias por segundo en la Jetson Orin NX.
- Consumo: 21,7-25,9 J por inferencia medidos en VDD_IN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neowise_pi0.5 | Gemma 2B + experto 300M | no disponible | GGUF (fp16, Q8_0) | other (pi0.5/openpi) | Hugging Face, repo de 0,0 GB |
| LGG100/g1-8tasks-pi (origen) | mismos pesos | no disponible | JAX/orbax, safetensors | other | Hugging Face |
| pi0.5 base (openpi) | Gemma 2B + experto 300M | no disponible | JAX/orbax | other (PaliGemma/Gemma) | Repositorio openpi |

La comparación relevante es con el checkpoint origen y con pi0.5 base, ya que no se dispone de datos de otras políticas VLA comparables en la información proporcionada. La diferencia práctica de neowise_pi0.5 frente al checkpoint JAX es el formato GGUF y la posibilidad de inferencia en C/CUDA sobre hardware embebido, con las métricas de latencia y energía ya citadas.

## Limitaciones y advertencias

- Modelo de política cerrado a ocho tareas: no generaliza a instrucciones fuera del conjunto entrenado; los prompts documentados son los únicos validados.
- Sin entrada de estado (`discrete_state_input=False`): la política depende exclusivamente de las tres cámaras, lo que puede degradar el rendimiento ante oclusiones o calibraciones deficientes.
- Sesgos: no documentados por el autor; al entrenarse sobre un único robot (Unitree G1 con pinzas Dex1) y un conjunto reducido de tareas, el sesgo de dominio es alto.
- Riesgo de alucinación: en un VLA se traduce en acciones incorrectas o inseguras; no hay evaluación de seguridad publicada.
- Idiomas: prompts de entrenamiento en inglés; no se documenta soporte multilingüe.
- Licencia: marcada como `other` y derivada de pi0.5/openpi con términos de PaliGemma y Gemma; es imprescindible revisar las licencias upstream antes de cualquier uso comercial.
- Reproducibilidad frágil: requiere commits concretos (`c253a1f`, `4eb88c5`, submódulo `a2d54e5`), QKV sin fusionar y JetPack 6 con CUDA 12.6; otras versiones pueden producir GGUFs incompatibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño declarado de 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o indexados.
- Las carpetas `q8_0/` y `neowise_q8/` contienen el mismo fichero GGUF byte a byte; la diferencia está solo en el kernel de inferencia, un detalle fácil de malinterpretar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JingwuLuo/neowise_pi0.5
- Checkpoint origen: https://huggingface.co/LGG100/g1-8tasks-pi
- Runtime de inferencia pi0.5-ggml: https://github.com/luo-jingw/pi0.5-ggml
- Kernels NEOWISE q8: https://github.com/amirtaherin/neowise-q8
- openpi (framework de pi0.5): no disponible en la información proporcionada
- Paper de pi0.5: no disponible en la información proporcionada
