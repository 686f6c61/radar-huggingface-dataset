# davinci-prover/davinci-prover-9B-midtrain-SFT

## Resumen

DaVinci-Prover-9B-Midtrain-SFT es un modelo de 9.400 millones de parámetros especializado en demostración automática de teoremas en Lean 4. Lo desarrolla el equipo davinci-prover y se construye a partir de un checkpoint de mid-training obtenido al continuar el preentrenamiento de Qwen3.5-9B-Base con secuencias de 32.000 tokens. El modelo no solo genera demostraciones: está entrenado para trabajar en varios turnos, invocar herramientas (el comprobador de Lean) y corregir su propuesta a partir del feedback que recibe.

La relevancia de esta versión radica en que aplica un ajuste supervisado (SFT) sobre 35.291 trayectorias de demostración verificadas, generadas por DeepSeek V4.1 Flash en Lean 4.35.0. Cada trayectoria recoge el teorema, el razonamiento del asistente, las llamadas a herramientas, la realimentación del verificador y la propuesta final aceptada. El resultado es un agente de demostración que combina razonamiento multi-turno con uso de herramientas.

El modelo declara resultados notables en miniF2F test (94,65% pass@1) y mantiene la licencia Apache 2.0, lo que facilita su uso comercial e investigación. Su pipeline declarado es image-text-to-text, aunque la model card se centra exclusivamente en la tarea de demostración en Lean 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B-Base) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (secuencias de mid-training); contexto máximo de inferencia no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF oficial) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base y se somete a un mid-training con secuencias de 32.000 tokens, tras lo cual se aplica un ajuste supervisado sobre el dataset davinci-prover/agentic-prover-SFT. Este dataset contiene 35.291 trayectorias exitosas de demostración generadas por DeepSeek V4.1 Flash en Lean 4.35.0; se usaron 34.955 para entrenamiento y se reservaron 336 para validación. Cada trayectoria registra el teorema, el razonamiento del asistente, las llamadas a herramientas, la realimentación recibida y la propuesta Lean verificada.

La función de pérdida se aplica únicamente a los tokens del asistente, dejando el teorema y las respuestas de las herramientas como contexto. Los pesos publicados corresponden al final de la época 7 (paso de optimizador 1.918), con batch global de 128 y tasa de aprendizaje máxima de 3 × 10⁻⁵. La innovación principal no es arquitectónica sino de procedimiento: el modelo aprende un bucle agéntico de proponer, compilar, leer el error y corregir, en lugar de generar una demostración de un solo disparo.

## Capacidades

- Demostración de teoremas en Lean 4 con verificación real mediante el comprobador.
- Razonamiento multi-turno: hasta 200 turnos y 200 llamadas a herramientas por teorema en la evaluación publicada.
- Uso de herramientas (tool calling) para enviar código Lean y recibir feedback del verificador.
- Corrección iterativa de la propuesta a partir de los errores de compilación.
- Razonamiento matemático formal (teoremas de competición y problemas avanzados).
- Capacidad conversacional multi-turno (tag declarado: conversational).
- Pipeline image-text-to-text declarado en los metadatos, aunque la model card no documenta tareas de visión.
- Capacidades multilingües: no disponible.

## Casos de uso

- Demostración automática en investigación matemática formal: el modelo recibe un teorema en Lean 4, propone tácticas, compila y corrige hasta obtener una prueba aceptada por el verificador. Adecuado por su entrenamiento específico en el bucle de verificación.
- Asistente de formalización para matemáticos: traduce esbozos informales a Lean 4 y refina la prueba con el feedback del compilador, reduciendo el trabajo manual de formalización.
- Generación de lemas auxiliares en proyectos Lean grandes: el modelo puede proponer y verificar lemas intermedios dentro de un desarrollo mayor, aprovechando su contexto de 32.000 tokens.
- Evaluación y benchmarking de pipelines de demostración: sirve como referencia para comparar estrategias de búsqueda y presupuestos de turnos en entornos como miniF2F o FATE.
- Formación y docencia de lógica formal: genera trayectorias de prueba paso a paso con justificación de cada táctica, útiles como material didáctico verificado.
- Integración en CI de repositorios Lean: como agente que intenta cerrar `sorry`s pendientes y solo acepta propuestas que compilan, encajando en pipelines automatizados de verificación.
- Investigación en agentes con uso de herramientas: su diseño de bucle proponer-verificar-corregir es un caso de estudio reproducible para estudiar agentes de razonamiento con feedback externo.

## Benchmarks y rendimiento

Resultados publicados por el autor (pass@1, una trayectoria por teorema, temperatura 1.0, top-p 1.0, hasta 200 turnos y 200 llamadas a herramientas):

| Benchmark | Resueltos / evaluados | Pass@1 |
|---|---:|---:|
| miniF2F test | 230 / 243 | 94,65% |
| FATE-H | 28 / 100 | 28,00% |
| FATE-X | 5 / 100 | 5,00% |
| Putnam200 (199 de 200 evaluados) | 36 / 199 | 18,09% |

Comparación interna del autor frente a un SFT directo sobre Qwen3.5-9B-Base con las mismas trayectorias durante siete épocas: en FATE-H el modelo con mid-training resolvió 28 teoremas frente a 20 del SFT directo; en los 242 teoremas de miniF2F evaluados en ambos, 230 frente a 228. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto corto y 40-80 GB para contextos largos.
- Cuantización a 8 bits: alrededor de 9,4 GB de pesos; a 4 bits, alrededor de 4,7 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegue con contexto completo; RTX 4090 (24 GB) viable en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en BF16 con gestión cuidadosa del contexto; en 16 GB requiere cuantización.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se publica GGUF oficial).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | miniF2F test | Licencia | Notas |
|---|---|---:|---:|---|---|
| DaVinci-Prover-9B-Midtrain-SFT | 9,4B | 32K (mid-training) | 94,65% | Apache 2.0 | Agente Lean 4 con tool calling |
| DeepSeek-Prover-V2 (referencia de la categoría) | no disponible en la información | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |
| Goedel-Prover (referencia de la categoría) | no disponible en la información | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de resultados homogéneos de modelos comparables en la información proporcionada; la comparación cuantitativa con alternativas queda pendiente de verificación independiente.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para Lean 4 y puede degradarse en tareas generales de lenguaje o código fuera de ese dominio.
- Riesgo de alucinación: aunque el bucle de verificación filtra pruebas incorrectas, el razonamiento intermedio puede contener pasos inválidos que el verificador no detecte si no se compilan.
- Dependencia del verificador: la calidad de la corrección depende de Lean 4.35.0 y de la herramienta de compilación; cambios de versión pueden alterar el comportamiento.
- Idiomas soportados no documentados; el rendimiento en castellano u otras lenguas distintas del inglés no está garantizado.
- Contexto de inferencia máximo no especificado más allá de las secuencias de 32K usadas en mid-training.
- Sin cuantizaciones oficiales ni formato GGUF publicado, lo que limita el despliegue en entornos de bajos recursos sin conversión manual.
- Resultados de benchmarks reportados por el propio autor, sin verificación independiente en la información disponible.
- Bajo número de descargas (35) y ausencia de likes: ecosistema y validación comunitaria aún incipientes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5 y del dataset de SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davinci-prover/davinci-prover-9B-midtrain-SFT
- Checkpoint de mid-training: https://huggingface.co/davinci-prover/davinci-prover-9B-midtrain
- Dataset de SFT: https://huggingface.co/datasets/davinci-prover/agentic-prover-SFT
- Repositorio de evaluación: https://github.com/GAIR-NLP/daVinci-prover
