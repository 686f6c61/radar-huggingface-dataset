# Hooshaai/llava-qwen-0.5b-regla-attention-scienceqa

## Resumen

`llava-qwen-0.5b-regla-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por Hooshaai dentro del proyecto NeuralOps. No es un modelo entrenado desde cero: es el resultado de una intervención quirúrgica sobre la atención del decodificador, sustituyendo parte de las capas de atención cuadrática por el operador `regla_attention` (ReGLAAttention, familia híbrida) y aplicando destilación de conocimiento posterior sobre el conjunto ScienceQA.

El objetivo del experimento es evaluar hasta qué punto se puede comprimir y alterar la atención de un VLM pequeño (0,5B de parámetros en el decodificador) manteniendo capacidades de razonamiento visual sobre preguntas de ciencia. El artefacto serializado pesa 402,31 MB frente a los 1,66 GB del modelo base en FP16, lo que supone una reducción del 76,4 % del peso en disco.

Su relevancia es principalmente metodológica: documenta de forma trazable qué capas se modificaron (18 de 24), qué componentes quedaron congelados (torre de visión SigLIP, proyector MLP, embeddings y MLPs del decodificador) y cómo evolucionan la precisión y la perplejidad antes y después de la destilación. El rendimiento final es modesto (38,75 % de precisión en el subconjunto con imagen de ScienceQA, frente al 63,75 % del modelo profesor), por lo que debe entenderse como una prueba de concepto de cirugía de atención, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con atención híbrida ReGLAAttention en 18 de 24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de la familia 0,5B (decodificador Qwen2 de 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors FP16 (`attention_weights.safetensors`, 840 tensores, formato `attention_only_fp16`) más manifiesto `surgical_manifest.json` (schema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es LLaVA interleaved sobre Qwen2-0.5B. La torre de visión SigLIP (27 capas) y el proyector multimodal de dos capas MLP permanecen congelados. El decodificador tiene 24 capas con dimensión oculta 1024, 16 cabezas de atención y `head_dim` de 64. La intervención quirúrgica afecta a 18 de las 24 capas (`hybrid_3_1`): en esas capas la atención cuadrática se sustituye por el operador ReGLAAttention (Refined Gated Linear Attention), de familia híbrida, mientras que se conservan como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23. También se entrenaron las `layernorm` del decodificador. Los MLPs, los embeddings y toda la parte de visión quedan excluidos del delta guardado.

El entrenamiento se realizó en dos etapas de destilación de conocimiento sobre `derek-thomas/ScienceQA`, con 332 pasos de optimización en total (102 en la etapa 1 y 230 en la etapa 2), una duración de 120,2 segundos y un pico de VRAM de 6823 MB en una NVIDIA GeForce RTX 3090 de 24 GB. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; el procedimiento documentado es destilación supervisada desde el modelo profesor.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes con contenido STEM: el pipeline declarado es `image-text-to-text`.
- Razonamiento multimodal de un solo turno orientado a preguntas de opción múltiple de ciencia (formato ScienceQA).
- Generación de texto condicionada por imagen mediante el template de chat incluido (`chat_template.json`).
- Soporte de conversación básica según la etiqueta `conversational` del repositorio.
- Capacidad multilingüe: limitada al inglés.
- No se documentan capacidades de tool calling, function calling, uso de agentes, modo de razonamiento explícito (etiquetas think), audio ni vídeo.

## Casos de uso

- Evaluación de técnicas de cirugía de atención: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atención cuadrática por atención lineal con compuertas en un VLM pequeño, comparando precisión y perplejidad antes y después de la destilación.
- Investigación en destilación de conocimiento multimodal: permite estudiar cuánto rendimiento se recupera con solo 332 pasos de destilación sobre un modelo ya degradado (de 32,50 % a 38,75 % de precisión).
- Prototipado de asistentes educativos de ciencia en inglés: para preguntas de opción múltiple sobre figuras y diagramas STEM en entornos de bajo presupuesto de cómputo, aceptando la precisión limitada del modelo.
- Docencia y divulgación sobre arquitecturas híbridas: el manifiesto `surgical_manifest.json` y el `config.json` permiten inspeccionar exactamente qué prefijos de tensor se modificaron, lo que resulta útil para explicar cómo se construye un delta de pesos.
- Pruebas de integración con la librería NeuralOps: el repositorio incluye un ejemplo de carga con `load_surgeried_model` y el pipeline de preprocesado de imagen, útil para validar flujos de carga de checkpoints parciales.
- Benchmarking interno de eficiencia de almacenamiento: con 402,31 MB frente a 1,66 GB del base, sirve para comparar estrategias de compresión de artefactos en repositorios de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`). Tarea: visual question answering sobre ScienceQA, subconjunto con imagen, split de validación.

