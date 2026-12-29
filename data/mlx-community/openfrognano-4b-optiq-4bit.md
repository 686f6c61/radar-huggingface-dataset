# mlx-community/OpenFrogNano-4B-OptiQ-4bit

## Resumen

OpenFrogNano-4B-OptiQ-4bit es una cuantización de precisión mixta en formato MLX del modelo Tiiny/OpenFrogNano-4B, un agente de programación de 4B de parámetros entrenado mediante refuerzo multi-ronda sobre tareas de ingeniería de software a partir de Qwen3.5-4B. Lo publica la comunidad mlx-community y está pensado para ejecutarse localmente en Apple Silicon mediante la librería mlx y el toolkit mlx-optiq, sin necesidad de PyTorch ni de servicios en la nube.

El modelo combina capacidades de agente de código, razonamiento multi-paso, tool calling en el formato nativo de Qwen3.5 y entrada multimodal de imagen y texto gracias a una torre de visión incluida. La cuantización OptiQ asigna el ancho de bit por capa: 173 capas a 4 bits y 76 capas a 8 bits, ocupando 3,9 GB en disco con el modelo de visión en bf16.

Es relevante ahora porque permite desplegar un agente de programación multimodal en portátiles y equipos Mac con memoria unificada, con un punto de entrada compatible con OpenAI y Anthropic vía `optiq serve`, y con licencia Apache 2.0 que autoriza uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (arquitectura qwen3_5) con torre de visión |
| Parametros totales | 4B (según identificador del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta OptiQ: 173 capas en 4 bits y 76 capas en 8 bits; torre de visión en bf16; KV cache en precisión mixta (`kv_config.json`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `optiq_vision.safetensors` para visión |
| Tamano en disco | 3,9 GB |
| Libreria | mlx (requiere mlx-optiq) |
| Pipeline | image-text-to-text |
| Modelo base | Tiiny/OpenFrogNano-4B (a su vez derivado de Qwen/Qwen3.5-4B) |

## Arquitectura y entrenamiento

El modelo original Tiiny/OpenFrogNano-4B es un agente de programación de 4B de parámetros derivado de Qwen3.5-4B, entrenado con aprendizaje por refuerzo multi-ronda sobre tareas de ingeniería de software. La arquitectura subyacente es la de Qwen3.5, que incluye decodificación multimodal imagen-texto mediante una torre de visión separada.

Esta versión concreta no reentrena pesos: aplica la cuantización OptiQ de precisión mixta, asignando el ancho de bits por capa. La asignación de bits se reutilizó de Qwen3.5-4B-OptiQ-4bit (misma arquitectura y tamaño de capas) y no se volvió a medir sobre este modelo. El reparto resultante es de 173 capas a 4 bits y 76 a 8 bits. La torre de visión se mantiene en bf16 en `optiq_vision.safetensors`, y la caché KV lleva su propia configuración de precisión mixta para `optiq serve`. El sufijo "4bit" designa la familia de cuantización, no un promedio, del mismo modo que llama.cpp nombra sus cuantizaciones mixtas.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de programación.
- Generación, edición y revisión de código, incluyendo resolución de problemas de software.
- Uso de herramientas (tool calling) en el formato nativo de Qwen3.5, con temperatura recomendada de 0,6.
- Comportamiento como agente: planificación y ejecución de tareas de ingeniería en varios pasos.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con torre de visión en bf16.
- Conversación multi-turno con plantilla de chat (`apply_chat_template`).
- Endpoint compatible con las APIs de OpenAI y Anthropic mediante `optiq serve`.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en macOS: cargar el modelo con `mlx_lm` y generar funciones o parches sin salir del portátil Apple Silicon, aprovechando que ocupa 3,9 GB en disco.
- Agente de resolución de issues en repositorios pequeños: usar el modo agente y el tool calling nativo para inspeccionar archivos, ejecutar comandos y proponer cambios en varios pasos.
- Automatización de revisión de código en CI local: desplegar con `optiq serve` un endpoint compatible con OpenAI para invocar al modelo desde scripts de pre-commit o pipelines de integración.
- Explicación de capturas de pantalla y diagramas: la torre de visión permite entrada de imagen en texto, útil para interpretar diagramas de arquitectura o mensajes de error en pantalla.
- Prototipado de aplicaciones con API de Anthropic: `optiq serve` expone un endpoint compatible con Anthropic, lo que permite sustituir llamadas a la nube por inferencia local en demos y entornos offline.
- Tutor de programación con seguimiento conversacional: gestionar sesiones multi-turno mediante la plantilla de chat de Qwen3.5 con temperatura 0,6 para obtener explicaciones consistentes.
- Generación de tests unitarios a partir de código o de una función descrita en lenguaje natural, con apoyo en tool calling para validar el resultado en ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este modelo en la información disponible. El modelo no fue evaluado; la model card incluye las métricas de la familia, medidas sobre Qwen3.5-4B-OptiQ-4bit (la cuantización de la que se reutilizó la asignación de bits):

| Metrica (Qwen3.5-4B-OptiQ-4bit) | Resultado |
|---|---:|
| MMLU (5-shot, 1000 muestras) | 69,9% |
| GSM8K (1000 muestras, 3-shot CoT) | 80,5% |
| IFEval (conjunto completo, estricto) | 69,1% |
| BFCL-V3 simple (200 llamadas) | 90,0% |
| HumanEval (164 problemas, pass@1) | 78,0% |
| HashHop (recuperación en contexto largo) | 25,0% |
| Capability Score (media de 6) | 68,76 |

Estos valores corresponden a Qwen3.5-4B-OptiQ-4bit y no a OpenFrogNano-4B; para resultados propios del fine-tune, la model card remite a la ficha del modelo base Tiiny/OpenFrogNano-4B.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 3,9 GB en disco; la inferencia requiere memoria adicional para el contexto y la caché KV (con configuración de precisión mixta para `optiq serve`). La model card advierte de que el alcance del recuento de parámetros no está verificado y no deben inferirse pesos ni VRAM a partir de él.
- Hardware objetivo: Apple Silicon (tags apple-silicon, librería mlx); no está pensado para GPUs NVIDIA.
- Modelo consumer: sí, cabe en equipos Mac con al menos 8 GB de memoria unificada, aunque el margen dependerá del contexto y de la caché KV; no hay datos publicados de latencia ni de throughput.
- Opciones de despliegue: `mlx_lm` con la librería `optiq` (registra la arquitectura y los archivos auxiliares) o `optiq serve --model mlx-community/OpenFrogNano-4B-OptiQ-4bit` para un endpoint compatible con OpenAI y Anthropic. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y cuantizacion | Licencia | Notas |
|---|---|---|---|---|
| OpenFrogNano-4B-OptiQ-4bit | 4B (sin verificar) | MLX safetensors, precisión mixta 4/8 bits, 3,9 GB | Apache 2.0 | Agente de código multimodal para Apple Silicon |
| Qwen3.5-4B-OptiQ-4bit | 4B | MLX safetensors, precisión mixta 4/8 bits | Apache 2.0 | Base arquitectónica; de aquí se reutilizó la asignación de bits; métricas de familia publicadas |
| Tiiny/OpenFrogNano-4B | 4B | No disponible | No disponible | Modelo fuente sin cuantizar; fue entrenado con RL sobre tareas de SWE |

No se dispone de datos de contexto, rendimiento propio ni licencia del modelo fuente en la información proporcionada, por lo que la comparativa de rendimiento entre las tres variantes no está disponible.

## Limitaciones y advertencias

- El modelo no ha sido evaluado individualmente: los únicos benchmarks disponibles son los de Qwen3.5-4B-OptiQ-4bit y no reflejan el efecto del entrenamiento por refuerzo en tareas de ingeniería de software.
- La asignación de bits por capa se reutilizó de otro modelo con la misma arquitectura y no se volvió a medir; podría no ser óptima para los pesos fine-tuneados de este modelo.
- La recuperación en contexto largo medida en la familia es baja (HashHop, 25,0%), un riesgo relevante para agentes que dependen de recuperar información en ventanas extensas.
- Riesgo de alucinación no cuantificado: no se han publicado datos propios de fiabilidad, sesgos ni idiomas soportados.
- Dependencia de la librería mlx-optiq: requiere Python, Apple Silicon y las dependencias de MLX; la integración con otros servidores de inferencia no está documentada.
- Orientado a un modelo de 4B: no es apropiado para tareas que exijan razonamiento de frontera; la puntuación media de familia es 68,76.
- Licencia Apache 2.0: permite uso comercial, pero la procedencia y el entrenamiento del modelo fuente Tiiny/OpenFrogNano-4B no detallan composición de dataset; conviene revisar esa ficha antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/OpenFrogNano-4B-OptiQ-4bit
- Modelo base (fuente sin cuantizar): https://huggingface.co/Tiiny/OpenFrogNano-4B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización de referencia de la familia: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Proyecto y toolkit mlx-optiq: https://mlx-optiq.com
- Todos los quants OptiQ: https://mlx-optiq.com/models
- Documentación de mlx-optiq: https://mlx-optiq.com/docs/
