# bascilly-ai/Pebble-10M-Chat-GGUF

## Resumen

Pebble-10M-Chat-GGUF es la exportación en formato GGUF del modelo conversacional Pebble-10M-Chat, desarrollado por bascilly-ai. Se trata de un modelo de lenguaje muy pequeño, con 11.068.176 parámetros totales (aproximadamente 11 millones), lo que lo sitúa en la categoría de modelos experimentales o didácticos más que en la de asistentes de propósito general. Su interés principal reside en la arquitectura: un híbrido Mamba2-Attention en proporción 3:1, es decir, tres capas de estado espacial Mamba2 por cada capa de atención, una combinación que busca reducir el coste computacional del mecanismo de atención clásico manteniendo cierta capacidad de modelado contextual.

El repositorio contiene únicamente dos ficheros de pesos, en cuantización F16 y Q8_0, generados a partir del checkpoint base. La relevancia de esta publicación es doble: por un lado, sirve como ejemplo práctico de exportación GGUF de una arquitectura no estándar; por otro, evidencia las limitaciones actuales de las herramientas de inferencia más extendidas, ya que ni llama.cpp ni el cargador integrado de LM Studio reconocen todavía la arquitectura `pebble`.

Al ser un modelo de 11 millones de parámetros, su utilidad práctica en producción es muy reducida. El propio autor indica que, para ejecutarlo hoy, es necesario recurrir al checkpoint en PyTorch con `trust_remote_code=True` (usando `mamba-ssm`) o a la variante MLX para Apple Silicon. No se dispone de información sobre licencia, idiomas soportados ni pipeline en los metadatos proporcionados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2-Attention (proporción 3:1), identificador `pebble` |
| Parámetros totales | 11.068.176 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (F16, Q8_0); checkpoint base en PyTorch; variante MLX |
| Modelo base | bascilly-ai/Pebble-10M-Chat |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Descargas | 0 |
| Likes | 4 |

## Arquitectura y entrenamiento

La arquitectura es un híbrido de tipo transformer con capas de estado espacial Mamba2 y capas de atención en una proporción de 3:1. Esto significa que por cada bloque de atención convencional hay tres bloques Mamba2, que procesan secuencias mediante un modelo de espacio de estados con complejidad lineal en lugar de cuadrática. El identificador de arquitectura registrado en los metadatos GGUF es `pebble`, un valor propio que no corresponde a ninguna arquitectura estándar reconocida por las herramientas de inferencia habituales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo base se distribuye con código de modelado propio (`modeling_pebble.py`, `configuration_pebble.py`), lo que implica que su carga requiere `trust_remote_code=True`. La model card destaca que todo el código de inferencia y modelado es de código abierto y legible en texto plano, sin binarios ofuscados ni llamadas de red ocultas.

## Capacidades

- Generación de texto conversacional, según se deduce del sufijo "Chat" del nombre y de la existencia del checkpoint base.
- Razonamiento y código: no hay evidencia documentada de capacidades específicas en estas áreas; el tamaño del modelo (11 millones de parámetros) hace improbable un rendimiento significativo.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en Apple Silicon mediante la variante MLX con el runner `run_pebble_mlx.py`.
- Inspección directa de tensores GGUF mediante `gguf.GGUFReader` en Python.

## Casos de uso

- Investigación sobre arquitecturas híbridas Mamba2-Attention: el modelo permite estudiar en un entorno de 11 millones de parámetros cómo se comporta la proporción 3:1 entre capas de estado espacial y capas de atención, sin necesidad de grandes recursos de cómputo.
- Docencia y aprendizaje de exportación GGUF: sirve como ejemplo real de cómo se empaquetan pesos de una arquitectura personalizada en formato GGUF y de los problemas que surgen cuando la arquitectura no está implementada en llama.cpp.
- Pruebas de integración con `mamba-ssm`: el checkpoint base permite validar flujos de carga con `trust_remote_code=True` y verificar la compatibilidad de la implementación de Mamba2 con la versión instalada de la librería.
- Desarrollo de runners personalizados: la variante MLX y el script `run_pebble_mlx.py` ofrecen una base para construir y depurar runners propios en Apple Silicon.
- Validación de pipelines de cuantización: los ficheros F16 y Q8_0 permiten comparar el comportamiento numérico entre ambas precisiones en un modelo pequeño, con tiempos de ejecución reducidos.
- Experimentos de decodificación y muestreo: al ser un modelo de 11 millones de parámetros, es viable ejecutar barridos de hiperparámetros de generación (temperatura, top-p, top-k) de forma rápida y económica en un solo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F16 (11 millones de parámetros a 2 bytes por parámetro) y en torno a 50 MB en Q8_0. Cifras estimadas a partir del recuento de parámetros; no confirmadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria es suficiente por capacidad; no se han publicado requisitos oficiales.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp y LM Studio no soportan la arquitectura `pebble` en sus cargadores actuales (error `unknown model architecture: 'pebble'`). Alternativas: PyTorch con `mamba-ssm` y `trust_remote_code=True`, o MLX en Apple Silicon con `run_pebble_mlx.py`. La inspección de tensores es posible con `gguf.GGUFReader`.
- Latencia y throughput: no disponibles. Dado el tamaño del modelo, se espera una latencia muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La combinación de arquitectura híbrida Mamba2-Attention con 11 millones de parámetros y exportación GGUF es poco habitual, y no se han facilitado alternativas de referencia. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Tamaño extremadamente reducido: con 11 millones de parámetros, la capacidad de razonamiento, conocimiento factual y coherencia en conversaciones largas es muy limitada; no es apto para tareas de producción reales.
- Incompatibilidad con herramientas estándar: llama.cpp y LM Studio no cargan la arquitectura `pebble`; el despliegue requiere código personalizado o el checkpoint base en PyTorch.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- Idiomas no documentados: se desconoce qué lenguas cubre el entrenamiento y con qué calidad.
- Longitud de contexto no documentada: no se puede planificar el uso en escenarios de contexto largo.
- Riesgo de alucinación: previsiblemente alto dado el tamaño del modelo y la ausencia de datos sobre alineación o entrenamiento con RLHF/DPO.
- Sesgos: no documentados; un modelo de este tamaño y con dataset desconocido puede reproducir sesgos de sus datos de entrenamiento sin mitigación conocida.
- Repositorio con 0 descargas y tamaño reportado de 0,0 GB: los metadatos podrían no reflejar el contenido real; conviene verificar los ficheros antes de confiar en ellos.
- `trust_remote_code=True` implica ejecutar código del autor; aunque la model card afirma que es auditable, debe revisarse antes de su uso en entornos sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bascilly-ai/Pebble-10M-Chat-GGUF
- Modelo base (PyTorch): https://huggingface.co/bascilly-ai/Pebble-10M-Chat
- Variante MLX para Apple Silicon: https://huggingface.co/bascilly-ai/Pebble-10M-Chat-MLX
- Perfil del autor: https://huggingface.co/bascilly-ai
