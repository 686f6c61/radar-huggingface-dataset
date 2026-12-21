# Hooshaai/llava-qwen-0.5b-performer-attention-scienceqa

## Resumen

llava-qwen-0.5b-performer-attention-scienceqa es un checkpoint experimental publicado por Hooshaai dentro del proyecto NeuralOps "Attention Surgery Zoo". Se trata de una cirugía de atención sobre el modelo base llava-hf/llava-interleave-qwen-0.5b-hf: un VLM multimodal formado por una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64). La modificación sustituye la auto-atención cuadrática de 18 de las 24 capas del decodificador por atención lineal Performer (FAVOR+, Fast Attention via Positive Orthogonal Random Features), manteniendo 6 capas ancla cuadráticas en los índices [3, 7, 11, 15, 19, 23] bajo un patrón híbrido 3:1.

El objetivo no es competir en calidad, sino servir como artefacto reproducible de investigación sobre compresión de atención y destilación de conocimiento: el checkpoint se entrenó mediante destilación offline con caché de representaciones en una RTX 3090 de 24 GB, sin VRAM del profesor en la GPU, y se evaluó en el subconjunto con imagen de ScienceQA (validación). El resultado es un paquete de solo 259,26 MB de pesos frente a los 1,66 GB del base en FP16, una reducción del 84,8 %.

Es relevante ahora porque documenta de forma transparente el coste de calidad de sustituir atención cuadrática por lineal en un VLM pequeño: la precisión cae del 63,75 % del profesor al 31,25 % tras la destilación, y la perplejidad mejora de 242,44 a 4,08. Es, por tanto, un caso de estudio sobre el compromiso entre huella de memoria y fidelidad, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atención híbrida Performer lineal en 18/24 capas y cuadrática en 6 capas ancla |
| Parametros totales | No disponible de forma explícita; el base es un modelo de 0,5B y el artefacto guardado contiene 516 tensores (259,26 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en FP16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, solo delta de atención); sin GGUF ni otros formatos publicados |

## Arquitectura y entrenamiento

El modelo parte de llava-interleave-qwen-0.5b-hf, un VLM compuesto por una torre de visión SigLIP de 27 capas congelada, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y dimensión de cabeza 64. La cirugía reemplaza la auto-atención de 18 de las 24 capas del decodificador por PerformerAttention (familia linear, implementación FAVOR+ con características ortogonales positivas aleatorias). Las 6 capas restantes, en los índices [3, 7, 11, 15, 19, 23], conservan atención cuadrática como anclas bajo un patrón híbrido 3:1. Los componentes congelados y excluidos del guardado son la torre de visión SigLIP, el proyector multimodal, los MLP del decodificador y los embeddings; además se entrenaron y guardaron los layernorms del decodificador. El artefacto final contiene 516 tensores en FP16 con formato attention_only_fp16 y un manifiesto surgical_manifest.json con esquema neuralops.surgery/v2.

El entrenamiento es una destilación de conocimiento offline con caché de representaciones (arquitectura NeuralOps §21.1) ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM del profesor en la GPU. Se realizaron 151 pasos de optimización (53 en la etapa 1 y 98 en la etapa 2) en 120,5 segundos, con un pico de 13.612 MB de VRAM. El dataset de evaluación es derek-thomas/ScienceQA, subconjunto con imagen de validación. No se documenta el número de tokens de entrenamiento, la composición del dataset de destilación ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text): responde preguntas sobre contenido visual.
- Razonamiento visual de preguntas y respuestas de tipo STEM, orientado al dominio ScienceQA.
- Conversación multimodal con plantilla de chat (chat_template.json incluido).
- Capacidad de razonamiento de varios pasos limitada: el modelo es un decodificador de 24 capas y 1024 de dimensión, sin modo de pensamiento explícito.
- Soporte multilingüe: solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Visión: sí, a través de la torre SigLIP congelada y el proyector MLP.
- Audio: no disponible.

## Casos de uso