| Metrica | Profesor (base) | Antes de destilacion | Final (publicado) | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 32,50 | 38,75 | +6,25 |
| Perplejidad | 2,45 | 14,87 | 3,20 | -11,67 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El entrenamiento consumió un pico de 6823 MB en una RTX 3090; la inferencia en FP16 de un modelo de la familia 0,5B con torre de visión SigLIP debería situarse por debajo de esa cifra, pero no se documenta.
- GPU recomendadas: el autor solo reporta entrenamiento en NVIDIA GeForce RTX 3090 (24 GB). No hay datos de despliegue en A100, H100 ni otras GPUs.
- GPU de consumo: cabe previsiblemente en GPUs de consumo con 8 GB o más de VRAM, aunque no se aporta medición directa.
- Opciones de despliegue: la única vía documentada es la librería NeuralOps (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; además, el artefacto contiene solo los pesos delta de atención, por lo que requiere el modelo base para funcionar.
- Latencia y throughput: no disponibles. El único dato temporal es la duración del entrenamiento (120,2 s para 332 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-regla-attention-scienceqa` (este) | Familia 0,5B (decodificador Qwen2) | No disponible | 38,75 % de precisión; PPL 3,20 | MIT | Hugging Face, requiere NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | Familia 0,5B | No disponible | 63,75 % de precisión; PPL 2,45 | No disponible en la información proporcionada | Hugging Face, transformers |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base es el dato más informativo: la cirugía de atención más la destilación reducen la precisión en 25 puntos porcentuales respecto al profesor, a cambio de un artefacto 4,23 veces más pequeño. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy inferior a la del modelo base: 38,75 % frente a 63,75 % en ScienceQA con imagen. No es adecuado para producción sin una validación adicional exhaustiva.
- Solo inglés: no hay soporte multilingüe documentado.
- Artefacto parcial: el repositorio contiene únicamente los pesos delta de atención (`attention_only_fp16`) y el manifiesto; es necesario el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir el modelo completo.
- Dependencia de una librería específica: la carga se documenta con `neuralops`, no con `transformers` estándar, lo que limita la portabilidad.
- Métricas no verificadas: los resultados del `model-index` tienen `verified: false` y proceden únicamente del autor.
- Riesgo de alucinación: no se ha evaluado en la información disponible; en un modelo de 0,5B con precisión del 38,75 % en su tarea objetivo, el riesgo es alto.
- Sesgos: no se documentan análisis de sesgos.
- Longitud de contexto: no disponible, lo que impide planificar usos con conversaciones largas o documentos extensos.
- Restricciones de licencia: MIT según la model card, con enlace a la licencia del repositorio NeuralOps; el uso comercial está permitido por la licencia, pero la calidad del modelo limita su aplicación real.
- Entrenamiento muy corto (332 pasos, 120,2 s): el ajuste está claramente orientado a un experimento de investigación, no a un modelo final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-regla-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA (derek-thomas): https://huggingface.co/datasets/derek-thomas/ScienceQA
- Implementación de `regla_attention` en NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/regla_attention.py
- Licencia (repositorio NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
