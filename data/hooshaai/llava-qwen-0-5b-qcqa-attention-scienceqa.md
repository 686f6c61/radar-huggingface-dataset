# Hooshaai/llava-qwen-0.5b-qcqa-attention-scienceqa

## Resumen

`llava-qwen-0.5b-qcqa-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor Hooshaai dentro del ecosistema NeuralOps. El modelo aplica una "cirugia de atencion" (attention surgery) sobre 18 de las 24 capas del decoder Qwen2, sustituyendo la atencion estandar por el operador `QCQAAttention` (Quality and Capacity-Aware Grouped Query Attention), y se ha ajustado mediante destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA.

La relevancia de este checkpoint no es tanto su rendimiento bruto como su caracter experimental: demuestra que es posible comprimir y modificar quirurgicamente un VLM de 0,5B parametros hasta reducir el artefacto de pesos a 370,67 MB (un 78,2 % menos que el base en FP16, 1,66 GB), manteniendo e incluso mejorando ligeramente la precision respecto al profesor (68,12 % frente a 63,75 % en ScienceQA, subconjunto con imagenes, split de validacion). Todo el proceso de destilacion se ejecuto en una unica RTX 3090 de 24 GB con 0 MB de VRAM dedicada al profesor, gracias a una arquitectura de cache offline de representaciones.

El modelo esta pensado para investigacion en eficiencia de atencion y destilacion multimodal, no como un asistente generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion QCQA en 18/24 capas |
| Parametros totales | no disponible (modelo base de 0,5B; el artefacto guardado contiene 750 tensores de atencion y layernorms del decoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP16; el autor no documenta variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, 370,67 MB) + `surgical_manifest.json` (schema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM que combina una torre de vision SigLIP congelada de 27 capas, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La modificacion quirurgica sustituye el modulo `self_attn` en 18 de las 24 capas del decoder por el operador `QCQAAttention` (familia "modern" en el registro de NeuralOps), manteniendo como anclas cuadraticas las capas `[3, 7, 11, 15, 19, 23]` segun el patron `hybrid_3_1`. Quedan congelados y excluidos del guardado la torre de vision, el proyector multimodal, los MLP del decoder y los embeddings; solo se serializan las atenciones modificadas y los layernorms del decoder entrenados.

El ajuste se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA` (subconjunto con imagenes, validacion). El entrenamiento consto de 292 pasos de optimizacion en dos etapas (127 en la etapa 1 y 165 en la etapa 2), con una duracion total de 120,6 segundos y un pico de VRAM de 16.091 MB en una NVIDIA GeForce RTX 3090. La model card no detalla la composicion exacta del dataset, hiperparametros de destilacion ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imagenes y texto intercalados, en el dominio STEM de ScienceQA.
- Generacion de texto conversacional multimodal en ingles (pipeline `image-text-to-text`).
- Razonamiento visual de un solo turno orientado a preguntas de ciencias con apoyo de imagen.
- Soporte de plantilla de chat (`chat_template.json`) para formateo conversacional.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni vision de video.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en eficiencia de atencion: el checkpoint permite reproducir y comparar el operador `QCQAAttention` frente a atencion cuadratica estandar en un VLM pequeno, usando el manifiesto quirurgico para auditar que capas se modificaron y cuales quedaron como anclas.
- Destilacion de bajo coste en hardware consumer: sirve como referencia de un flujo completo de destilacion offline de representaciones que entrena en 120,6 segundos con 16 GB de VRAM en una RTX 3090, replicable para otros dominios STEM.
- Evaluacion de compresion de artefactos: con 370,67 MB frente a 1,66 GB del base, es util para estudiar el impacto de reducir el peso en disco un 78,2 % sobre la precision en tareas visuales.
- Prototipado de asistentes educativos de ciencias: para preguntas de ScienceQA con imagen, el modelo alcanza 68,12 % de precision en validacion, suficiente para demos academicas y pruebas de concepto en aula o tutoria STEM.
- Benchmarking de operadores de atencion: integrable en pipelines de comparacion de capas hibridas (patron 3:1) midiendo perplejidad (2,38 en el split de validacion) y precision frente a variantes cuadraticas.
- Estudio de recuperacion tras cirugia de atencion: la model card reporta una caida a 31,87 % de precision en zero-shot tras la cirugia y una recuperacion a 68,12 % tras la destilacion, lo que lo convierte en un caso de estudio de "attention surgery" y post-entrenamiento correctivo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ScienceQA, subconjunto con imagenes, split de validacion:

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 31,87 | 68,12 | +36,25 (frente a pre-KD); +4,37 frente al profesor |
| Perplejidad | 2,45 | 5,22 | 2,38 | -2,84 (frente a pre-KD); -0,07 frente al profesor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto de pesos ocupa 370,67 MB en FP16, por lo que la inferencia completa (incluyendo torre de vision y decoder) deberia caber holgadamente en GPUs consumer de 8 GB o menos, aunque el autor no publica cifras de inferencia.
- VRAM de entrenamiento documentada: pico de 16.091 MB en una NVIDIA GeForce RTX 3090 (24 GB) para la destilacion offline.
- GPU recomendadas: RTX 3090 (validada por el autor para entrenamiento); para inferencia, cualquier GPU con al menos 4-8 GB de VRAM es plausible segun el tamano del artefacto, aunque no esta verificado.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 y superiores; no confirmado por el autor.
- Opciones de despliegue: la model card solo documenta carga mediante `neuralops.hub.load_surgeried_model` con la libreria `neuralops`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-qcqa-attention-scienceqa` | ~0,5B (base) | no disponible | 68,12 % en ScienceQA (imagenes, val) | MIT | Hugging Face, 44 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | no disponible | 63,75 % en ScienceQA segun el autor de esta ficha | no disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos solidos es frente a su propio modelo base, que actua como profesor en la destilacion. No se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se ha hecho exclusivamente sobre ScienceQA (subconjunto con imagenes), por lo que el rendimiento fuera de preguntas STEM con imagen no esta caracterizado.
- Solo ingles: el modelo no declara soporte multilingue.
- Riesgo de alucinacion: no evaluado por el autor; al ser un modelo de 0,5B ajustado en un dominio estrecho, es esperable una fiabilidad baja en preguntas abiertas.
- Artefacto parcial: el repositorio no contiene los pesos completos del modelo, sino un delta quirurgico (`attention_weights.safetensors`) que requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto con la libreria `neuralops`. No es un checkpoint autonomo en formatos estandar como transformers o GGUF.
- Dependencia de una libreria no estandar: `neuralops` (con enlace a GitHub del autor) no es una libreria mainstream; el despliegue en produccion con vLLM, TGI o llama.cpp no esta soportado.
- Metricas no verificadas: los resultados de ScienceQA estan marcados como `verified: false` en el model-index; proceden exclusivamente del autor.
- Sesgos: no documentados; al entrenarse en un dataset educativo en ingles, es previsible sesgo hacia ese dominio y ese idioma.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base y la libreria `neuralops` pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Autor con escasa traccion: 44 descargas y 0 likes en el momento de la consulta; sin comunidad ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-qcqa-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `QCQAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/qcqa_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
