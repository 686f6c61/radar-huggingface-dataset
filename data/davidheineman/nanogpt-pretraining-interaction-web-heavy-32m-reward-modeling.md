# davidheineman/nanogpt-pretraining-interaction-web-heavy-32m-reward-modeling

## Resumen

NanoGPT: web-heavy, reward_modeling es un checkpoint de investigación publicado por davidheineman dentro de un experimento sobre interacción entre preentrenamiento y aprendizaje por refuerzo. Se trata de un modelo de tipo NanoGPT (implementación minimalista de un transformer decoder-only en PyTorch) de aproximadamente 32 millones de parámetros, afinado mediante SFT y posteriormente RL para una tarea de modelado de recompensa (reward modeling). El repositorio incluye dos puntos de control: `sft.pt`, que corresponde al endpoint del ajuste supervisado previo, y `model.pt`, que es el endpoint final tras el entrenamiento con refuerzo.

El modelo no está pensado como un asistente de propósito general ni como un producto listo para producción, sino como un artefacto reproducible de un estudio académico sobre cómo el tipo de datos de preentrenamiento (en este caso, una mezcla con peso elevado de contenido web) condiciona el comportamiento posterior durante el RL. Forma parte de una familia de ejecuciones comparables (variantes de mezcla de datos y de tarea) cuyas curvas y paneles de evaluación fijos se alojan en el dataset asociado `davidheineman/nanogpt-pretraining-interaction`.

Su relevancia es metodológica: ofrece pesos originales byte a byte, un entrenador congelado y un script `model.py` para cargar el checkpoint, lo que permite reproducir exactamente el punto final del entrenamiento y analizar la dinámica de recompensa. No se han publicado especificaciones formales de contexto, tokenizador ni licencia en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo NanoGPT (PyTorch) |
| Parametros totales | ~32 millones (según el identificador del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, `sft.pt`), cargables con `model.py` o `tiny_rl.training.sampling.load_model` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia NanoGPT, la implementación de referencia minimalista de GPT-2 en PyTorch. Con unos 32 millones de parámetros, se sitúa muy por debajo de los modelos de lenguaje convencionales y está diseñado para ejecutarse y entrenarse en hardware modesto. El checkpoint contiene las claves `config` y `model`, de modo que la configuración exacta (número de capas, dimensión oculta, cabezas de atención, vocabulario) se recupera al cargar el archivo con el `model.py` incluido.

El entrenamiento consta de dos fases documentadas: un ajuste supervisado (SFT) cuyo endpoint se guarda en `sft.pt`, seguido de un entrenamiento con aprendizaje por refuerzo orientado a modelado de recompensa, cuyo endpoint final es `model.pt`. La model card indica que se trata de la ejecución principal seleccionada («primary-seed run») empleada en la figura de cuatro tareas de un blog, y que ambos archivos preservan los bytes originales del entrenamiento. La variante «web-heavy» hace referencia a la composición de la mezcla de datos de preentrenamiento, con mayor peso de contenido web. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como DPO o RLHF con modelo de recompensa separado.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only de 32 millones de parámetros.
- Modelado de recompensa: el checkpoint final está entrenado para puntuar o evaluar respuestas dentro del pipeline de RL del experimento.
- Ajuste supervisado previo disponible como punto de partida reproducible (`sft.pt`).
- Carga directa en PyTorch mediante el `model.py` incluido o la función `tiny_rl.training.sampling.load_model` del paquete de entrenamiento congelado.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Reproducción de experimentos de RL: cargar `model.pt` y `sft.pt` para replicar exactamente la curva de recompensa y el punto final del estudio sobre interacción preentrenamiento-RL.
- Investigación sobre mezclas de datos: comparar esta ejecución «web-heavy» con otras variantes del dataset `nanogpt-pretraining-interaction` para medir el efecto de la composición del preentrenamiento en el comportamiento tras RL.
- Análisis de dinámica de recompensa: usar el modelo como reward model de referencia en experimentos a pequeña escala donde el coste computacional debe ser mínimo.
- Docencia y formación: servir de ejemplo ejecutable de un pipeline SFT + RL completo en PyTorch, con pesos y entrenador congelados para prácticas reproducibles.
- Pruebas de infraestructura de entrenamiento: validar frameworks, scripts de carga y pipelines de evaluación con un checkpoint pequeño (0,3 GB) antes de escalar a modelos mayores.
- Estudios de alineación a pequeña escala: examinar cómo un modelo de 32 millones de parámetros internaliza señales de recompensa y qué artefactos genera, como caso base controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para un modelo de ~32 millones de parámetros (los pesos ocupan del orden de 128 MB en fp32); el repositorio completo pesa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Cabe en RTX 3060, RTX 4090, e incluso en CPU para inferencia.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1-2 GB de VRAM; también en entornos sin GPU.
- Opciones de despliegue: carga nativa en PyTorch con el `model.py` incluido o `tiny_rl.training.sampling.load_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en formato GGUF ni safetensors, estas herramientas requerirían conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT web-heavy 32M (este) | ~32 M | no disponible | Reward modeling tras SFT+RL | no disponible | Hugging Face (0 descargas) |
| NanoGPT original (Karpathy) | ~10-124 M según configuración | 1024 típicamente | Modelado de lenguaje | MIT (repo de referencia) | GitHub / reproducible desde cero |
| Otras ejecuciones del dataset `nanogpt-pretraining-interaction` | ~32 M | no disponible | Variantes de mezcla de datos y tarea | no disponible | Hugging Face (dataset asociado) |

La comparación con modelos de producción no es pertinente: se trata de un artefacto de investigación de escala muy reducida, sin benchmarks publicados ni licencia declarada, cuyo valor está en la reproducibilidad del experimento y no en el rendimiento absoluto.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican condiciones de uso comercial ni de redistribución; debe contactarse con el autor antes de cualquier uso fuera de investigación.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas estándar (MMLU, HumanEval, GSM8K) que permita evaluar su rendimiento.
- Escala muy reducida (~32 M de parámetros): la capacidad de razonamiento, conocimiento factual y coherencia de texto es limitada por diseño; no es adecuado como asistente de propósito general.
- Riesgo elevado de alucinación y de generación incoherente en contextos largos o dominios especializados, propio de modelos de este tamaño.
- Idiomas y tokenizador no documentados: no puede asumirse un soporte multilingüe ni un comportamiento fiable fuera del dominio de entrenamiento.
- Longitud de contexto no especificada: debe consultarse la clave `config` del checkpoint para conocerla antes de usarlo.
- Pesos en formato PyTorch (`model.pt`): no hay conversión a safetensors ni GGUF, lo que limita la integración directa con herramientas de despliegue estándar.
- Orientado a modelado de recompensa dentro de un pipeline concreto: su uso como reward model fuera de ese contexto experimental no está validado.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-web-heavy-32m-reward-modeling
- Dataset asociado (datos, paneles de evaluación fijos, entrenador congelado y curvas): https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
