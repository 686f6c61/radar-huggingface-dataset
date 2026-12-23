# LoyalAI/Loyal-Puli-30B

## Resumen
Loyal Puli 30B es un modelo de lenguaje conversacional de 27,85B parámetros desarrollado por Loyal AI, obtenido mediante fine-tuning del modelo base meta-models/Muse-Glimmer-30B y convertido a pesos ternarios (-1, 0, +1). El resultado es un checkpoint de 6,9 GB (frente a los 55,7 GB del modelo original en 16 bits), aproximadamente 8 veces más pequeño, manteniendo la ventana de contexto de 131K tokens del modelo base.

El modelo está orientado a asistentes personales y despliegue local, con soporte de tool calling a través de su plantilla de chat y un modo de razonamiento cuya intensidad es configurable mediante el parámetro `--strength`. Es la primera versión publicada por el autor y, según la propia model card, sigue en entrenamiento: supera al modelo completo en las pruebas propias de tool calling (Underdog Bench), pero queda por debajo en el resto de benchmarks públicos, especialmente en IFBench y generación de código.

Su relevancia actual radica en la combinación de tamaño reducido (6,9 GB de descarga), contexto largo (131K) y capacidad de tool calling, lo que permite ejecutarlo en un único GPU CUDA o en Apple Silicon (MLX) sin necesidad de infraestructura de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (-1, 0, +1); arquitectura base de Muse Glimmer 30B (no se detalla en la información disponible) |
| Parámetros totales | 27,85B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (131K) |
| Tipos de cuantización | Pesos ternarios empaquetados (2 bits por peso en memoria en MLX); conversión a 16 bits para vLLM |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (license_name: no-anthropic-license-v1.0) |
| Formato de pesos | safetensors empaquetados; no hay GGUF ni versión llama.cpp |

## Arquitectura y entrenamiento
Loyal Puli 30B parte de Muse Glimmer 30B de Meta y aplica una transformación a pesos ternarios: casi todos los pesos se almacenan como -1, 0 o +1. El paquete completo (modelo, tokenizador y plantilla de chat) ocupa 6,9 GB, frente a 55,7 GB del modelo equivalente en 16 bits. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO durante el fine-tuning.

La model card indica que se trata de un primer checkpoint todavía en entrenamiento. La inferencia empaquetada mantiene los pesos ternarios en memoria (2 bits por peso en MLX), mientras que la ruta vLLM descomprime los pesos a 16 bits. El modelo conserva la ventana de contexto de 131K tokens del modelo base y soporta un modo de razonamiento con intensidad configurable (`--strength`). Incluye además un mecanismo de decodificación especulativa opcional mediante DFlash 2 de Z Lab (modelo draft de 5,5 GB, reducido a 4 bits al cargar).

## Capacidades
- Generación de texto conversacional en inglés (idiomas adicionales no disponibles).
- Razonamiento con intensidad configurable mediante `--strength`; la model card menciona etiquetas think en la plantilla de chat.
- Tool calling y function calling a través de la plantilla de chat, con capacidad para múltiples llamadas simultáneas.
- Razonamiento multi-paso para resolución de tareas de usuario (evaluado en τ²-bench y τ³-bench).
- Seguimiento de instrucciones (evaluado en IFEval e IFBench).
- Generación de código (evaluada en HumanEval+ y MBPP+).
- Razonamiento sobre historias largas (evaluado en MuSR).
- Contexto largo de hasta 131.072 tokens.
- Solo texto: no se mencionan capacidades de visión ni audio.

## Casos de uso
- Asistente personal local: el modelo está diseñado explícitamente para asistentes personales en un único equipo. Con 6,9 GB de descarga y 10 GB de memoria pico en M5 Max, puede ejecutarse en un portátil con Apple Silicon o en una GPU consumer, gestionando conversaciones multi-turno con hasta 131K tokens de contexto.
- Automatización con tool calling: su punto fuerte según la model card son las pruebas de llamadas a herramientas (78,3 en Underdog Bench frente a 67,5 del modelo completo; 64,0 frente a 43,0 en tareas con múltiples llamadas simultáneas), lo que lo hace adecuado para agentes que orquestan varias APIs en paralelo.
- Agentes de resolución de problemas de usuario: con 80,6 en τ²-bench y 62,0 en τ³-bench (incluyendo banca), puede emplearse en flujos de atención al cliente o soporte que requieran completar tareas con herramientas y memoria.
- Servicio de API en producción: mediante la ruta vLLM (descomprimiendo a 16 bits, requiere espacio para 56 GB adicionales en disco y una GPU que aloje el modelo en 16 bits), puede servir peticiones con la plantilla de chat y tool calling integrados.
- Procesamiento de documentos largos: la ventana de 131K tokens permite analizar contratos, informes o hilos conversacionales extensos; en MuSR obtiene 61,8 (90% del modelo base), lo que indica capacidad razonable de razonamiento sobre narrativas largas.
- Generación de código asistida: con 76,2 en HumanEval+ y 65,9 en MBPP+ (82-84% del modelo base), es utilizable para autocompletado y generación de código en entornos locales, aunque con menor calidad que el modelo completo.
- Prototipado en Mac: el script `puli_mlx.py` permite probar el modelo en Apple Silicon con 45 tokens/s (66 con `--draft`) en un M5 Max de 128 GB, adecuado para desarrollo y evaluación rápida sin GPU dedicada.

