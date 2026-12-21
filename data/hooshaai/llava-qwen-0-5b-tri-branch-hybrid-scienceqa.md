# Hooshaai/llava-qwen-0.5b-tri-branch-hybrid-scienceqa

## Resumen

llava-qwen-0.5b-tri-branch-hybrid-scienceqa es un checkpoint multimodal de tipo vision-language derivado de llava-hf/llava-interleave-qwen-0.5b-hf mediante una tecnica de "attention surgery" (sustitucion selectiva de capas de atencion) implementada en la libreria NeuralOps. El modelo sustituye 18 de las 24 capas de atencion del decoder Qwen2 por un operador hibrido propietario denominado TriBranchHybridAttention (clave de registro `tri_branch_hybrid`), manteniendo congelados el vision tower SigLIP, el proyector MLP de dos capas y seis capas de atencion cuadratica ancla.

El resultado es un artefacto de solo 97,40 MB en safetensors FP16 (frente a 1,66 GB del modelo base completo, una reduccion del 94,3 %) que se distribuye como delta quirurgico y no como pesos completos. El checkpoint ha sido destilado sobre el subconjunto con imagenes de ScienceQA (validacion), alcanzando un 44,38 % de accuracy y una perplejidad de 3,19, frente al 63,75 % del profesor original.

Su relevancia es principalmente metodologica: sirve como referencia reproducible de cirugia de atencion y destilacion de conocimiento sobre un VLM pequeno (0,5B), con telemetria completa de entrenamiento (209 pasos, 120,2 s, 16,9 GB de VRAM pico en una RTX 3090). No es un modelo listo para produccion generalista, sino un experimento de investigacion empaquetado de forma auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: SigLIP congelado + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con 18/24 capas sustituidas por TriBranchHybridAttention (hibrido_3_1) |
| Parametros totales | No disponible (heredados del base LLaVA-Qwen-0.5B; el artefacto empaquetado contiene solo 534 tensores de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16 (weights_format=attention_only_fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirurgico `attention_weights.safetensors`, 97,40 MB) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de llava-interleave-qwen-0.5b-hf y aplica una cirugia de atencion sobre 18 de las 24 capas del decoder. Las capas `language_model.model.layers.{i}.self_attn` seleccionadas se reemplazan por el operador TriBranchHybridAttention, de familia `hybrid`, mientras que las capas de atencion cuadratica ancla en los indices [3, 7, 11, 15, 19, 23], los MLP del decoder, los embeddings, el proyector multimodal y el vision tower SigLIP de 27 capas permanecen congelados y excluidos del artefacto. Tambien se entrenan los layernorms del decoder.

El entrenamiento se realiza en dos etapas de destilacion de conocimiento: Stage 1 con 86 pasos y Stage 2 con 123 pasos (209 en total), completadas en 120,2 s sobre una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 16.953 MB de VRAM. El dataset empleado es derek-thomas/ScienceQA, en su subconjunto con imagenes de validacion. El manifiesto quirurgico (`schema_version=neuralops.surgery/v2`, `saved_tensor_count=534`) permite auditar exactamente que prefijos fueron modificados, lo que facilita reproducir o revertir la cirugia.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline image-text-to-text).
- Razonamiento visual sobre preguntas de ciencia y materias STEM con soporte de imagen.
- Respuesta a preguntas de opcion multiple (el ejemplo de la model card pide responder con la letra de la opcion).
- Formato conversacional con plantilla de chat (`chat_template.json`).
- Capacidad multilingue: solo ingles.
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Investigacion en eficiencia de atencion: el checkpoint permite comparar el operador TriBranchHybridAttention frente a la atencion cuadratica original sobre el mismo base, con metricas de accuracy y perplejidad ya registradas en ScienceQA.
- Reproduccion de experimentos de destilacion: el paquete incluye `training_metrics.json` y `surgical_manifest.json`, lo que permite replicar la configuracion de 209 pasos y validar el delta de +13,75 % de accuracy reportado.
- Evaluacion de tecnicas de "attention surgery" en VLMs pequenos: sirve como banco de pruebas para medir cuanto se degrada un modelo de 0,5B al sustituir 18 de sus 24 capas de atencion.
- Prototipado de asistentes educativos de ciencias en ingles: con 44,38 % de accuracy en ScienceQA, es adecuado para demos internas y validacion de pipeline, no para tutoria real.
- Estudio de compresion de artefactos: el delta de 97,40 MB frente a 1,66 GB del base ilustra una estrategia de distribucion de pesos quirurgicos que puede aplicarse a otros checkpoints.
- Base para fine-tuning adicional: al estar bajo licencia MIT y mantener intactos el vision tower y el proyector, se puede continuar el ajuste sobre tareas STEM concretas sin partir del modelo completo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 30,63 | 44,38 | +13,75 |
| Perplejidad en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 4,16 | 3,19 | -0,97 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto de atencion ocupa 97,40 MB en FP16, pero la inferencia requiere cargar ademas el vision tower SigLIP, el proyector y el resto del decoder Qwen2 del modelo base.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 16.953 MB.
- Cabe en GPU de consumo: si, segun la telemetria de entrenamiento en RTX 3090; no se confirma para GPUs de menor VRAM.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-tri-branch-hybrid-scienceqa | Base 0,5B (delta de atencion de 97,40 MB) | No disponible | 44,38 % accuracy / PPL 3,19 en ScienceQA (validacion) | MIT | Hugging Face (66 descargas, 0 likes) |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | 0,5B | No disponible | 63,75 % accuracy / PPL 2,45 en ScienceQA (validacion) | No disponible en la informacion | Hugging Face |
| Otros VLM pequenos de la familia LLaVA-Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El artefacto no contiene pesos completos: es un delta quirurgico que requiere el modelo base llava-hf/llava-interleave-qwen-0.5b-hf y la libreria NeuralOps para cargarse.
- La accuracy final (44,38 %) es 19,37 puntos inferior a la del profesor (63,75 %), por lo que el modelo no es apto para tareas STEM en produccion.
- Solo soporta ingles.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden exclusivamente del autor.
- Riesgo de alucinacion: no se documenta evaluacion de alucinaciones ni de sesgos; en un VLM de 0,5B con 18/24 capas de atencion sustituidas, el riesgo es alto.
- La licencia MIT se enlaza a un fichero del repositorio GitHub de NeuralOps; conviene verificar compatibilidad con la licencia del modelo base antes de uso comercial.
- La libreria `neuralops` no es un estandar de la comunidad (no es transformers, vLLM ni llama.cpp), lo que limita la portabilidad del checkpoint.
- La model card no documenta longitud de contexto, cuantizaciones alternativas ni latencia, datos necesarios para planificar un despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-tri-branch-hybrid-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/tri_branch_hybrid_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: derek-thomas/ScienceQA (referenciado en la model card)
