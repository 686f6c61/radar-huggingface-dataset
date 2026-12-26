# LoyalAI/Loyal-Puli-30B

## Resumen

Loyal Puli 30B es un modelo de lenguaje ternario desarrollado por Loyal AI, construido como un ajuste fino del modelo Muse Glimmer 30B de Meta. Su característica principal es que prácticamente todos los pesos se almacenan en valores ternarios (-1, 0, +1), lo que reduce el peso total del modelo, tokenizador y plantilla de chat a 6,9 GB frente a los 55,7 GB del mismo modelo en 16 bits, es decir, unas 8 veces menos.

El modelo conserva la ventana de contexto de 131K tokens del modelo base y está orientado a asistentes personales y despliegue local: incorpora modo de razonamiento y llamadas a herramientas a través de su plantilla de chat. Según la propia model card, supera al modelo base completo en las pruebas de tool calling del autor (78,3 frente a 67,5 en Underdog Bench, y 64,0 frente a 43,0 en tareas que requieren múltiples llamadas simultáneas), aunque queda por debajo en la mayoría de los benchmarks públicos.

Se trata de un primer checkpoint todavía en entrenamiento, disponible desde el 22 de diciembre de 2026. La model card recomienda usar Loyal Puli 1.5, versión más reciente construida sobre Muse Glimmer 1.5 30B con el mismo tamaño de descarga y mejores resultados en todas las pruebas realizadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Muse Glimmer 30B con pesos ternarios (-1, 0, +1) |
| Parametros totales | 27,85B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (131K) |
| Tipos de cuantizacion | Ternaria empaquetada (2 bits por peso en memoria con el runner MLX); ruta vLLM con descompactado a 16 bits |
| Idiomas soportados | No disponible |
| Licencia | no-anthropic-license-v1.0 (licencia "other", archivo LICENSE-NAL.txt) |
| Formato de pesos | safetensors empaquetados (repo de 7,0 GB); no hay GGUF ni llama.cpp |

## Arquitectura y entrenamiento

Loyal Puli 30B parte de Muse Glimmer 30B de Meta y aplica una representación ternaria de los pesos: casi todos se almacenan como -1, 0 o +1. El modelo conserva la ventana de contexto de 131K tokens del modelo base y está afinado específicamente para trabajo de asistente, con razonamiento previo a la respuesta (etiquetas think) y llamadas a herramientas mediante la plantilla de chat. El usuario puede regular la intensidad del razonamiento con el parámetro `--strength`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. La model card indica que este es el primer checkpoint y que sigue en entrenamiento, lo que explica su menor rendimiento en IFBench y escritura de código frente al modelo base. Para de decodificación, el autor proporciona integración opcional con DFlash 2 de Z Lab como modelo borrador (5,5 GB adicionales, reducido a 4 bits al cargar) para decodificación especulativa en Apple silicon.

## Capacidades

- Generación de texto en modo conversacional, en formato solo texto (sin visión ni audio).
- Razonamiento configurable mediante etiquetas think, con nivel de esfuerzo seleccionable.
- Tool calling y function calling a través de la plantilla de chat, con soporte para varios tipos de uso de herramientas.
- Ejecución de tareas que requieren múltiples llamadas a herramientas simultáneas.
- Seguimiento de instrucciones (IFEval e IFBench).
- Razonamiento sobre historias largas (MuSR) y resolución de problemas de usuario en entornos de agente (τ²-bench y τ³-bench, incluida banca).
- Generación de código (HumanEval+ y MBPP+), aunque con pérdida notable frente al modelo base.
- Contexto largo de hasta 131K tokens.

## Casos de uso

