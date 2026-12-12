# davidheineman/nanogpt-pretraining-interaction-chat-heavy-32m-mmlu

## Resumen

NanoGPT chat-heavy mmlu es un checkpoint de investigación publicado por davidheineman dentro de un estudio sobre interacción entre preentrenamiento y ajuste por refuerzo (RL) en modelos de lenguaje de escala reducida. Se trata de un punto final de RL obtenido tras una fase previa de SFT, entrenado sobre una arquitectura tipo NanoGPT (transformer decoder-only) con aproximadamente 32 millones de parámetros, según indica el identificador del repositorio. No es un modelo de propósito general, sino un artefacto experimental reproducible pensado para analizar curvas de entrenamiento y paneles de evaluación fijos.

El modelo forma parte de una figura de blog de cuatro tareas, donde este run corresponde a la variante "chat-heavy" evaluada en MMLU con la semilla primaria seleccionada. El repositorio incluye dos ficheros de pesos: `model.pt`, que es el punto final de RL, y `sft.pt`, que es el punto final de SFT previo; ambos preservan los bytes originales del entrenamiento. El paquete de datos, evaluaciones congeladas, entrenador congelado y curvas crudas se alojan en el dataset asociado `davidheineman/nanogpt-pretraining-interaction`.

Su relevancia es metodológica más que de producto: permite reproducir experimentos de RL sobre modelos pequeños, inspeccionar el efecto del preentrenamiento en el resultado del RL y comparar puntos de control intermedios. No debe confundirse con un modelo listo para producción: el tamaño del repositorio (0,3 GB) y el número de descargas (0) reflejan su carácter de artefacto de investigación recién publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo NanoGPT (según tags y nombre del repo) |
| Parametros totales | ~32M (según identificador del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, `sft.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo NanoGPT, implementado en PyTorch y cargable mediante el `model.py` incluido en el repositorio o mediante `tiny_rl.training.sampling.load_model` del paquete de entrenamiento congelado. El checkpoint contiene las claves `config` y `model`, lo que permite reconstruir la configuración exacta del modelo sin depender de documentación externa.

El entrenamiento consta de dos fases: una fase de SFT (cuyo punto final es `sft.pt`) y una fase posterior de ajuste por refuerzo (cuyo punto final es `model.pt`). La model card no especifica el número de tokens de preentrenamiento, la composición del dataset, ni los detalles del algoritmo de RL (por ejemplo, PPO, DPO u otra variante). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El valor del artefacto reside en la trazabilidad: los bytes originales se conservan y las curvas crudas están disponibles en el dataset asociado.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el tamaño de ~32M parámetros.
- Evaluación en MMLU como tarea de referencia del run (según el nombre del repositorio).
- Punto de comparación SFT frente a RL: permite analizar el efecto del ajuste por refuerzo sobre el comportamiento del modelo.
- Reproducibilidad experimental: carga directa en PyTorch con el código incluido.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.

## Casos de uso

- Reproducción de experimentos de RL: cargar `sft.pt` y `model.pt` para comparar el comportamiento antes y después del ajuste por refuerzo en las mismas evaluaciones congeladas.
- Investigación sobre preentrenamiento e interacción: usar el run "chat-heavy" como punto de datos en estudios sobre cómo la composición del preentrenamiento afecta al resultado del RL.
- Docencia y divulgación: modelo de 32M parámetros adecuado para explicar pipelines de SFT y RL en un blog o curso sin requerir hardware especializado.
- Validación de infraestructura de entrenamiento: servir como caso de prueba del paquete `tiny_rl.training` y de los scripts de carga de modelos.
- Análisis de curvas de entrenamiento: cruzar los checkpoints con las curvas crudas del dataset para estudiar dinámicas de aprendizaje.
- Pruebas de pipelines de evaluación: usar los paneles fijos de MMLU para verificar que un harness de evaluación reproduce los resultados publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona MMLU como tarea del run y remite a las curvas crudas del dataset asociado, pero no incluye cifras numéricas en el repositorio del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para ~32M parámetros (aproximadamente 128 MB de pesos); no confirmado en la documentación.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: PyTorch nativo mediante el `model.py` incluido o `tiny_rl.training.sampling.load_model`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT chat-heavy mmlu (este) | ~32M | no disponible | Checkpoint de investigación SFT + RL | no disponible | Hugging Face |
| GPT-2 small | 124M | 1024 | LM preentrenado generalista | MIT (según publicación original) | Amplia |
| NanoGPT original (Karpathy) | ~10M-124M configurable | configurable | Reproducción de preentrenamiento | MIT (repo de referencia) | GitHub |

La comparación es orientativa: este checkpoint no busca competir en rendimiento generalista, sino servir como artefacto reproducible de un estudio concreto. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Modelo de investigación de ~32M parámetros: su calidad de generación será muy inferior a la de modelos de escala producción.
- No se especifica licencia: no hay autorización explícita para uso comercial; debe contactarse con el autor antes de cualquier uso fuera de investigación.
- No se documentan idiomas soportados ni sesgos conocidos; se desconoce el comportamiento fuera del dominio de entrenamiento.
- Riesgo de alucinación elevado por el tamaño reducido y la naturaleza experimental del entrenamiento.
- Longitud de contexto no documentada: no debe asumirse una ventana amplia.
- No hay soporte documentado de tool calling ni de despliegue en servidores de inferencia estándar.
- El checkpoint preserva bytes originales del entrenamiento; cambios en el código de carga pueden alterar la reproducibilidad.
- Sin descargas ni likes en el momento de la ficha: no existe validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-chat-heavy-32m-mmlu
- Dataset asociado (datos, evaluaciones congeladas, entrenador y curvas): https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
