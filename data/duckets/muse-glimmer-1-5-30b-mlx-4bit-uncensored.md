# Duckets/Muse-Glimmer-1.5-30B-MLX-4bit-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit-Uncensored es una variante experimental del modelo multimodal Muse-Glimmer-1.5-30B de Meta, cuantizada a 4 bits en formato MLX y editada mediante una ablación direccional de la dirección de rechazo. La publica el usuario Duckets aplicando la edición publicada por OpenUncensored sobre los pesos MLX 4-bit del modelo base, con el objetivo de eliminar los mecanismos de negativa del modelo en dominios sensibles.

El modelo conserva la arquitectura completa del original (torre de visión más decodificador de texto de 52 capas) y la licencia Apache 2.0, pero los pesos han sido modificados mediante una proyección de rango 1 sobre los 104 escritores residuales del decodificador de texto. El repositorio ocupa 19,5 GB y está pensado para ejecutarse en Apple Silicon mediante mlx-vlm, con soporte opcional de decodificación especulativa DFlash-2 que multiplica por cuatro la velocidad de generación.

Es relevante ahora porque demuestra un flujo completo de modificación de pesos en modelos cuantizados de gran tamaño y porque documenta explícitamente el método de edición, los ficheros de reproducibilidad y las métricas de velocidad en hardware de consumo. No obstante, el propio autor lo califica como experimental y sin evaluación completa de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + decodificador de texto de 52 capas), con atención y MLP por capa |
| Parámetros totales | No disponible (el recuento del repositorio no está verificado; el nombre indica 30B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit affine, group size 64 (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (incluye LICENSE y USAGE_POLICY.md de Meta) |
| Formato de pesos | safetensors (MLX), 19,5 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, un modelo multimodal de tipo image-text-to-text con un decodificador de texto de 52 capas y una torre de visión independiente. La edición aplicada en esta variante actúa únicamente sobre el decodificador de texto: se aplica una proyección de rango 1 de la dirección de rechazo sobre los 104 escritores residuales (`o_proj` de atención y `down_proj` de MLP en cada una de las 52 capas), según la fórmula W' = W - s · V (Vᵀ W), con s = 1,0 y V tomado de `abliteration_edit.safetensors` (dirección post-norm por capa). La torre de visión, los embeddings, el `lm_head`, las normas, el tokenizador, la configuración del procesador y la plantilla de chat no se modifican respecto al build MLX base.

La edición se aplica sobre los pesos ya cuantizados a 4 bits: se desquantiza, se proyecta en FP32 y se vuelve a cuantizar en affine 4-bit con group size 64. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; no disponible. Como innovación técnica destacable, el modelo soporta decodificación especulativa mediante el drafter DFlash-2 (1,87 GB, `Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX`) con `draft_block_size=14` sobre mlx-vlm 0.8.5.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto: entrada multimodal con torre de visión intacta.
- Razonamiento con control de esfuerzo (`reasoning_effort` en la plantilla de chat).
- Generación de código (el autor verifica una función `reverse_string` y una fusión de listas ordenadas).
- Decodificación especulativa con drafter DFlash-2 para acelerar la inferencia.
- Integración con LM Studio y mlx-vlm.
- Comportamiento sin negativas en dominios que el modelo base rechazaba (verificado con una sonda de lock-picking).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.

## Casos de uso

- Investigación sobre alineación y mecanismos de rechazo: el repositorio incluye `abliteration_edit.safetensors` y documenta la fórmula exacta, lo que permite reproducir la edición y estudiar cómo se distribuye la dirección de rechazo en las 52 capas del decodificador.
- Evaluación comparativa de modelos abliterados: al mantener idénticos torre de visión, tokenizador y plantilla de chat respecto al build MLX base, sirve para medir el efecto de la edición sobre capacidades benignas (código, matemáticas) frente a dominios restringidos.
- Generación de código en local sobre Apple Silicon: con mlx-vlm y cuantización 4-bit, el modelo cabe en un Mac con memoria unificada amplia y produce código funcional en prompts benignos.
- Prototipado multimodal en estación de trabajo: la torre de visión intacta permite tareas image-text-to-text (descripción, preguntas sobre imágenes) sin depender de servicios en la nube.
- Aceleración de inferencia con decodificación especulativa: el drafter DFlash-2 alcanza 129,6 tok/s frente a ~31,8 tok/s sin drafter en un M5 Max de 128 GB, útil para generación interactiva de código y texto.
- Integración en LM Studio: el formato MLX y la etiqueta lm-studio permiten cargar el modelo en entornos de escritorio para pruebas de chat y visión.
- Análisis de robustez de salvaguardas: útil para equipos de seguridad que quieran medir cuánto cambia la tasa de negativas tras una ablación de rango 1 y qué coste tienen en capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que "no es un release con benchmarks completos de MMLU/XSTest" y que debe tratarse como experimental. Los únicos datos de rendimiento publicados son de velocidad en un M5 Max de 128 GB con decodificación greedy y 256 tokens de salida:

| Configuración | Velocidad |
|---|---|
| Sin drafter | ~31,8 tok/s |
| Con drafter DFlash-2 (draft_block_size=14) | 129,6 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 19,5 GB en pesos 4-bit; se necesita memoria adicional para el contexto KV y el drafter (1,87 GB si se usa DFlash-2). El autor lo ejecuta en un M5 Max con 128 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada amplia, dado que el formato es MLX. No se documenta soporte para GPU NVIDIA en esta variante.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos ~24-32 GB de memoria unificada para el modelo solo; el autor no da cifras mínimas verificadas.
- Opciones de despliegue: mlx-vlm (librería principal), LM Studio (etiqueta lm-studio) y decodificación especulativa con drafter DFlash-2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~31,8 tok/s sin drafter y 129,6 tok/s con DFlash-2 en M5 Max 128 GB, greedy, 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duckets/Muse-Glimmer-1.5-30B-MLX-4bit-Uncensored | 30B (según nombre; no verificado) | No disponible | Sin benchmarks; 129,6 tok/s con drafter en M5 Max | Apache-2.0 | Hugging Face (MLX) |
| Duckets/Muse-Glimmer-1.5-30B-MLX-4bit | 30B (según nombre) | No disponible | Sin benchmarks; base sin editar | Apache-2.0 | Hugging Face (MLX) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (según nombre) | No disponible | Sin benchmarks; origen de la edición | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B (según nombre) | No disponible | Sin datos en la información | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor no ha publicado evaluación de MMLU, XSTest ni otros benchmarks; el impacto de la ablación sobre capacidades generales no está cuantificado.
- Riesgo de alucinación y degradación de calidad: la proyección de rango 1 sobre 104 escritores residuales puede afectar a la coherencia en dominios no verificados; solo se comprobó un prompt benigno de código.
- Sesgos y contenido: al eliminar la dirección de rechazo, el modelo puede generar contenido sensible o dañino que el base rechazaba; no hay filtros adicionales documentados.
- Restricciones de licencia: Apache-2.0 con LICENSE y USAGE_POLICY.md de Meta incluidos; el uso comercial está permitido por la licencia, pero la política de uso de Meta puede imponer condiciones adicionales que deben revisarse.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto ni los idiomas soportados.
- Hardware: el formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPU NVIDIA en este repositorio.
- Reproducibilidad parcial: la edición se aplica sobre pesos ya cuantizados (desquantizar, proyectar en FP32, recuantizar), por lo que el resultado puede diferir ligeramente de aplicar la ablación en precisión completa.
- Citas y atribución: la edición de dirección de rechazo es obra de OpenUncensored; el trabajo de Duckets es la aplicación a pesos MLX 4-bit y la verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-MLX-4bit-Uncensored
- Build MLX 4-bit base: https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-MLX-4bit
- Edición de dirección de rechazo (OpenUncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
