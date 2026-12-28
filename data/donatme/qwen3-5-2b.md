# Donatme/Qwen3.5-2B

## Resumen

Qwen3.5-2B es un modelo causal de lenguaje con codificador de visión de 2.274 millones de parámetros, publicado por el equipo de Qwen (Alibaba) y redistribuido en el repositorio `Donatme/Qwen3.5-2B` como fine-tune sobre `Qwen/Qwen3.5-2B-Base`. Emplea una arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención completa con compuerta y una capa de salida MoE dispersa, lo que reduce el coste de inferencia manteniendo 262.144 tokens de contexto nativos.

El modelo está entrenado con fusión temprana de tokens multimodales, lo que le permite procesar imágenes y texto en la misma secuencia, y declara soporte para 201 idiomas y dialectos. Su escala de 2B lo sitúa en el segmento de prototipado, fine-tuning específico e investigación, donde ofrece capacidades de razonamiento, visión y agentes a un coste de GPU muy contenido.

Es relevante ahora porque representa la primera generación de Qwen que unifica visión y lenguaje en un único checkpoint pequeño, con paridad declarada frente a Qwen3 en tareas de razonamiento, código y agentes, y compatibilidad con Transformers, vLLM, SGLang y KTransformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrida: Gated DeltaNet (atención lineal) + Gated Attention + FFN; 24 capas en bloques 6 x (3 x (Gated DeltaNet -> FFN) + 1 x (Gated Attention -> FFN)) |
| Parametros totales | 2.274.069.824 (2,27B) |
| Parametros activos | No aplica (no se declara como MoE en las specs; la descripción menciona MoE disperso a nivel de familia) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible (no se listan cuantizaciones publicadas; el repo contiene solo safetensors) |
| Idiomas soportados | 201 idiomas y dialectos (según la model card de la familia); el listado concreto por idioma no está disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 4,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 24 capas con dimensión oculta 2048 y vocabulario de 248.320 tokens (embeddings y cabeza LM ligados). La disposición de capas alterna bloques de Gated DeltaNet (atención lineal con 16 cabezas para V y 16 para QK, dimensión de cabeza 128) y bloques de Gated Attention (8 cabezas Q y 2 KV, dimensión de cabeza 256, RoPE de dimensión 64). La FFN tiene dimensión intermedia 6144. Según la model card de la familia, la combinación de Gated Delta Networks con MoE disperso busca alto throughput con baja latencia. El checkpoint incluye entrenamiento con MTP (multi-token prediction) en varios pasos, lo que posibilita decodificación especulativa con predicción múltiple.

El entrenamiento pasa por pre-training y post-training con fusión temprana de tokens multimodales, de modo que el modelo aprende texto e imagen en un mismo espacio de tokens. La model card de la familia menciona escalado de RL sobre entornos con millones de agentes y una eficiencia de entrenamiento multimodal cercana al 100% respecto a texto puro. No se detallan la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicó DPO/RLHF de forma específica en este checkpoint. La model card indica que los artefactos son compatibles con Transformers, vLLM, SGLang y KTransformers.

## Capacidades

- Generación de texto, razonamiento en modo instruct (no-thinking) y modo thinking seleccionable mediante etiquetas think.
- Comprensión de imágenes: pipeline `image-text-to-text` con fusión temprana, lo que permite preguntas sobre imágenes, descripción y extracción de información visual.
- Razonamiento matemático y de sentido común (evaluado en MMLU-Pro, MMLU-Redux, C-Eval).
- Soporte de tool calling / function calling y uso en pipelines de agentes multi-paso (mencionado en los highlights de la familia).
- Multilingüe: declaración de soporte para 201 idiomas y dialectos.
- Decodificación especulativa habilitada por MTP entrenado en varios pasos.
- Compatible con frameworks de inferencia de alto rendimiento (vLLM, SGLang, KTransformers) y con Transformers.

## Casos de uso

