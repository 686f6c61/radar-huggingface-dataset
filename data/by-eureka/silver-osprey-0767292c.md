# By-Eureka/Silver-Osprey-0767292c

## Resumen

Silver Osprey (identificador `By-Eureka/Silver-Osprey-0767292c`) es un modelo de lenguaje especializado en la prediccion de la siguiente tactica de Lean 4 a partir de un estado de prueba. Lo desarrolla el usuario By-Eureka como un ajuste fino (finetune) del modelo base `Qwen/Qwen3.8-27B`, y se distribuye bajo licencia Apache 2.0. Su proposito es asistir en la automatizacion de demostraciones formales: dado un goal y un contexto de hipotesis en Lean 4, el modelo genera la tactica candidata que avanza la demostracion.

El modelo cuenta con aproximadamente 26.896 millones de parametros en pesos (segun los metadatos del Hub) y se publica en formato safetensors con un tamano de repositorio de 53,8 GB. La arquitectura declarada en las etiquetas es `qwen3_5_text`, lo que indica que hereda la arquitectura de texto de la familia Qwen 3.x. La model card es extremadamente escueta (una sola linea funcional), por lo que la mayoria de los detalles tecnicos de entrenamiento, datos y evaluacion no estan disponibles.

Su relevancia actual radica en el creciente interes por la demostracion automatica de teoremas y la verificacion formal asistida por IA, donde modelos especializados en tacticas de Lean 4 pueden integrarse en entornos de desarrollo interactivo como LeanDojo, Mathlib o asistentes de prueba. Al ser un finetune de un modelo de 27B con licencia permisiva, es desplegable en infraestructura propia con GPUs de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer de texto, segun etiqueta del Hub) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 53,8 GB |
| Tarea | Prediccion de siguiente tactica en Lean 4 |

## Arquitectura y entrenamiento

La etiqueta `qwen3_5_text` del Hub indica que el modelo parte de la arquitectura de texto de la familia Qwen 3.x, un transformer denso (no se indica que sea MoE) con aproximadamente 26,9B de parametros. El modelo es un ajuste fino del checkpoint `Qwen/Qwen3.8-27B`, por lo que hereda la tokenizacion, la ventana de contexto y las capacidades base del modelo original, aunque no se publican detalles especificos de la configuracion.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos (presumiblemente estados de prueba y tacticas de Lean 4 extraidos de Mathlib u otros corpus formales, pero no confirmado), ni sobre si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo con verificador. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card solo declara la tarea: predecir la siguiente tactica de Lean 4 a partir de un estado de prueba.

## Capacidades

- Prediccion de la siguiente tactica de Lean 4 dado un estado de prueba (goal y contexto de hipotesis).
- Generacion de texto en el dominio de demostraciones formales.
- Razonamiento paso a paso orientado a tacticas de prueba (no confirmado explicitamente, pero implicito en la tarea).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistencia interactiva en Lean 4: integrar el modelo en un entorno como LeanDojo o VS Code con la extension de Lean para sugerir la siguiente tactica en tiempo real mientras el usuario escribe una demostracion, reduciendo el tiempo de busqueda manual de tacticas.
- Automatizacion de pruebas en Mathlib: usar el modelo como generador de candidatos de tactica dentro de un bucle de busqueda (por ejemplo, con un verificador que comprueba si la tactica compila) para descargar trabajo repetitivo en demostraciones de lemas auxiliares.
- Generacion de datos sinteticos de entrenamiento: emplear el modelo para producir pares (estado de prueba, tactica) que alimenten el entrenamiento de modelos mas pequenos o de sistemas de busqueda de tacticas.
- Integracion en pipelines de CI para proyectos formales: ejecutar el modelo sobre goals pendientes en un repositorio Lean y proponer parches de tactica que luego se validan automaticamente con `lake build`.
- Prototipado de tutores de logica formal: construir un asistente educativo que, dado un goal, proponga tacticas y explique el paso siguiente a estudiantes de Lean 4.
- Investigacion en demostracion automatica de teoremas: servir como policy model en sistemas de busqueda tipo MCTS o best-first search, donde el modelo prioriza que tacticas explorar en cada estado de prueba.
- Evaluacion comparativa de finetunes para Lean: usar el modelo como referencia en experimentos de ajuste fino sobre Qwen 3.x para tareas de formalizacion matematica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (por ejemplo, tasa de exito en Lean 4, pass@k en Mathlib o benchmarks de demostracion formal), y las etiquetas del Hub no aportan resultados numericos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 54 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 64-80 GB de VRAM.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 27 GB de pesos, mas overhead; cabe en GPUs de 40-48 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 14-16 GB de pesos; potencialmente desplegable en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contexto moderado.
- GPUs recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU para precision completa; A6000/RTX 6000 Ada (48 GB) para 8 bits; RTX 4090 (24 GB) para 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversion a GGUF, no publicada); Ollama requeriria una conversion a GGUF no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silver Osprey (By-Eureka) | ~26,9B | no disponible | Siguiente tactica Lean 4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | Proposito general | Apache 2.0 (segun el finetune) | Hugging Face |
| DeepSeek-Prover (familia) | variable (7B/671B) | no disponible | Demostracion formal Lean 4 | MIT / Apache (segun version) | Hugging Face |
| Goedel-Prover (familia) | variable (7B/32B) | no disponible | Demostracion formal Lean 4 | Apache 2.0 (segun version) | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos comparables no se han verificado en la informacion proporcionada; se listan como referencia de categoria. No hay benchmarks publicados de Silver Osprey que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card es minima (una linea), por lo que no hay documentacion sobre datos de entrenamiento, sesgos, evaluacion ni limitaciones conocidas.
- Riesgo de alucinacion: como modelo generativo de tacticas, puede producir tacticas sintacticamente validas pero semanticamente incorrectas o no aplicables al goal; se requiere verificacion con el compilador de Lean 4.
- Dominio muy restringido: el modelo esta especializado en Lean 4 y no se garantiza su comportamiento en otras tareas de proposito general.
- Longitud de contexto no documentada: no se conoce la ventana maxima soportada, lo que limita el diseno de prompts con estados de prueba largos.
- Idiomas no documentados: no se especifica si el modelo maneja instrucciones en castellano u otros idiomas ademas del contenido formal.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones del modelo base Qwen.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion independiente; el modelo es reciente (creado en diciembre de 2026) y no ha sido contrastado.
- No se publican cuantizaciones GGUF ni versiones optimizadas, lo que dificulta el despliegue en hardware consumer sin trabajo adicional de conversion.

## Enlaces

- Hugging Face: https://huggingface.co/By-Eureka/Silver-Osprey-0767292c
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
