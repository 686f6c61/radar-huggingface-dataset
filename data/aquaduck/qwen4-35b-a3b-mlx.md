# aquaduck/Qwen4-35B-A3B-MLX

## Resumen
`aquaduck/Qwen4-35B-A3B-MLX` es una redistribución en formato MLX de 4 bits del modelo `qwen/qwen4-35b-a3b` (Qwen4-35B-A3B-UD), desarrollado por Qwen Team / Alibaba Cloud y cuantizado por mlx-lm. Aquaduck actúa únicamente como anfitrión del empaquetado: publica el fichero MLX completo y, además, dos shards intermedios por capas para carga por etapas o en varios nodos.

El modelo base es un transformer causal de arquitectura MoE con 56,8B parámetros totales, 40 capas, GQA (16 cabezas Q / 2 KV) y una ventana nativa de 1.048.576 tokens. La variante aquí publicada reduce los pesos a 4 bits para permitir inferencia local en Apple Silicon mediante mlx-lm, a costa de una posible degradación de calidad frente a las versiones de mayor precisión.

Es relevante porque demuestra un patrón de distribución práctico para modelos MoE grandes en hardware de consumo: cuantización agresiva combinada con particionado por capas para despliegue escalonado. No obstante, el repositorio no aporta evaluaciones propias ni datos de entrenamiento; todo el comportamiento hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (Qwen4-35B-A3B-UD), GQA 16 Q / 2 KV, 40 capas, hidden dim 2048 |
| Parametros totales | 56,8B (según model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Multilingüe (mismos que el modelo base; lista concreta no disponible) |
| Licencia | other (heredada de `qwen/qwen4-35b-a3b`) |
| Formato de pesos | safetensors (MLX), empaquetado `mlx-package-v1` con layer shards opcionales |

## Arquitectura y entrenamiento
El modelo base es un transformer causal con mezcla de expertos (MoE) de 56,8B parámetros, 40 capas y dimensión oculta de 2048, con atención GQA de 16 cabezas query y 2 cabezas key/value. Esta ficha corresponde a una cuantización a 4 bits en MLX del modelo base, no a un reentrenamiento: los pesos provienen de `Qwen/Qwen4-35B-A3B` y se redistribuyen sin modificaciones más allá del empaquetado.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. Tampoco se describen innovaciones técnicas específicas del modelo base (decodificación especulativa, atención lineal, etc.). El único elemento técnico distintivo del repositorio es el particionado por capas: dos shards contiguos (`layers-0-8` y `layers-8-40`) con índices de fin exclusivos, pensados para carga por etapas con el formato `aqd mlx-package-v1` (máximo 2 etapas, corte en la capa 8).

## Capacidades
- Generación de texto conversacional en modo chat, con plantilla de chat del modelo base (incluye modos thinking e instruct según la model card base).
- Razonamiento y generación de código: heredados del modelo base, sin evaluaciones propias publicadas en este repositorio.
- Capacidades multilingües: el modelo base se declara multilingüe; la lista concreta de idiomas no está disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): el modo thinking se menciona como parte de la plantilla de chat del modelo base; visión y audio no disponibles.
- Carga por etapas: los shards intermedios permiten despliegue escalonado o multi-nodo con la app Aquaduck, no con mlx-lm estándar.

