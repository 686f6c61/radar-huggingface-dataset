# LoyalAI/Loyal-Puli-1.5-30B

## Resumen
Loyal Puli 1.5 30B es un modelo de lenguaje de tipo ternario desarrollado por Loyal AI, obtenido mediante destilación cuantizada del modelo base Muse Glimmer 1.5 30B (27,85B parámetros, contexto de 131K tokens). El modelo almacena casi todos sus pesos como valores -1, 0 o +1, lo que reduce el tamaño del paquete completo (lenguaje, tokenizador y plantilla de chat) a 6,9 GB, frente a los 55,7 GB del mismo modelo en 16 bits: una reducción de 8 veces.

La propuesta principal es ofrecer un modelo de 30B con contexto largo (131K tokens) y capacidades de razonamiento y llamada a herramientas (tool calling) apto para ejecución local y asistentes personales sobre una única GPU CUDA, reduciendo drásticamente los requisitos de memoria. Incluye un modo de razonamiento configurable (etiquetas think) con cuatro niveles de intensidad (`low`, `medium`, `high`, `xhigh`).

Es relevante ahora porque combina el rendimiento cercano al modelo base en tareas de agentes y herramientas (mantiene entre el 81% y el 99% de la puntuación del modelo completo en siete pruebas) con un tamaño de descarga que cabe en GPUs de consumo y en entornos de inferencia de un solo nodo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Muse Glimmer 1.5 30B con pesos ternarios (-1, 0, +1) |
| Parámetros totales | 27,85B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (131K) |
| Tipos de cuantización | Ternario nativo (pesos -1/0/+1); soporte de "unpacking" a 16 bits para vLLM |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (licencia "other") |
| Formato de pesos | Safetensors empaquetados (6,9 GB); requiere descompresión a 16 bits para vLLM (56 GB) |

## Arquitectura y entrenamiento
Loyal Puli 1.5 es una reconstrucción ternaria del modelo Muse Glimmer 1.5 30B de Meta, con 27,85B parámetros totales. Todos los pesos del transformer se almacenan en formato ternario (valores -1, 0 y +1), lo que reduce drásticamente el tamaño en disco y memoria. El modelo incluye tokenizador y plantilla de chat propios, permitiendo llamadas a herramientas a través de la plantilla de chat nativa.

El modo de razonamiento se controla mediante etiquetas think y un parámetro `--strength` con cuatro niveles (`low`, `medium`, `high`, `xhigh`). El modelo usa decodificación greedy en el script de ejemplo y soporta una ventana de contexto de 131.072 tokens. No se divulgan detalles del proceso de destilación ni del dataset de entrenamiento del modelo ternario en la información disponible. Los benchmarks publicados indican que el modelo se evaluó con prompts y semillas idénticos a los del modelo base de 16 bits, con respuestas de hasta 64K tokens.

## Capacidades
- Generación de texto y razonamiento de múltiples pasos con modo "thinking" configurable en cuatro niveles de intensidad.
- Llamada a herramientas (tool calling) integrada en la plantilla de chat, incluyendo llamadas paralelas y múltiples llamadas en secuencia.
- Agentes conversacionales: capacidad de resolver tareas estructuradas en bancos de pruebas de tipo τ²-bench y τ³-bench.
- Solución de problemas complejos de usuario (τ²-bench: 82,4 puntos; τ³-bench: 66,3 puntos).
- Seguimiento estricto de instrucciones (IFEval: 88,2 puntos).
- Generación de código (HumanEval+: 82,9 puntos).
- Razonamiento sobre narrativas largas (MuSR: 65,5 puntos).
- Multilingüismo: no disponible en la información proporcionada.
- Visión y audio: no disponibles (modelo solo de texto según la model card).

