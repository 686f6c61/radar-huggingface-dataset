# davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-python

## Resumen

NanoGPT code-heavy, mbpp_docstring es un checkpoint de investigación publicado por davidheineman dentro de un estudio sobre interacción entre preentrenamiento y ajuste por refuerzo (RL) en modelos pequeños. Se trata de una variante de NanoGPT de aproximadamente 32 millones de parámetros, entrenada con un corpus con alta proporción de código y afinada sobre la tarea mbpp_docstring (generación de docstrings a partir de código Python). El artefacto principal, `model.pt`, es el punto final del entrenamiento por RL, mientras que `sft.pt` corresponde al endpoint de SFT previo.

El modelo no está pensado como un asistente de propósito general ni como un modelo de producción: es una pieza reproducible de un experimento académico. Su interés radica en que permite inspeccionar, byte a byte, el efecto del RL sobre un modelo base pequeño y comparar curvas de entrenamiento con paneles de evaluación fijos. La model card remite a un dataset hermano (`davidheineman/nanogpt-pretraining-interaction`) que contiene los datos, el entrenador congelado y las curvas crudas.

La información publicada es muy escasa: no se declaran licencia, idiomas soportados, longitud de contexto ni resultados de benchmarks. Todo lo que sigue se limita a lo que la model card y los metadatos de Hugging Face permiten afirmar; cualquier dato ausente se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo NanoGPT (según nombre del modelo y tag `nanogpt`) |
| Parametros totales | ~32M (según el identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, `sft.pt`), cargables con `model.py` incluido |
| Pipeline declarado | reinforcement-learning |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia NanoGPT, con alrededor de 32 millones de parámetros según el identificador del repositorio. El entrenamiento se organiza en dos fases: una fase de SFT cuyo endpoint se guarda como `sft.pt`, seguida de una fase de RL cuyo endpoint final es `model.pt`. Ambos ficheros conservan los bytes originales del entrenamiento, lo que sugiere que el autor prioriza la reproducibilidad exacta sobre la portabilidad del formato.

El preentrenamiento se realizó sobre un corpus «code-heavy», es decir, con una proporción elevada de código fuente, y el ajuste se orienta a la tarea mbpp_docstring, que consiste en generar el docstring de una función Python dada su implementación. La model card menciona que este run es el «primary-seed» seleccionado para una figura de blog con cuatro tareas, pero no detalla el número de tokens, la composición exacta del dataset, ni si se emplearon RLHF, DPO u otra variante de RL. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only de 32M de parámetros.
- Generación de docstrings para funciones Python, que es la tarea objetivo del ajuste (mbpp_docstring).
- Manejo de código Python a nivel de función, derivado del corpus code-heavy de preentrenamiento.
- Punto de comparación SFT frente a RL: el par `sft.pt` / `model.pt` permite evaluar el delta introducido por el RL.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de RL sobre modelos pequeños: cargar `model.pt` y `sft.pt` con `model.py` o con `tiny_rl.training.sampling.load_model` para replicar las curvas del blog y verificar el efecto del RL sobre el checkpoint SFT.
- Estudio de la interacción entre preentrenamiento code-heavy y ajuste por refuerzo: comparar el comportamiento en mbpp_docstring de este run con otros runs del mismo dataset para aislar la contribución de la composición del preentrenamiento.
- Generación automática de docstrings en entornos controlados: dado que la tarea de ajuste es exactamente esa, puede emplearse como baseline de 32M en experimentos de documentación de código, siempre con revisión humana.
- Enseñanza y divulgación: el tamaño reducido (0,3 GB de repositorio) permite ejecutar el modelo en portátiles y mostrar en clase cómo se comporta un transformer pequeño antes y después del RL.
- Investigación sobre alineación en modelos pequeños: analizar si las técnicas de RL que funcionan a 32M escalan o no, usando los endpoints congelados como referencia reproducible.
- Auditoría de artefactos de investigación: al conservarse los bytes originales del entrenamiento, el checkpoint sirve para verificar afirmaciones de papers o blogs sobre ganancias de RL en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 32M de parámetros (unos 128 MB de pesos), más el overhead del runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también es viable en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: el autor indica PyTorch con el `model.py` incluido o `tiny_rl.training.sampling.load_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse GGUF no hay ruta directa a llama.cpp sin conversión manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT code-heavy mbpp_docstring (este) | ~32M | no disponible | Preentrenamiento code-heavy + SFT + RL sobre mbpp_docstring | no disponible | Hugging Face (0 descargas) |
| GPT-2 small | 124M | 1024 | Preentrenamiento generalista | MIT | Ampliamente disponible |
| Modelos NanoGPT estándar (p. ej. shakespeare) | ~10-124M | 256-1024 | Preentrenamiento educativo | MIT (habitual) | Ampliamente disponibles |
| CodeGen-350M | 350M | 2048 | Preentrenamiento de código | Apache 2.0 (habitual) | Ampliamente disponible |

La comparación es aproximada: no hay benchmarks publicados de este checkpoint que permitan contrastar calidad frente a las alternativas. Su ventaja diferencial no es el rendimiento, sino la trazabilidad completa del pipeline SFT y RL.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en mbpp_docstring ni en ninguna otra tarea.
- Licencia no declarada: no puede asumirse uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas no declarados: no hay garantía de comportamiento en castellano ni en ningún idioma distinto del inglés técnico del código.
- Longitud de contexto desconocida: limita su uso en funciones o ficheros largos y en conversaciones multi-turno.
- Riesgo alto de alucinación y de código sintácticamente inválido, esperable en un modelo de 32M sin ajuste de instrucciones.
- Sin soporte documentado de tool calling, agentes ni formato de chat; no es un modelo conversacional.
- Artefacto de investigación con 0 descargas y 0 likes: no hay comunidad que haya validado su comportamiento.
- Los pesos se distribuyen como `model.pt` en formato PyTorch, no como safetensors, lo que requiere `torch.load` y las precauciones de seguridad asociadas.
- No debe usarse en producción sin una evaluación propia y sin una revisión humana de las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-python
- Dataset asociado (datos, paneles de evaluación, entrenador congelado y curvas): https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
- Repositorio NanoGPT original (referencia de arquitectura): https://github.com/karpathy/nanoGPT
- Paper de referencia de NanoGPT: https://arxiv.org/abs/2305.16264
