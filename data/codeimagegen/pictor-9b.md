# CodeImageGen/Pictor-9B

## Resumen

Pictor-9B es un modelo de generación de imágenes por código desarrollado por CodeImageGen, un grupo de investigación vinculado al paper "Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards" (arXiv:2612.02434). A diferencia de los modelos text-to-image convencionales que producen píxeles directamente, Pictor-9B genera un programa JavaScript que, al renderizarse en un navegador Chrome headless, produce la imagen final. Este enfoque híbrido entre razonamiento de código y síntesis visual es la propuesta central del modelo.

El modelo parte de Qwen3.5-9B (8.953.803.264 parámetros reales según safetensors) y se entrena en dos fases: primero con SFT sobre programas de profesor y después con GRPO usando una recompensa denominada IPR (image+program reward) que evalúa conjuntamente la calidad del programa generado y de la imagen renderizada. Es la variante de 9B de la familia Pictor, que incluye también Pictor-27B y varias ablaciones.

Su relevancia radica en que demuestra que un modelo de ~9B puede abordar la generación de imágenes a través de código ejecutable, lo que abre la puerta a imágenes editables, deterministas y auditables, a diferencia de los modelos de difusión puros. La licencia Apache-2.0 y el formato safetensors lo hacen apto para uso comercial e investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B), entrenado con SFT + GRPO |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en fp16, merged weights) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors` para decodificación especulativa) |

## Arquitectura y entrenamiento

Pictor-9B es un fine-tune de Qwen3.5-9B, un transformer decoder-only de ~9B parámetros. El entrenamiento se realiza en dos etapas: una fase de SFT (supervised fine-tuning) sobre programas de profesor, probablemente derivados del dataset Pictor-SFT-35k, seguida de una fase de GRPO (Group Relative Policy Optimization) con la recompensa IPR que combina la calidad del programa JavaScript generado con la de la imagen resultante tras renderizarse en Chrome headless.

La innovación técnica principal es el propio paradigma de generación de imágenes por código: el modelo no produce píxeles, sino un programa ejecutable. Adicionalmente, el repositorio incluye un head MTP (`model-mtp.safetensors`) para decodificación especulativa, lo que sugiere optimizaciones de latencia en inferencia. Los pesos se distribuyen en fp16 con pesos fusionados (merged weights). No se dispone de información sobre el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de imágenes mediante código JavaScript renderizable en Chrome headless.
- Generación de texto y razonamiento heredados del modelo base Qwen3.5-9B.
- Generación de código en JavaScript orientada a la síntesis visual (formas, colores, composición).
- Decodificación especulativa opcional mediante el head MTP incluido.
- Soporte conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Generación de ilustraciones y diagramas reproducibles: el modelo escribe un programa JavaScript que, al ejecutarse, produce la imagen; esto permite versionar, auditar y modificar la imagen editando el código, algo imposible con modelos de difusión.
- Prototipado rápido de assets visuales en pipelines de desarrollo: al integrarse en un flujo con Chrome headless, se pueden generar iconos, banners o ilustraciones de forma determinista y automatizada dentro de un CI/CD.
- Generación de gráficos técnicos y visualizaciones: el enfoque basado en código facilita producir diagramas con parámetros explícitos (colores, formas, posiciones) que pueden validarse programáticamente.
- Investigación en generación de imágenes basada en código: sirve como baseline reproducible para comparar con Pictor-27B y las ablaciones publicadas (IR, PR, avgR).
- Educación y demostraciones: permite mostrar cómo un LLM puede razonar sobre código ejecutable para producir resultados visuales, útil en docencia de IA generativa.
- Generación de imágenes editables en producción: al ser el output un programa, los equipos pueden aplicar transformaciones posteriores (cambiar paleta, reescalar, localizar textos) sin regenerar la imagen desde cero.
- Experimentación con decodificación especulativa: el head MTP permite estudiar y medir aceleraciones en inferencia sobre un modelo de 9B.

## Benchmarks y rendimiento

| Benchmark | Pictor-9B |
|---|---|
| GenEval2 GM | 38.4 |
| GenEval2 AM | 69.7 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para uso cómodo.
- GPU recomendadas: A100 (40/80 GB), H100, L40S, RTX 4090 (24 GB) para fp16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El renderizado adicional en Chrome headless añade un coste no cuantificado en la información proporcionada.
- La decodificación especulativa con `model-mtp.safetensors` puede reducir latencia, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-9B | 8,95B | no disponible | Generación de imagen por código JS | Apache-2.0 | Hugging Face |
| Pictor-27B | no disponible | no disponible | Generación de imagen por código JS | Apache-2.0 (según base) | Hugging Face |
| Pictor-9B-SFT | no disponible | no disponible | Variante solo SFT | Apache-2.0 (según base) | Hugging Face |
| Qwen3.5-9B | ~9B | no disponible | LLM base (texto) | Apache-2.0 | Hugging Face |

No se dispone de comparativas numéricas de rendimiento frente a modelos de difusión (p. ej. SDXL, FLUX) ni frente a otros modelos code-based en la información proporcionada.

## Limitaciones y advertencias

- El modelo depende de un renderizador externo (Chrome headless) y de un entorno de ejecución no publicado aún ("Code coming soon"), lo que limita su reproducibilidad inmediata.
- Solo se han publicado dos métricas (GenEval2 GM y AM); no hay evaluación de sesgos, robustez ni alucinación visual.
- Al generar código ejecutable, existe riesgo de programas inválidos, no deterministas o con errores de renderizado.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- No se especifica la longitud de contexto, lo que dificulta planificar prompts largos o composiciones complejas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-9B y del renderizador Chrome.
- El modelo es un fine-tune de investigación con solo 1 like y ~1.085 descargas en el momento de la consulta; madurez y soporte comunitario limitados.
- No hay información sobre cuantizaciones oficiales, lo que puede complicar el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/CodeImageGen/Pictor-9B
- Paper: https://arxiv.org/abs/2612.02434
- Página del proyecto: https://codeimagegen.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pictor-27B: https://huggingface.co/CodeImageGen/Pictor-27B
- Pictor-27B-ablation-IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Pictor-27B-ablation-PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Pictor-27B-ablation-avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-27B-SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