- Asistente personal local: el modelo cabe en 6,9 GB de disco y puede ejecutarse en un portátil con GPU Apple silicon o en una única GPU CUDA, lo que permite un asistente privado sin servicios en la nube.
- Automatización de agentes con múltiples herramientas: la puntuación de 64,0 en Underdog Tool Bench (frente a 43,0 del modelo base) lo hace adecuado para flujos donde una tarea exige encadenar varias llamadas a API en un mismo turno.
- Atención al cliente con contexto largo: la ventana de 131K tokens permite mantener conversaciones multi-turno con historial extenso y documentación de soporte incluida en el prompt.
- Integración en pipelines de CI/CD para generación de código: aunque su HumanEval+ (76,2) es inferior al modelo base (90,9), puede gestionar tareas de código asistidas por herramientas en entornos con recursos limitados.
- Automatización de banca y tareas administrativas: el modelo puntúa 62,0 en τ³-bench con banca incluida, lo que lo hace apto para agentes que consultan y operan sobre sistemas estructurados.
- Razonamiento sobre documentos extensos: el benchmark MuSR (61,8) y el contexto de 131K permiten resumir y razonar sobre informes, contratos o expedientes largos en local.
- Servicio de API interno: mediante la ruta vLLM con pesos descompactados a 16 bits se puede servir como endpoint, a cambio de necesitar hardware para el modelo completo (56 GB de disco adicionales).

## Benchmarks y rendimiento

Muse Glimmer 30B ejecutado a 16 bits sobre las mismas pruebas. "Kept" es la puntuación de Puli como porcentaje de la del modelo base.

| Capacidad | Benchmark | Muse Glimmer 30B | Loyal Puli 30B | Kept |
|---|---|---:|---:|---:|
| Tool calling | Underdog Bench* | 67,5 | **78,3** | 116% |
| Múltiples tool calls a la vez | Underdog Tool Bench* | 43,0 | **64,0** | 149% |
| Resolución de problemas de usuario | τ²-bench | **87,4** | 80,6 | 92% |
| Finalización de tareas | τ³-bench (incluida banca) | **72,2** | 62,0 | 86% |
| Herramientas y memoria | BFCL v4, overall | **63,9** | 54,4 | 85% |
| Seguimiento de instrucciones | IFEval | **92,4** | 84,3 | 91% |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | **66,0** | 44,7 | 68% |
| Razonamiento sobre historias largas | MuSR | **68,6** | 61,8 | 90% |
| Escritura de código | HumanEval+ | **90,9** | 76,2 | 84% |
| Escritura de código | MBPP+ | **80,7** | 65,9 | 82% |

\* Pruebas propias del autor elaboradas a partir de tareas de BFCL: 120 tareas repartidas en cinco tipos de uso de herramientas y 100 que requieren varias llamadas cada una.

En promedio, Puli conserva el 85% de la puntuación del modelo base en las ocho pruebas públicas y el 94% incluyendo las dos propias. No se han publicado resultados de matemáticas.

Rendimiento medido en un M5 Max de 128 GB con respuestas de 300 tokens: 45 tokens/s con 10 GB de memoria pico en modo empaquetado, y 66 tokens/s con 11,3 GB usando `--draft` (DFlash 2). Con un prompt de 6.000 tokens la velocidad baja a 27 tokens/s, y a 21 con `--draft`, por lo que el borrador no se recomienda en prompts largos. El autor advierte de que estas cifras proceden de un único M5 Max y empeoran con el calentamiento del equipo.

## Requisitos de hardware

