# Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-4bit

## Resumen

K2-Horizon-0.9B-System1-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo K2-Horizon-0.9B-System1, un fine-tune "System 1" (sin bloque de razonamiento previo) del modelo base K2-Horizon-0.9B de IFM. El modelo responde de forma directa en lugar de generar primero una cadena de pensamiento larga, lo que reduce la latencia y el coste de tokens de salida en aplicaciones conversacionales.

El modelo original tiene una arquitectura tipo Llama con aproximadamente 1.080 millones de parámetros totales (1.078.285.824 según los safetensors) y un contexto original de 8K tokens, extendido mediante YaRN RoPE con factor ×16. Esta versión MLX 4-bit está pensada para ejecutarse en hardware Apple Silicon mediante la librería mlx-lm, con un tamaño de repositorio de 0,6 GB.

La relevancia de esta ficha radica en que combina un modelo pequeño (sub-1B), licencia Apache-2.0 y un formato optimizado para inferencia local en Mac, lo que lo sitúa en el segmento de modelos ligeros para prototipado rápido, asistentes conversacionales y despliegues en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (model type `llama` en mlx-lm), con YaRN RoPE ×16 sobre contexto original de 8K |
| Parametros totales | 1.078.285.824 (~1,08B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8K original, extendido con YaRN RoPE ×16 (contexto efectivo no especificado en la informacion disponible) |
| Tipos de cuantizacion | 4-bit (esta version); el modelo base dispone de cuantizaciones GGUF dinamicas segun la model card |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |
| Tamano del repositorio | 0,6 GB |
| Libreria de inferencia | mlx-lm |
| Modelo base | Lucasgitguy-co/K2-Horizon-0.9B-System1 |
| Modelo original | IFM/K2-Horizon-0.9B |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con forma Llama, empaquetada en MLX con el tipo de modelo `llama` de mlx-lm. El contexto original es de 8K tokens y se ha extendido mediante YaRN RoPE con un factor de escala ×16. La variante System1 es un fine-tune del modelo IFM/K2-Horizon-0.9B orientado a eliminar el bloque de razonamiento previo: en lugar de generar primero una cadena de pensamiento extensa, el modelo produce la respuesta directamente. La model card indica que se puede recuperar el modo de razonamiento completo pasando `reasoning_effort="high"` en `apply_chat_template`.

La cuantización a 4 bits en MLX se ha validado comparando respuestas greedy a 5 prompts de prueba contra el modelo en bf16; según el autor, las respuestas coinciden, con ligeras variaciones de redacción atribuibles al drift de la cuantización. El repositorio incluye un directorio `calibration/` con el conjunto de calibración, el conjunto de validación (held-out), resultados y comandos para las cuantizaciones GGUF dinámicas, y un directorio `training/` que documenta el proceso de entrenamiento y cómo hacer fine-tuning adicional. El tooling asociado es `lvw-calibrate`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con respuesta directa (modo System 1, sin bloque de razonamiento previo).
- Modo de razonamiento completo opcional mediante `reasoning_effort="high"` en la plantilla de chat.
- Plantilla de chat integrada (`apply_chat_template`) para diálogo multi-turno.
- Razonamiento aritmético básico y tareas de conocimiento general (el ejemplo de la model card usa `17*23`).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo de razonamiento extendido podría habilitarlo, pero no se confirma.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo se ejecuta con mlx-lm sobre Apple Silicon en un repositorio de 0,6 GB, lo que permite desplegar un chatbot en un Mac sin GPU dedicada y con latencia baja gracias al modo System 1 sin bloque de pensamiento.
- Prototipado rápido de aplicaciones de chat: la plantilla de chat integrada y la API de `mlx_lm.generate` permiten iterar sobre prompts y flujos conversacionales con muy poco código.
- Clasificación y extracción de información en texto: al responder de forma directa, es adecuado para tareas de etiquetado, resumen corto o extracción de entidades donde no se necesita cadena de razonamiento.
- Generación de respuestas en asistentes de soporte de baja latencia: el modo System 1 evita el coste de tokens de un bloque de razonamiento, lo que reduce el tiempo hasta el primer token útil en conversaciones multi-turno.
- Evaluación comparativa de cuantizaciones: el repositorio incluye conjuntos de calibración y validación, útil para investigadores que quieran medir el impacto del 4-bit frente al bf16 en tareas concretas.
- Base para fine-tuning ligero: el directorio `training/` documenta cómo adaptar el modelo, lo que lo hace adecuado como punto de partida para ajustes específicos de dominio en entornos con recursos limitados.
- Tareas de razonamiento moderado activando el modo de pensamiento completo: cuando la consulta requiere más elaboración, `reasoning_effort="high"` permite cambiar el comportamiento sin cargar otro modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona una comprobación cualitativa: las respuestas greedy a 5 prompts de prueba coinciden con el modelo en bf16, con ligeras variaciones de redacción en la versión 4-bit.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 0,6 GB en 4-bit; la inferencia requiere espacio adicional para caché KV y overhead de mlx-lm, por lo que se recomienda al menos 2-3 GB de memoria unificada disponible.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm. No está pensado para GPU NVIDIA en este formato.
- GPU consumer: no aplica en el sentido tradicional; el modelo cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python `load`/`generate`). Para otros entornos, el modelo base dispone de cuantizaciones GGUF según la model card, desplegables con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-MLX-4bit | ~1,08B | 8K (YaRN ×16) | Apache-2.0 | MLX 4-bit, mlx-lm | Fine-tune System 1, orientado a Apple Silicon |
| K2-Horizon-0.9B-System1 (bf16) | ~1,08B | 8K (YaRN ×16) | Apache-2.0 | safetensors bf16 | Modelo de referencia sin cuantizar |
| IFM/K2-Horizon-0.9B | ~1,08B | 8K (YaRN ×16) | No disponible | safetensors | Modelo original con bloque de razonamiento |
| Modelos sub-1B comparables (p. ej. Qwen2.5-0.5B, Llama-3.2-1B) | 0,5B-1,2B | 32K-128K en algunos casos | Apache-2.0 / Llama | GGUF, safetensors, MLX | Alternativas de tamaño similar; datos de rendimiento no comparados aquí por falta de benchmarks publicados |

