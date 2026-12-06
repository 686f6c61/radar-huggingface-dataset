# mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1 es un ajuste fino del modelo Qwen2.5-3B-Instruct desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko. El modelo aplica lo que el autor denomina "cirugía Lancet", un proceso de eliminación quirúrgica de la dirección de rechazo (abliteración) con preservación de norma y proyección bidireccional, seguido de un entrenamiento GRPO con compuertas para reducir el "slop" (texto genérico de relleno) y exportado como checkpoint en FP8 (E4M3) listo para proveedores de inferencia.

El objetivo declarado es ofrecer un modelo de 3.000 millones de parámetros sin rechazos innecesarios, con salidas más concisas y directas, manteniendo intactas las capacidades de razonamiento, JSON y tool calling del modelo base. Se distribuye con pesos safetensors y una escalera completa de cuantizaciones GGUF en un repositorio complementario, lo que facilita su despliegue en vLLM, llama.cpp, Ollama, LM Studio y MLX sin necesidad de código personalizado ni `trust_remote_code`.

La relevancia actual radica en su enfoque de despliegue ligero (cabe en GPU de consumo) y en que el autor publica evaluaciones sobre un conjunto propio de 3.566 prompts con vLLM. No obstante, conviene tratar con cautela las afirmaciones de rendimiento: los benchmarks declarados son autoinformados, no verificados, y algunos resultados (GSM8K con 0 de coincidencia estricta) sugieren limitaciones importantes en matemáticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino de Qwen2.5-3B-Instruct |
| Parámetros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantización | FP8 (E4M3) en el checkpoint principal; GGUF con IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en el repositorio complementario |
| Idiomas soportados | inglés, chino y ruso (según la model card); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2, un transformer decoder-only con atención de múltiples cabezas y RoPE, sin mezcla de expertos. Sobre esa base, el autor aplica el motor Lancet, descrito como una cirugía de subespacio que preserva la norma y proyecta en dos direcciones para identificar y neutralizar la dirección de rechazo, en lugar de una abliteración ingenua. Posteriormente se finaliza con un entrenamiento GRPO con compuertas orientado a reducir el "slop", y se exporta como checkpoint FP8 (E4M3) compatible con vLLM y proveedores de OpenRouter.

El autor menciona tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases adicionales de RLHF o DPO más allá del GRPO citado. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La model card advierte que las cuantizaciones uniformes de terceros pueden degradar la ortogonalidad del subespacio Lancet y recomienda usar la escalera GGUF oficial protegida por CKA.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones, con un modo "terse-think" mencionado como preset personalizable.
- Generación de código y soporte de tool calling / function calling (etiquetas de la model card: agentic, tool-use, coding).
- Capacidades agénticas y de razonamiento multi-paso.
- Salidas estructuradas tipo JSON, según el autor.
- Multilingüe limitado a inglés, chino y ruso.
- Modo sin rechazos (abliterated/uncensored): reduce las negativas automáticas del modelo base.
- Reducción de "slop": salidas menos genéricas y con menos relleno.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistencia conversacional sin fricción: el modelo puede mantener diálogos multi-turno evitando rechazos innecesarios en consultas legítimas, gracias a la cirugía de la dirección de rechazo aplicada sobre el modelo base.
- Generación de código en pipelines de desarrollo: su soporte de tool calling y su tamaño de 3B permiten integrarlo en flujos de CI/CD o asistentes de IDE con latencia baja y requisitos de VRAM moderados.
- Agentes automatizados de múltiples pasos: las etiquetas agentic y tool-use indican que puede encadenar llamadas a herramientas, adecuado para orquestadores ligeros en entornos con presupuesto de GPU limitado.
- Extracción de datos estructurados: la preservación de salidas JSON declarada por el autor lo hace apto para tareas de parsing y transformación de documentos en producción.
- Despliegue en local o en el borde: con cuantización Q4_K_M o IQ4_XS cabe en GPU de consumo, lo que permite prototipado y demos sin infraestructura en la nube.
- Escritura creativa y generación de contenido: la evaluación EQ-Bench Creative Writing & Slop reporta una tasa de slop y rechazo de 0, lo que sugiere utilidad para redacción con menos tópicos repetitivos.
- Evaluación comparativa de técnicas de abliteración: investigadores pueden usar este checkpoint como referencia para estudiar el efecto de la cirugía Lancet frente a la abliteración convencional.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, ejecutados con vLLM sobre Tenet OpenEvals):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,0 |
| GSM8K | Accuracy | 0,0 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