- **Prototipado de asistentes visuales**: el modelo acepta imagen y texto en la misma secuencia, por lo que sirve para construir prototipos de问答 sobre capturas, documentos digitalizados o fotos de producto sin coste de GPU elevado.
- **Fine-tuning específico de dominio**: al ser un base fine-tune sobre Qwen3.5-2B-Base con licencia Apache 2.0, es adecuado como punto de partida para ajustes supervisados en tareas concretas (clasificación de tickets, extracción de datos de facturas escaneadas, etc.).
- **Agentes de bajo coste con contexto largo**: sus 262.144 tokens nativos permiten mantener conversaciones multi-turno extensas o cargar documentos largos completos sin truncar, útil en asistentes internos sobre bases documentales.
- **Atención al cliente automatizada multilingüe**: con soporte declarado para 201 idiomas, puede atender consultas en varios idiomas desde un único despliegue, reduciendo la huella de GPU frente a modelos de 7B o 13B.
- **Generación de código asistida en entornos de desarrollo**: el modelo soporta tool calling y razonamiento modo thinking, lo que permite integrarlo en editores o pipelines de revisión de código donde la latencia importa y la GPU es limitada.
- **Investigación en entrenamiento multimodal**: su arquitectura híbrida (DeltaNet + atención + MoE) y su MTP lo convierten en una referencia pequeña para estudiar técnicas de atención lineal y decodificación especulativa en producción.
- **Análisis de imágenes en dispositivos o nodos edge**: la escala de 2,27B parámetros y el formato safetensors de 4,6 GB permiten desplegarlo en GPUs de consumo, útil en prototipos de inspección visual en planta o en local.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la model card de la familia Qwen3.5 en modo instruct (no-thinking):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado en la información disponible resultados de benchmarks de visión, código o agentes para este checkpoint concreto.

## Requisitos de hardware

- **VRAM estimada**: en precisión nativa (bf16) los pesos ocupan unos 4,5 GB; en cuantización 8 bits ronda 2,3 GB y en 4 bits unos 1,2-1,5 GB, sin contar la caché KV. Con 262.144 tokens de contexto, la caché KV domina el consumo; en ventanas prácticas (8k-32k) conviene presupuestar varios GB adicionales.
- **GPUs recomendadas**: A100 o H100 para contextos muy largos y despliegues con vLLM/SGLang; RTX 4090 (24 GB) para ventanas de 32k-128k con margen amplio; L4 o A10G para despliegues moderados.
- **GPU de consumo**: cabe en tarjetas de 16 GB (RTX 4080/4060 Ti 16 GB) con bf16 y ventanas moderadas, y en tarjetas de 8-12 GB con cuantización 8 bits o 4 bits.
- **Opciones de despliegue**: Transformers, vLLM, SGLang y KTransformers según la model card; llama.cpp u Ollama no están declarados explícitamente, pero el pipeline `image-text-to-text` y el formato safetensors requieren conversión a GGUF para llama.cpp.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Redux | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B (este) | 2,27B | 262.144 | 69,2 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | No disponible en la información | 64,4 | No disponible | Hugging Face |
| Qwen3-4B-2507 | 4B | No disponible en la información | 84,2 | No disponible | Hugging Face |
| Qwen3.5-0.8B | 0,8B | No disponible en la información | 48,5 | Apache 2.0 (licencia de la familia) | Hugging Face |

Qwen3.5-2B se sitúa entre Qwen3-1.7B y Qwen3-4B-2507 en tamaño: mejora a Qwen3-1.7B en todos los benchmarks mostrados, pero queda por debajo de Qwen3-4B-2507. Frente a la generación anterior incorpora visión, contexto de 262.144 tokens y arquitectura híbrida con DeltaNet.

## Limitaciones y advertencias

- Es un fine-tune publicado por un tercero (`Donatme`) sobre Qwen/Qwen3.5-2B-Base: los benchmarks mostrados son los de la model card de la familia y pueden no reflejar exactamente el comportamiento de este checkpoint.
- No se detallan los datos de fine-tuning del autor, por lo que se desconoce si el ajuste ha introducido sesgos o degradado capacidades.
- Riesgo de alucinación propio de un modelo de 2B: la precisión factual y la coherencia en razonamientos largos son inferiores a modelos de 7B-70B; conviene validación humana en producción.
- Los idiomas concretos dentro de los 201 declarados no están listados; puede haber degradación en lenguas con pocos datos.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene revisar la licencia enlazada del modelo base (`Qwen/Qwen3.5-2B/blob/main/LICENSE`) por si impone condiciones adicionales en la redistribución.
- La ventana de 262.144 tokens no garantiza retención efectiva de información en toda la ventana; la degradación en ventanas muy largas no está documentada.
- El tamaño del repositorio (4,6 GB) asume precisión bf16; para despliegue en CPU o GPUs pequeñas será necesario cuantizar y verificar compatibilidad con el framework elegido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Donatme/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Blog de la familia Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
