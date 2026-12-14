# b2z/Qwen3.5-9B-MLX-oQ4h-mtp

## Resumen

`b2z/Qwen3.5-9B-MLX-oQ4h-mtp` es una cuantización mixta en formato MLX del modelo base `Qwen/Qwen3.5-9B`, publicada por el usuario b2z. El checkpoint emplea la herramienta oQ (oMLX v0.8.6rc2) para aplicar cuantización de precisión mixta combinando capas en 6 bits afín, 6 bits Trellis, 8 bits afín y BF16, con una media efectiva de 7,375 bits por peso. Incluye además una cabeza MTP (multi-token prediction) y un componente de visión, lo que indica que el modelo base es multimodal.

El interés de esta ficha radica en que permite ejecutar un modelo de la familia Qwen3.5 en hardware Apple Silicon mediante MLX, reduciendo el peso en disco a unos 4 GiB de almacenamiento lógico (10,8 GB de repositorio completo con todos los ficheros). Es una variante orientada a despliegue local, no a entrenamiento ni a servidores de alta concurrencia.

La información pública disponible es limitada: la model card del autor está parcialmente desactualizada (el título interno menciona "Qwen3.5-4B-oQ6h-mtp" mientras que el ID del repositorio es 9B), y no se publican licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión) con cabeza MTP, según los componentes del checkpoint; detalles internos no disponibles |
| Parametros totales | 4,660B lógicos según la model card (el ID del repositorio indica 9B; discrepancia no resuelta) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 6-bit afín (grupo 64), 6-bit Trellis (row scale), 8-bit afín (grupo 64) y BF16; media efectiva 7,375 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El checkpoint corresponde a una cuantización posterior al entrenamiento del modelo `Qwen/Qwen3.5-9B`. La model card detalla la distribución de precisión por componente:

- Modelo de lenguaje: 4,206B parámetros lógicos, 3,514 GB (3,273 GiB).
- Visión: 0,334B parámetros lógicos, 0,667 GB (0,621 GiB).
- Cabeza MTP: 0,121B parámetros lógicos, 0,115 GB (0,107 GiB).
- Total: 4,660B parámetros lógicos, 4,296 GB (4,001 GiB).

La distribución de bits por tipo de almacenamiento es la siguiente: 0,739B en 6-bit afín (15,864%), 2,559B en 6-bit Trellis (54,906%), 1,014B en 8-bit afín (21,771%) y 0,348B en BF16 (7,459%). La cuantización se realizó con oMLX v0.8.6rc2 y fue actualizada el 2026-12-14, por lo que versiones anteriores del repositorio deben descargarse de nuevo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. La presencia de una cabeza MTP sugiere soporte para decodificación especulativa, pero no se documenta su funcionamiento en la model card.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.5-9B (capacidades concretas no documentadas en la model card).
- Procesamiento de imágenes, dado que el checkpoint incluye un componente de visión de 0,334B parámetros.
- Decodificación multi-token prediction (MTP) mediante la cabeza dedicada de 0,121B parámetros.
- Ejecución en Apple Silicon a través de MLX.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está en formato MLX y pesa unos 4 GiB en almacenamiento lógico, lo que permite cargarlo en equipos con memoria unificada moderada (16 GB o más) sin necesidad de GPU dedicada.
- Prototipado de aplicaciones multimodales en local: al incluir un componente de visión, puede emplearse para tareas de descripción de imágenes o preguntas visuales en entornos de desarrollo sin conexión a servicios en la nube.
- Evaluación de cuantizaciones mixtas: útil para investigadores que comparan el impacto de la cuantización Trellis frente a la afín en calidad de salida y velocidad de decodificación.
- Decodificación especulativa experimental: la cabeza MTP permite probar técnicas de generación acelerada en MLX, comparando throughput frente a la decodificación autoregresiva estándar.
- Integración en pipelines de desarrollo con MLX: el formato safetensors de MLX se integra directamente con la librería `mlx` y con herramientas compatibles del ecosistema Apple.
- Despliegue en entornos con restricciones de memoria: la cuantización a 7,375 bits/peso efectivos reduce la huella frente al modelo base en BF16, facilitando la ejecución en dispositivos con memoria limitada.
- Base para ajuste fino ligero (LoRA) en local: al ser un checkpoint MLX, puede servir como punto de partida para experimentos de adaptación en Apple Silicon, siempre que la licencia del modelo base lo permita (no confirmada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4 GiB de pesos en almacenamiento lógico (4,001 GiB según la model card), más overhead de activaciones y contexto; el repositorio completo ocupa 10,8 GB.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA en este formato.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 16 GB o superior; en GPUs NVIDIA no es directamente utilizable sin conversión.
- Opciones de despliegue: librería `mlx` de Apple; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b2z/Qwen3.5-9B-MLX-oQ4h-mtp | 4,660B lógicos (cuantizado) | No disponible | MLX safetensors | No disponible | Hugging Face (48 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B (según ID) | No disponible | Safetensors | No disponible | Hugging Face |
| Otras cuantizaciones MLX de Qwen3.5 | No disponible | No disponible | MLX | No disponible | No disponible |

La comparativa se limita al modelo base y a la propia variante cuantizada, ya que no se dispone de datos de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia entre el ID del repositorio (9B) y el recuento de parámetros de la model card (4,660B lógicos): conviene verificar el modelo base antes de usarlo en producción.
- La model card tiene un título interno que menciona "Qwen3.5-4B-oQ6h-mtp", lo que sugiere que el documento puede estar parcialmente desactualizado o copiado de otra ficha.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `Qwen/Qwen3.5-9B` antes de desplegarlo.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- La cuantización mixta introduce pérdida de precisión frente al modelo base en BF16; el impacto en calidad no está cuantificado en la información disponible.
- Riesgo de alucinación: no evaluado en la model card; debe asumirse el riesgo habitual de los modelos de lenguaje.
- Solo es utilizable en el ecosistema MLX (Apple Silicon); no hay conversión documentada a GGUF ni a otros formatos.
- El repositorio se actualizó el 2026-12-14 con una recuantización; las copias anteriores pueden presentar diferencias de calidad.
- El recuento de parámetros no está verificado por la plataforma, según la propia ficha de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/b2z/Qwen3.5-9B-MLX-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