## Benchmarks y rendimiento

| Capacidad | Benchmark | Muse Glimmer 30B | Loyal Puli 30B | Conservado |
|---|---|---:|---:|---:|
| Tool calling | Underdog Bench* | 67,5 | **78,3** | 116% |
| Múltiples tool calls simultáneas | Underdog Tool Bench* | 43,0 | **64,0** | 149% |
| Resolución de problemas de usuario | τ²-bench | **87,4** | 80,6 | 92% |
| Completado de tareas | τ³-bench (incluye banca) | **72,2** | 62,0 | 86% |
| Herramientas y memoria | BFCL v4 (overall) | **63,9** | 54,4 | 85% |
| Seguimiento de instrucciones | IFEval | **92,4** | 84,3 | 91% |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | **66,0** | 44,7 | 68% |
| Razonamiento sobre historias largas | MuSR | **68,6** | 61,8 | 90% |
| Generación de código | HumanEval+ | **90,9** | 76,2 | 84% |
| Generación de código | MBPP+ | **80,7** | 65,9 | 82% |

\* Pruebas propias del autor construidas a partir de tareas de BFCL: 120 en cinco tipos de uso de herramientas y 100 que requieren múltiples llamadas.

En promedio, Puli conserva el 85% de la puntuación del modelo completo en los ocho tests públicos, y el 94% incluyendo los dos propios. No se han publicado resultados de matemáticas. Muse Glimmer 30B se ejecutó en 16 bits en los mismos tests.

## Requisitos de hardware
- Inferencia empaquetada (pesos ternarios): 6,9 GB en disco; aproximadamente 10 GB de memoria pico en M5 Max con 128 GB (11,3 GB con `--draft`).
- GPU recomendadas: una GPU CUDA para la ruta empaquetada (`chat.py`, requiere PyTorch, safetensors, Triton y una versión de Transformers con soporte de Muse Glimmer); Apple Silicon para MLX (`puli_mlx.py`). Para vLLM se necesita un equipo GPU que aloje el modelo en 16 bits (56 GB adicionales en disco).
- Cabe en GPU consumer: sí, en la ruta empaquetada (un único GPU CUDA o Mac con Apple silicon); la model card no especifica modelos concretos de GPU consumer.
- Opciones de despliegue: `puli_mlx.py` (MLX en Apple silicon), `chat.py` (CUDA, pesos empaquetados), vLLM (requiere descomprimir a 16 bits). No hay GGUF ni llama.cpp disponibles.
- Latencia y throughput: en M5 Max de 128 GB con respuesta de 300 tokens, 45 tokens/s (66 con `--draft`); con prompt de 6.000 tokens, 27 tokens/s (21 con `--draft`, por lo que se recomienda desactivarlo en prompts largos). La model card indica que solo se ha probado en un M5 Max y que la velocidad cae al calentarse el equipo. La model card menciona además que Puli es un 71% más rápido que Muse Glimmer 30B en M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal Puli 30B | 27,85B (ternario) | 131K | 6,9 GB | no-anthropic-license-v1.0 | Hugging Face (LoyalAI/Loyal-Puli-30B) |
| Muse Glimmer 30B | 30B (16 bits) | 131K | 55,7 GB | no disponible en la información | Hugging Face (meta-models/Muse-Glimmer-30B) |
| Muse-Glimmer-30B-DFlash2 | Modelo draft (5,5 GB, 4 bits al cargar) | no disponible | 5,5 GB | no disponible en la información | Hugging Face (z-lab/Muse-Glimmer-30B-DFlash2) |

No se dispone de datos de otros modelos ternarios comparables en la información proporcionada.

## Limitaciones y advertencias
- Es un primer checkpoint todavía en entrenamiento; la model card advierte explícitamente de que puntúa por debajo del modelo completo en la mayoría de benchmarks (IFBench al 68%, código al 82-84%).
- En las pruebas propias del autor con temperatura 1,0 (la configuración de Muse Glimmer), este checkpoint cometió más errores de hechos que el modelo base; por defecto decodifica de forma greedy.
- La licencia no-anthropic-license-v1.0 no se detalla en la información disponible; debe revisarse el archivo LICENSE-NAL.txt antes de cualquier uso comercial.
- No hay versión GGUF ni llama.cpp, lo que limita las opciones de despliegue en entornos sin CUDA o Apple Silicon.
- La ruta vLLM descomprime los pesos a 16 bits, perdiendo la ventaja de tamaño (requiere 56 GB adicionales en disco y una GPU que aloje el modelo en 16 bits).
- El rendimiento medido solo se ha probado en un M5 Max; la velocidad cae con el calentamiento del equipo y con prompts largos.
- Riesgo de bucles de repetición: `chat.py` incluye un mecanismo de reparación (rebobinado y prohibición del token repetido) tras detectar bucles exactos, con un reintento tras cinco reparaciones.
- Idiomas soportados no disponibles; la model card está en inglés y no documenta cobertura multilingüe.
- No se han publicado resultados de matemáticas.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Licencia: https://huggingface.co/LoyalAI/Loyal-Puli-30B/blob/main/LICENSE-NAL.txt
- Model overview: https://loyal.ai/puli
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo draft DFlash 2: https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
- BFCL leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