La comparación cuantitativa con alternativas no está disponible porque el autor no publica resultados de benchmarks.

## Limitaciones y advertencias

- Modelo de ~1B parámetros: la capacidad de razonamiento, conocimiento factual y calidad de código es limitada en comparación con modelos de mayor tamaño; el riesgo de alucinación es elevado en preguntas factuales complejas.
- Idiomas soportados no documentados: no se garantiza un rendimiento adecuado fuera del inglés, idioma de los ejemplos de la model card.
- La cuantización 4-bit introduce drift en la redacción respecto al bf16, según admite el propio autor; para tareas sensibles a la formulación exacta conviene validar contra el modelo completo.
- Contexto efectivo tras YaRN ×16 no especificado: la extensión de contexto puede degradar la calidad en posiciones lejanas; no hay evaluación publicada.
- Sin benchmarks publicados: no es posible comparar su rendimiento con alternativas de forma rigurosa.
- Formato MLX exclusivo: no es directamente desplegable en GPU NVIDIA ni en servidores x86 sin conversión; para esos entornos hay que recurrir al modelo base o a sus cuantizaciones GGUF.
- Soporte de tool calling y agentes no documentado: no debe asumirse en producción sin validación previa.
- Licencia Apache-2.0: permite uso comercial, pero al ser un fine-tune conviene revisar también las condiciones del modelo original IFM/K2-Horizon-0.9B, cuya licencia no se detalla en la información disponible.
- Modelo con muy poca tracción (76 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria extensa.

## Enlaces

- Hugging Face (esta versión MLX 4-bit): https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-4bit
- Modelo base del fine-tune: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo original: https://huggingface.co/IFM/K2-Horizon-0.9B
- Tooling de calibración: https://github.com/Gitguy268/lvw-calibrate
