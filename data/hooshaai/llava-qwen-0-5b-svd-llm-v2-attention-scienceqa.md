# Hooshaai/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` es un checkpoint de investigacion derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una tecnica propia del autor llamada `svd_llm_v2_attention`, que factoriza por SVD las capas de atencion de 18 de las 24 capas del decoder Qwen2 y anade adaptadores LoRA de recuperacion entrenados por destilacion. El modelo conserva el tower de vision SigLIP congelado, el proyector MLP de dos capas y seis capas de atencion cuadratica intactas (indices 3, 7, 11, 15, 19 y 23), formando un esquema hibrido 3:1.

El propio autor lo etiqueta explicitamente como resultado negativo y artefacto de diagnostico, no como checkpoint desplegable: la precision en ScienceQA (subconjunto con imagenes, split de validacion) cae al 38,12 % frente al 63,75 % del modelo profesor, una perdida de 25,63 puntos porcentuales, con una perplejidad de 3,04. La utilidad del repositorio es documentar un modo de fallo de la cirugia de atencion por SVD bajo destilacion offline corta, no ofrecer un VLM competitivo.

Su relevancia es metodologica: muestra que factorizar la atencion en matrices U, Sigma y V^H con adaptadores LoRA de recuperacion reduce el artefacto en disco a 94,82 MB (un 94,4 % menos que el base FP16 de 1,66 GB) pero degrada gravemente el razonamiento visual cuando el presupuesto de destilacion es de solo 274 pasos y 120 segundos en una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: tower de vision SigLIP congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion SVD factorizada en 18/24 capas con 6 anclas cuadraticas |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B (denominacion del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (formato `attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (safetensors FP16, solo delta de atencion y layernorms del decoder) |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf`, un VLM que combina un encoder de vision SigLIP congelado, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimension oculta 1024 y 16 cabezas de atencion de dimension 64. La cirugia `svd_llm_v2_attention` sustituye la atencion estandar en 18 de las 24 capas por una atencion factorizada por SVD con buffers explicitos U, Sigma y V^H, mas adaptadores LoRA entrenables para recuperar capacidad. Las capas 3, 7, 11, 15, 19 y 23 mantienen atencion cuadratica completa (patron `hybrid_3_1`), y quedan congelados el tower de vision, el proyector multimodal, los MLP del decoder y los embeddings.

El entrenamiento consistio en destilacion por capas offline en dos etapas (120 pasos en la etapa 1 y 154 en la etapa 2, 274 en total) sobre el dataset `derek-thomas/ScienceQA`, con una duracion total de 120,2 segundos y un pico de VRAM de 17 252 MB en una RTX 3090 de 24 GB. Solo se guardaron y entrenaron las 18 capas de atencion modificadas y los layernorms del decoder, con 498 tensores serializados. El resultado es un delta de pesos de 94,82 MB (99 426 072 bytes) frente a los 1,66 GB del base FP16, una reduccion del 94,4 % (17,94 veces menor). No se menciona RLHF, DPO ni datos adicionales fuera de ScienceQA.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual basico sobre diagramas y figuras de ScienceQA, aunque con precision muy degradada (38,12 %).
- Formato conversacional con plantilla de chat incluida (`chat_template.json`).
- Soporte multilingue limitado al ingles.
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni capacidades de agente multi-paso.
- Capacidad de recuperacion parcial tras compresion SVD: la perplejidad baja de 11,61 en cero-shot a 3,04 tras la destilacion, frente a 2,45 del profesor.

## Casos de uso

- Investigacion sobre compresion de atencion: sirve como referencia reproducible de un modo de fallo concreto (SVD de atencion mas LoRA) para comparar frente a otras tecnicas de cirugia de capas en VLMs pequenos.
- Auditoria de artefactos de destilacion: el manifiesto `surgical_manifest.json` (esquema `neuralops.surgery/v2`, 498 tensores) permite verificar que prefijos se modificaron y cuales quedaron congelados en experimentos de poda o factorizacion.
- Docencia y divulgacion: ejemplo practico de que una reduccion del 94,4 % en el peso en disco no implica una perdida proporcional de calidad, y de como medir el coste real en precision frente al profesor.
- Validacion de pipelines de evaluacion multimodal: el par accuracy/perplejidad en ScienceQA con imagenes permite comprobar que un harness de evaluacion de NeuralOps funciona de extremo a extremo.
- Reproduccion de telemetria de entrenamiento: los datos de `training_metrics.json` (274 pasos, 120,2 s, 17 252 MB de pico) permiten calibrar presupuestos de destilacion en GPUs de consumo.
- Base para experimentos de recuperacion: los adaptadores LoRA entrenados y los buffers SVD pueden reutilizarse como punto de partida en estudios con presupuestos de destilacion mayores, aunque el checkpoint actual no es apto para produccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (base) | Cero-shot tras cirugia | Final tras destilacion | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 37,50 | 38,12 | +0,62 pp frente a cero-shot; -25,63 pp frente al profesor |
| Perplejidad en ScienceQA (validacion) | 2,45 | 11,61 | 3,04 | -8,57 frente a cero-shot |

Telemetria de entrenamiento: RTX 3090 (24 GB), 274 pasos de optimizacion (120 en etapa 1, 154 en etapa 2), 120,2 segundos, pico de 17 252 MB de VRAM, marca temporal 2026-11-11T10:38:15Z.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; el delta de pesos ocupa 94,82 MB en FP16, pero la inferencia completa requiere cargar el modelo base `llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) junto con el tower SigLIP y el proyector.
- GPU recomendadas: el autor valido el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 17 252 MB; para inferencia de un VLM de 0,5B en FP16 el requisito es muy inferior.
- GPU de consumo: cabe con holgura en GPUs de consumo de 8 GB o mas en FP16, y previsiblemente en GPUs de 4-6 GB con cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: la libreria declarada es `neuralops`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `attention_only_fp16` con buffers SVD y LoRA no es estandar en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA | Licencia | Estado |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` | 0,5B (base) | No disponible | 38,12 % accuracy, PPL 3,04 | MIT | Artefacto de diagnostico (resultado negativo) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % accuracy, PPL 2,45 | No disponible en la informacion | Checkpoint desplegable de referencia |
| Otros VLMs de ~0,5B (p. ej. variantes LLaVA-Qwen o SmolVLM) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al par profesor-alumno porque la informacion proporcionada no incluye datos de terceros.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: la precision cae 25,63 puntos porcentuales respecto al profesor; el repositorio se conserva como artefacto de diagnostico, no como checkpoint para despliegue.
- La destilacion fue muy corta (274 pasos, 120,2 segundos), por lo que las conclusiones sobre la tecnica SVD quedan condicionadas a ese presupuesto.
- Riesgo elevado de respuestas incorrectas o incoherentes en preguntas visuales fuera del dominio STEM de ScienceQA.
- Solo ingles; no hay soporte multilingue documentado.
- Licencia MIT, permisiva para uso comercial, pero la idoneidad tecnica del checkpoint para produccion es nula segun el propio autor.
- El formato de pesos no es estandar (`attention_only_fp16` con manifiesto de cirugia), lo que complica su carga en motores de inferencia habituales.
- No se documentan sesgos especificos, pero al estar ajustado solo sobre ScienceQA cabe esperar un sesgo fuerte hacia ese dominio y formato de pregunta.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de la capa: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_llm_v2_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
