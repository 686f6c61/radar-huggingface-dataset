# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix es una cuantización en bloque de coma flotante (`bfloat4_b`) del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, a su vez derivado de Qwen/Qwen3.6-35B-A3B. El trabajo lo firma el usuario hletrd y está orientado a su ejecución sobre aceleradores Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole) mediante el stack tt-metal/ttnn. La cuantización reduce el checkpoint a 20,991 GB, lo que facilita el despliegue en NPUs con presupuesto de memoria limitado.

Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, lo que lo sitúa en la categoría de modelos grandes pero eficientes en inferencia. La variante "Uncensored" elimina los filtros de rechazo del modelo original, y "Aggressive" indica un ajuste adicional orientado a respuestas más directas. Esta ficha se centra en la versión cuantizada para Tenstorrent, de solo texto (sin torre de visión ni capa MTP).

La relevancia de esta publicación radica en que demuestra la viabilidad de ejecutar modelos MoE de 35B en hardware de Tenstorrent con cuantización de 4 bits en bloque, manteniendo una fidelidad razonable frente al checkpoint de referencia (KL media de 0,04970 y 89,90% de coincidencia top-1 sobre 8.188 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención, Gated DeltaNet, expertos enrutados y expertos compartidos |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point) para atención, Gated DeltaNet, expertos enrutados y compartidos; `bf16` para puertas de expertos compartidos, `lm_head`, embeddings y normas |
| Idiomas soportados | no disponible (la evaluación de precisión usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-35B-A3B, un transformer MoE con 35B parámetros totales y unos 3B activos. La arquitectura incorpora mecanismos de atención estándar junto con capas Gated DeltaNet, expertos enrutados y expertos compartidos. La versión publicada por hletrd es una cuantización `bfloat4_b` (block-floating-point de 4 bits) realizada a partir del checkpoint de referencia `Q8_K_P` (hash `f12a584f`) del modelo HauhauCS Aggressive. Según la model card, la atención, Gated DeltaNet, los expertos enrutados y los expertos compartidos usan `bfloat4_b`, mientras que las puertas de expertos compartidos, `lm_head`, embeddings y normas permanecen en `bf16`; el mapa por proyección está en `quant4.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La variante "Uncensored" y "Aggressive" sugiere un ajuste fino posterior para eliminar rechazos, pero no se detallan los datos ni el procedimiento. La cuantización se validó midiendo divergencia KL y coincidencia top-1 frente al checkpoint `Q8_K_P` de referencia sobre 8.188 tokens de texto en inglés y coreano. Esta versión está recortada a solo texto: no incluye torre de visión ni capa MTP.

## Capacidades

- Generación de texto conversacional y de formato libre.
- Razonamiento y respuesta a preguntas en múltiples turnos (según el pipeline `text-generation` y `conversational`).
- Capacidad multilingüe: no confirmada oficialmente; la evaluación de precisión usa inglés y coreano.
- Modo "uncensored": el modelo no aplica los filtros de rechazo habituales del modelo original.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones con roles user/assistant.
- No incluye visión (torre de visión eliminada) ni capa MTP en esta versión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en NPUs de Tenstorrent (Blackhole/Wormhole): el checkpoint está cuantizado específicamente para el stack tt-metal/ttnn, por lo que es adecuado para entornos con aceleradores Tensix y presupuesto de memoria de ~21 GB.
- Investigación en cuantización de MoE: sirve como caso de estudio de cuantización `bfloat4_b` en bloque con métricas de fidelidad publicadas (KL y top-1) frente a una referencia `Q8_K_P`.
- Generación de texto en inglés y coreano: la evaluación de precisión cubre ambos idiomas, por lo que es una opción razonable para aplicaciones en esos idiomas.
- Prototipado de asistentes conversacionales sin filtros de rechazo: útil para investigación sobre comportamiento de modelos "uncensored" en entornos controlados.
- Evaluación comparativa de hardware: permite medir throughput y latencia de un MoE de 35B en NPUs Tensix frente a GPU.
- Integración con transformers: el checkpoint se carga con `AutoModelForCausalLM` y `AutoTokenizer` en `bfloat16`, lo que facilita su uso en pipelines existentes de Python.
- Experimentos de destilación o fine-tuning sobre un modelo MoE cuantizado de 4 bits en bloque.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al checkpoint `Q8_K_P` de referencia, medidas sobre 8.188 tokens de texto en inglés y coreano:

| Cuantización | Tamaño | KL media | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las comparativas completas se encuentran en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint cuantizado ocupa 20,991 GB; el repositorio completo pesa 69,3 GB. La carga en `bfloat16` con `device_map="auto"` puede requerir más memoria que el tamaño del checkpoint cuantizado.
- GPU recomendadas: no disponible en la información proporcionada. El modelo está orientado a NPUs Tensix de Tenstorrent (Blackhole, Wormhole) mediante tt-metal/ttnn.
- Cabe en GPU de consumo: no disponible; el tamaño de 20,991 GB del checkpoint cuantizado supera la VRAM de la mayoría de GPUs de consumo (por ejemplo, RTX 4090 con 24 GB), aunque la carga en `bfloat16` puede necesitar más.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained` con `dtype="bfloat16"`, `device_map="auto"`), stack tt-metal/ttnn para Tenstorrent. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix | 35B totales / ~3B activos (sin verificar) | no disponible | Apache 2.0 | Hugging Face, cuantizado `bfloat4_b` para Tensix |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / ~3B activos (sin verificar) | no disponible | no disponible | Hugging Face, checkpoint de referencia `Q8_K_P` |
| Qwen/Qwen3.6-35B-A3B | 35B totales / ~3B activos (sin verificar) | no disponible | no disponible | Hugging Face, modelo original |

Los tres modelos comparten la misma arquitectura MoE de 35B/3B; la diferencia principal es el nivel de cuantización y el ajuste "uncensored/aggressive". No se dispone de datos de rendimiento comparativo entre ellos más allá de las métricas de fidelidad de la cuantización.

## Limitaciones y advertencias

- La versión "Uncensored" elimina los filtros de rechazo; puede generar contenido sensible o inapropiado, lo que exige controles adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad.
- La cuantización `bfloat4_b` introduce pérdida de precisión (KL media 0,04970, top-1 89,90% frente a la referencia `Q8_K_P`).
- Esta versión es solo texto: no incluye torre de visión ni capa MTP, por lo que no soporta tareas multimodales.
- Idiomas soportados no confirmados oficialmente; la evaluación de precisión solo cubre inglés y coreano.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste "uncensored" pueden tener implicaciones legales o éticas según el uso.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Modelo base (HauhauCS): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Benchmarks completos: `BENCHMARKS.md` en el repositorio de Hugging Face
- Mapa de cuantización: `quant4.json` en el repositorio de Hugging Face
