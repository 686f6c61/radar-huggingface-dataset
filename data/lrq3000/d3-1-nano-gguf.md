# lrq3000/d3.1-nano-GGUF

## Resumen

d3.1-nano-GGUF es un repositorio de Hugging Face creado por el usuario lrq3000 que estaba destinado a alojar una conversión a formato GGUF del modelo `vllm-sr/d3.1-nano`, un modelo de decisión (zero-shot classification) basado en `Qwen/Qwen3.5-2B`. Sin embargo, en el momento de la consulta no contiene ningún archivo de pesos GGUF publicado: la conversión quedó bloqueada por una incompatibilidad entre el checkpoint original y el conversor de llama.cpp/Unsloth.

El modelo upstream es un modelo multimodal de 2,21B parámetros (incluyendo un codificador visual de 0,33B) con arquitectura `Qwen3_5Model`, capaz de procesar texto, JSON, imágenes y vídeos, y de emitir decisiones de tipo Choice, Yes/No y Score. Su relevancia radica en su uso como modelo de decisión ligero y de bajo coste, pero el repositorio GGUF en sí no es utilizable actualmente.

La ficha describe tanto el estado del repositorio GGUF como las características conocidas del modelo upstream, ya que el repositorio no aporta pesos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5Model (modelo de decisión con `attention_mode: prefix_bidir`, `pooling: last`, `prompt: d3`) |
| Parametros totales | 2,21B (incluye codificador visual de 0,33B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (planificado, no publicado); int8 con SmoothQuant y BF16 en Flide; FP8 no soportado en GPUs no Ada/Hopper/Blackwell |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (no publicado); pesos originales en Hugging Face (safetensors, según el repositorio upstream) |

## Arquitectura y entrenamiento

El modelo upstream `vllm-sr/d3.1-nano` se basa en `Qwen/Qwen3.5-2B` con arquitectura `Qwen3_5Model` y 2,21B parámetros totales, de los cuales 0,33B corresponden a un codificador visual. Incorpora un `decision_config.json` que declara `attention_mode: "prefix_bidir"`, `pooling: "last"` y `prompt: "d3"`, lo que define su comportamiento como modelo de decisión con atención bidireccional de prefijo y pooling sobre el último token. Acepta entradas de texto/JSON, imágenes y vídeos, y produce decisiones de tipo Choice, Yes/No y Score.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el modo de atención `prefix_bidir`, que no está soportado por el conversor de llama.cpp para checkpoints `d3-code-readout-v1` (solo acepta `attention_mode == "noncausal_full_attention"`), lo que impide la conversión a GGUF. El runtime nativo es Flide 0.2.5, que detecta `prefix_bidir` y carga los pesos originales de Hugging Face.

## Capacidades

- Clasificación zero-shot y toma de decisiones con tipos Choice, Yes/No y Score.
- Procesamiento multimodal: entradas de texto, JSON, imágenes y vídeos.
- Soporte de prompts estructurados con el prompt `d3`.
- Ejecución nativa mediante Flide 0.2.5 (runtime específico para modelos de decisión).
- Cuantización int8 con calibración SmoothQuant en el backbone Qwen3.5.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Clasificación de listados de productos: el modelo puede evaluar entradas de texto o JSON y emitir decisiones binarias (Yes/No) o de elección entre categorías, útil en pipelines de moderación o filtrado de catálogo.
- Búsqueda de compras con validación: en el benchmark local se incluye un caso de búsqueda de compras en inglés (`en_wanted_reject`) donde el modelo decide si una oferta coincide con la intención del usuario.
- Verificación visual de cajas y objetos: gracias a su codificador visual de 0,33B, puede clasificar imágenes de cajas o productos en tareas de inspección automatizada.
- Enrutamiento de consultas en asistentes: como modelo de decisión ligero, puede determinar si una consulta debe escalarse a otro modelo o responderse directamente.
- Filtrado de contenido en tiempo real: con latencias medianas de 45 ms en int8 para texto, es adecuado para clasificación de flujos de texto de baja latencia.
- Análisis de vídeo de corta duración: el soporte de vídeo permite tareas de decisión sobre clips, aunque con latencias mayores (753 ms medianos en int8 para imágenes).
- Evaluación de calidad en pipelines de datos: puede puntuar (Score) muestras de texto o imagen para seleccionar datos de entrenamiento.

## Benchmarks y rendimiento

Mediciones locales publicadas en la model card sobre los pesos originales de Hugging Face (no sobre GGUF), con un benchmark sintético fijo de 10 casos (8 listados de texto, 2 imágenes de cajas; prompt E0), 3 ensayos por caso, en una NVIDIA GeForce RTX 3060 Laptop de 6 GB, WSL2, PyTorch 2.15.0+cu132 y Flide 0.2.5:

| Configuracion Flide | Exactitud | Mediana texto | Mediana imagen | Pico GPU | Pico RSS | Arranque |
|---|---:|---:|---:|---:|---:|---:|
| BF16, `--no-cuda-graphs` | 1,00 | 189 ms | 991 ms | 5822 MiB | 6,44 GB | 20,7 s (cache caliente) |
| int8, `--no-cuda-graphs` | 0,90 | 45 ms | 753 ms | 4118 MiB | 6,43 GB | 22,4 s (cache caliente) |

Notas adicionales de la model card: BF16 con CUDA graphs por defecto no alcanzó estado saludable en 600 s y saturó la GPU de 6 GB (`max_gpu_used_mib` 5970), por lo que fue necesario `--no-cuda-graphs`. La cuantización FP8 fue rechazada en esa GPU (`RuntimeError: qwen3_5: FP8 needs float8 products (NVIDIA Ada, Hopper or Blackwell), not cuda:0`). La cuantización int8 funciona con calibración SmoothQuant (96 pesos, 16 peticiones de calibración). El único error en int8 fue el caso `en_wanted_reject`, clasificado como oferta con `noul` 0,53 en lugar de por debajo de 0,5.

No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5822 MiB en BF16 y 4118 MiB en int8 (medidos en el benchmark local con Flide).
- GPU recomendadas: RTX 3060 Laptop 6 GB funciona con `--no-cuda-graphs`; GPUs Ada, Hopper o Blackwell son necesarias para FP8.
- Cabe en GPU de consumo de 6 GB o superior, aunque con margen ajustado en BF16.
- Opciones de despliegue: Flide 0.2.5 es el runtime nativo recomendado para los pesos originales; llama.cpp y Unsloth no soportan actualmente `prefix_bidir`, por lo que no pueden cargar estos checkpoints como GGUF.
- Latencia y throughput: medianas de 189 ms (texto) y 991 ms (imagen) en BF16; 45 ms (texto) y 753 ms (imagen) en int8. El arranque es de unos 20-22 s con caché caliente. No se proporciona throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3.1-nano (upstream) | 2,21B (0,33B vision) | no disponible | Decisión multimodal zero-shot | Apache-2.0 | Pesos en HF, runtime Flide |
| d3.1-nano-GGUF (este repo) | 2,21B | no disponible | Decisión multimodal | Apache-2.0 | Sin pesos GGUF publicados |
| Qwen/Qwen3.5-2B | ~2B | no disponible | LLM base multimodal | no disponible | Disponible en HF |

No se dispone de comparativas de rendimiento con otros modelos de decisión en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene ningún archivo de pesos GGUF: no es utilizable para inferencia con llama.cpp ni con Ollama.
- La conversión está bloqueada por la incompatibilidad de `attention_mode: "prefix_bidir"` con el conversor de llama.cpp (que solo acepta `noncausal_full_attention`).
- Forzar la conversión editando `attention_mode` cambiaría la semántica de atención y no es una conversión soportada.
- El CLI `unsloth export` falló en el entorno local por ausencia de PyTorch y un error de `from_pretrained`.
- En BF16 con CUDA graphs por defecto el modelo no alcanzó estado saludable en 600 s sobre 6 GB.
- FP8 no está soportado en GPUs no Ada, Hopper o Blackwell.
- La cuantización int8 introduce errores de clasificación (exactitud 0,90 frente a 1,00 en BF16 en el benchmark sintético).
- No hay información sobre sesgos, riesgo de alucinación, cobertura de idiomas ni longitud de contexto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo upstream debe obtenerse de su repositorio original.
- No se documenta soporte de tool calling ni de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lrq3000/d3.1-nano-GGUF
- Modelo upstream: https://huggingface.co/vllm-sr/d3.1-nano (revisión `b7b1be1c6856c965d8ace1efee278669ac815599`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