## Casos de uso
- **Asistentes personales locales**: el modelo cabe en 6,9 GB empaquetados y se puede ejecutar en una única GPU CUDA, lo que permite utilizarlo en estaciones de trabajo o portátiles con GPU para asistentes conversacionales privados sin depender de API externas.
- **Agentes con tool calling en producción**: la plantilla de chat nativa y el rendimiento de 91,0 puntos en Underdog Tool Bench (llamadas paralelas) lo hacen adecuado para pipelines de agentes que encadenan varias llamadas a herramientas en un mismo turno.
- **Atención al cliente automatizada multi-turno**: con 131K tokens de contexto, puede gestionar conversaciones largas con historial completo de interacciones, manteniendo el contexto de pedidos, incidencias y datos del usuario sin truncar.
- **Flujos de trabajo de banca y telecomunicaciones**: los resultados en τ²-bench (82,4/100, 229 tareas resueltas de 278) y τ³-bench (66,3/100, 248 de 374) indican capacidad de completar tareas estructuradas con herramientas en dominios de negocio reales.
- **Generación y revisión de código asistida**: HumanEval+ 82,9 lo hace útil en editores y herramientas de revisión de código donde se requiera razonamiento antes de responder; el modo thinking controla el presupuesto de razonamiento.
- **Seguimiento de instrucciones para generación de contenido estructurado**: IFEval de 88,2 permite usar el modelo en pipelines donde la salida debe cumplir restricciones de formato estrictas.
- **Inferencia remota en una sola GPU**: el modo empaquetado (archivo `chat.py`) permite servir el modelo en entornos con memoria limitada, con picos de 7,4 GB en H200 para una conversación corta.
- **Despliegue con vLLM**: descomprimiendo a 16 bits (56 GB + 6,9 GB empaquetados) se puede servir mediante vLLM en infraestructura GPU que quepa el modelo completo en 16 bits.

## Benchmarks y rendimiento
Los resultados publicados comparan Puli 1.5 con el modelo base Muse Glimmer 1.5 30B en 16 bits y con la primera versión, Loyal Puli (sobre Muse Glimmer 30B), bajo el mismo harness, prompts y semillas, con respuestas de hasta 64K tokens.

| Capacidad | Benchmark | Muse Glimmer 1.5 30B (16 bits) | Loyal Puli (base 30B) | Loyal Puli 1.5 | Retenido |
|---|---|---:|---:|---:|---:|
| Llamadas paralelas a herramientas | Underdog Tool Bench* | 92,0 | 64,0 | **91,0** | 99% |
| Tool calling | Underdog Bench* | 91,7 | 78,3 | **87,5** | 95% |
| Seguimiento de instrucciones | IFEval | 93,7 | 84,3 | **88,2** | 94% |
| Resolución de problemas de usuario | τ²-bench v0.2.0 | 91,0 | 80,6 | **82,4** | 91% |
| Generación de código | HumanEval+ (EvalPlus 0.3.1) | 93,9 | 76,2 | **82,9** | 88% |
| Razonamiento narrativo largo | MuSR | 79,4 | 61,8 | **65,5** | 83% |
| Completado de tareas | τ³-bench v1.0.1 (con banking) | 81,8 | 62,0 | **66,3** | 81% |

\* Pruebas propios del autor, construidos a partir de tareas BFCL: 120 tareas repartidas en cinco tipos de uso de herramientas y 100 que requieren varias llamadas.

Detalles de la evaluación:
- **τ²-bench v0.2.0**: 278 tareas de aerolínea, comercio y telecomunicaciones. Puli 1.5 resolvió 229; el modelo base, 253.
- **τ³-bench v1.0.1 con banking**: 374 tareas. Puli 1.5 resolvió 248; el modelo base, 306. La tarea 5 de banking queda excluida en ambos modelos.
- **Underdog Bench**: 24 casos BFCL de cada tipo (simple, multiple, parallel, parallel multiple, irrelevance). Puli 1.5 pasó 105 de 120; el base, 110.
- **Underdog Tool Bench**: 62 casos parallel y 38 parallel multiple. Puli 1.5 pasó 91 de 100; el base, 92.
- **IFEval**: precisión "loose" a nivel de prompt sobre 541 prompts.
- **MuSR**: media de sus tres secciones, 756 preguntas.
- **HumanEval+**: EvalPlus 0.3.1, 164 tareas. Puli 1.5 pasó 136; el base, 154.
- Una respuesta vacía cuenta como fallo.