- Inferencia empaquetada: 6,9 GB de disco; en Apple silicon, aproximadamente 10 GB de memoria pico (11,3 GB con el modelo borrador DFlash 2, que añade 5,5 GB de descarga).
- GPU CUDA única: el runner `chat.py` ejecuta los pesos empaquetados directamente en una GPU CUDA con PyTorch, safetensors, Triton y una versión de Transformers con soporte para Muse Glimmer.
- Ruta vLLM para servir API: requiere descompactar los pesos a 16 bits, con 56 GB adicionales de disco y un conjunto de GPU capaz de alojar el modelo completo en 16 bits.
- Cabe en GPU de consumo: la versión empaquetada de 6,9 GB es compatible con tarjetas de 12 GB o más (por ejemplo, RTX 4090) en modo CUDA, y con Macs con Apple silicon. No se han publicado requisitos para GPUs de menor VRAM.
- Despliegue: `puli_mlx.py` con mlx-lm en Mac (pesos ternarios a 2 bits por peso en memoria) y `chat.py` en CUDA. La model card indica explícitamente que no hay versión GGUF ni llama.cpp, ni soporte en Ollama o TGI.
- Latencia y throughput: 45 tokens/s (66 con `--draft`) en M5 Max con respuesta de 300 tokens; 27 tokens/s con prompt de 6.000 tokens. No hay datos publicados para CUDA ni para vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento relativo |
|---|---|---|---|---|---|
| Loyal Puli 30B | 27,85B (ternario, 6,9 GB) | 131K | no-anthropic-license-v1.0 | safetensors empaquetados | Conserva 85% del base en pruebas públicas; supera en tool calling |
| Muse Glimmer 30B (base) | 30B (16 bits, 55,7 GB) | 131K | No disponible | safetensors 16 bits | Referencia: mejor en IFBench, código y τ-bench |
| Loyal Puli 1.5 30B | 30B ternario (6,9 GB, sobre Muse Glimmer 1.5 30B) | No disponible | No disponible | safetensors empaquetados | Según el autor, superior a Puli 1.0 en las siete pruebas realizadas; pasa de 64 a 91 en tareas con muchas tool calls |
| Muse Glimmer 30B DFlash 2 | Modelo borrador (5,5 GB) | No disponible | No disponible | Empaquetado para decodificación especulativa | Acelera la inferencia, no es un sustituto |

No se dispone de datos sobre otros modelos ternarios comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un primer checkpoint y sigue en entrenamiento: rinde por debajo del modelo base en ocho de las diez pruebas publicadas, con una caída especialmente marcada en IFBench (68% del rendimiento del base) y en código (82-84%).
- La licencia no-anthropic-license-v1.0 es de tipo "other" y tiene un archivo propio (LICENSE-NAL.txt); conviene revisarla antes de cualquier uso comercial.
- El autor recomienda usar Loyal Puli 1.5 en lugar de esta versión.
- No hay resultados publicados de matemáticas.
- La decodificación codiciosa (top token) es el modo por defecto; con temperatura 1.0, el ajuste propio del modelo base, el autor detectó más errores de hechos en sus comprobaciones.
- No hay versión GGUF ni llama.cpp, lo que restringe el despliegue a runners propios (MLX y CUDA empaquetado) o a vLLM descompactando a 16 bits.
- Las mediciones de velocidad proceden de un único M5 Max y empeoran con la temperatura del equipo.
- No se detallan idiomas soportados ni datos sobre sesgos o tasas de alucinación.
- En Mac, el modelo borrador DFlash 2 reduce la velocidad con prompts largos (21 frente a 27 tokens/s tras 6.000 tokens).

## Enlaces

- [Modelo en Hugging Face: LoyalAI/Loyal-Puli-30B](https://huggingface.co/LoyalAI/Loyal-Puli-30B)
- [Licencia LICENSE-NAL.txt](https://huggingface.co/LoyalAI/Loyal-Puli-30B/blob/main/LICENSE-NAL.txt)
- [Loyal Puli 1.5 (versión recomendada)](https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B)
- [Página de Loyal Puli](https://loyal.ai/puli)
- [Página de Loyal Puli 1.5](https://loyal.ai/puli1.5)
- [Modelo borrador Muse-Glimmer-30B-DFlash2 (Z Lab)](https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2)
- [Repositorio τ²-bench / τ³-bench](https://github.com/sierra-research/tau2-bench/tree/v0.2.0)
- [Leaderboard BFCL (Gorilla, Berkeley)](https://gorilla.cs.berkeley.edu/leaderboard.html)
