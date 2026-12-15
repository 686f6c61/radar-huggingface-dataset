# Hooshaai/llava-qwen-0.5b-spectraformer-attention-scienceqa

## Resumen

`llava-qwen-0.5b-spectraformer-attention-scienceqa` es un checkpoint multimodal vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante un proceso de "cirugia de atencion" (attention surgery) llevado a cabo con la libreria NeuralOps. El autor, Hooshaai, sustituye la atencion cuadratica estandar en 18 de las 24 capas del decoder Qwen2 por una atencion lineal denominada SpectraformerAttention, basada en kernelizacion con caracteristicas aleatorias, manteniendo seis capas ancla cuadraticas para preservar capacidad expresiva.

El modelo se ha afinado sobre el subconjunto con imagenes de ScienceQA (validacion) mediante destilacion de conocimiento en dos etapas, y se distribuye como un delta quirurgico de solo 259,26 MB en safetensors FP16, lo que supone un 84,8 % menos de peso que el modelo base completo (1,66 GB). Su relevancia practica radica en demostrar un flujo de compresion modular de VLMs pequenos (0,5B) con trazabilidad completa del manifiesto quirurgico y telemetria de entrenamiento reproducible.

La arquitectura subyacente combina una torre de vision SigLIP congelada, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimension oculta 1024 y 16 cabezas de atencion. El pipeline declarado es `image-text-to-text` y el idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: SigLIP congelado + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal Spectraformer en 18/24 capas |
| Parametros totales | no disponible (modelo base de ~0,5B; delta guardado de 516 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos guardados en `attention_only_fp16`); no se declaran otras |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 259,26 MB) + manifiesto JSON (`surgical_manifest.json`) |

## Arquitectura y entrenamiento

El checkpoint parte de `llava-hf/llava-interleave-qwen-0.5b-hf` y aplica una cirugia selectiva: se reemplaza la atencion cuadratica por `SpectraformerAttention` (familia `linear`, atencion lineal en tiempo exacto mediante kernelizacion con caracteristicas aleatorias) en 18 de las 24 capas del decoder, con patron `hybrid_3_1`. Las capas `[3, 7, 11, 15, 19, 23]` permanecen como anclas cuadraticas, y se congelan la torre de vision SigLIP (27 capas), el proyector multimodal, los MLP del decoder y los embeddings. Solo se entrenan las capas de atencion modificadas y los layernorms del decoder.

El ajuste se realizo sobre el split de validacion del subconjunto con imagenes de `derek-thomas/ScienceQA` mediante destilacion de conocimiento en dos etapas (129 + 166 pasos, 295 en total) durante 120,2 segundos en una NVIDIA RTX 3090 (24 GB), con un pico de VRAM de 15.668 MB. El delta final ocupa 271.852.720 bytes (259,26 MB) y el paquete completo 274,45 MB, frente a los 1,66 GB del modelo base, lo que supone un ahorro de 1,41 GB (6,56x mas pequeno).

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en ingles.
- Razonamiento visual sobre preguntas de tipo STEM con opciones multiples (formato ScienceQA).
- Respuesta a preguntas visuales de un solo turno y conversacionales basicas segun el pipeline declarado.
- Soporte de chat mediante `chat_template.json` incluido en el repositorio.
- No se declara soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Evaluacion de tecnicas de atencion lineal en VLMs: el checkpoint sirve como referencia reproducible para comparar SpectraformerAttention frente a atencion cuadratica en tareas de razonamiento visual, gracias al manifiesto `surgical_manifest.json` y a `training_metrics.json` incluidos.
- Investigacion en destilacion de conocimiento sobre modelos pequenos: la telemetria de dos etapas (pre-KD 42,50 % de accuracy, post-KD 38,12 %) permite estudiar el equilibrio entre compresion y rendimiento en un presupuesto de 15,7 GB de VRAM en una RTX 3090.
- Prototipado de asistentes educativos de ciencias en ingles: el modelo responde preguntas de ScienceQA con imagen y opciones, adecuado para demos de bajo coste en entornos academicos.
- Despliegue en hardware de consumo: el delta de 259 MB y el modelo base de 0,5B permiten cargar el conjunto en GPUs de gama media con cuantizacion FP16, util para pruebas locales de pipelines VLM.
- Audicion de artefactos quirurgicos: los ficheros `surgical_manifest.json` (schema `neuralops.surgery/v2`, 516 tensores) y `config.json` permiten verificar integridad y topologia de las capas modificadas en pipelines de CI.
- Generacion de preguntas y respuestas visuales de bajo coste en entornos sin GPU dedicada: al ser un VLM de 0,5B con atencion lineal en la mayoria de capas, el coste computacional por token es reducido frente a VLMs de mayor tamano.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Teacher baseline | Pre-KD (zero-shot) | Post-KD (final) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (Image-Bearing STEM Subset, validation) | 63,75 | 42,50 | 38,12 | -4,38 |
| Perplexity en ScienceQA (Image-Bearing STEM Subset, validation) | 2,45 | 200,85 | 3,63 | -197,22 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento consumio un pico de 15.668 MB en una RTX 3090 (24 GB) con el modelo base y el delta; la inferencia en FP16 del conjunto completo (base 1,66 GB + delta 259 MB) deberia caber en GPUs consumer de 8-12 GB, aunque no se proporciona una medicion explicita.
- GPU recomendadas: NVIDIA RTX 3090 (usada en el entrenamiento); cualquier GPU con al menos 8 GB de VRAM es candidata razonable para inferencia en FP16, sin datos confirmados.
- Cabe en consumer GPU: si, segun el tamano del artefacto (274,45 MB el paquete, 1,66 GB el base), aunque no hay mediciones de inferencia publicadas.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato temporal es la duracion de entrenamiento (120,2 s para 295 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-spectraformer-attention-scienceqa` | ~0,5B (base) | no disponible | 38,12 % accuracy (validacion, declarado) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | ~0,5B | no disponible | 63,75 % accuracy (baseline declarado) | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Caida de rendimiento frente al teacher: la accuracy pasa de 63,75 % a 38,12 % (-25,63 puntos porcentuales), lo que limita su uso en produccion para tareas STEM exigentes.
- El ajuste se realizo unicamente sobre el split de validacion de ScienceQA, lo que plantea riesgo de sobreajuste al conjunto de evaluacion.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.
- La carga requiere la libreria NeuralOps (`neuralops.hub.load_surgeried_model`), no el stack estandar de transformers; el checkpoint es un delta quirurgico que depende del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`.
- Los resultados de benchmarks estan marcados como `verified: false` en el model-index.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de sesgo ni de robustez publicadas.
- La licencia MIT se enlaza a un fichero del repositorio `tahamajs/NeuralOps`; conviene verificar compatibilidad con el modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-spectraformer-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion SpectraformerAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/spectraformer_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
