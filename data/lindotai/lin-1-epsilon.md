# LindotAI/Lin-1-Epsilon

## Resumen

Lin-1 Epsilon Preview es un modelo de generación de código especializado en Rust, desarrollado por LindotAI y publicado como versión preliminar. Se trata de un fine-tuning de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only denso de aproximadamente 494 millones de parámetros (0,5B). Su propósito es ofrecer completados rápidos, generación de funciones simples y bucles de generar-y-probar en entornos con recursos limitados, incluyendo CPU de portátil.

El modelo resulta relevante por su tamaño reducido y su enfoque vertical: en lugar de competir en capacidades generales, optimiza el rendimiento en tareas de Rust mediante un pipeline de ajuste supervisado sobre código compilado, seguido de aprendizaje por refuerzo con GRPO y una recompensa basada en el paso de tests, más un promediado de pesos entre los checkpoints de SFT y RL. Según los datos del autor, supera de forma notable a su modelo base en benchmarks de Rust (48,4 frente a 23,8 en HumanEval-Rust p@1).

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card; los datos no disponibles se indican explícitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (derivado de Qwen2, según tag `qwen2`) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 incluido en el repo (~0,5 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, heredado de Qwen2.5-Coder-0.5B-Instruct. No se documentan modificaciones arquitectónicas propias; la innovación reside en el proceso de entrenamiento. El pipeline consta de tres fases: ajuste supervisado (SFT) sobre código Rust curado y verificado por compilación, aprendizaje por refuerzo con GRPO usando una recompensa basada en el paso de tests sobre tareas de Rust, y finalmente un promediado de pesos entre los checkpoints de SFT y RL.

El autor indica que todos los datos de entrenamiento fueron decontaminados contra los conjuntos de evaluación mediante un filtro de solapamiento de n-gramas de tamaño 12, lo que refuerza la validez de los resultados reportados. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre el tokenizador más allá de su herencia del modelo base.

## Capacidades

- Generación de código en Rust: funciones, completados y fragmentos con verificación por compilación.
- Generación de texto conversacional en formato chat (plantilla de chat heredada de Qwen2.5).
- Razonamiento de un solo paso y tareas de lógica simple; el autor advierte de más errores en lógica multi-paso.
- Capacidad de generar y probar: adecuado para bucles iterativos donde el código generado se compila y ejecuta contra tests.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; limitado por el tamaño del modelo.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Completado de código en el editor: el modelo puede sugerir funciones Rust cortas y completados de línea en IDE con latencia baja, gracias a sus 0,5B de parámetros y su ejecución viable en CPU.
- Bucles de generar-y-probar en CI: integrar el modelo en un pipeline que genere una función, la compile con `cargo` y ejecute tests, usando los fallos como señal para reintentar; el entrenamiento con recompensa de tests lo hace especialmente adecuado para este patrón.
- Asistente de refactorización local: proponer versiones alternativas de funciones Rust (por ejemplo, invertir un `Vec<i32>` in situ) en herramientas de desarrollo sin conexión a la nube.
- Generación de tests unitarios: producir casos de prueba para funciones existentes en proyectos Rust, aprovechando su familiaridad con la sintaxis y las convenciones del lenguaje.
- Prototipado en portátiles y entornos sin GPU: al caber en CPU y disponer de un GGUF Q8_0 de ~0,5 GB, permite experimentar con generación de código en máquinas modestas mediante llama.cpp u Ollama.
- Educación y ejemplos de Rust: generar fragmentos didácticos y ejercicios simples de Rust para materiales de aprendizaje, con revisión humana posterior.
- Preprocesado en pipelines de datos: generar borradores de código Rust a gran escala que después se filtran por compilación, como paso previo a un modelo mayor como Lin-1 Locus (4B).

## Benchmarks y rendimiento

Resultados medidos por el autor con el mismo arnés para todos los modelos (ports a Rust de los benchmarks; el código generado se compila y ejecuta contra los tests).

| Modelo | HumanEval-Rust p@1 / p@10 | MBPP-Rust p@1 / p@10 | Holdout (Rust) | LBPP-Rust |
|---|---|---|---|---|
| Lin-1 Epsilon Preview (0.5B) | 48,4 / 65,2 | 41,3 / 54,2 | 30,3 | 4,1 |
| Temper 2 Ion | 48,1 / 57,6 | 45,5 / 53,8 | 31,0 | 4,5 |
| Temper 1 0.5B | 36,3 / 46,3 | 39,3 / 46,9 | — | — |
| ThoxEdge-RustCoder-0.5B | 28,7 / 44,8 | 33,2 / 43,1 | — | — |
| Qwen2.5-Coder-0.5B-Instruct (base) | 23,8 / — | — | — | — |
| Qwen3.5-0.8B | 10,1 / 22,1 | 14,5 / 25,5 | — | — |

El conjunto Holdout es un conjunto privado de tareas Rust con tests que nunca se usó para entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1 GB para los pesos (494M parámetros); en Q8_0, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050); también funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (con `device_map="auto"`), llama.cpp (`llama-cli`), Ollama (a partir del GGUF incluido), text-generation-inference (el repo declara compatibilidad con TGI y endpoints).
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, se espera latencia de decodificación baja en CPU y muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval-Rust p@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lin-1 Epsilon Preview | 0,5B | No disponible | 48,4 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Temper 2 Ion | No disponible | No disponible | 48,1 | No disponible | No disponible en la información |
| ThoxEdge-RustCoder-0.5B | 0,5B | No disponible | 28,7 | No disponible | No disponible en la información |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | No disponible | 23,8 | Apache 2.0 | Hugging Face |

Frente a su modelo base, Lin-1 Epsilon duplica aproximadamente el p@1 en HumanEval-Rust y mejora el p@10 (65,2 frente a sin dato). Frente a Temper 2 Ion, el rendimiento es muy similar en p@1 (48,4 frente a 48,1), aunque Lin-1 Epsilon es mejor en p@10 y peor en MBPP-Rust y LBPP-Rust.

## Limitaciones y advertencias

- Versión preview: un modelo de 0,5B comete más errores que modelos mayores en lógica multi-paso; el autor lo advierte explícitamente.
- Enfoque exclusivo en Rust: el rendimiento en otros lenguajes no está garantizado ni documentado.
- El código generado debe compilarse y probarse siempre; no debe asumirse corrección.
- Riesgo de alucinación en APIs inexistentes o firmas de funciones incorrectas, típico de modelos pequeños.
- Idiomas: solo inglés declarado; el soporte de castellano no está documentado.
- Longitud de contexto no disponible; no se debe asumir una ventana amplia.
- Licencia Apache 2.0, igual que el modelo base, por lo que el uso comercial está permitido con las obligaciones habituales de atribución y aviso de licencia.
- Los benchmarks son mediciones del propio autor con su arnés; no hay validación independiente publicada.
- El modelo base es Qwen2.5-Coder-0.5B-Instruct, por lo que hereda sus sesgos y limitaciones subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LindotAI/Lin-1-Epsilon
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Modelo hermano mayor (Lin-1 Locus, 4B): https://huggingface.co/LindotAI/Lin-1-Locus
