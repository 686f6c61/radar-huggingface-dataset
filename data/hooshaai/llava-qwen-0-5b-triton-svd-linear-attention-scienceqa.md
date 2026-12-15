# Hooshaai/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa

## Resumen

`llava-qwen-0.5b-triton-svd-linear-attention-scienceqa` es un checkpoint experimental de visión-lenguaje publicado por Hooshaai dentro del proyecto NeuralOps, orientado a la técnica de "atención quirúrgica" (attention surgery). Se deriva del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM de aproximadamente 0,5 mil millones de parámetros que combina una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64).

La particularidad del checkpoint es que sustituye la atención cuadrática estándar en 18 de las 24 capas del decodificador por un operador de atención lineal acelerado con Triton y proyecciones SVD de bajo rango (`TritonSVDLinearAttention`), manteniendo 6 capas de anclaje cuadráticas en un patrón híbrido 3:1. Tras un proceso de destilación de conocimiento de 200 pasos sobre ScienceQA, el modelo alcanza un 41,88 % de precisión y una perplejidad de 3,26 en el subconjunto con imágenes de validación, frente a un 63,75 % del profesor original.

Su relevancia radica en que demuestra una metodología reproducible de compresión y cirugía de atención sobre modelos multimodales: el artefacto de pesos serializado ocupa 49,73 MB frente a los 1,66 GB del base en FP16, una reducción del 97,1 %. Es, por tanto, más un caso de estudio de investigación que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención lineal Triton+SVD en 18/24 capas y anclajes cuadráticos en [3, 7, 11, 15, 19, 23] |
| Parámetros totales | ~0,5 mil millones (modelo base); el artefacto quirúrgico guarda 228 tensores de atención en FP16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos guardados en FP16 safetensors) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 49,73 MB), con manifiesto `surgical_manifest.json` (schema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf` y aplica una cirugía selectiva sobre el decodificador: 18 de las 24 capas de self-attention se reemplazan por `TritonSVDLinearAttention`, un operador de atención lineal implementado en Triton que usa proyecciones de bajo rango obtenidas mediante SVD genuina, junto con RoPE, GQA y atención enmascarada. Las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) conservan atención cuadrática como anclajes, configurando un patrón híbrido 3:1. La torre de visión SigLIP, el proyector multimodal, los MLP del decodificador y los embeddings permanecen congelados y no se incluyen en el artefacto serializado.

El ajuste se realizó mediante destilación de conocimiento del modelo profesor en dos etapas (70 + 130 pasos, 200 en total) sobre el dataset `derek-thomas/ScienceQA`. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 11 749 MB, una duración total de 120,1 s y fecha de registro 2026-11-11. El checkpoint final guarda únicamente las 18 capas de atención modificadas más los layernorms del decodificador entrenados.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM, orientada al formato de opción múltiple de ScienceQA.
- Razonamiento multimodal básico sobre figuras, diagramas y elementos visuales de preguntas científicas.
- Conversación multi-turno según la plantilla de chat incluida (`chat_template.json`).
- Soporte de instrucciones en inglés únicamente.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Evaluación comparativa de operadores de atención lineal: el checkpoint sirve como referencia reproducible para medir la degradación de precisión al sustituir atención cuadrática por Triton+SVD en un VLM de 0,5 B, con cifras de partida (63,75 % profesor, 31,87 % zero-shot, 41,88 % post-KD).
- Investigación en destilación de conocimiento para modelos comprimidos: el par de métricas antes/después de KD (perplejidad 9,76 → 3,26) permite estudiar cuánto recupera la destilación tras una cirugía agresiva de atención.
- Prototipado de asistentes educativos STEM en inglés sobre preguntas con imagen, aprovechando que el modelo está ajustado específicamente al formato de ScienceQA.
- Benchmark de eficiencia de memoria: al ocupar 49,73 MB en disco frente a 1,66 GB del base, es útil para validar pipelines de carga modular y auditoría de artefactos en entornos con almacenamiento restringido.
- Estudio de arquitecturas híbridas de atención: el patrón 3:1 con anclajes cuadráticos en capas concretas permite analizar el impacto de la posición de las capas cuadráticas en la calidad final.
- Base para experimentos de "attention zoo": al estar integrado en NeuralOps, permite intercambiar operadores (familia `svd`) y comparar configuraciones sobre el mismo modelo base.
- Docencia y divulgación sobre cirugía de modelos: el manifiesto `surgical_manifest.json` y el desglose de componentes modificados/congelados facilitan explicar cómo se compone un checkpoint parcial.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imágenes, split de validación:

| Métrica | Profesor (base) | Zero-shot pre-KD | Final post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 31,87 | 41,88 | +10,01 |
| Perplejidad | 2,45 | 9,76 | 3,26 | -6,50 |

Telemetría de entrenamiento: 200 pasos (70 + 130), 120,1 s, pico de 11 749 MB de VRAM en RTX 3090.

## Requisitos de hardware

- El artefacto quirúrgico en disco ocupa 49,73 MB (pesos de atención en FP16); el paquete completo, 64,92 MB.
- Para inferencia completa hay que cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) y superponer las capas modificadas, por lo que la VRAM necesaria es la del base más el delta.
- Con ~0,5 B de parámetros en FP16, la inferencia cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; el entrenamiento documentado usó una RTX 3090 con 11,7 GB de pico.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5 B | no disponible | 63,75 % accuracy, PPL 2,45 (según el autor) | no disponible en la información | Hugging Face |
| `llava-qwen-0.5b-triton-svd-linear-attention-scienceqa` | ~0,5 B | no disponible | 41,88 % accuracy, PPL 3,26 | MIT | Hugging Face |
| Otros VLM de ~0,5 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida sustancial de precisión frente al profesor: 41,88 % frente a 63,75 % en ScienceQA, una caída de casi 22 puntos porcentuales.
- El checkpoint no es autocontenido: requiere cargar el modelo base y aplicar el delta quirúrgico mediante la librería NeuralOps (`load_surgeried_model`); sin ese flujo, los pesos de atención aislados no son utilizables.
- Solo inglés; no hay soporte multilingüe documentado.
- Ajustado exclusivamente a ScienceQA y al formato de opción múltiple; el rendimiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación no cuantificado; al ser un modelo de 0,5 B con atención lineal parcial, la coherencia en contextos largos es incierta.
- La longitud de contexto no está especificada, lo que dificulta planificar usos con entradas extensas.
- Los resultados de benchmarks están marcados como `verified: false`; son cifras declaradas por el autor.
- El repositorio tiene 57 descargas y 0 likes, sin validación de la comunidad.
- Licencia MIT, permisiva para uso comercial, pero el modelo base puede tener condiciones propias no reflejadas en esta ficha.
- No se documenta compatibilidad con ecosistemas estándar de inferencia (vLLM, llama.cpp, TGI), lo que limita su despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/triton_svd_linear_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
