# Hooshaai/llava-qwen-0.5b-samba-moe-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-samba-moe-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor Hooshaai dentro del ecosistema NeuralOps. El modelo sustituye parte de las capas de atencion del decoder Qwen2 por bloques hibridos SSM/MoE (`SambaMoEBlock`, clave de registro `samba_moe`), aplicando una "cirugia de atencion" sobre 18 de las 24 capas y manteniendo 6 capas de atencion cuadratica como anclas. El resultado es un artefacto de pesos de 910,19 MB frente a los 1,66 GB del base en FP16, es decir, un 46,5 % menos de huella en disco.

El modelo esta ajustado y destilado sobre el subconjunto con imagenes de ScienceQA (validacion), una tarea de razonamiento visual STEM. Su interes practico es servir como demostracion reproducible de una tecnica de compresion arquitectonica: reemplazar atencion cuadratica por bloques SSM/MoE con copia de pesos preentrenados y destilacion de conocimiento, consiguiendo un modelo mas pequeno que conserva una precision razonable en una tarea concreta. Con 0,5B parametros de base y un pipeline `image-text-to-text`, esta pensado para entornos con recursos limitados y para investigacion sobre eficiencia de modelos multimodales.

Es relevante ahora porque ilustra una via de compresion de VLMs pequenos que no requiere reentrenar desde cero: solo se modifican y guardan las capas de atencion afectadas y los layernorms del decoder, mientras que el vision tower SigLIP, el proyector MLP y los MLP/embeddings del decoder permanecen congelados y excluidos del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida LLaVA (SigLIP + proyector MLP + decoder Qwen2 de 24 capas) con sustitucion de atencion por bloques SambaMoE (SSM/MoE) en 18/24 capas |
| Parametros totales | no disponible (modelo base de 0,5B; el artefacto guardado contiene 1074 tensores de atencion en FP16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, formato `attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un vision tower SigLIP congelado de 27 capas, un proyector MLP de 2 capas y un decoder Qwen2 de 24 capas con dimension 1024, 16 cabezas y head_dim 64. La intervencion quirurgica sustituye la atencion en 18 de las 24 capas del decoder por bloques `SambaMoEBlock` (familia `ssm`, con arquitectura hibrida SambaMoE: SAMBA-M3 + REAP-MoE y copia de pesos preentrenados), bajo un esquema `hybrid_3_1`. Se conservan 6 capas de atencion cuadratica como anclas en los indices `[3, 7, 11, 15, 19, 23]`. Permanecen congelados y fuera del artefacto el vision tower, el proyector multimodal, los MLP del decoder y los embeddings; solo se guardan las 18 capas de atencion modificadas y los layernorms entrenados del decoder.

El ajuste se realiza mediante destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA (`derek-thomas/ScienceQA`, split de validacion). El entrenamiento consta de 44 pasos de optimizacion (15 en la etapa 1 y 29 en la etapa 2), con una duracion total de 120,5 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, alcanzando un pico de 20.312 MB de VRAM. La evaluacion comparativa reportada por el autor muestra que la destilacion recupera practicamente la precision del baseline pre-destilacion (42,50 % -> 43,75 %) y reduce drasticamente la perplejidad (1.158,13 -> 3,99), aunque sigue lejos del profesor (63,75 % de precision y 2,45 de perplejidad).

## Capacidades

- Generacion de texto condicionada por imagen (`image-text-to-text`) con formato conversacional.
- Respuesta a preguntas visuales sobre contenido STEM, orientada al formato de opcion multiple de ScienceQA.
- Razonamiento multimodal de un solo turno o multi-turno segun la plantilla de chat incluida (`chat_template.json`).
- Soporte de plantilla de chat y tokenizador BPE rapido con ficheros `tokenizer.json`, `vocab.json` y `merges.txt`.
- Capacidad multilingue limitada al ingles (`en`).
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de compresion arquitectonica: el checkpoint permite reproducir el experimento de sustitucion de atencion por bloques SambaMoE sobre un VLM pequeno y medir el impacto en precision y perplejidad frente al modelo base.
- Investigacion sobre destilacion de conocimiento en VLMs: sirve como caso de estudio de recuperacion de perplejidad tras una cirugia agresiva de capas (de 1.158,13 a 3,99 en 44 pasos).
- Clasificacion y respuesta de preguntas STEM con imagenes: puede usarse para responder preguntas de opcion multiple sobre diagramas y figuras cientificas en el dominio de ScienceQA.
- Despliegue en entornos con VRAM limitada: su artefacto de 910,19 MB en FP16 y su base de 0,5B lo hacen viable en GPUs de consumo, a diferencia de VLMs de mayor tamano.
- Prototipado de asistentes educativos visuales en ingles: integrable en demos que reciben una imagen y una pregunta y devuelven una respuesta breve.
- Banco de pruebas para comparar arquitecturas hibridas SSM/MoE frente a atencion cuadratica en tareas de razonamiento visual.
- Referencia para pipelines de "attention surgery" reproducibles: el manifiesto `surgical_manifest.json` con `schema_version=neuralops.surgery/v2` documenta la topologia modificada y permite auditar que componentes se guardaron.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Metrica | Profesor (base) | Pre-destilacion / zero-shot | Post-destilacion / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 42,50 | 43,75 | +1,25 |
| Perplejidad en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 1.158,13 | 3,99 | -1.154,14 |

Tarea evaluada: `visual-question-answering` sobre `derek-thomas/ScienceQA`, split `validation`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio un pico de 20.312 MB en una RTX 3090 de 24 GB. El artefacto en disco ocupa 910,19 MB en FP16.
- GPU recomendadas: no disponible; el autor reporta entrenamiento en NVIDIA GeForce RTX 3090 (24 GB).
- Compatibilidad con GPU de consumo: por el tamano del artefacto (910,19 MB) y la base de 0,5B, es previsible que quepa en GPUs de consumo con suficiente VRAM, aunque no se publican requisitos minimos.
- Opciones de despliegue: la model card proporciona un ejemplo con la libreria `neuralops` (`load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El unico dato de telemetria temporal es la duracion de entrenamiento (120,5 s para 44 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-samba-moe-scienceqa` | base 0,5B (artefacto de atencion de 910,19 MB) | no disponible | 43,75 % de precision y 3,99 de perplejidad en ScienceQA (validacion) | MIT | Hugging Face (46 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | 0,5B | no disponible | profesor reportado: 63,75 % de precision y 2,45 de perplejidad en ScienceQA | no disponible en la informacion | Hugging Face |
| Otros VLMs pequenos de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible comparativas con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Precision final de 43,75 % en ScienceQA, muy por debajo del 63,75 % del modelo profesor: la compresion arquitectonica degrada notablemente el rendimiento.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- El modelo esta especializado en el dominio de ScienceQA y en ingles; no hay evidencia de generalizacion a otras tareas visuales o idiomas.
- La longitud de contexto, los parametros activos y las opciones de cuantizacion no estan documentadas.
- El artefacto guardado contiene solo 1074 tensores de atencion y layernorms del decoder; requiere el modelo base y la libreria `neuralops` para cargarse correctamente, por lo que no es un checkpoint autonomo en formatos estandar como GGUF.
- La model card incluye un ejemplo de codigo que referencia el identificador `tahamajs/llava-qwen-0.5b-samba-moe-scienceqa`, distinto del ID del repositorio (`Hooshaai/llava-qwen-0.5b-samba-moe-scienceqa`); conviene verificar cual es la ruta valida antes de integrarlo.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez.
- Licencia MIT: permite uso comercial segun los terminos de la licencia del proyecto NeuralOps enlazada en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-samba-moe-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Implementacion del bloque SambaMoE en NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/samba_moe.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
