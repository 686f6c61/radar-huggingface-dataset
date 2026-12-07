# bascilly-experimental/Pebble-50M-beta

## Resumen

Pebble-50M-beta es un modelo de lenguaje experimental de tipo base desarrollado por el usuario bascilly-experimental, diseñado para validar el comportamiento de la arquitectura Pebble a mayor escala dentro del ecosistema de modelos de este autor. Se trata de un modelo híbrido que combina bloques Mamba2 con bloques de atención Transformer en una proporción de 3:1, con aproximadamente 61,9 millones de parámetros reales según los pesos en safetensors (el autor declara ~49,3 millones en la model card). Su propósito es probar cómo rinde la arquitectura Pebble con un vocabulario de 16.384 tokens y una ventana de contexto de 16.384 tokens.

El modelo se entrenó sobre unos 25.000 millones de tokens procedentes de una mezcla de datasets educativos y matemáticos (FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase y NPset). Es relevante en el contexto de la investigación en arquitecturas híbridas eficientes, ya que explora la sustitución mayoritaria de capas de atención por capas de espacio de estados (Mamba2), una línea de trabajo que busca reducir el coste computacional del contexto largo.

Conviene subrayar que el propio autor lo presenta como un resultado experimental fallido en términos de calidad: Pebble-50M-beta rindió por debajo de Pebble-25M y, en algunas evaluaciones, incluso de Pebble-10M. Por tanto, su interés es fundamentalmente académico y de reproducibilidad de la arquitectura, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención, repetido) |
| Parametros totales | 61.917.360 según safetensors (el autor declara ~49.334.448) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta | 768 |
| Capas | 8 (6 Mamba2, 2 de atención) |
| Vocabulario | 16.384 tokens (BPE a nivel de byte, personalizado) |
| Tokens de entrenamiento | ~25.000 millones |
| Optimizador | Muon (pesos 2D) + AdamW (embeddings, normas, escalares) |
| Precisión de entrenamiento | pesos maestros fp32 con autocast bf16 |

## Arquitectura y entrenamiento

La arquitectura Pebble es un transformer híbrido en el que la mayor parte de las capas se sustituyen por bloques Mamba2 (state space model). En concreto, el modelo tiene 8 capas organizadas con un patrón repetido de 3 bloques Mamba2 seguidos de 1 bloque de atención, lo que da 6 capas Mamba2 y 2 de atención. La dimensión oculta es de 768 y el vocabulario, de 16.384 tokens, se construyó con un tokenizador BPE a nivel de byte propio. Esta combinación busca aprovechar la eficiencia lineal en contexto de los SSM y la capacidad de recuperación precisa de la atención.

El entrenamiento se realizó sobre aproximadamente 25.000 millones de tokens repartidos en seis datasets: FineWeb-Edu (30%), DCLM (20%), Cosmopedia-v2 (15%), FineMath-4+ (15%), FinePhrase (12%) y NPset (8%). Se empleó el optimizador Muon para los pesos bidimensionales ocultos y AdamW para embeddings, normalizaciones y escalares, con pesos maestros en fp32 y autocast en bf16. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna fase de ajuste por preferencias; se trata de un modelo base. El autor indica que el modelo no requiere la librería `mamba-ssm` y que está pensado para funcionar con implementaciones de inferencia estándar basadas en PyTorch, incluyendo código personalizado (`custom_code`).

## Capacidades

- Generación de texto autoregresiva como modelo base (no ajustado por instrucciones).
- Razonamiento y conocimiento general derivado del entrenamiento sobre datasets educativos (FineWeb-Edu, Cosmopedia-v2).
- Capacidad matemática reforzada por la inclusión de FineMath-4+ (15% del corpus).
- Manejo de contexto largo de hasta 16.384 tokens gracias a la combinación de capas Mamba2 y atención.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste instructivo).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución potencial en CUDA, GPU AMD, GPU Intel y CPU según el framework de inferencia.

## Casos de uso

