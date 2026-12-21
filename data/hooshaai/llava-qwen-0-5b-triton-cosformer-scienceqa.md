# Hooshaai/llava-qwen-0.5b-triton-cosformer-scienceqa

## Resumen

`llava-qwen-0.5b-triton-cosformer-scienceqa` es un checkpoint multimodal de tipo visión-lenguaje publicado por Hooshaai dentro del ecosistema NeuralOps. Parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con D=1024 y 16 cabezas) y aplica una cirugía de atención que sustituye la atención cuadrática por `TritonCosformerAttention`, una implementación de atención lineal acelerada con Triton y totalmente diferenciable con autograd, soporte de RoPE y atención enmascarada.

La modificación afecta a 18 de las 24 capas del decodificador (esquema `hybrid_3_1`), manteniendo seis capas de anclaje cuadráticas en los índices 3, 7, 11, 15, 19 y 23. El checkpoint resultante se evalúa en el subconjunto con imagen de ScienceQA (validación), donde declara un 42,50 % de precisión y una perplejidad de 3,17 tras destilación de conocimiento desde el modelo profesor.

Su relevancia es fundamentalmente metodológica: demuestra que es posible comprimir y modificar quirúrgicamente un VLM de 0,5B parámetros guardando solo los pesos de atención modificados (144,22 MB en safetensors FP16, frente a 1,66 GB del base completo, un 91,5 % menos), lo que facilita experimentar con operadores de atención alternativos en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre visual SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención lineal Triton Cosformer en 18/24 capas |
| Parámetros totales | No disponible de forma explícita; el modelo base es de aproximadamente 0,5B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en FP16 safetensors; el operador Triton es compatible con ejecución en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, solo atención modificada y layernorms del decodificador) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA interleaved de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre visual SigLIP congelada de 27 capas, un proyector multimodal de dos capas MLP y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim 64. Sobre esta base se aplica una "cirugía de atención" que reemplaza la atención cuadrática estándar por `TritonCosformerAttention` en 18 de las 24 capas del decodificador, bajo un esquema híbrido `hybrid_3_1` que conserva seis capas cuadráticas como anclas (índices 3, 7, 11, 15, 19 y 23). Los componentes congelados y excluidos del guardado son la torre visual SigLIP completa, el proyector multimodal, los MLP del decodificador, los embeddings y las seis capas de anclaje.

El entrenamiento se realizó en dos etapas (76 + 157 pasos, 233 en total) con destilación de conocimiento desde el modelo profesor, sobre el dataset `derek-thomas/ScienceQA`. La ejecución completa duró 120,3 segundos en una NVIDIA GeForce RTX 3090 con un pico de 12.465 MB de VRAM. El resultado es un artefacto de solo 144,22 MB (151.226.208 bytes) que contiene 174 tensores en FP16, frente a los 1,66 GB del modelo base completo. La innovación técnica principal es el operador Triton Cosformer: atención lineal con autograd completo, soporte de RoPE y máscara de atención, implementado en Triton para acelerar la inferencia en GPU.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales sobre contenido STEM (ciencia, tecnología, ingeniería y matemáticas) con formato de opción múltiple.
- Razonamiento multimodal básico sobre figuras, diagramas e ilustraciones científicas.
- Conversación multi-turno con plantilla de chat incluida (`chat_template.json`).
- Capacidad de sustituir atención cuadrática por atención lineal en 18/24 capas manteniendo el resto de la arquitectura intacta.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Modo de razonamiento extendido (etiquetas think), visión adicional o audio: no disponible.

## Casos de uso

- Evaluación de operadores de atención lineal en VLMs: el checkpoint permite comparar el rendimiento de `TritonCosformerAttention` frente a atención cuadrática estándar en un modelo pequeño y reproducible, útil para investigación en eficiencia de transformers multimodales.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas de ScienceQA con imagen y opciones múltiples, adecuado para construir demos de tutoría científica en inglés con requisitos de memoria muy bajos (144 MB de pesos de atención).
- Experimentos de atención quirúrgica y destilación: sirve como referencia reproducible de un flujo `attention surgery` con manifiesto (`surgical_manifest.json`) y métricas de entrenamiento, útil para validar pipelines de compresión en modelos multimodales.
- Despliegue en GPU de consumo: con un pico de entrenamiento de 12,5 GB en RTX 3090 y un artefacto de 144 MB, es viable ejecutar inferencia en tarjetas de gama media (RTX 3060 12 GB, RTX 4070) para pruebas de concepto.
- Investigación sobre híbridos atención lineal/cuadrática: el esquema `hybrid_3_1` con seis capas de anclaje permite estudiar el equilibrio entre coste computacional y calidad de representación en un VLM de 0,5B.
- Generación de datasets sintéticos de preguntas visuales: el modelo puede producir respuestas candidatas sobre imágenes STEM para aumentar corpus de entrenamiento, siempre con validación humana posterior.
- Integración en pipelines de CI para regresión de modelos: al ser un artefacto pequeño y con métricas declaradas (accuracy 42,50 %, PPL 3,17), puede usarse como caso de prueba en suites de evaluación de operadores personalizados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Métrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagen, validación) | 63,75 | 39,38 | 42,50 | +3,12 |
| Perplejidad en ScienceQA (subconjunto con imagen, validación) | 2,45 | 238,57 | 3,17 | -235,40 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de atención ocupa 144,22 MB en FP16 y el pico de entrenamiento registrado fue de 12.465 MB en una RTX 3090 (24 GB), por lo que la inferencia completa con torre visual y decodificador Qwen2 de 0,5B debería caber holgadamente en 8-12 GB.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (usada en el entrenamiento); cualquier GPU con soporte Triton y al menos 8 GB de VRAM es candidata razonable.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070 y superiores.
- Opciones de despliegue: el modelo se carga mediante `neuralops.hub.load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo (233 pasos) tardó 120,3 segundos en RTX 3090, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-triton-cosformer-scienceqa` | ~0,5B (base) | No disponible | 42,50 % accuracy, PPL 3,17 (subconjunto con imagen, validación) | MIT | Hugging Face (62 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | 63,75 % accuracy, PPL 2,45 (profesor declarado) | No disponible en la información | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y al checkpoint quirúrgico; no se dispone de datos de otros VLMs comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se garantiza rendimiento en otros idiomas.
- La precisión declarada (42,50 %) es sustancialmente inferior a la del profesor (63,75 %), una caída de más de 21 puntos porcentuales, por lo que no es adecuado para tareas de razonamiento visual de alta exigencia.
- Los resultados de benchmarks no están verificados (`verified: false` en el model-index) y proceden únicamente del autor.
- El checkpoint guarda solo los pesos de atención modificados y los layernorms del decodificador; requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto quirúrgico para su uso completo.
- La dependencia del ecosistema NeuralOps (`neuralops.hub`, operador Triton) limita la portabilidad a frameworks estándar como transformers, vLLM o llama.cpp.
- La atención lineal Cosformer puede degradar el modelado de dependencias de largo alcance; el esquema híbrido con seis capas cuadráticas mitiga parcialmente este efecto, pero no lo elimina.
- Riesgo de alucinación en preguntas visuales abiertas: no se reportan evaluaciones de fidelidad ni de calibración.
- Licencia MIT: permite uso comercial, pero el modelo base y los componentes congelados (SigLIP, Qwen2) pueden tener licencias propias que deben verificarse antes de producción.
- El modelo está especializado en ScienceQA; su generalización a otros dominios visuales no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-triton-cosformer-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de TritonCosformerAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/triton_cosformer.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
