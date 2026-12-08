# bascilly-ai/Pebble-10M-Chat-MLX

## Resumen

Pebble-10M-Chat-MLX es la conversión a formato MLX (float16) del modelo de chat Pebble-10M-Chat, desarrollado por bascilly-ai. Se trata de un modelo de lenguaje de escala muy reducida, con 11.068.176 parámetros totales, diseñado para ejecutarse en Apple Silicon mediante el framework MLX de Apple. El modelo emplea una arquitectura híbrida poco habitual que combina capas Mamba2 con capas de atención tradicional en una proporción 3:1 (tres capas Mamba2 por cada capa de atención).

La relevancia de este modelo no reside en su capacidad bruta, sino en su carácter experimental y educativo: demuestra cómo se puede implementar y servir una arquitectura híbrida SSM/attention en hardware de consumo Apple con un runner propio. Al no estar registrado de forma nativa en `mlx_lm` ni en el motor `mlx-lm` de LM Studio, requiere un script de inferencia específico (`run_pebble_mlx.py`) incluido en el repositorio.

El modelo es la variante MLX del checkpoint base Pebble-10M-Chat, afinado para conversación. Toda la lógica de carga e inferencia está publicada como código abierto y legible, lo que permite auditar el comportamiento antes de ejecutarlo localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + atención, ratio 3:1 (tipo `pebble_10m`) |
| Parametros totales | 11.068.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (formato del repo MLX); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, float16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida que intercala capas Mamba2 (modelo de espacio de estados) con capas de atención en una proporción de tres a una. Esta combinación busca reducir el coste computacional y de memoria asociado a la atención cuadrática en secuencias largas, manteniendo la capacidad de modelado de dependencias globales que aporta la atención. El tipo de modelo registrado internamente es `pebble_10m` (dentro de la familia `pebble_25m`/`pebble_10m`), lo que implica una implementación personalizada no cubierta por las librerías estándar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. El checkpoint es un fine-tune del modelo base `bascilly-ai/Pebble-10M-Chat`, que a su vez es la referencia para esta conversión MLX. La innovación técnica destacable es la propia integración de Mamba2 con atención en un modelo de este tamaño y su empaquetado para MLX con código de inferencia propio.

## Capacidades

- Generación de texto conversacional: el modelo está afinado para chat (sufijo `-Chat`).
- Razonamiento y conocimiento general: limitado por su escala de 11M de parámetros.
- Codigo y matematicas: no se documentan capacidades específicas; previsiblemente muy limitadas por el tamaño.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; idiomas soportados no disponibles.
- Capacidades especiales: ninguna documentada (sin visión, audio ni modo thinking).

## Casos de uso

- Experimentación con arquitecturas híbridas SSM/attention: sirve para estudiar en local cómo se comporta una mezcla 3:1 de Mamba2 y atención en Apple Silicon, inspeccionando el código de `modeling_pebble.py`.
- Pruebas de integración de MLX en pipelines propios: útil para validar el flujo `hf download` + runner personalizado antes de escalar a modelos mayores con la misma arquitectura.
- Docencia y divulgación: modelo de tamaño mínimo (11M parámetros) que cabe en cualquier Mac y permite explicar el funcionamiento interno de Mamba2 y de la atención sin infraestructura costosa.
- Desarrollo de runners y herramientas de inferencia: el repositorio incluye un runner standalone (`run_pebble_mlx.py`) que sirve como base para construir utilidades de carga de modelos personalizados no soportados por `mlx_lm`.
- Auditoría de seguridad de código de inferencia: al ser código abierto y legible, permite verificar la ausencia de llamadas de red ocultas antes de ejecutar con `trust_remote_code=True`.
- Prototipado de chatbots de bajo coste en dispositivos Apple: para demos locales donde la latencia y el consumo importan más que la calidad de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 11,07M de parámetros en float16, los pesos ocupan aproximadamente 22 MB; el consumo total dependerá de la longitud de contexto y de los estados internos de Mamba2.
- GPU recomendadas: cualquier chip Apple Silicon (serie M1 en adelante) con soporte MLX; no requiere GPU dedicada NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también en GPUs de consumo convencionales si se convierte a otro formato, aunque el repo está orientado a MLX.
- Opciones de despliegue: runner propio `run_pebble_mlx.py` con `mlx` y `huggingface_hub`; no es compatible de forma nativa con `mlx_lm.load`, LM Studio ni, presumiblemente, con vLLM, llama.cpp u Ollama sin conversión adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M-Chat-MLX | 11,07M | no disponible | Híbrida Mamba2+atención 3:1 | no disponible | MLX (Apple Silicon) |
| Pebble-10M-Chat | no disponible | no disponible | Híbrida Mamba2+atención 3:1 | no disponible | Checkpoint base |
| Alternativas de ~10M parámetros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Escala muy reducida: con 11M de parámetros, la calidad de respuesta, el conocimiento factual y la coherencia en conversaciones largas serán muy limitados; no es apto para producción general.
- Riesgo elevado de alucinación: los modelos de este tamaño tienden a generar contenido plausible pero incorrecto.
- Idiomas y contexto no documentados: se desconoce la ventana de contexto efectiva y los idiomas con los que fue entrenado.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue comercial.
- Compatibilidad restringida: no funciona con `mlx_lm.load` ni con el motor integrado de LM Studio; requiere el runner incluido y, en su caso, `trust_remote_code=True`.
- Dependencia de código personalizado: la carga del modelo pasa por `modeling_pebble.py` y `configuration_pebble.py`, por lo que cualquier cambio en esos ficheros afecta al comportamiento; audítalos antes de ejecutar.
- Sin datos de benchmarks ni de alineación: no hay evidencia publicada sobre sesgos, robustez ni seguridad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bascilly-ai/Pebble-10M-Chat-MLX
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-10M-Chat
- Repositorio del autor: https://huggingface.co/bascilly-ai
- Framework MLX: https://github.com/ml-explore/mlx
- Documentación de MLX: https://ml-explore.github.io/mlx/
