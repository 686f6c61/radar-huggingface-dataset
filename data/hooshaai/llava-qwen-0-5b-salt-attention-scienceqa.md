# Hooshaai/llava-qwen-0.5b-salt-attention-scienceqa

## Resumen

`llava-qwen-0.5b-salt-attention-scienceqa` es un checkpoint de investigación publicado por Hooshaai dentro del proyecto NeuralOps, que aplica una cirugía de atención ("attention surgery") al modelo multimodal LLaVA-Interleave-Qwen-0.5B de LLaVA-HF. El objetivo no es tanto maximizar el rendimiento como demostrar que es posible sustituir las proyecciones lineales estándar de la atención por módulos SALTAttention (basados en SVD), comprimir el modelo y recuperar parte del rendimiento perdido mediante destilación de conocimiento.

El modelo base es un VLM de tipo LLaVA: torre de visión SigLIP congelada, proyector MLP de 2 capas y decodificador Qwen2 de 24 capas con dimensión oculta 1024 y 16 cabezas de atención (head_dim 64). La cirugía afecta a 18 de las 24 capas del decodificador, dejando 6 capas cuadráticas intactas como anclas, y el artefacto resultante pesa 46,40 MB en safetensors FP16 frente a los 1,66 GB del modelo base completo (una reducción del 97,3 %).

Es relevante para desarrolladores e investigadores interesados en compresión de modelos multimodales, técnicas de SVD aplicadas a atención y pipelines de destilación sobre modelos pequeños de visión-lenguaje. El checkpoint está evaluado únicamente en el subconjunto con imagen de ScienceQA (validación), con una precisión del 33,12 % y una perplejidad de 3,04.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (SigLIP vision tower + MLP projector + decodificador Qwen2 de 24 capas) con módulos SALTAttention en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base se etiqueta como 0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, delta quirúrgico de 46,40 MB) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre de visión SigLIP de 27 capas congelada, un proyector multimodal MLP de 2 capas y un decodificador Qwen2 de 24 capas con D=1024, H=16 y head_dim=64. Sobre esa base se aplica una cirugía de atención con el operador `salt_attention` (familia SVD), que reemplaza las proyecciones lineales estándar por `SALTLinear`. El alcance de la cirugía es de 18 de las 24 capas del decodificador (esquema `hybrid_3_1`), manteniendo intactas 6 capas cuadráticas ancla en los índices [3, 7, 11, 15, 19, 23], así como los MLP, embeddings, el proyector multimodal y la torre de visión.

El entrenamiento se realizó en dos etapas (Stage 1: 133 pasos; Stage 2: 162 pasos; total 295 pasos) con destilación de conocimiento desde el modelo profesor, sobre un subconjunto de ScienceQA con imagen. Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de VRAM de 16.489 MB y una duración total de 120,4 s. El resultado: la precisión pasa del 31,25 % en zero-shot al 33,12 % tras destilación (+1,87 puntos), y la perplejidad baja de 14,07 a 3,04, acercándose al profesor (63,75 % de precisión y 2,45 de PPL). El artefacto serializado contiene 606 tensores en `attention_weights.safetensors` y un manifiesto `surgical_manifest.json` con `schema_version=neuralops.surgery/v2`.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales sobre contenido STEM (ScienceQA), incluyendo selección de opción y razonamiento breve.
- Soporte de conversación multi-turno mediante plantilla de chat incluida (`chat_template.json`).
- Procesamiento de imágenes con preprocesador propio (`preprocessor_config.json`).
- Capacidad de operar como checkpoint modular: los pesos guardados son un delta quirúrgico que debe cargarse con la API de NeuralOps (`load_surgeried_model`) sobre el modelo base.
- No dispone de tool calling, function calling, agentes, modo thinking ni capacidades de audio según la información disponible.

## Casos de uso

- Investigación en compresión de atención: sirve como referencia reproducible para medir el impacto de sustituir proyecciones lineales por módulos SVD en un VLM pequeño, comparando precisión y perplejidad antes y después de la destilación.
- Evaluación de pipelines de destilación de conocimiento: el par profesor/alumno y las métricas pre/post-KD permiten validar recetas de KD sobre modelos multimodales de menos de 1B de parámetros.
- Prototipado de asistentes educativos STEM: para preguntas visuales de ciencias en inglés sobre imágenes de ScienceQA, el modelo puede integrarse en demos de bajo coste con 46 MB de pesos delta.
- Benchmarking de operadores de atención: el zoo de atención de NeuralOps permite comparar `salt_attention` frente a otras variantes sobre la misma base LLaVA-Qwen-0.5B.
- Experimentos de despliegue en hardware limitado: al ocupar un artefacto de 46,40 MB, es viable cargarlo en GPUs de consumo para pruebas de inferencia multimodal.
- Estudio de trade-offs de compresión: útil para analizar cuánta precisión se pierde al pasar de 1,66 GB a 46,40 MB (−97,3 %) y cuánto se recupera con KD.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Metrica | Profesor (base) | Zero-shot / pre-KD | Final / post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagen, validación) | 63,75 | 31,25 | 33,12 | +1,87 |
| Perplejidad en ScienceQA (subconjunto con imagen, validación) | 2,45 | 14,07 | 3,04 | −11,03 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento usó un pico de 16.489 MB en una RTX 3090 (24 GB). El artefacto delta pesa 46,40 MB, pero la inferencia requiere cargar también el modelo base (`llava-hf/llava-interleave-qwen-0.5b-hf`, 1,66 GB en FP16).
- GPU recomendadas: RTX 3090 (24 GB) fue la usada para el entrenamiento; por tamaño del modelo base, cabría en GPUs de consumo con 8-12 GB en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores, aunque no hay mediciones publicadas de inferencia.
- Opciones de despliegue: la model card solo documenta la carga mediante la API de NeuralOps (`neuralops.hub.load_surgeried_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-salt-attention-scienceqa` | ~0.5B (base) | No disponible | 33,12 % accuracy (validación, subconjunto con imagen) | MIT | Hugging Face (60 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0.5B | No disponible | 63,75 % accuracy (profesor, según el autor) | No disponible en la información | Hugging Face |
| Otros VLM de ~0.5B (p. ej. variantes LLaVA-Qwen) | ~0.5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y al checkpoint evaluado; no hay datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La precisión final (33,12 %) está muy lejos del profesor (63,75 %); es un checkpoint experimental, no apto para producción sin validación adicional.
- Evaluado solo en el subconjunto con imagen de ScienceQA en inglés; no hay evidencia de generalización a otras tareas multimodales.
- El checkpoint es un delta quirúrgico: no es autocontenido y requiere el modelo base y la librería `neuralops` para cargarse.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre ScienceQA, puede heredar sesgos del dataset.
- Riesgo de alucinación: no evaluado en la información disponible.
- Licencia MIT, pero el enlace de licencia apunta al repositorio de NeuralOps; verificar compatibilidad con el modelo base antes de uso comercial.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`).
- No se documentan cuantizaciones ni opciones de despliegue estándar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-salt-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación SALTAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/salt_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