- Investigación sobre atención lineal en VLMs: el checkpoint sirve para reproducir y comparar el efecto de sustituir atención cuadrática por Performer FAVOR+ en un VLM de 0,5B, con un delta de precisión medido (−8,13 puntos frente al pre-KD y −32,5 puntos frente al profesor).
- Estudio de destilación con caché de representaciones: permite validar la metodología NeuralOps §21.1 de destilación offline sin VRAM del profesor, replicando los 151 pasos y el pico de 13,6 GB en una RTX 3090.
- Auditoría de artefactos quirúrgicos: el manifiesto surgical_manifest.json y el recuento de 516 tensores permiten verificar qué capas se modificaron y qué componentes quedaron congelados en un pipeline de auditoría de modelos.
- Prototipado de VLM de baja huella de memoria: el paquete de 259,26 MB (frente a 1,66 GB del base) es útil para pruebas de carga en entornos con almacenamiento o ancho de banda limitados, siempre que se acepte la pérdida de precisión.
- Evaluación comparativa de operadores de atención: al convivir 18 capas Performer y 6 capas cuadráticas, el modelo permite medir el impacto de la proporción híbrida 3:1 en tareas de razonamiento visual STEM.
- Docencia y divulgación técnica: sirve como ejemplo reproducible de cirugía de atención y de cómo la perplejidad (de 242,44 a 4,08) y la precisión (de 39,38 % a 31,25 %) pueden evolucionar en direcciones opuestas durante la destilación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), sobre ScienceQA, subconjunto con imagen de validación:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 39,38 | 31,25 | −8,13 |
| Perplejidad (PPL) | 2,45 | 242,44 | 4,08 | −238,36 |

Telemetría de entrenamiento declarada: RTX 3090 (24 GB), 151 pasos (53 etapa 1, 98 etapa 2), 120,5 s, pico de 13.612 MB de VRAM. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de pesos ocupa 259,26 MB en FP16, por lo que la inferencia completa (pesos + activaciones + torre de visión) debería caber con holgura en GPUs de 8-12 GB, aunque no se documenta una medición.
- GPU recomendadas: no disponible; el autor solo documenta la RTX 3090 (24 GB) para el entrenamiento, con pico de 13.612 MB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090 y en GPUs de gama media con 8-12 GB, aunque no hay medición publicada.
- Opciones de despliegue: la librería neuralops (load_surgeried_model desde neuralops.hub); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-performer-attention-scienceqa | ~0,5B (24 capas Qwen2, D=1024) | No disponible | 31,25 % accuracy, PPL 4,08 (validación, declarado) | MIT | Hugging Face (46 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (base/profesor) | ~0,5B | No disponible | 63,75 % accuracy, PPL 2,45 (según el autor) | No disponible en esta ficha | Hugging Face |
| Otros modelos de la Attention Surgery Zoo (NeuralOps) | No disponible | No disponible | No disponible | MIT (según el repositorio NeuralOps) | No disponible |

El único comparable directo documentado es el modelo base, que actúa como profesor y supera al checkpoint en 32,5 puntos de precisión en el mismo subconjunto. No se dispone de datos de otros VLMs de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión significativa: 31,25 % de accuracy frente al 63,75 % del profesor en ScienceQA, y caída de 8,13 puntos respecto al estado pre-KD.
- La perplejidad baja de 242,44 a 4,08 mientras la precisión cae, lo que indica que la destilación optimizó la fluidez del lenguaje a costa de la corrección de la respuesta; no debe interpretarse la PPL como señal de calidad.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de alucinación elevado en un VLM de 0,5B con atención lineal y precisión del 31 % en razonamiento visual STEM.
- Restricciones de licencia: MIT, uso comercial permitido, pero el modelo base y los componentes derivados pueden tener condiciones adicionales no detalladas en esta ficha.
- Dependencia de la librería neuralops: el checkpoint es un delta quirúrgico (attention_only_fp16) que requiere cargar el modelo base y aplicar el manifiesto; no es un paquete autónomo.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Artefacto de investigación: 46 descargas y 0 likes; sin verificación externa de los resultados (verified: false en el model-index).
- No se documentan cuantizaciones ni formatos alternativos, lo que limita el despliegue en entornos sin soporte de safetensors FP16.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-performer-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación PerformerAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/performer_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