- Investigación en arquitecturas híbridas SSM/Transformer: el modelo sirve como banco de pruebas reproducible para estudiar cómo se comporta un patrón 3:1 de Mamba2 y atención a escala de ~50-60M de parámetros, comparándolo con Pebble-25M y Pebble-10M.
- Experimentos de tokenización: permite evaluar el impacto de un vocabulario de 16.384 tokens con BPE a nivel de byte en tareas de generación, útil para quienes investigan el equilibrio entre tamaño de vocabulario y calidad.
- Pruebas de contexto largo en hardware modesto: con 16.384 tokens de ventana y un tamaño reducido, es adecuado para validar pipelines de inferencia con secuencias largas en entornos con recursos limitados.
- Docencia y divulgación: su tamaño (~62M parámetros) permite ejecutarlo en CPU o GPU de consumo y usarlo como ejemplo didáctico de arquitectura híbrida y de entrenamiento con optimizador Muon.
- Reproducción de recetas de entrenamiento: la mezcla de datasets y el esquema de optimización documentados permiten reproducir o adaptar la receta a otros dominios (por ejemplo, sustituir FineMath por corpus de código).
- Evaluación comparativa de frameworks de inferencia: al no requerir `mamba-ssm` y funcionar con PyTorch estándar, sirve para comparar latencia y compatibilidad entre backends (PyTorch nativo, llama.cpp si se convierte, etc.).
- Generación de texto exploratoria en inglés: para prototipos de completado de texto sin requisitos de calidad estrictos, dado su carácter de modelo base experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los registros originales de evaluación se perdieron y que, cualitativamente, Pebble-50M-beta rindió por debajo de Pebble-25M y, en algunas evaluaciones, de Pebble-10M.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con ~62M de parámetros, en fp16/bf16 ocupa aproximadamente 0,12 GB de pesos; en fp32, unos 0,25 GB. El coste dominante será el KV cache y los estados de las capas Mamba2 para contextos de hasta 16.384 tokens.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 3060 e incluso GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: PyTorch nativo con `transformers` y `trust_remote_code=True` (arquitectura personalizada); el autor indica que no requiere `mamba-ssm`. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Pebble-50M-beta | ~62M (safetensors) | 16.384 | Híbrida Mamba2/Transformer (3:1) | Apache 2.0 | Experimental; rinde por debajo de Pebble-25M |
| Pebble-25M | ~25M (según nombre) | no disponible | Pebble (híbrida) | no disponible | Supera a Pebble-50M-beta según el autor |
| Pebble-10M | ~10M (según nombre) | no disponible | Pebble (híbrida) | no disponible | Supera a Pebble-50M-beta en algunas evaluaciones |
| Mamba-130M (referencia) | 130M | no disponible | Mamba puro (SSM) | Apache 2.0 | Alternativa SSM de mayor tamaño para comparar arquitecturas |

Los datos de Pebble-25M y Pebble-10M proceden únicamente de las menciones en la model card de Pebble-50M-beta; no se dispone de sus especificaciones completas ni de sus resultados de benchmarks.

## Limitaciones y advertencias

- Calidad inferior a modelos más pequeños de la misma familia: el autor reconoce que Pebble-50M-beta rindió por debajo de Pebble-25M y, en algunos casos, de Pebble-10M, por lo que no es el modelo Pebble más recomendable.
- Ausencia de benchmarks: los registros de evaluación se perdieron, de modo que no hay métricas objetivas publicadas (MMLU, HumanEval, GSM8K, etc.).
- Modelo base sin ajuste instructivo: no sigue instrucciones de forma fiable ni está alineado con preferencias humanas; puede generar contenido incoherente o inapropiado.
- Solo inglés: la model card declara únicamente el idioma inglés, sin garantías de comportamiento en castellano u otros idiomas.
- Riesgo de alucinación: al ser un modelo base de tamaño reducido entrenado con 25B de tokens, la generación de hechos incorrectos es esperable.
- Sesgos: no se documenta ningún análisis de sesgos; los datasets de origen (FineWeb-Edu, DCLM, etc.) pueden introducir sesgos propios de la web filtrada.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un experimento sin garantías de calidad, su uso en producción no está recomendado por el propio autor.
- Requiere `trust_remote_code`: al usar arquitectura personalizada (`custom_code`), es necesario habilitar código remoto en `transformers`, lo que implica revisar el código antes de ejecutarlo.
- Estado beta/experimental: pensado para investigación, sin soporte ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/bascilly-experimental/Pebble-50M-beta
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
