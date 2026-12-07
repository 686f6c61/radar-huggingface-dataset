# mhndayesh/mosv

## Resumen

MoSV v4 (Mixture of Steering Vectors) es un modelo de investigación construido sobre Qwen3-4B-Instruct-2507 que incorpora "vectores de dirección de tarea" (steering vectors) dentro de la propia red como capas de mezcla de expertos. Lo desarrolla el usuario independiente mhndayesh y resuelve un problema concreto: adaptar el estilo y el comportamiento de un modelo pequeño a tareas específicas (depuración, redacción de correos, narración, docencia, explicación, guías prácticas) sin necesidad de un prompt de sistema ni de código auxiliar externo. La idea es que el propio modelo elija, token a token, qué "experto" de estilo aplicar.

Arquitectura derivada de Qwen3 (transformer denso de 4.049.079.296 parámetros) con tres capas MoE añadidas en las posiciones 9, 18 y 27, cada una con 8 expertos SwiGLU pequeños más el MLP original como experto compartido siempre activo. El contexto heredado de Qwen3-4B-Instruct-2507 es de 262.144 tokens (dato del modelo base, no reespecificado en la model card). Se distribuye como un único GGUF de 8,1 GB en F16 con arquitectura `hy_v3`, cargable en builds de llama.cpp que incluyan esa arquitectura y en LM Studio.

Es relevante ahora porque demuestra una vía alternativa al ajuste fino clásico: destilar comportamiento mediante vectores de dirección entrenados con RL (juez Claude Haiku) y luego integrarlos como expertos enrutados por una compuerta lineal. Es un proyecto de investigación, no un modelo para producción, y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 con capas MoE de steering vectors (`hy_v3`) en capas 9, 18 y 27 |
| Parámetros totales | 4.049.079.296 |
| Parámetros activos | No aplica en el sentido clásico: el MLP original es experto compartido siempre activo y la compuerta activa 1 de 8 expertos pequeños por token |
| Longitud de contexto | No especificada en la model card (heredada de Qwen3-4B-Instruct-2507: 262.144 tokens) |
| Tipos de cuantización | El repo publica F16 (8,1 GB); la model card recomienda KV cache Q8_0 o Q4_0 (Q4_1 no tiene kernel de Flash Attention) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `MoSV-Qwen3-4B-F16.gguf`, 8.104.645.440 bytes); vectores v3 en GGUF de control vector y router en `.pt` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 sin modificar el resto de la red. En las capas 9, 18 y 27 se añade, junto al MLP original (que queda como experto compartido siempre activo), un experto 0 de todos ceros ("sin steering") y 8 expertos SwiGLU pequeños, uno por temática: ingeniería, relato, docencia, depuración, resolución matemática, explicación, correo profesional y guía práctica. Una compuerta lineal con sigmoide, top-1 y peso 1 selecciona un experto por token. Los expertos y las compuertas se destilaron de la versión v3, que añade un vector entrenado por RL por temática tras esas mismas capas, con un router que elige el vector una vez por prompt.

El entrenamiento de los vectores v3 se hizo con RL usando Claude Haiku como juez. Las versiones posteriores del proyecto (MoSV-Qwen3-4B, MoSV-Gemma-4-12B, MoSV-Qwen3-4B-Writing) abandonan el RL y usan entrenamiento supervisado directo sobre respuestas finales. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset. El proyecto se construyó y probó únicamente en AMD (RX 9070 XT, Vulkan y ROCm); NVIDIA no está probado.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen3-4B-Instruct-2507.
- Steering de estilo por temática integrado: depuración, correo profesional, relato, docencia, explicación, guía práctica, ingeniería y matemáticas.
- Enrutamiento por token entre turnos de conversación: la model card reporta que el 91-100 % de los tokens de cada respuesta reciben el experto correcto.
- Razonamiento y matemáticas: el modelo base los soporta, pero el steering no mejora el rendimiento en matemáticas (4,43 frente a 4,53 del Qwen normal).
- No dispone de anulación por petición: para respuestas sin steering hay que usar el Qwen3-4B-Instruct-2507 original.
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.
- Multilingüe: no, solo inglés.

## Casos de uso

