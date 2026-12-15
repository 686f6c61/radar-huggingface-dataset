# Hooshaai/llava-qwen-0.5b-samba-m3-scienceqa

## Resumen

llava-qwen-0.5b-samba-m3-scienceqa es un checkpoint multimodal vision-lenguaje publicado por Hooshaai dentro del marco NeuralOps, derivado de llava-hf/llava-interleave-qwen-0.5b-hf. El modelo aplica una cirugía de atención sobre 18 de las 24 capas del decodificador Qwen2: sustituye la atención cuadrática por bloques híbridos SAMBA-M3 (atención local de ventana deslizante combinada con un componente SSM tipo Mamba espectral), manteniendo seis capas de anclaje cuadráticas en los índices 3, 7, 11, 15, 19 y 23. El resultado es un artefacto de 296,34 MB en safetensors FP16, un 82,6 % más pequeño que el modelo base completo (1,66 GB).

El checkpoint se ha ajustado mediante destilación de conocimiento sobre el subconjunto con imágenes de ScienceQA (split de validación), partiendo de una precisión cero-shot del 33,75 % y alcanzando el 56,88 % tras la destilación, frente al 63,75 % del profesor. Es relevante porque demuestra una receta reproducible de compresión estructural para modelos visión-lenguaje pequeños, entrenada en una única RTX 3090 en 120,7 segundos y 91 pasos de optimización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas sustituidas por bloques SAMBA-M3 (atención local de ventana deslizante + SSM espectral) |
| Parametros totales | No disponible (el modelo base Qwen2-0.5B ronda los 500 M, pero el autor no declara el recuento exacto del checkpoint cirugido) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, 296,34 MB, FP16) |

## Arquitectura y entrenamiento

La arquitectura parte de llava-interleave-qwen-0.5b-hf: una torre de visión SigLIP congelada (27 capas), un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión 1024, 16 cabezas de atención y head_dim de 64. La intervención NeuralOps sustituye el módulo `self_attn` en 18 de las 24 capas por bloques `SAMBAM3Block` (familia SSM), bajo un esquema híbrido 3:1 que conserva atención cuadrática en las capas 3, 7, 11, 15, 19 y 23 como anclas. La torre de visión, el proyector, los MLP del decodificador y los embeddings permanecen congelados y no se incluyen en el artefacto serializado.

El ajuste se realizó con destilación de conocimiento en dos etapas (31 + 60 pasos, 91 en total) sobre ScienceQA, en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 15.121 MB de VRAM y una duración total de 120,7 segundos. La precisión pasó del 33,75 % en cero-shot al 56,88 % tras la destilación, y la perplejidad bajó de 3,23 a 2,54, acercándose al profesor (63,75 % de precisión y 2,45 de perplejidad). El manifiesto `surgical_manifest.json` (schema `neuralops.surgery/v2`) registra 660 tensores guardados en formato `attention_only_fp16`.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes con contenido STEM, evaluada específicamente en ScienceQA.
- Generación de texto condicionada por imagen mediante el pipeline `image-text-to-text`.
- Razonamiento multimodal de un solo turno orientado a preguntas de opción múltiple con letra de opción.
- Formato conversacional con plantilla de chat (`chat_template.json` incluido en el repositorio).
- Procesamiento de imágenes mediante preprocesador SigLIP configurado en el repositorio.
- Capacidad multilingüe limitada al inglés.
- No se declara soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni vídeo.

## Casos de uso

- Evaluación de técnicas de cirugía de atención: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atención cuadrática por bloques SSM híbridos en un VLM de 0,5 B, comparando precisión y perplejidad frente al profesor.
- Investigación en destilación de conocimiento multimodal: permite reproducir el pipeline de dos etapas (31 + 60 pasos) sobre ScienceQA en una única GPU de consumo, con telemetría completa de VRAM y duración.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas con imagen y opciones de respuesta, adecuado para experimentos de tutoría automática en ciencias a pequeña escala.
- Compresión de modelos visión-lenguaje para despliegue en el borde: el artefacto de 296,34 MB (frente a 1,66 GB del base) facilita pruebas de despliegue en entornos con almacenamiento y memoria limitados.
- Benchmarking de arquitecturas híbridas SSM/atención: útil para comparar variantes del zoo NeuralOps (`samba_m3` frente a otras cirugías) bajo el mismo protocolo de evaluación.
- Docencia y divulgación técnica: ejemplo práctico de cómo se modifica un decodificador Qwen2 capa a capa y se serializa únicamente el delta quirúrgico con un manifiesto verificable.
- Validación de pipelines de carga con la API `neuralops.hub.load_surgeried_model`, útil para equipos que integren el ecosistema NeuralOps en sus flujos de inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imágenes, split de validación:

| Metrica | Profesor (base) | Cero-shot previo a KD | Final tras KD | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 33,75 | 56,88 | +23,13 |
| Perplejidad | 2,45 | 3,23 | 2,54 | -0,69 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió un pico de 15.121 MB en una RTX 3090, por lo que la inferencia en FP16 debería caber holgadamente en GPUs de 8-12 GB, aunque el autor no publica cifras de inferencia.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la hardware de entrenamiento declarada; cualquier GPU con al menos 8 GB debería ser suficiente para inferencia en FP16, si bien no hay mediciones publicadas.
- Cabe en GPU de consumo: sí, según el tamaño del artefacto (296,34 MB de pesos) y el pico de entrenamiento de 15 GB.
- Opciones de despliegue: la model card documenta la API `neuralops.hub.load_surgeried_model`; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Notas |
|---|---|---|---|---|---|
| llava-qwen-0.5b-samba-m3-scienceqa | No disponible (base ~0,5 B) | No disponible | 56,88 % accuracy, PPL 2,54 | MIT | 18/24 capas SAMBA-M3, artefacto de 296,34 MB |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | ~0,5 B | No disponible | 63,75 % accuracy, PPL 2,45 | No disponible en la información | Modelo base completo (1,66 GB) |
| Otras variantes del zoo NeuralOps | No disponible | No disponible | No disponible | MIT (según repositorio NeuralOps) | No se detallan en la información proporcionada |

## Limitaciones y advertencias

- El checkpoint contiene únicamente los pesos quirúrgicos de atención (`attention_only_fp16`, 660 tensores); requiere cargar la torre de visión, el proyector y el resto de componentes desde el modelo base llava-hf/llava-interleave-qwen-0.5b-hf.
- La evaluación se limita a ScienceQA (subconjunto con imágenes, validación) y los resultados están marcados como no verificados (`verified: false`) en el model-index.
- Pérdida de precisión respecto al profesor: 56,88 % frente a 63,75 % (-6,87 puntos), y perplejidad ligeramente superior (2,54 frente a 2,45).
- El modelo solo declara inglés; no hay evidencia de capacidades multilingües.
- No se documentan sesgos, riesgos de alucinación específicos ni evaluaciones de seguridad.
- El pipeline `neuralops` y la API `load_surgeried_model` no son estándar de facto; la integración con ecosistemas habituales (transformers, vLLM, llama.cpp) no está garantizada.
- La licencia MIT se enlaza a un LICENSE del repositorio NeuralOps; conviene verificar la compatibilidad con la licencia del modelo base antes de uso comercial.
- El autor no publica longitud de contexto, cuantizaciones soportadas, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-samba-m3-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación SAMBA-M3: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/samba_m3.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
