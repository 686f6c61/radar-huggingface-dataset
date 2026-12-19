# fansic04/craftax-cl-at-policies

## Resumen

Craftax CL-AT es un conjunto de seis checkpoints de políticas de aprendizaje por refuerzo entrenadas para resolver tareas del entorno Craftax, un benchmark de agentes basado en el videojuego Crafter. El modelo lo publica el usuario fansic04 y forma parte de un experimento sobre tokenización adaptativa (adaptive tokenization, de ahí "AT") combinada con aprendizaje continuo (CL). Los checkpoints comparan distintas arquitecturas de política —GPT-2 con BPE, H-Net y variantes híbridas con núcleo GPT-2— antes y después de entrenamiento con PPO.

El interés del proyecto reside en la comparación controlada entre tokenizadores fijos (BPE de 2.048 tokens) y mecanismos de segmentación adaptativa guiados por la estructura del mapa, evaluando su efecto en la generalización a mapas no vistos. Los archivos son pesos PyTorch (`.pt`) que requieren un cargador de políticas personalizado del repositorio del proyecto; no son modelos de lenguaje generativos al uso, sino políticas de agente para un entorno concreto. El tamaño total del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de agente basadas en transformer (GPT-2, H-Net y variantes híbridas H-Net + núcleo GPT-2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vocabulario BPE de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión original) |
| Idiomas soportados | en (etiqueta del repositorio; el modelo no es generativo de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), cargador de políticas personalizado |

## Arquitectura y entrenamiento

El proyecto compara tres familias de política: GPT-2 con tokenización BPE fija de 2.048 tokens, H-Net (una arquitectura de red jerárquica con segmentación dinámica) y una variante híbrida que combina H-Net con un núcleo GPT-2. Las variantes "grid-aware" fuerzan fronteras de segmentación en las celdas del mapa, alineando la tokenización con la estructura espacial del entorno. Cada ejecución de PPO consume 229.376 pasos de entorno, y existe una variante con pérdida de razón (ratio loss) con coeficiente 0,03 y objetivo de cuatro posiciones de byte por chunk.

Los checkpoints se evalúan en tres conjuntos con semillas distintas: validación (200 episodios), test zero-shot (30 episodios) y mapas reservados del dataset (100 episodios). La métrica es el número de episodios en los que el agente alcanza su objetivo asignado. La serie Qwen se menciona como control separado, aunque no se incluye en los archivos publicados.

## Capacidades

- Ejecución de políticas de agente en el entorno Craftax (tareas de recolección, crafteo y supervivencia).
- Segmentación adaptativa del mapa mediante tokenización dinámica (variantes H-Net e híbridas).
- Alineación de fronteras de token con celdas del mapa en las variantes grid-aware.
- Evaluación comparativa entre tokenizadores fijos (BPE) y adaptativos.
- Entrenamiento y ajuste con PPO, incluyendo una variante con regularizador de razón.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso fuera del entorno.

## Casos de uso

- Investigación en tokenización adaptativa: usar los seis checkpoints para reproducir la comparación entre BPE fijo y segmentación dinámica en un entorno controlado, con métricas de éxito por episodio ya publicadas.
- Estudio de generalización zero-shot: evaluar las políticas en mapas no vistos (conjunto de test de 30 episodios y mapas reservados de 100) para medir la transferencia fuera de la distribución de entrenamiento.
- Benchmark de aprendizaje por refuerzo en entornos tipo Crafter: integrar los checkpoints como línea base en experimentos que comparen algoritmos de RL o arquitecturas de política sobre Craftax.
- Análisis de alineación estructura-tokenización: comparar las variantes grid-aware frente a las no grid-aware para cuantificar el efecto de forzar fronteras en celdas del mapa.
- Reproducción de experimentos de PPO: ejecutar los scripts del repositorio (`scripts/artifacts.py`, `scripts/reproduce.py`) para validar los resultados de la tabla de evaluación con las semillas originales.
- Docencia y formación en RL: utilizar el proyecto como ejemplo práctico de entrenamiento con PPO, evaluación con múltiples semillas y comparación de arquitecturas de política en un entorno de código abierto.

## Benchmarks y rendimiento

Resultados publicados en la model card (número de episodios con objetivo alcanzado):

| Checkpoint | Política | Validación / 200 | Test / 30 | Reservado / 100 |
|---|---|---:|---:|---:|
| gpt2-pre.pt | GPT-2 con BPE | 123 | 13 | 53 |
| hnet-pre.pt | H-Net | 95 | 14 | 51 |
| hybrid-pre.pt | H-Net con núcleo GPT-2 | 116 | 23 | 50 |
| gpt2-ppo.pt | GPT-2 tras PPO | 144 | 23 | 66 |
| hybrid-ppo.pt | Híbrido tras PPO | 148 | 21 | 72 |
| hybrid-ppo-ratio.pt | Híbrido tras PPO con ratio loss | 141 | 23 | 67 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,1 GB, por lo que los checkpoints individuales son pequeños y caben con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible; por el tamaño del repositorio, una GPU consumer (por ejemplo RTX 3060 o superior) es suficiente para cargar y evaluar las políticas.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño total de 0,1 GB.
- Opciones de despliegue: carga mediante PyTorch con el cargador de políticas personalizado del repositorio `AnastasiayA26/CL-AT-Craftax`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Craftax CL-AT (este) | Políticas RL para Craftax | no disponible | no disponible | Ver tabla de benchmarks | no disponible | Hugging Face + GitHub |
| Serie Qwen (control del proyecto) | Control separado | no disponible | no disponible | no disponible | no disponible | No incluida en los archivos publicados |
| Otras políticas para Craftax | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas externas de la misma categoría.

## Limitaciones y advertencias

- Los conjuntos de test (30 episodios) y reservado (100 episodios) son pequeños, y el entrenamiento usa una única semilla, lo que limita las conclusiones sobre generalización, según advierte la propia model card.
- Los archivos requieren un cargador de políticas personalizado del repositorio; la model card advierte explícitamente de cargar solo archivos de confianza.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución.
- El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingües más allá de la etiqueta "en" del repositorio.
- El rendimiento está ligado a un entorno y una configuración concretos (Craftax, PPO con 229.376 pasos); no se garantiza transferencia a otros entornos.
- No se documentan sesgos, riesgos de alucinación ni requisitos de contexto fuera del ámbito del entorno de RL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansic04/craftax-cl-at-policies
- Dataset asociado: https://huggingface.co/datasets/fansic04/craftax-cl-at
- Repositorio de código: https://github.com/AnastasiayA26/CL-AT-Craftax
- Logs y rutas del experimento: https://github.com/AnastasiayA26/CL-AT-Craftax/blob/main/ARTIFACTS.md
