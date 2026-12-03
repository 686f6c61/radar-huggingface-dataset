# CodeImageGen/Pictor-27B-ablation-IR

## Resumen

Pictor-27B-ablation-IR es un modelo de generación de imágenes basado en código, desarrollado por CodeImageGen, que aborda la generación texto-a-imagen de una forma poco convencional: en lugar de producir píxeles directamente, el modelo escribe un programa JavaScript que, al renderizarse en un Chrome headless, da lugar a la imagen final. El modelo parte de Qwen/Qwen3.8-27B (26.895.998.464 parámetros reales según los pesos safetensors) y se ha afinado mediante SFT seguido de GRPO con una recompensa basada únicamente en la imagen renderizada (IR, image-only reward).

Esta variante concreta es un modelo de ablación del paper "Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards" (arXiv:2612.02434), no el modelo publicado por el autor. Su propósito es servir de comparación experimental: el juez de la recompensa ve solo la imagen renderizada, sin acceso al código intermedio. El modelo principal recomendado por el autor es Pictor-27B.

Es relevante ahora porque propone un paradigma alternativo a los difusores y a los modelos autorregresivos de píxeles: la imagen como artefacto de un programa ejecutable, lo que en teoría permite control composicional explícito y trazabilidad del resultado. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-27B, familia qwen3_5_text) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16, pesos fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye model-mtp.safetensors opcional para decodificación especulativa) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.8-27B, con pesos fusionados en fp16. El entrenamiento consta de dos fases: un ajuste supervisado (SFT) sobre datos de generación de programas JavaScript para prompts de texto, seguido de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization). En esta ablación concreta, la función de recompensa es IR (image-only reward): el juez evalúa únicamente la imagen renderizada, sin considerar el código generado. El checkpoint publicado corresponde al paso 250 de GRPO.

La innovación técnica central es el enfoque code-based image generation: el modelo no genera píxeles sino un programa JavaScript que se ejecuta en un navegador headless (Chrome) para producir la imagen. El repositorio incluye además un cabezal MTP (multi-token prediction) opcional en `model-mtp.safetensors` para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (más allá de la existencia del dataset Pictor-SFT-35k) ni detalles sobre el pipeline de RLHF/DPO.

## Capacidades

- Generación de programas JavaScript a partir de prompts de texto, orientados a producir imágenes al renderizarse.
- Generación texto-a-imagen mediante ejecución del código en Chrome headless.
- Decodificación especulativa opcional mediante el cabezal MTP incluido.
- Conversacional (tag `conversational` en Hugging Face).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en generación de imágenes basada en código: comparar la recompensa image-only (IR) frente a variantes PR y avgR del mismo paper para estudiar cómo afecta la señal de recompensa a la calidad del código generado y de la imagen resultante.
- Reproducción de experimentos del paper: usar este checkpoint como baseline de ablación junto a Pictor-27B, Pictor-27B-ablation-PR y Pictor-27B-ablation-avgR para validar los resultados de GenEval2.
- Generación de ilustraciones programáticas reproducibles: al ser la salida un programa JavaScript, el resultado es inspeccionable, versionable y editable, lo que encaja en flujos donde se necesita trazabilidad del artefacto generado.
- Prototipado de gráficos vectoriales o composiciones geométricas: el enfoque basado en código permite construir figuras con parámetros explícitos (posiciones, colores, formas) en lugar de píxeles opacos.
- Evaluación de pipelines de renderizado headless: sirve para probar la infraestructura de Chrome headless y el entorno de ejecución descrito en el repositorio del proyecto.
- Estudio de decodificación especulativa con cabezal MTP: el archivo `model-mtp.safetensors` permite medir el impacto en latencia y throughput en este modelo concreto.
- Benchmarking de modelos code-to-image: como punto de comparación cuantitativo (GenEval2 GM 45.8, AM 75.0) frente a otros enfoques de generación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Pictor-27B-ablation-IR |
|---|---|---|
| GenEval2 | GM | 45.8 |
| GenEval2 | AM | 75.0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 54 GB solo para pesos (26.896 M de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. No se especifican requisitos oficiales.
- En GPU de consumo: no cabe en fp16 en tarjetas de 24 GB (RTX 4090); requeriría cuantización, de la que no se documentan opciones.
- Opciones de despliegue: transformers (librería declarada); el autor proporciona un script de evaluación (`python -m grpo.t2i.eval.generate_one`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Requiere además un entorno de renderizado con Chrome headless para convertir el código generado en imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-27B-ablation-IR | 26.9 B | no disponible | Code-based, recompensa IR | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-PR | no disponible | no disponible | Code-based, recompensa PR | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-avgR | no disponible | no disponible | Code-based, recompensa avgR | Apache-2.0 | Hugging Face |
| Pictor-27B | no disponible | no disponible | Code-based, modelo publicado | Apache-2.0 | Hugging Face |
| Pictor-9B | ~9 B | no disponible | Code-based | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, salvo la mención de los resultados GenEval2 de esta ablación.

## Limitaciones y advertencias

- Este checkpoint es un modelo de ablación experimental, no el modelo recomendado por el autor; para uso práctico debe emplearse Pictor-27B.
- La recompensa IR evalúa solo la imagen renderizada, lo que puede producir código poco legible, frágil o no generalizable aunque la imagen resultante sea aceptable.
- Dependencia crítica de un entorno de renderizado (Chrome headless) y del repositorio de código, que aún no está publicado ("coming soon"); sin él, el modelo no es directamente utilizable.
- Riesgo de alucinación en el código generado: programas que no renderizan, errores de JavaScript o resultados distintos a los esperados.
- No se documentan sesgos conocidos, cobertura idiomática ni limitaciones de contexto.
- Licencia Apache-2.0 permite uso comercial, pero al ser una versión modificada de Qwen3.8-27B conviene revisar también las condiciones del modelo base.
- Sin datos publicados de benchmarks más allá de GenEval2; no apto para decisiones de producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Modelo principal: https://huggingface.co/CodeImageGen/Pictor-27B
- Ablación PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Ablación avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-27B-SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2612.02434
- Página del proyecto: https://codeimagegen.github.io