El autor también cita una evaluación de terceros ("Model Fight Card 16", división Minors) en la que el modelo habría quedado primero con 90 HP, 21 de 22 escapes y 22 de 22 artefactos clasificables, por delante de referencias como Qwen3-0.6B, Llama-3.2-1B, Gemma-3-4B, DeepSeek-R1-1.5B y SmolLM3-3B. Estos datos proceden de una fuente externa no revisada por pares y deben interpretarse con cautela. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en FP8 (E4M3), alrededor de 2-2,5 GB en Q4_K_M y cerca de 1,8-2 GB en IQ4_XS, según el tamaño del checkpoint y la cuantización.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con vLLM; RTX 4090, RTX 3090 o RTX 4080 para inferencia local con buena latencia.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más, incluidas RTX 3060, RTX 4060 y similares, usando cuantizaciones GGUF.
- Opciones de despliegue: vLLM (formato FP8), llama.cpp, Ollama, LM Studio y MLX; también compatible con proveedores de OpenRouter.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 | 3,09 B | no disponible | Apache 2.0 | Ajuste sin rechazos y sin slop sobre Qwen2.5-3B | Hugging Face, GGUF, FP8 |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (modelo base) | Apache 2.0 | Modelo instructivo generalista | Hugging Face, amplia adopción |
| Llama-3.2-3B-Instruct | 3,21 B | 131.072 tokens | Llama 3.2 Community License | Modelo instructivo generalista | Hugging Face, ecosistema amplio |
| Gemma-3-4B | 4 B (aprox.) | no disponible | Gemma Terms of Use | Modelo instructivo multimodal | Hugging Face |

La comparación directa de rendimiento no es posible con los datos disponibles, ya que el autor no publica resultados frente a estos modelos en benchmarks estándar verificados. La ventaja principal de Tenet-3B es su licencia Apache 2.0 permisiva y su orientación a despliegues sin rechazos, frente a las licencias con restricciones de Llama y Gemma.

## Limitaciones y advertencias

- Los benchmarks son autoinformados y no verificados; el resultado de GSM8K (0 de coincidencia estricta, 0,45 en extracción flexible) indica un rendimiento matemático muy débil y poco fiable.
- El proceso de abliteración puede degradar capacidades de razonamiento y aumentar la probabilidad de respuestas inapropiadas o dañinas, ya que elimina mecanismos de rechazo del modelo base.
- Riesgo de alucinación inherente a un modelo de 3B, especialmente en tareas de conocimiento factual y matemáticas.
- Idiomas soportados limitados a inglés, chino y ruso; el castellano no figura entre los idiomas declarados, por lo que su calidad en español no está garantizada.
- No se especifica la longitud de contexto efectiva del ajuste; conviene validarla empíricamente antes de usarla en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en dominios sensibles.
- La model card advierte que las cuantizaciones uniformes de terceros pueden degradar el modelo; se recomienda la escalera GGUF oficial.
- El ecosistema del autor (tenet-lab, onlymodels.gg) es de un único investigador y no cuenta con validación independiente por pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Repositorio GGUF complementario: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Space de auditoría FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Discusión con resultados de evaluación: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1/discussions/1
- Model Fight Card 16: https://onlymodels.gg/cards/2026-11-20.html
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
