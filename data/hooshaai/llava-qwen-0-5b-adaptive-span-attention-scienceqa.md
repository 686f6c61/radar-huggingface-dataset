# Hooshaai/llava-qwen-0.5b-adaptive-span-attention-scienceqa

## Resumen

LLaVA-Qwen-0.5B con atención de span adaptativa aplicada a ScienceQA es un modelo de visión-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario Hooshaai bajo el marco NeuralOps. Combina un codificador visual SigLIP congelado, un proyector MLP multimodal de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16) en el que 18 de las 24 capas de atención han sido sustituidas por el operador subcuadrático `adaptive_span_attention` mediante una cirugía de atención con patrón híbrido 3:1.

El objetivo del modelo es evaluar cómo un mecanismo de atención de span adaptativo, de coste subcuadrático, gestiona el enrutamiento multimodal denso entre tokens visuales y textuales cuando se mantiene el tower de visión completamente congelado. Tras una destilación de conocimiento en dos etapas sobre el subconjunto con imagen del dataset ScienceQA, el modelo alcanza un 61,88 % de precisión visual, frente al 63,75 % del modelo profesor original, recuperando 23,13 puntos respecto al punto de partida sin destilar (38,75 %).

Es relevante ahora porque demuestra que es posible sustituir la mayoría de capas de atención cuadrática por operadores subcuadráticos en un VLM de 0,5B sin degradar gravemente el rendimiento en razonamiento visual, y porque los pesos de atención resultantes (459,16 MB en FP16) se cargan directamente sobre el modelo base congelado, lo que facilita la experimentación reproducible en una sola GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: codificador visual SigLIP + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas; 18/24 capas con `adaptive_span_attention` (patrón híbrido 3:1) |
| Parámetros totales | 0,5B (modelo base `llava-interleave-qwen-0.5b-hf`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en FP16; cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 459,16 MB en FP16) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con codificador visual SigLIP, proyector MLP multimodal de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024, 16 cabezas de atención y cabeza de 64 dimensiones. Sobre esa base se aplica una cirugía de atención: 18 de las 24 capas del decodificador se reemplazan por el operador `AdaptiveSpanAttention` (registrado como `adaptive_span_attention` en el `ATTENTION_REGISTRY` de NeuralOps), manteniendo 6 capas de anclaje cuadrático en las posiciones [3, 7, 11, 15, 19, 23] para preservar la capacidad de atención global.

El tower de visión y el proyector multimodal permanecen completamente congelados, de modo que el entrenamiento aísla el efecto del mecanismo subcuadrático en el enrutamiento cross-modal. La destilación se realiza sobre preguntas con imagen del dataset `derek-thomas/ScienceQA` en dos etapas (82 + 134 pasos, 216 en total), con una duración de 120,2 s y un pico de VRAM de 17 993 MB en una NVIDIA RTX 3090 de 24 GB. El resultado empaquetado incluye únicamente los pesos de atención y layernorm transplantados (459,16 MB en FP16), más configuraciones de processor/tokenizer y `training_metrics.json`.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) en inglés.
- Respuesta a preguntas visuales de razonamiento científico (ScienceQA).
- Razonamiento multimodal de un solo turno orientado a preguntas de opción múltiple con contexto visual.
- Conversación básica en inglés (pipeline `image-text-to-text`, etiqueta `conversational`).
- Integración con la API de NeuralOps Hub (`load_surgeried_model`) para carga directa de pesos quirúrgicos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni capacidades de audio.

## Casos de uso

- Evaluación de mecanismos de atención subcuadráticos: el modelo sirve como banco de pruebas reproducible para medir cómo `adaptive_span_attention` afecta al enrutamiento cross-modal con el tower de visión congelado, comparando contra el profesor original (63,75 % frente a 61,88 %).
- Investigación en eficiencia de atención: permite estudiar el compromiso entre coste cuadrático y subcuadrático en VLMs pequeños, con 18 capas sustituidas y 6 anclas cuadráticas como configuración de referencia.
- Respuesta a preguntas visuales educativas: adecuado para prototipos de tutores de ciencias que responden preguntas de opción múltiple sobre diagramas e imágenes de ScienceQA en inglés.
- Destilación de conocimiento multimodal: el pipeline de dos etapas y las métricas de telemetría (pasos, VRAM, duración) sirven de plantilla para destilar otros VLMs sobre datasets con imagen.
- Despliegue ligero en GPU de consumo: con 0,5B de parámetros y pesos FP16 de 459 MB para la parte de atención, cabe en GPUs de 8-24 GB para experimentación local.
- Integración en pipelines de NeuralOps: la carga mediante `load_surgeried_model` facilita la evaluación automatizada de variantes de atención dentro de un zoo de operadores.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el subconjunto con imagen de `derek-thomas/ScienceQA`, split de validación:

| Métrica | Profesor (`llava-interleave-qwen-0.5b`) | Zero-shot sin destilar (`adaptive_span_attention`) | Destilado (`adaptive_span_attention`) | Delta |
|---|---:|---:|---:|---:|
| Precisión visual ScienceQA (%) | 63,75 | 38,75 | 61,88 | +23,13 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 3,62 | 2,27 | -1,35 |

Telemetría de entrenamiento: 216 pasos de optimización (82 en etapa 1, 134 en etapa 2), 120,2 s de duración, pico de 17 993 MB de VRAM en RTX 3090 24 GB, timestamp 2026-11-11T04:38:10Z.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 requiere aproximadamente 1-2 GB de VRAM; el pico registrado durante el entrenamiento fue de 17 993 MB en RTX 3090 24 GB.
- GPU recomendadas: NVIDIA RTX 3090 (usada en el entrenamiento), RTX 4090, A100, H100; cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para inferencia en FP16.
- Cabe en GPU de consumo: sí, en RTX 3060/3070/3080/3090/4060/4070/4080/4090 con margen amplio.
- Opciones de despliegue: carga mediante `transformers` (`LlavaForConditionalGeneration` + `apply_qwen_attention_surgery`) o mediante la API `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScienceQA visual (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`llava-qwen-0.5b-adaptive-span-attention-scienceqa`) | 0,5B | No disponible | 61,88 | MIT | Hugging Face (74 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 | No disponible en la información | Hugging Face |
| Modelo base sin destilar con `adaptive_span_attention` | 0,5B | No disponible | 38,75 | MIT | Derivado del mismo repo |

No se dispone de datos de benchmarks de otros VLMs de 0,5B comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Entrenado únicamente sobre el subconjunto con imagen de ScienceQA, por lo que el dominio de generalización es limitado a preguntas visuales de ciencias.
- Riesgo de alucinación inherente a VLMs pequeños de 0,5B, especialmente fuera del dominio de entrenamiento.
- La precisión visual (61,88 %) es inferior a la del profesor (63,75 %), con una caída de 1,87 puntos atribuible a la cirugía de atención.
- La longitud de contexto no está documentada; no debe asumirse una ventana larga.
- Los pesos publicados son solo de atención y layernorm (459,16 MB); es obligatorio cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugía de atención antes de cargar el checkpoint.
- Las métricas de benchmarks están marcadas como no verificadas (`verified: false`) en el model-index.
- La librería `neuralops` y el script `apply_qwen_attention_surgery` son dependencias externas al ecosistema estándar de transformers; su mantenimiento y compatibilidad no están garantizados.
- Licencia MIT permite uso comercial, pero el modelo base y el dataset ScienceQA tienen sus propias condiciones que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-adaptive-span-attention-scienceqa
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `AdaptiveSpanAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/adaptive_span_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