- Depuración asistida en entornos de desarrollo: el experto de debugging eleva la puntuación media de 1,70 (Qwen normal) a 4,09 sobre 5 en el test ciego del autor, lo que lo hace útil para explicar errores y proponer correcciones en inglés dentro de un IDE o un chatbot interno.
- Redacción de correo profesional: el experto de correo profesional obtiene 4,03 frente a 3,22 del base, adecuado para generar borradores de comunicación formal en inglés con tono consistente.
- Generación de material docente: el experto de teaching sube de 2,72 a 3,55, útil para producir explicaciones estructuradas y ejercicios en pipelines de creación de contenido educativo.
- Narración y escritura creativa breve: el experto de story alcanza 3,66 frente a 2,55, apropiado para prototipos de generación de relatos en inglés.
- Guías prácticas paso a paso: el experto de how-to guide mejora de 3,00 a 3,21, aplicable a documentación técnica y tutoriales.
- Experimentación en investigación sobre steering vectors: el repo incluye los vectores v3 como control vectors de llama.cpp y el router en PyTorch, lo que permite reproducir y comparar el enfoque con el modelo base.
- Evaluación de técnicas de destilación de comportamiento: sirve como caso de estudio de integración de MoE ligero sobre un transformer denso sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados del autor sobre 86 prompts reservados (80 de temática más 6 adicionales), respuestas completas, evaluadas a ciegas por Claude Haiku con rúbrica de 5 criterios (1-5) y cada par juzgado dos veces con orden invertido. Decodificación greedy en todos los casos (temperatura 0).

| Temática | Qwen normal | v3 | MoSV (v4) |
|---|---|---|---|
| Depuración | 1,70 | 4,12 | 4,09 |
| Correo profesional | 3,22 | 4,01 | 4,03 |
| Relato | 2,55 | 3,82 | 3,66 |
| Docencia | 2,72 | 3,43 | 3,55 |
| Explicación | 2,90 | 3,45 | 3,49 |
| Guía práctica | 3,00 | 2,86 | 3,21 |
| Ingeniería | 2,48 | 2,18 | 2,41 |
| Matemáticas | 4,53 | 4,47 | 4,43 |
| Media 80 prompts de temática | 2,89 | 3,54 | 3,61 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,1 GB para el GGUF F16, más la KV cache. La model card indica que cabe en una GPU de 16 GB.
- GPU recomendadas: la model card solo documenta pruebas en AMD RX 9070 XT con Vulkan y ROCm (runtime ROCm 2.80.1 de LM Studio). NVIDIA no está probado.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con el runtime adecuado.
- Opciones de despliegue: `llama-server` de un build de llama.cpp que incluya la arquitectura `hy_v3`, y LM Studio con el runtime llama.cpp ROCm 2.80.1. No es compatible con vLLM ni con Ollama en la información disponible.
- KV cache: usar Q8_0 o Q4_0; Q4_1 no tiene kernel de Flash Attention.
- Muestreo recomendado: temperatura 0.7, top_k 20, top_p 0.8, con el resto de samplers desactivados explícitamente (`--min-p 0`, `--xtc-probability 0`, `--dry-multiplier 0`, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV v4 (este) | 4,05 B | No especificado (base Qwen3: 262.144) | Qwen3-4B + MoE de steering vectors | Apache 2.0 | GGUF en HF, llama.cpp `hy_v3`, LM Studio |
| Qwen3-4B-Instruct-2507 | 4,05 B | 262.144 | Transformer denso instruct | Apache 2.0 | Múltiples formatos (safetensors, GGUF, etc.) |
| MoSV-Qwen3-4B (versión nueva) | 4,05 B | No especificado | Siete expertos, entrenamiento supervisado sin RL | Apache 2.0 | GGUF en HF |
| MoSV-Qwen3-4B-Coder | 4,05 B | No especificado | Expertos de depuración, rendimiento y seguridad | Apache 2.0 | GGUF en HF |

No se dispone de datos de benchmarks comparativos con modelos ajenos al proyecto en la información proporcionada.

## Limitaciones y advertencias

- Proyecto de investigación: la model card indica explícitamente "not for production use".
- Solo inglés; no hay soporte multilingüe.
- Ingeniería y matemáticas no mejoran con el steering (incluso empeoran ligeramente frente al base en matemáticas).
- Cada temática tiene solo 10 prompts de test, por lo que la significación estadística es baja.
- En un mismo prompt que mezcla dos tareas, el experto de la segunda tarea parpadea token a token.
- No hay anulación de steering por petición; para respuestas sin dirección hay que usar Qwen3-4B-Instruct-2507.
- No se evaluó la precisión factual con los vectores activados: riesgo de alucinación no cuantificado.
- Evaluación con un único juez (Claude Haiku) y decodificación greedy, distinta del muestreo recomendado.
- Construido y probado solo en AMD; el código de entrenamiento puede requerir cambios en NVIDIA.
- Requiere un build de llama.cpp con la arquitectura `hy_v3`; no funciona en runtimes estándar sin ese soporte.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas y la falta de evaluación factual desaconsejan ese uso.

## Enlaces

- Hugging Face: https://huggingface.co/mhndayesh/mosv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- GitHub del proyecto: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Paper v6.0.1 (archivado): https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/paper/archive/paper_v6_0_1.md
- Versión nueva MoSV-Qwen3-4B: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- MoSV-Gemma-4-12B: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
- MoSV-Qwen3-4B-Writing: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Writing
- MoSV-Qwen3-4B-Coder: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Coder
- MoSV-Qwen3-4B-v6.0.1: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-v6.0.1
- MoSV-Gemma-4-12B v6.0.1: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B-v6.0.1
