# Hooshaai/llava-qwen-0.5b-rpc-attention-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-rpc-attention-scienceqa` es un checkpoint experimental de vision-language model publicado por el autor Hooshaai dentro del proyecto NeuralOps. Deriva de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de 2 capas y decodificador Qwen2 de 24 capas, D=1024, H=16, head_dim=64) y aplica una cirugía de atención consistente en sustituir la atención cuadrática estándar por el operador `rpc_attention` (Random Projection Compressed Attention, familia linear) en 18 de las 24 capas del decodificador, dejando 6 capas ancla cuadráticas en los índices [3, 7, 11, 15, 19, 23].

El modelo se ha ajustado y destilado sobre el subconjunto con imagen de ScienceQA (validación) y se distribuye como delta quirúrgico de solo 87,14 MB en safetensors FP16, frente a los 1,66 GB del base en FP16 (reducción del 94,9 %). Es relevante como artefacto de investigación reproducible sobre compresión de atención en VLMs pequeños, no como modelo listo para producción: la precisión declarada en ScienceQA es del 30,00 %, muy por debajo del 63,75 % del profesor.

La ficha refleja únicamente los datos publicados en la model card y en el model-index; cualquier parámetro no documentado se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención híbrida: 18/24 capas con `rpc_attention` (linear) y 6 capas cuadráticas ancla [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el base `llava-interleave-qwen-0.5b-hf` ronda los 0,5B en el decodificador. El delta guardado contiene 876 tensores (87,14 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | MIT (enlace a LICENSE del repositorio NeuralOps) |
| Formato de pesos | `attention_weights.safetensors` (delta quirúrgico FP16, `weights_format=attention_only_fp16`) + `surgical_manifest.json` (schema `neuralops.surgery/v2`) + config/tokenizer estándar |

## Arquitectura y entrenamiento

La arquitectura base es LLaVA-Interleave con Qwen2-0.5B como decodificador de lenguaje. La cirugía sustituye la self-attention cuadrática por `rpc_attention` (RPCAttention, Random Projection Compressed Attention, familia linear) en 18 de las 24 capas, manteniendo 6 capas cuadráticas como anclas en los índices [3, 7, 11, 15, 19, 23] (esquema `hybrid_3_1`). Permanecen congelados y excluidos del artefacto la torre de visión SigLIP, el proyector multimodal, las MLPs del decodificador, los embeddings y las capas ancla. Solo se guardan las 18 capas modificadas de `self_attn` más los layernorms entrenados del decodificador.

El entrenamiento se realizó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de VRAM de 16.827 MB, 274 pasos de optimización (119 en la etapa 1 y 155 en la etapa 2) y una duración total de 120,1 s. El proceso combina ajuste sobre ScienceQA con destilación de conocimiento desde el profesor original: la perplejidad pasa de 6,10 en el estado pre-KD/zero-shot a 3,08 tras la destilación, mientras que la precisión cae de 41,88 % a 30,00 % respecto al estado intermedio y queda 33,75 puntos por debajo del profesor (63,75 %). La innovación técnica destacable es precisamente el operador de atención lineal comprimido y el formato de delta quirúrgico reproducible con manifiesto.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM, orientada al formato de opción múltiple de ScienceQA.
- Razonamiento visual básico sobre figuras y diagramas científicos, con calidad limitada (30 % de precisión en el subconjunto evaluado).
- Conversación multimodal de un solo turno o multi-turno mediante plantilla de chat (`chat_template.json`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles: solo inglés.
- No se documentan modos especiales (thinking, audio, vídeo) ni decodificación especulativa.

## Casos de uso

- Investigación en compresión de atención: el checkpoint permite reproducir el experimento de sustituir atención cuadrática por `rpc_attention` en un VLM de 0,5B y medir el impacto en perplejidad y precisión sobre ScienceQA, comparando con el profesor.
- Docencia y divulgación sobre cirugía de modelos: el delta de 87,14 MB con manifiesto `neuralops.surgery/v2` sirve para explicar cómo se serializan solo las capas modificadas de un transformer multimodal.
- Prototipado de pipelines VLM en hardware muy limitado: al cargarse como delta sobre el base, el artefacto ocupa menos de 0,1 GB y permite experimentar en GPUs de gama media o incluso inferencia en CPU con el base cuantizado aparte.
- Evaluación comparativa de operadores lineales: útil como punto de referencia en estudios de atención lineal frente a alternativas como sliding window o atención dispersa, siempre que se asuma la caída de precisión.
- Generación de datos sintéticos de bajo coste para tareas de opción múltiple sobre imágenes: con supervisión humana en el bucle, puede preetiquetar preguntas de ScienceQA para revisión posterior.
- Integración en cuadernos de investigación reproducibles: la API pública `load_surgeried_model` del hub NeuralOps permite cargar el checkpoint en scripts de evaluación sin gestionar manualmente los pesos del base.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) sobre ScienceQA, subconjunto con imagen, split de validación:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta final vs. profesor |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 41,88 | 30,00 | -33,75 |
| Perplejidad | 2,45 | 6,10 | 3,08 | +0,63 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el entrenamiento consumió un pico de 16.827 MB en una RTX 3090 con el base completo más el proceso de destilación; la inferencia del base de 0,5B en FP16 debería situarse en el rango de 2-4 GB, pero es una estimación no confirmada por el autor.
- GPU recomendadas: el autor solo documenta la RTX 3090 (24 GB) para entrenamiento. No hay recomendaciones de GPU para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM al cargar el base en FP16, aunque no está verificado en la model card.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model` con PyTorch y PIL. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un delta quirúrgico con atención lineal personalizada, la carga en motores estándar requeriría el código de `neuralops/layers/linear/rpc_attention.py`.
- Latencia y throughput: no disponibles. El único dato temporal es la duración del entrenamiento (120,1 s para 274 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-rpc-attention-scienceqa` | ~0,5B (decodificador) | No disponible | 30,00 % accuracy, PPL 3,08 (validación, subconjunto con imagen) | MIT | Hugging Face, 38 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B (decodificador) | No disponible | 63,75 % accuracy, PPL 2,45 (mismo split, según el autor) | No disponible en la información | Hugging Face |
| `llava-hf/llava-1.5-7b-hf` | ~7B | No disponible | No disponible | No disponible en la información | Hugging Face |
| `Qwen/Qwen2-VL-2B-Instruct` | ~2B | No disponible | No disponible | No disponible en la información | Hugging Face |

La comparativa se limita al profesor y a alternativas de la misma familia; no se han publicado en la información disponible resultados de benchmarks de los modelos alternativos sobre el mismo split, por lo que la comparación de rendimiento solo es directa frente al profesor.

## Limitaciones y advertencias

- Caída de precisión severa: 30,00 % frente al 63,75 % del profesor en ScienceQA, una pérdida de 33,75 puntos. El modelo no es apto para uso en producción sin una evaluación adicional.
- El autor marca las métricas como `verified: false`; no hay verificación independiente de los resultados.
- Sesgos conocidos: no documentados. Al estar ajustado solo sobre ScienceQA en inglés, es probable un sesgo hacia el formato de opción múltiple y el dominio STEM escolar.
- Riesgo de alucinación: alto, coherente con una precisión del 30 % en preguntas visuales; las respuestas pueden ser plausibles pero incorrectas.
- Limitación de idioma: solo inglés; no se documenta comportamiento en castellano ni en otros idiomas.
- Limitación de contexto: la longitud de contexto no está documentada, lo que impide planificar casos de uso con entradas largas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base y los pesos del proyecto NeuralOps deben cumplir también sus propias licencias, no detalladas en la información disponible.
- Caveats de producción: el checkpoint es un delta quirúrgico (`attention_only_fp16`) que requiere cargar el base `llava-hf/llava-interleave-qwen-0.5b-hf` y el código de `neuralops` para el operador `rpc_attention`; no es un checkpoint autónomo cargable con `transformers` sin adaptación.
- El repositorio tiene 38 descargas y 0 likes; no hay evidencia de uso comunitario ni de mantenimiento continuado.
- El ejemplo de la model card apunta a `tahamajs/llava-qwen-0.5b-rpc-attention-scienceqa`, distinto del ID del repositorio (`Hooshaai/...`), lo que puede causar errores al seguir la guía de inicio rápido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-rpc-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador `rpc_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/rpc_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