## Requisitos de hardware
- **Tamaño en disco**: 6,9 GB empaquetado (pesos ternarios, tokenizador y plantilla de chat). Para ejecutar con vLLM hay que descomprimir a 16 bits: 56 GB adicionales.
- **VRAM en modo empaquetado**: pico de 7,4 GB en una H200 con una conversación corta. Permite ejecución en una única GPU CUDA.
- **GPU recomendadas**: el modo empaquetado custodio la presión de memoria, aunque no se specifica una GPU mínima concreta. El modelo base en 16 bits necesita una GPU con capacidad para 55,7 GB de pesos (varias GPUs o una GPU de gran memoria como A100/H100/H200 con configuración multi-GPU o un modelo mayor).
- **GPU de consumo**: no hay versión GGUF/Mac disponible, por lo que no se confirma compatibilidad con GPUs de consumo pequeñas. El pico de 7,4 GB sugiere que GPUs con al menos 8 GB de VRAM podrían alojar el modelo empaquetado, aunque no se especifica soporte oficial.
- **Opciones de despliegue**: script `chat.py` para inferencia empaquetada en CUDA (requiere Python 3.11+, PyTorch, safetensors, Triton y Transformers con soporte de Muse Glimmer 1.5); vLLM para servir API tras descomprimir a 16 bits.
- **Latencia y throughput**: no disponible. No se publican cifras de tokens/s.
- **Restricciones de ejecución**: `chat.py` verifica cada archivo contra `SHA256SUMS` antes de cargar, decodifica de forma greedy y espera a que la respuesta esté completa antes de devolverla.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables de terceros en la información proporcionada. La única comparativa directa es contra el modelo base y contra la versión anterior del mismo modelo:

| Modelo | Parámetros | Contexto | Underdog Tool Bench | HumanEval+ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Loyal Puli 1.5 30B | 27,85B (ternario) | 131K | 91,0 | 82,9 | no-anthropic-license-v1.0 | Hugging Face (6,9 GB) |
| Loyal Puli 30B (anterior) | no disponible | no disponible | 64,0 | 76,2 | no disponible | Hugging Face |
| Muse Glimmer 1.5 30B (base, 16 bits) | 27,85B | no disponible | 92,0 | 93,9 | no disponible | 55,7 GB en disco |

## Limitaciones y advertencias
- **Degradación frente al modelo base**: Puli 1.5 retiene entre el 81% y el 99% de las puntuaciones del modelo de 16 bits según la tarea. La mayor pérdida se da en τ³-bench (81%) y MuSR (83%); cualquier caso de uso sensible a precisión debería validarse con el modelo base.
- **Escasa tracción de la publicación**: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado y actualizado el mismo día. No hay evidencia externa de uso en producción.
- **Licencia restrictiva**: la licencia `no-anthropic-license-v1.0` ("other") está vinculada al archivo `LICENSE-NAL.txt`; no se han detallado aquí sus términos comerciales. Debe revisarse antes de cualquier uso comercial.
- **Idiomas no declarados**: la información no especifica qué idiomas soporta; no se garantiza cobertura multilingüe más allá del inglés.
- **Riesgo de alucinación**: no se publican evaluaciones específicas de factualidad o tasas de alucinación; el modelo de razonamiento extendido y tool calling puede generar llamadas incorrectas cuando las respuestas no son válidas (las respuestas vacías se cuentan como fallo en los benchmarks).
- **Dependencia de CUDA y stack específico**: el ejecutor empaquetado requiere Python 3.11+, PyTorch, safetensors, Triton y una release de Transformers con soporte de Muse Glimmer 1.5. No hay versión GGUF ni soporte Mac.
- **Repetición en decodificación greedy**: la documentación advierte de que el modelo puede entrar en bucles de repetición en decodificación greedy (sección "Options, and what happens when it repeats itself").
- **Coste de descompresión**: el uso con vLLM exige 56 GB adicionales de disco para convertir los pesos a 16 bits, lo que anula la ventaja de tamaño en despliegue de servidor.
- **Sesgos**: no se dispone de información sobre sesgos evaluados ni sobre la composición del dataset de entrenamiento del modelo ternario.

## Enlaces
- Hugging Face: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Página del modelo en Loyal AI: https://loyal.ai/puli1.5
- Repositorio Loyal AI: https://loyal.ai/
- Loyal Puli (versión anterior): https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Licencia (LICENSE-NAL.txt): https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B/blob/main/LICENSE-NAL.txt
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
- EvalPlus (HumanEval+): https://github.com/evalplus/evalplus
