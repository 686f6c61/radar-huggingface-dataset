# flintglass/Gemma-4-E4B-PrismRust

## Resumen

Gemma-4-E4B-PrismRust es un adaptador LoRA (PEFT) sobre el modelo base google/gemma-4-e4b-it, desarrollado por el usuario flintglass, especializado en generacion de codigo Rust 2021 seguro para programacion de sistemas. El adaptador se ha entrenado sobre el corpus sintetico flintglass/PrismRust-Hard-Corpus y se ha validado con rustc 1.84.0 en modo estricto (--edition 2021 --crate-type lib -D warnings y #![forbid(unsafe_code)]), incluyendo ejecucion de tests visibles y ocultos. Resuelve el problema de la baja tasa de compilacion y correccion del modelo base en Rust: segun la model card, pasa de un 8,60% de Pass@1 en el modelo base a un 35,40% en el adaptador entrenado sobre un conjunto held-out de 500 tareas.

El adaptador pesa 0,3 GB en el repositorio (solo pesos LoRA en safetensors) y requiere cargar el modelo base para su uso. La relevancia actual radica en que demuestra que un ajuste LoRA de bajo coste puede mejorar de forma sustancial la generacion de codigo Rust verificado por compilador en un modelo pequeno, aunque queda lejos de modelos frontera como Gemma-4-31B-IT (59,20% Pass@1) o GPT-OSS-120B (53,20%). El modelo esta orientado exclusivamente a Rust 2021 con biblioteca estandar, sin soporte para ecosistemas externos de Cargo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base google/gemma-4-e4b-it) |
| Parametros totales | no disponible (adaptador de 0,3 GB; parametros del modelo base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el adaptador; existe GGUF Q4_K_M en el repo hermano flintglass/Gemma-4-E4B-PrismRust-GGUF (5,30 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT/LoRA sobre el modelo base google/gemma-4-e4b-it, un transformer decoder-only de la familia Gemma 4. No se dispone de detalles sobre el rango del LoRA, los modulos objetivo ni la configuracion exacta de entrenamiento. El corpus de entrenamiento es flintglass/PrismRust-Hard-Corpus, un conjunto sintetico de tareas Apache-2.0 generadas con google/gemma-4-26b-a4b-it y openai/gpt-oss-120b y filtradas estrictamente mediante compilacion con rustc 1.84.0 (-D warnings, #![forbid(unsafe_code)]) y ejecucion de multiples tests usando solo std.

La seleccion del checkpoint se realizo exclusivamente sobre el split de validacion (Epoch 2, Val All-Rust Pass@1 = 44,00%) y la evaluacion final se hizo en un proceso nuevo sobre el conjunto held-out hard_test (n=500). No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal es el filtrado por verificacion real de compilador y ejecucion de tests, que garantiza que las muestras de entrenamiento compilan sin warnings y pasan pruebas visibles y ocultas.

## Capacidades

- Generacion de codigo Rust 2021 seguro para biblioteca estandar (std), con #![forbid(unsafe_code)].
- Compilacion verificada con rustc 1.84.0 en modo -D warnings (sin warnings).
- Generacion de tests unitarios visibles y capacidad de pasar tests ocultos (45,0% y 35,4% respectivamente en el conjunto de evaluacion).
- Razonamiento sobre el borrow checker y programacion de sistemas.
- Reduccion del numero medio de tokens generados: 883,3 frente a 1725,2 del modelo base (reduccion del 48,8%).
- Capacidades heredadas del modelo base google/gemma-4-e4b-it (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (language: en).

## Casos de uso

- Generacion de bibliotecas Rust seguras en CI/CD: el adaptador produce codigo que compila con -D warnings y #![forbid(unsafe_code)], por lo que puede integrarse en pipelines que validen automaticamente los fragmentos generados antes de fusionarlos.
- Asistencia a desarrolladores en tareas de borrow checker: el ajuste sobre el corpus PrismRust-Hard-Corpus mejora la tasa de compilacion en tareas dificiles de prestamos y lifetimes, reduciendo iteraciones manuales.
- Generacion de tests unitarios en Rust: el modelo alcanza un 45,0% de exito en tests visibles, util para proponer suites de pruebas que luego se ejecutan con cargo test.
- Prototipado de utilidades de linea de comandos y bibliotecas std-only: adecuado para proyectos que no pueden depender de crates externos y requieren codigo Rust 2021 puro.
- Educacion y formacion en Rust: el modelo puede generar ejemplos verificados por compilador que sirven como material didactico con garantia de compilacion.
- Evaluacion comparativa de adaptadores LoRA: sirve como referencia reproducible para medir el impacto de un ajuste PEFT sobre un modelo base pequeno en una tarea de codigo especializada.
- Generacion de codigo en entornos con recursos limitados: al ser un adaptador de 0,3 GB sobre un modelo base pequeno, puede desplegarse en GPUs de consumo mediante la version GGUF Q4_K_M de 5,30 GB.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto held-out hard_test (n=500), verificados con rustc 1.84.0:

| Modelo | All-Rust Pass@1 (n=500) | Zero-Warn Lib (-D warnings) | Tests visibles | Tests ocultos | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismRust (entrenado) | 35,40% (+26,80 pts) | 56,6% | 45,0% | 35,4% | 883,3 (-48,8%) |
| google/gemma-4-e4b-it (base) | 8,60% | 17,0% | 11,4% | 8,6% | 1725,2 |
| Gemma-4-31B-IT (zero-shot) | 59,20% | 78,2% | 71,2% | 59,2% | 1093 |
| GPT-OSS-120B (zero-shot) | 53,20% | 70,2% | 64,8% | 53,2% | 1971 |
| Qwen3.8-27B (zero-shot) | 31,60% | 45,6% | 38,6% | 31,6% | 1488 |
| Qwen3.6-35B-A3B (zero-shot) | 30,00% | 51,0% | 42,0% | 30,0% | 1406 |
| DeepSeek-V3.2 (zero-shot) | 5,00% | 9,4% | 7,0% | 5,0% | 1970 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA ocupa 0,3 GB y requiere cargar el modelo base google/gemma-4-e4b-it en bfloat16 (tamano del base no disponible en la informacion).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; existe una version GGUF Q4_K_M de 5,30 GB (flintglass/Gemma-4-E4B-PrismRust-GGUF) que sugiere viabilidad en GPUs de consumo con al menos 6-8 GB de VRAM, aunque no se detalla.
- Opciones de despliegue: transformers + peft (uso mostrado en la model card), llama.cpp, Ollama y LM Studio mediante la version GGUF Q4_K_M.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Pass@1 Rust (n=500) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Gemma-4-E4B-PrismRust | LoRA sobre Gemma-4-E4B | 35,40% | Apache-2.0 | Hugging Face (adaptador) + GGUF |
| google/gemma-4-e4b-it | Modelo base | 8,60% | no disponible | Hugging Face |
| Gemma-4-31B-IT | Modelo frontera | 59,20% | no disponible | Hugging Face |
| GPT-OSS-120B | Modelo frontera | 53,20% | no disponible | Hugging Face |
| Qwen3.8-27B | Modelo frontera | 31,60% | no disponible | Hugging Face |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre parametros, contexto ni licencias de los modelos alternativos.

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos generados por google/gemma-4-26b-a4b-it y openai/gpt-oss-120b; puede heredar sesgos y errores de esos modelos.
- Riesgo de alucinacion en APIs, crates y funciones de la biblioteca estandar no presentes en el corpus de entrenamiento.
- Especializado exclusivamente en Rust 2021 con std; los ecosistemas externos de Cargo (tokio, serde, axum) quedan fuera del alcance del especialista.
- Solo soporta ingles (language: en).
- La licencia del adaptador es Apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base google/gemma-4-e4b-it, no detallada en la informacion disponible.
- El rendimiento (35,40% Pass@1) sigue siendo inferior al de modelos frontera como Gemma-4-31B-IT (59,20%) o GPT-OSS-120B (53,20%); no es adecuado para produccion sin validacion por compilador y revision humana.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Requiere cargar el modelo base ademas del adaptador; el despliegue en transformers + peft necesita GPU con memoria suficiente para el base en bfloat16.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismRust
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismRust-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
