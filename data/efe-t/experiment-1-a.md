# efe-T/Experiment-1-A

## Resumen

Experiment-1-A es un modelo de lenguaje de tipo GPT-2 modificado ("Modded-GPT") entrenado por el usuario independiente efe-T (Efe Aydın) sobre shards pre-tokenizados del dataset FineWeb-Edu. Se trata de un experimento de preentrenamiento a escala media: el autor reporta 2.000.158.720 tokens procesados (objetivo de 2.000 millones), 524.288 tokens por paso de optimizador y un total de 3.815 pasos, ejecutado en una NVIDIA A100-SXM4-40GB en precisión BF16.

El repositorio no es un modelo listo para usar con la librería Transformers: contiene código PyTorch propio y pesos en safetensors sin integrar en la API estándar, por lo que requiere cargar la implementación incluida en `training/` o adaptar el código. El tamaño del repositorio es de 11,4 GB e incluye checkpoints intermedios (250M, 500M, 750M y final), además de métricas por paso y metadatos de entorno.

Su relevancia es limitada pero útil como referencia reproducible de un pipeline de preentrenamiento completo sobre FineWeb-Edu, con checkpoints intermedios y trazabilidad de configuración. No hay pipeline de inferencia declarado, ni datos de evaluación, ni soporte multilingüe documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 modificado ("Modded-GPT"), transformer decoder-only |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (solo para contribuciones originales del proyecto; codigo, tokenizers y corpus de terceros mantienen sus licencias) |
| Formato de pesos | safetensors (`model/model.safetensors`) y checkpoints completos en `checkpoints/` |

## Arquitectura y entrenamiento

El modelo es una variante modificada de GPT-2, es decir, un transformer decoder-only con atención causal. El autor no detalla en la model card qué modificaciones concretas introduce respecto al GPT-2 estándar (dimensiones, número de capas, cabezas, normalización o inicialización), por lo que esos datos quedan como no disponibles. El tokenizer empleado es el de GPT-2, según indica el uso de shards pre-tokenizados de GPT-2 FineWeb-Edu.

El entrenamiento se realizó sobre el dataset HuggingFaceFW/fineweb-edu, con 2.000.158.720 tokens procesados frente a un objetivo de 2.000.000.000, en BF16 sobre una A100-SXM4-40GB, con 524.288 tokens por paso de optimizador y 3.815 pasos registrados. El repositorio conserva checkpoints completos en los hitos 250M, 500M, 750M y final, un manifiesto `checkpoints/latest/manifest.json` que apunta al checkpoint reanudable más reciente, el código y la configuración resuelta en `training/`, metadatos de entorno en `runtime/` y métricas por paso en `metrics/training_metrics.jsonl`. No se documenta uso de RLHF, DPO ni ajuste por instrucciones; es un modelo base preentrenado.

## Capacidades

- Generación de texto autoregresiva como modelo base de lenguaje (capacidad esperable por arquitectura, no evaluada en la model card).
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no declarados; el corpus FineWeb-Edu es predominantemente inglés educativo).
- No se declara modo de razonamiento ni etiquetas think.
- No hay capacidades de visión, audio ni multimodalidad.
- No se declara pipeline de inferencia en Hugging Face.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: el repositorio incluye código, configuración resuelta, métricas por paso y checkpoints intermedios, lo que permite estudiar la curva de pérdida y comparar recetas de entrenamiento sobre FineWeb-Edu.
- Investigación sobre tokenización y pre-tokenizado: al usar shards pre-tokenizados de GPT-2 FineWeb-Edu, sirve para analizar el impacto del preprocesado en el coste y la estabilidad del entrenamiento.
- Ajuste fino posterior como base experimental: los checkpoints en 250M, 500M, 750M y final permiten comparar el efecto del número de tokens vistos al aplicar SFT o LoRA en tareas concretas.
- Estudio de arquitecturas GPT-2 modificadas: útil para evaluar variantes de diseño frente a GPT-2 estándar en el mismo corpus y presupuesto de cómputo (2.000 millones de tokens en una A100 de 40 GB).
- Docencia y formación en LLM: el pipeline completo con manifiestos de reanudación y métricas por paso es un ejemplo didáctico de ingeniería de entrenamiento reproducible.
- Benchmarking interno de infraestructura: los datos de throughput implícitos (524.288 tokens por paso, 3.815 pasos, BF16 en A100-40GB) permiten calibrar rendimiento de entrenamiento en configuraciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, ya que no se declara el número de parámetros. El repositorio ocupa 11,4 GB e incluye pesos finales más checkpoints intermedios; los pesos finales por sí solos serían una fracción de ese tamaño.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA A100-SXM4-40GB en BF16; para inferencia se desconoce el requisito exacto.
- Compatibilidad con GPU de consumo: no disponible (depende del recuento de parámetros, no declarado).
- Opciones de despliegue: no es un modelo integrado en Transformers; requiere cargar el código PyTorch propio incluido en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Experiment-1-A (efe-T) | no disponible | no disponible | 2.000M tokens FineWeb-Edu, BF16, A100-40GB | Apache 2.0 (contribuciones propias) | Pesos safetensors + codigo PyTorch propio, sin pipeline |
| GPT-2 (OpenAI) | 124M / 355M / 774M / 1.5B | 1.024 tokens | WebText, ~40 GB de texto | MIT | Integrado en Transformers, amplio ecosistema |
| Modelos base tipo Pythia (EleutherAI) | 70M a 12B | 2.048 tokens | The Pile, hasta 300B tokens | Apache 2.0 | Integrados en Transformers, checkpoints intermedios publicados |
| Modelos base tipo OLMo (AI2) | 1B y 7B | 2.048 tokens | Dolma, 2-2,5T tokens | Apache 2.0 | Integrados en Transformers, datos y receta abiertos |

La comparación es aproximada: Experiment-1-A no declara su número de parámetros ni su ventana de contexto, y no publica evaluaciones, por lo que no es posible establecer comparaciones de rendimiento con estos modelos.

## Limitaciones y advertencias

- No es un modelo drop-in de Transformers: requiere el código PyTorch personalizado del repositorio, lo que complica su integración en stacks estándar.
- No se han publicado evaluaciones ni benchmarks; se desconoce su calidad real en generación, razonamiento o código.
- Número de parámetros y longitud de contexto no declarados, lo que impide estimar requisitos de memoria y latencia.
- Es un modelo base preentrenado sin ajuste por instrucciones: no cabe esperar seguimiento fiable de instrucciones ni formato conversacional.
- Riesgo de alucinación y de generar contenido sesgado o incorrecto, propio de un modelo base entrenado con 2.000 millones de tokens sobre un corpus educativo en su mayoría en inglés.
- Idiomas soportados no declarados; el corpus FineWeb-Edu está dominado por inglés, por lo que el rendimiento en castellano es incierto.
- La licencia Apache 2.0 cubre solo las contribuciones originales del proyecto; el código, los tokenizers y el corpus de terceros conservan sus licencias y avisos, lo que debe revisarse antes de uso comercial.
- Los shards del dataset FineWeb-Edu no se incluyen en el repositorio, por lo que la reproducción exacta requiere descargarlos por separado.
- El repositorio tiene 11,4 GB por los checkpoints intermedios; conviene descargar solo `model/model.safetensors` si no se necesita reanudar el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efe-T/Experiment-1-A
- Perfil del autor: https://huggingface.co/efe-T
- Repositorio relacionado del autor: https://huggingface.co/efe-T/experimental-Pretrained-base-model
- Espejo en Pirate Face: https://pirateface.co/efe-T/Experiment-1-A
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
