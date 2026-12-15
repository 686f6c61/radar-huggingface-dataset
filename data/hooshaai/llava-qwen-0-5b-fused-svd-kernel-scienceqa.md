# Hooshaai/llava-qwen-0.5b-fused-svd-kernel-scienceqa

## Resumen

`llava-qwen-0.5b-fused-svd-kernel-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una técnica de cirugía de atención y compresión por SVD que el autor denomina `fused_svd_kernel` (`FusedSVDKernelAttention`, familia `svd`). El modelo combina una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), y ha sido ajustado y destilado sobre el subconjunto con imágenes de ScienceQA en su split de validación.

Lo relevante de este checkpoint no es su rendimiento absoluto, sino el enfoque de ingeniería: el autor sustituye las capas de atención cuadrática en 18 de las 24 capas del decodificador por módulos de atención lineal basados en SVD, manteniendo seis capas ancla cuadráticas en los índices `[3, 7, 11, 15, 19, 23]` bajo un patrón `hybrid_3_1`. El resultado es un artefacto de pesos de 144,23 MB (frente a los 1,66 GB del base en FP16, una reducción del 91,5 %), lo que reduce drásticamente los requisitos de almacenamiento y memoria.

El modelo está pensado como pieza de una "Attention Surgery Zoo" del proyecto NeuralOps, con fines de investigación en compresión de modelos multimodales y destilación de representaciones offline, más que como un asistente visual de propósito general. La precisión declarada en ScienceQA (31,25 %) frente al 63,75 % del profesor indica una degradación sustancial tras la cirugía, aunque la perplejidad mejora de forma notable tras la destilación (de 12.161,91 a 3,25).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con atención lineal SVD en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de ~0,5B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 144,23 MB) + tokenizer BPE y ficheros de configuración |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, una arquitectura LLaVA interleaved que empareja un codificador visual SigLIP (27 capas, congelado) con un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas. Sobre esa base, el autor aplica una cirugía de atención con el operador `fused_svd_kernel` en 18 de las 24 capas del decodificador, bajo un esquema híbrido `hybrid_3_1`: se sustituyen las atenciones cuadráticas por módulos de atención lineal basados en descomposición SVD, dejando intactas seis capas ancla cuadráticas en los índices 3, 7, 11, 15, 19 y 23. La torre de visión, el proyector multimodal, los MLP del decodificador y los embeddings permanecen congelados y excluidos del artefacto guardado.

El entrenamiento se realizó mediante destilación de representaciones offline (NeuralOps Offline Representation Caching Architecture, §21.1) sobre el dataset `derek-thomas/ScienceQA`, con 244 pasos de optimización repartidos en dos etapas (96 + 148), una duración total de 120,3 s y un pico de VRAM de 17.472 MB en una NVIDIA GeForce RTX 3090 (24 GB), sin VRAM de profesor en GPU. Los únicos componentes modificados y serializados son las atenciones de las 18 capas indicadas más los layernorm del decodificador entrenados.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales sobre contenido STEM, entrenado específicamente en el subconjunto con imágenes de ScienceQA.
- Razonamiento visual de un solo turno orientado a preguntas de ciencia (física, biología, química, geografía, etc., según la taxonomía de ScienceQA).
- Soporte conversacional básico mediante plantilla de chat (`chat_template.json`).
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento explícito ni procesamiento de audio.

## Casos de uso

- Investigación en compresión de modelos multimodales: el checkpoint sirve como referencia reproducible de cómo afecta la sustitución de atención cuadrática por atención lineal SVD en un VLM de 0,5B, permitiendo comparar precisión (31,25 %) y perplejidad (3,25) frente al profesor y frente a variantes del zoo.
- Evaluación de técnicas de destilación offline: el autor documenta que la destilación con caché de representaciones reduce la perplejidad de 12.161,91 a 3,25 en 244 pasos y 120,3 s en una RTX 3090, por lo que el modelo es un caso de estudio útil para validar pipelines de Knowledge Distillation sin VRAM de profesor.
- Despliegue en entornos con restricciones severas de almacenamiento: el artefacto de 144,23 MB (frente a 1,66 GB del base) permite empaquetar un VLM en dispositivos edge o contenedores pequeños donde el modelo original no cabe, aceptando la pérdida de precisión asociada.
- Prototipado de asistentes educativos de ciencia: para preguntas de ScienceQA con imagen en inglés, el modelo puede integrarse como baseline de bajo coste en demos de VQA educativa antes de escalar a modelos mayores.
- Benchmarking de operadores de atención: al exponer el operador `fused_svd_kernel` como módulo reutilizable, el checkpoint permite medir latencia y calidad de atención lineal en arquitecturas Qwen/LLaMA dentro de un pipeline de investigación.
- Validación de reproducibilidad de cirugía de atención: el repositorio incluye `surgical_manifest.json` con la topología exacta de capas modificadas, lo que facilita replicar la cirugía sobre otros checkpoints del zoo (DistilBERT, RoBERTa, GPT-2 Conv1D, Qwen/LLaMA).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (Image-Bearing STEM Subset, validation) | 63,75 | 33,75 | 31,25 | -2,50 |
| Perplejidad (PPL) en ScienceQA (Image-Bearing STEM Subset, validation) | 2,45 | 12.161,91 | 3,25 | -12.158,66 |

Telemetría de entrenamiento declarada: 244 pasos (etapa 1: 96, etapa 2: 148), 120,3 s de duración total, pico de VRAM de 17.472 MB en RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de pesos ocupa 144,23 MB en FP16, por lo que la inferencia completa (torre SigLIP + decodificador Qwen2 0,5B) debería caber holgadamente en GPUs consumer de 8 GB o menos, aunque el autor no publica cifras de VRAM de inferencia.
- GPU recomendadas: el autor valida el entrenamiento en NVIDIA GeForce RTX 3090 (24 GB); para inferencia no se especifican modelos recomendados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM dado el tamaño de 0,5B y el artefacto de 144 MB, aunque no hay medición publicada.
- Opciones de despliegue: el autor documenta carga mediante la API pública de NeuralOps Hub (`neuralops.hub.load_surgeried_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint parcial (solo atenciones modificadas + layernorms) requiere recomponerlo con el modelo base antes de usar frameworks estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-fused-svd-kernel-scienceqa` | ~0,5B (base) | No disponible | 31,25 % accuracy / 3,25 PPL en ScienceQA validation (declarado) | MIT | Hugging Face, 53 descargas, 1 like |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | 63,75 % accuracy / 2,45 PPL en ScienceQA validation (según el autor) | No disponible en la información proporcionada | Hugging Face |
| Otras variantes del Attention Surgery Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT (según LICENSE del repo NeuralOps) | Repositorio NeuralOps |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (VLM de ~0,5B como SmolVLM o Qwen2-VL-0.5B) porque la información proporcionada no incluye sus métricas en ScienceQA.

## Limitaciones y advertencias

- Degradación de precisión: la accuracy en ScienceQA cae del 63,75 % del profesor al 31,25 % tras la cirugía y la destilación, lo que supone una pérdida de más de la mitad del rendimiento; no es apto para uso en producción sin validación adicional.
- El checkpoint es parcial: solo contiene las atenciones modificadas de 18/24 capas y los layernorm entrenados; requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar, por lo que no es autocontenido en frameworks estándar.
- Idioma: solo inglés; no hay evidencia de capacidades multilingües.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar casos de uso con conversaciones largas o documentos extensos.
- Sesgos y alucinaciones: no hay evaluación de sesgos ni de tasa de alucinación; al estar ajustado únicamente sobre ScienceQA, es esperable un sobreajuste al dominio STEM y un comportamiento pobre fuera de él.
- Licencia MIT: permite uso comercial según el texto de la licencia, pero el modelo base y el dataset ScienceQA tienen sus propias condiciones que deben verificarse por separado.
- Métricas no verificadas: los resultados de benchmarks están marcados como `verified: false` en el `model-index`; son cifras declaradas por el autor y no han sido reproducidas de forma independiente.
- Librería `neuralops`: el modelo depende de una librería no estándar (`neuralops`) y de un repositorio externo (`tahamajs/NeuralOps`), lo que añade riesgo de mantenimiento y de compatibilidad a largo plazo.
- Número de descargas muy bajo (53) y un solo like: no hay evidencia de adopción comunitaria ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-fused-svd-kernel-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador `fused_svd_kernel`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
