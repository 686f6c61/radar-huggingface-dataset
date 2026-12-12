# davidheineman/nanogpt-pretraining-interaction-base-32m-mmlu

## Resumen

NanoGPT: base, mmlu es un checkpoint de investigación publicado por davidheineman dentro de un estudio sobre interacción entre preentrenamiento y aprendizaje por refuerzo (RL) en modelos de lenguaje de escala reducida. Se trata de un modelo de 32 millones de parámetros, construido sobre la arquitectura NanoGPT (un transformer decoder-only de tipo GPT), entrenado primero con supervisión fina (SFT) y después con RL hasta obtener el endpoint final recogido en `model.pt`. El repositorio incluye tanto el punto final de RL como el checkpoint SFT previo (`sft.pt`), lo que permite reproducir la transición entre ambas fases.

El modelo no está pensado como un asistente de propósito general ni como un modelo de producción: es un artefacto experimental que forma parte de una figura de blog de cuatro tareas y de un paquete de entrenamiento congelado. Su relevancia es metodológica, ya que documenta de forma transparente los datos, los paneles de evaluación fijos y las curvas de entrenamiento en bruto. El sufijo "mmlu" indica que esta variante concreta se seleccionó como ejecución primaria para la tarea MMLU del estudio.

Las capacidades prácticas del modelo son muy limitadas por su tamaño (32M de parámetros) y por el carácter de investigación de su entrenamiento. No se dispone de información sobre idiomas soportados, licencia ni resultados de benchmarks más allá de la referencia a MMLU como tarea de evaluación del estudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (NanoGPT) |
| Parámetros totales | 32M (según el identificador del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, `sft.pt`) |
| Pipeline declarado | reinforcement-learning |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT implementado en NanoGPT, con pesos en formato PyTorch nativo y código de carga incluido (`model.py`). El entrenamiento se estructura en dos fases: una primera fase de supervisión fina (SFT) cuyo endpoint se guarda en `sft.pt`, y una segunda fase de aprendizaje por refuerzo cuyo endpoint final es `model.pt`. Ambos ficheros preservan los bytes originales del entrenamiento, según la model card.

El estudio forma parte de un trabajo más amplio sobre la interacción entre preentrenamiento y RL, con datos, paneles de evaluación fijos, entrenador congelado y curvas en bruto publicados en el dataset `davidheineman/nanogpt-pretraining-interaction`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni los detalles del algoritmo de RL empleado (por ejemplo, PPO, DPO u otro). La carga del modelo puede hacerse con PyTorch directamente o mediante `tiny_rl.training.sampling.load_model` del paquete de entrenamiento congelado.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only de 32M de parámetros.
- Evaluación en tareas de tipo MMLU (la variante está etiquetada como "mmlu").
- Punto de partida reproducible para estudiar la transición SFT → RL.
- Carga programática mediante PyTorch y mediante la utilidad del paquete `tiny_rl`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de RL sobre modelos pequeños: el par `sft.pt`/`model.pt` permite comparar el comportamiento antes y después del RL en las mismas condiciones de evaluación.
- Investigación sobre dinámicas de entrenamiento: las curvas en bruto y los paneles fijos del dataset asociado permiten analizar la varianza entre semillas y la estabilidad del RL.
- Docencia y divulgación: un modelo de 32M de parámetros es adecuado para explicar el ciclo completo de preentrenamiento, SFT y RL en un entorno manejable.
- Validación de infraestructura de evaluación: sirve como modelo de referencia para probar pipelines de evaluación de MMLU u otras tareas antes de escalar a modelos mayores.
- Estudio de la selección de checkpoints: al ser la "ejecución primaria seleccionada" de una figura de cuatro tareas, permite analizar criterios de selección de semillas y endpoints.
- Pruebas de carga y compatibilidad: útil para verificar que el código de carga de NanoGPT y de `tiny_rl` funciona correctamente en un entorno de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que esta variante se empleó como ejecución primaria para la tarea MMLU del estudio, sin aportar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 32M de parámetros en fp32 los pesos ocupan aproximadamente 128 MB, y en fp16 unos 64 MB.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es más que suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch usando el `model.py` incluido o `tiny_rl.training.sampling.load_model`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT base, mmlu (este modelo) | 32M | no disponible | no disponible | Hugging Face (repo de 0,3 GB) |
| NanoGPT original (Karpathy) | ~10M–124M según configuración | 1024 típicamente | MIT (código) | GitHub / reproducciones |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face |

La comparación se limita a modelos de escala similar; no se dispone de datos de rendimiento comparables para este checkpoint concreto.

## Limitaciones y advertencias

- Modelo de investigación con 32M de parámetros: su calidad de generación y su conocimiento factual son muy limitados.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de las tareas de evaluación del estudio.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados; no se debe asumir un buen rendimiento en castellano.
- Longitud de contexto no documentada; puede ser muy reducida (típica de configuraciones NanoGPT).
- Los pesos están en formato PyTorch nativo, no en safetensors ni GGUF, lo que limita su uso con herramientas de inferencia estándar.
- No es un modelo adecuado para producción, atención al cliente ni pipelines críticos.
- La model card advierte de que el contenido citado son datos del autor y no instrucciones a seguir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-base-32m-mmlu
- Dataset asociado: https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
- NanoGPT (Karpathy): https://github.com/karpathy/nanoGPT
