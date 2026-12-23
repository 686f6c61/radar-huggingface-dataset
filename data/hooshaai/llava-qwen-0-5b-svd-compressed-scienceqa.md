# Hooshaai/llava-qwen-0.5b-svd-compressed-scienceqa

## Resumen

`llava-qwen-0.5b-svd-compressed-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante técnicas de cirugía de atención con descomposición SVD truncada (`SVDCompressedAttention`) y destilación de conocimiento. Lo publica el autor Hooshaai dentro del ecosistema NeuralOps, una librería experimental orientada a modificar componentes internos de modelos preentrenados en lugar de reentrenarlos por completo.

El modelo combina una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, 16 cabezas, head_dim=64) del que se han comprimido 18 de las 24 capas de atención, dejando seis capas ancla sin modificar en los índices [3, 7, 11, 15, 19, 23]. El resultado es un artefacto de pesos de 58,79 MB (frente a 1,66 GB del modelo base en FP16, una reducción del 96,5 %) evaluado sobre el subconjunto con imágenes de ScienceQA.

Su relevancia es fundamentalmente metodológica: demuestra que es posible reducir drásticamente el peso de un VLM pequeño mediante SVD sobre las proyecciones de atención y recuperar parte de la precisión perdida con destilación, todo entrenado en una única RTX 3090 en 120,6 segundos. No obstante, la precisión final (43,75 %) queda muy por debajo del profesor original (63,75 %), por lo que debe entenderse como un experimento de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) |
| Parametros totales | No disponible de forma explícita; el modelo base es de aproximadamente 0,5B y el artefacto serializado pesa 58,79 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, `attention_weights.safetensors`, 426 tensores, solo atención y layernorms del decodificador) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM que empareja una torre SigLIP congelada de 27 capas con un decodificador Qwen2 de 24 capas. La cirugía se aplica sobre 18 de las 24 capas de atención (`hybrid_3_1`), sustituyendo la atención multi-cabeza estándar por `SVDCompressedAttention`: proyecciones de atención con descomposición SVD truncada, adaptadores LoRA entrenables, soporte de GQA y RoPE, y residuos dispersos opcionales. Se mantienen congelados la torre de visión, el proyector multimodal, los MLP del decodificador, los embeddings y seis capas ancla cuadráticas en los índices 3, 7, 11, 15, 19 y 23.

El entrenamiento se realizó en dos etapas sobre el dataset `derek-thomas/ScienceQA`: 64 pasos en la etapa 1 y 103 pasos en la etapa 2, un total de 167 pasos de optimización en 120,6 segundos sobre una NVIDIA GeForce RTX 3090 con un pico de 16.872 MB de VRAM. El proceso combina compresión SVD con destilación de conocimiento desde el modelo profesor (`llava-hf/llava-interleave-qwen-0.5b-hf`), lo que permitió recuperar parte de la precisión perdida tras la compresión: la precisión pasó de 39,38 % en zero-shot previo a la destilación a 43,75 % tras ella, y la perplejidad bajó de 4,36 a 3,13. El profesor original alcanzaba 63,75 % de precisión y 2,45 de perplejidad.

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text) y respuesta a preguntas visuales de tipo STEM, entrenado específicamente sobre ScienceQA.
- Razonamiento multimodal básico sobre diagramas y figuras científicas del subconjunto con imágenes de ScienceQA.
- Conversación de un solo turno o multi-turno mediante la plantilla de chat incluida (`chat_template.json`).
- Capacidad de responder con formato de opción múltiple (letra de opción) según la instrucción del prompt, tal como se muestra en el ejemplo de uso de la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no dispone de modo de pensamiento explícito, visión adicional ni audio.

## Casos de uso

- Investigación sobre compresión de modelos multimodales: sirve como caso reproducible para estudiar cuánto rendimiento se pierde al aplicar SVD truncada sobre las proyecciones de atención de un VLM de 0,5B y cuánto se recupera con destilación de conocimiento.
- Evaluación comparativa de técnicas de "attention surgery": permite medir el impacto de `SVDCompressedAttention` frente a otras variantes del zoo (por ejemplo, atención cuadrática o híbrida) sobre un benchmark controlado como ScienceQA.
- Prototipado rápido en entornos con recursos muy limitados: con un artefacto de 58,79 MB y entrenamiento en una RTX 3090, es útil para experimentar con VLM en máquinas de gama media o incluso en GPUs de consumo con poca VRAM.
- Clasificación asistida de preguntas visuales de ciencias en contextos educativos controlados: puede utilizarse en demos de respuesta a preguntas de opción múltiple sobre diagramas STEM, siempre que el dominio esté cerca de ScienceQA.
- Generación de datasets sintéticos o aumentación de datos: sirve como generador débil de respuestas visuales para filtrar o preetiquetar ejemplos antes de una revisión humana.
- Referencia para pipelines de destilación: el código y los manifiestos (`surgical_manifest.json`, `training_metrics.json`) pueden reutilizarse como plantilla para aplicar el mismo flujo de compresión a otros VLM de la familia LLaVA-Qwen.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card, sobre el subconjunto con imágenes de ScienceQA (split de validación):

| Metrica | Profesor (base) | Pre-destilacion (zero-shot) | Final (post-destilacion) | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 39,38 | 43,75 | +4,37 |
| Perplejidad | 2,45 | 4,36 | 3,13 | -1,23 |

Los valores de precisión (43,75 %) y perplejidad (3,13) están marcados como no verificados (`verified: false`) en el `model-index`. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Dado que el artefacto serializado ocupa 58,79 MB en FP16 y el modelo base es de aproximadamente 0,5B, la inferencia completa (incluyendo torre de visión y proyector) debería caber holgadamente en GPUs de consumo, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: el autor reporta entrenamiento en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 16.872 MB de VRAM. Para inferencia no se especifican GPU recomendadas.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no hay confirmación oficial en la model card.
- Opciones de despliegue: la model card utiliza la API pública `neuralops.hub.load_surgeried_model` de la librería NeuralOps. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos (solo atención comprimida, no un checkpoint completo) sugiere que no es directamente compatible con esos motores sin reconstruir el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision ScienceQA (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-svd-compressed-scienceqa` | ~0,5B (artefacto 58,79 MB) | No disponible | 43,75 % | MIT | Hugging Face (35 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % | No disponible en la informacion | Hugging Face |
| Otras variantes del zoo NeuralOps | No disponible | No disponible | No disponible | MIT (segun repo NeuralOps) | No disponible |

El modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` supera al checkpoint comprimido en 20 puntos porcentuales de precisión sobre ScienceQA, a cambio de un artefacto 28,94 veces mayor en disco. No se dispone de datos de otros modelos comparables de la misma categoría (VLM de ~0,5B afinados en ScienceQA) en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy inferior al modelo profesor: 43,75 % frente a 63,75 % en ScienceQA, lo que limita su uso en aplicaciones reales que requieran respuestas fiables.
- El checkpoint solo contiene pesos de atención y layernorms del decodificador (426 tensores, `attention_only_fp16`), no un modelo completo; requiere cargar el modelo base y aplicar el manifiesto de cirugía mediante NeuralOps.
- Entrenado exclusivamente sobre ScienceQA en inglés, por lo que el dominio y el idioma están fuertemente restringidos; no se garantiza un comportamiento correcto fuera de ese dominio.
- No hay información sobre sesgos, tasas de alucinación ni evaluación fuera del benchmark declarado.
- La evaluación está marcada como no verificada (`verified: false`) en el `model-index`; los números proceden únicamente del autor.
- La librería NeuralOps es experimental y no está integrada en los motores de despliegue habituales (vLLM, TGI, llama.cpp, Ollama), lo que complica su puesta en producción.
- Aunque la licencia es MIT, la model card apunta a un enlace de licencia en el repositorio de GitHub de NeuralOps; conviene revisar los términos exactos antes de un uso comercial.
- El número de descargas (35) y de likes (0) indica un modelo con muy poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-svd-compressed-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de SVDCompressedAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_compressed.py
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