## Casos de uso
- Asistente conversacional local en Apple Silicon: el fichero MLX completo (`model-00001-of-00007.safetensors`) se carga con mlx-lm y permite conversaciones multi-turno con hasta 1.048.576 tokens de contexto, adecuado para resúmenes de documentos largos en un equipo de escritorio.
- Análisis de documentos extensos: la ventana nativa de ~1M tokens permite procesar contratos, informes o bases de código completas en una sola pasada sin troceado agresivo.
- Despliegue escalonado en varios nodos: los shards `layers-0-8` y `layers-8-40` permiten repartir el modelo entre dos máquinas o cargarlo por fases con la app Aquaduck, útil cuando no cabe entero en un solo dispositivo.
- Prototipado de pipelines de generación de texto: al ser compatible con mlx-lm, sirve para validar prompts, plantillas de chat y modos thinking/instruct antes de pasar a versiones de mayor precisión.
- Evaluación comparativa de cuantización: útil para medir la pérdida de calidad de 4 bits frente a releases de mayor precisión en tareas de razonamiento y código.
- Integración en la app de escritorio Aquaduck: el catálogo la marca como "Recommended" cuando es el mayor modelo que cabe en el dispositivo, lo que simplifica la selección y descarga automática del fichero correcto.
- Generación de código en entornos locales: el modelo base está orientado a tareas de código; este empaquetado permite ejecutarlo sin GPU dedicada, aunque sin benchmarks propios que confirmen el rendimiento tras la cuantización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a `qwen/qwen4-35b-a3b` para cualquier dato de rendimiento.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el fichero MLX completo ocupa ~31,26 GB, por lo que se necesita al menos ese espacio en memoria unificada o VRAM, más margen para el contexto KV (la ventana de 1M tokens puede disparar el consumo según la longitud real de la secuencia).
- GPU recomendadas: no hay datos específicos; el formato MLX está orientado a Apple Silicon (M-series con memoria unificada de 32 GB o más para el fichero completo).
- Cabe en GPU de consumo: en GPUs NVIDIA no es un formato nativo (MLX); en Apple Silicon de 32 GB o más sí es viable con el fichero completo, y con 16 GB por nodo usando los shards.
- Opciones de despliegue: mlx-lm para el fichero completo; app Aquaduck para carga por etapas o multi-nodo con los shards. vLLM, llama.cpp, Ollama y TGI no soportan este empaquetado MLX de forma directa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aquaduck/Qwen4-35B-A3B-MLX` (esta ficha) | 56,8B (MoE, activos no disponibles) | 1.048.576 | MLX 4 bits + shards | other | Hugging Face, app Aquaduck |
| `Qwen/Qwen4-35B-A3B` | 56,8B | 1.048.576 | MLX 4 bits | other | Hugging Face |
| `qwen/qwen4-35b-a3b` | 56,8B | 1.048.576 | safetensors (precisión original) | other | Hugging Face |

La diferencia entre los tres es únicamente de empaquetado y precisión: el modelo base en precisión original, la cuantización MLX de Qwen y la redistribución de Aquaduck con shards intermedios. No se dispone de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: hereda los sesgos del modelo base `qwen/qwen4-35b-a3b`; no se documentan sesgos específicos en esta ficha.
- Riesgo de alucinación: presente como en cualquier LLM; la cuantización a 4 bits puede aumentar la degradación de calidad frente a releases de mayor precisión.
- Limitaciones de contexto e idioma: la ventana nativa es de 1.048.576 tokens, pero el consumo de memoria KV crece con la longitud real; la lista concreta de idiomas no está disponible.
- Restricciones de licencia: licencia "other" heredada del modelo base; no se detallan los términos comerciales en la información disponible, por lo que debe consultarse la model card de `qwen/qwen4-35b-a3b` antes de uso comercial.
- Los shards `layers-*-*/model.safetensors` no son modelos completos utilizables con mlx-lm estándar; solo funcionan con carga por etapas de Aquaduck.
- Debe usarse la plantilla de chat del modelo base (incluidos modos thinking e instruct); otros formatos no funcionarán correctamente.
- El recuento de parámetros (56,8B) figura como no verificado en la información de Hugging Face.
- No hay evaluaciones propias del MLX ni de los shards; el rendimiento real tras la cuantización no está medido en este repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/aquaduck/Qwen4-35B-A3B-MLX
- Modelo base: https://huggingface.co/qwen/qwen4-35b-a3b
- Fuente de la cuantización MLX: https://huggingface.co/Qwen/Qwen4-35B-A3B
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Perfil del autor: https://huggingface.co/aquaduck
